"""Validate Meta-CKR YAML or JSON documents."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "schema" / "ckr.schema.json"

ALLOWED_TYPES = {
    "claim",
    "fact",
    "rule",
    "constraint",
    "requirement",
    "decision",
    "rationale",
    "assumption",
    "evidence",
    "exception",
    "conflict",
    "information_gap",
    "conclusion",
    "reasoning_result",
}

ALLOWED_RELATIONSHIPS = {
    "supports",
    "opposes",
    "contradicts",
    "derived_from",
    "evidenced_by",
    "justified_by",
    "depends_on",
    "applies_to",
    "exception_to",
    "overrides",
    "defeats",
    "supersedes",
    "produces",
    "requires",
    "affects",
}

ALLOWED_RESULT_STATUSES = {"SUPPORTED", "REFUTED", "CONFLICTED", "UNDETERMINED"}
ALLOWED_CRITICALITY = {"low", "medium", "high", "critical"}


def load_document(path: Path) -> Any:
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".json":
        return json.loads(text)

    try:
        import yaml
    except ImportError as exc:
        raise RuntimeError("YAML validation requires PyYAML. Install with: pip install pyyaml") from exc

    return yaml.safe_load(text)


def validate_with_jsonschema(document: Any) -> list[str]:
    try:
        import jsonschema
    except ImportError:
        return []

    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = jsonschema.Draft202012Validator(schema)
    errors = []
    for error in sorted(validator.iter_errors(document), key=lambda item: list(item.path)):
        location = ".".join(str(part) for part in error.absolute_path) or "<root>"
        errors.append(f"{location}: {error.message}")
    return errors


def _item_label(index: int, item: Any) -> str:
    if isinstance(item, dict) and item.get("id"):
        return str(item["id"])
    return f"items[{index}]"


def _references_from_item(item: dict[str, Any]) -> list[tuple[str, str]]:
    refs: list[tuple[str, str]] = []
    item_id = str(item.get("id", "<unknown>"))

    for relationship in item.get("relationships") or []:
        if isinstance(relationship, dict) and "target" in relationship:
            refs.append((item_id, str(relationship["target"])))

    for field in (
        "derived_from",
        "needed_for",
        "rationale",
        "assumptions",
        "produces",
        "items",
        "supporting_items",
        "opposing_items",
        "conflicts",
        "affected_items",
        "affected_goal_or_conclusion",
    ):
        for target in item.get(field) or []:
            refs.append((item_id, str(target)))

    for field in ("exception_to",):
        if item.get(field):
            refs.append((item_id, str(item[field])))

    return refs


def _validate_information_requirements(label: str, value: Any, errors: list[str]) -> None:
    if value is None:
        return
    if not isinstance(value, list):
        errors.append(f"{label}: information_requirements must be a list")
        return
    for index, requirement in enumerate(value):
        if not isinstance(requirement, dict):
            errors.append(f"{label}: information_requirements[{index}] must be an object")
            continue
        if not requirement.get("id"):
            errors.append(f"{label}: information_requirements[{index}] missing id")
        if not requirement.get("requirement"):
            errors.append(f"{label}: information_requirements[{index}] missing requirement")


def semantic_errors(document: Any) -> list[str]:
    errors: list[str] = []

    if not isinstance(document, dict):
        return ["document must be an object"]

    items = document.get("items")
    if not isinstance(items, list):
        return ["items must be a list"]

    seen: dict[str, int] = {}
    ids: set[str] = set()

    for index, item in enumerate(items):
        label = _item_label(index, item)
        if not isinstance(item, dict):
            errors.append(f"items[{index}] must be an object")
            continue

        item_id = item.get("id")
        item_type = item.get("type")

        if not item_id:
            errors.append(f"{label}: missing required id")
        elif not isinstance(item_id, str):
            errors.append(f"{label}: id must be a string")
        elif item_id in seen:
            errors.append(f"{label}: duplicate id also appears at items[{seen[item_id]}]")
        else:
            seen[item_id] = index
            ids.add(item_id)

        if item_type not in ALLOWED_TYPES:
            errors.append(f"{label}: unknown knowledge type {item_type!r}")

        relationships = item.get("relationships") or []
        if not isinstance(relationships, list):
            errors.append(f"{label}: relationships must be a list")
        else:
            for rel_index, relationship in enumerate(relationships):
                if not isinstance(relationship, dict):
                    errors.append(f"{label}: relationships[{rel_index}] must be an object")
                    continue
                rel_type = relationship.get("type")
                target = relationship.get("target")
                if rel_type not in ALLOWED_RELATIONSHIPS:
                    errors.append(f"{label}: malformed relationship with type {rel_type!r}")
                if not target or not isinstance(target, str):
                    errors.append(f"{label}: malformed relationship missing string target")
                criticality = relationship.get("criticality")
                if criticality is not None and criticality not in ALLOWED_CRITICALITY:
                    errors.append(f"{label}: relationship criticality {criticality!r} is invalid")
                reassess_if_changed = relationship.get("reassess_if_changed")
                if reassess_if_changed is not None and not isinstance(reassess_if_changed, str):
                    errors.append(f"{label}: relationship reassess_if_changed must be a string")

        if item_type == "rule" and "conclusion" not in item:
            errors.append(f"{label}: rule without a conclusion")

        if item_type == "conflict":
            conflict_items = item.get("items")
            if not isinstance(conflict_items, list) or len(conflict_items) < 2:
                errors.append(f"{label}: conflict must reference at least two items")

        if item_type == "information_gap" and not item.get("unknown"):
            errors.append(f"{label}: information gap without an unknown proposition")

        _validate_information_requirements(label, item.get("information_requirements"), errors)

        if item_type == "reasoning_result":
            result_status = item.get("result_status")
            if result_status not in ALLOWED_RESULT_STATUSES:
                errors.append(f"{label}: invalid reasoning result status {result_status!r}")
            if not item.get("question") and not item.get("goal"):
                errors.append(f"{label}: reasoning result requires question or goal")
            if not item.get("evaluated_against"):
                errors.append(f"{label}: reasoning result requires evaluated_against")
            if not item.get("derived_from"):
                errors.append(f"{label}: reasoning result requires derived_from")

    for item in items:
        if not isinstance(item, dict):
            continue
        for source, target in _references_from_item(item):
            if target and target not in ids and target.startswith((
                "CLAIM-",
                "FACT-",
                "RULE-",
                "CONSTRAINT-",
                "REQ-",
                "DECISION-",
                "RATIONALE-",
                "ASSUMPTION-",
                "EVIDENCE-",
                "EXCEPTION-",
                "CONFLICT-",
                "GAP-",
                "CONCLUSION-",
            )):
                errors.append(f"{source}: reference to missing item {target}")

    return errors


def validate_file(path: Path) -> list[str]:
    try:
        document = load_document(path)
    except Exception as exc:
        return [f"{path}: failed to load: {exc}"]

    errors = validate_with_jsonschema(document)
    errors.extend(semantic_errors(document))
    return errors


def iter_input_files(path: Path) -> list[Path]:
    if path.is_file():
        return [path]
    return sorted(
        candidate
        for candidate in path.rglob("*")
        if candidate.suffix.lower() in {".yaml", ".yml", ".json"}
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path, help="CKR YAML/JSON file or directory")
    args = parser.parse_args(argv)

    failed = False
    for input_path in args.paths:
        files = iter_input_files(input_path)
        if not files:
            print(f"{input_path}: no YAML or JSON files found")
            failed = True
            continue
        for path in files:
            errors = validate_file(path)
            if errors:
                failed = True
                print(f"{path}: invalid")
                for error in errors:
                    print(f"  - {error}")
            else:
                print(f"{path}: valid")

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

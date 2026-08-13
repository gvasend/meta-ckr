from pathlib import Path

import pytest

from tools.validate_ckr import semantic_errors, validate_file


ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("path", sorted((ROOT / "examples").glob("*.yaml")))
def test_examples_are_valid(path: Path) -> None:
    assert validate_file(path) == []


def test_duplicate_ids_are_rejected() -> None:
    document = {
        "ckr_version": "0.1",
        "items": [
            {"id": "CLAIM-0001", "type": "claim", "statement": "A"},
            {"id": "CLAIM-0001", "type": "claim", "statement": "B"},
        ],
    }

    assert any("duplicate id" in error for error in semantic_errors(document))


def test_unknown_type_is_rejected() -> None:
    document = {
        "ckr_version": "0.1",
        "items": [{"id": "THING-0001", "type": "application_widget"}],
    }

    assert any("unknown knowledge type" in error for error in semantic_errors(document))


def test_rule_without_conclusion_is_rejected() -> None:
    document = {
        "ckr_version": "0.1",
        "items": [
            {
                "id": "RULE-0001",
                "type": "rule",
                "semantics": "strict",
                "premises": ["employee(X)"],
            }
        ],
    }

    assert any("rule without a conclusion" in error for error in semantic_errors(document))


def test_conflict_requires_two_items() -> None:
    document = {
        "ckr_version": "0.1",
        "items": [
            {
                "id": "CONFLICT-0001",
                "type": "conflict",
                "items": ["CLAIM-0001"],
                "reason": {"type": "contradictory_propositions"},
            }
        ],
    }

    assert any("at least two items" in error for error in semantic_errors(document))


def test_information_gap_requires_unknown() -> None:
    document = {
        "ckr_version": "0.1",
        "items": [
            {
                "id": "GAP-0001",
                "type": "information_gap",
                "needed_for": ["CONCLUSION-0001"],
            }
        ],
    }

    assert any("without an unknown proposition" in error for error in semantic_errors(document))


def test_missing_relationship_target_is_rejected() -> None:
    document = {
        "ckr_version": "0.1",
        "items": [
            {
                "id": "CLAIM-0001",
                "type": "claim",
                "statement": "A",
                "relationships": [{"type": "supports", "target": "CLAIM-9999"}],
            }
        ],
    }

    assert any("reference to missing item CLAIM-9999" in error for error in semantic_errors(document))

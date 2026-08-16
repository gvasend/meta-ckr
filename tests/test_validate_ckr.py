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


def test_reasoning_result_valid_statuses_are_accepted() -> None:
    for status in ("SUPPORTED", "REFUTED", "CONFLICTED", "UNDETERMINED"):
        document = {
            "ckr_version": "0.2",
            "items": [
                {"id": "FACT-0001", "type": "fact", "statement": "A"},
                {
                    "id": f"RESULT-{status}",
                    "type": "reasoning_result",
                    "question": "Is A supported?",
                    "result_status": status,
                    "evaluated_against": {"baseline_id": "TEST"},
                    "derived_from": ["FACT-0001"],
                },
            ],
        }

        assert semantic_errors(document) == []


def test_reasoning_result_invalid_status_is_rejected() -> None:
    document = {
        "ckr_version": "0.2",
        "items": [
            {"id": "FACT-0001", "type": "fact", "statement": "A"},
            {
                "id": "RESULT-0001",
                "type": "reasoning_result",
                "question": "Is A supported?",
                "result_status": "TRUE",
                "evaluated_against": {"baseline_id": "TEST"},
                "derived_from": ["FACT-0001"],
            },
        ],
    }

    assert any("invalid reasoning result status" in error for error in semantic_errors(document))


def test_reasoning_result_requires_question_or_goal() -> None:
    document = {
        "ckr_version": "0.2",
        "items": [
            {
                "id": "RESULT-0001",
                "type": "reasoning_result",
                "result_status": "SUPPORTED",
                "evaluated_against": {"baseline_id": "TEST"},
                "derived_from": ["FACT-0001"],
            }
        ],
    }

    assert any("requires question or goal" in error for error in semantic_errors(document))


def test_relationship_reassessment_metadata_is_accepted() -> None:
    document = {
        "ckr_version": "0.2",
        "items": [
            {
                "id": "CONCLUSION-0001",
                "type": "conclusion",
                "statement": "A remains valid.",
                "derived_from": ["FACT-0001"],
                "relationships": [
                    {
                        "type": "depends_on",
                        "target": "FACT-0001",
                        "criticality": "critical",
                        "reassess_if_changed": "Reassess if FACT-0001 changes.",
                    }
                ],
            },
            {"id": "FACT-0001", "type": "fact", "statement": "A"},
        ],
    }

    assert semantic_errors(document) == []


def test_relationship_invalid_criticality_is_rejected() -> None:
    document = {
        "ckr_version": "0.2",
        "items": [
            {
                "id": "CLAIM-0001",
                "type": "claim",
                "statement": "A",
                "relationships": [
                    {"type": "supports", "target": "CLAIM-0001", "criticality": "urgent"}
                ],
            }
        ],
    }

    assert any("criticality" in error and "invalid" in error for error in semantic_errors(document))


def test_information_requirements_are_accepted() -> None:
    document = {
        "ckr_version": "0.2",
        "items": [
            {
                "id": "GAP-0001",
                "type": "information_gap",
                "unknown": "Whether A is true.",
                "needed_for": ["CONCLUSION-0001"],
                "information_requirements": [
                    {
                        "id": "IR-0001",
                        "requirement": "Provide evidence for A.",
                        "likely_sources": ["test_evidence"],
                    }
                ],
            },
            {
                "id": "CONCLUSION-0001",
                "type": "conclusion",
                "statement": "A is true.",
                "derived_from": ["GAP-0001"],
            },
        ],
    }

    assert semantic_errors(document) == []


def test_malformed_information_requirement_is_rejected() -> None:
    document = {
        "ckr_version": "0.2",
        "items": [
            {
                "id": "GAP-0001",
                "type": "information_gap",
                "unknown": "Whether A is true.",
                "needed_for": ["CONCLUSION-0001"],
                "information_requirements": [{"id": "IR-0001"}],
            }
        ],
    }

    assert any("missing requirement" in error for error in semantic_errors(document))

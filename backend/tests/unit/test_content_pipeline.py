"""Unit tests for content pipeline fingerprints and validation."""

from __future__ import annotations

from app.content_pipeline.fingerprints import duplicate_kind, fingerprint, normalize_stem
from app.content_pipeline.validators import validate_question


def test_normalize_and_fingerprint_equivalent_stems():
    a = "What is the capital of India?"
    b = "Which city is the capital of India?"
    assert normalize_stem(a) != normalize_stem(b)
    assert duplicate_kind(a, b) in {"semantic", "near_concept", None}


def test_exact_duplicate():
    t = "Select the correct option regarding Article 32."
    assert duplicate_kind(t, t) == "exact"
    assert fingerprint(t) == fingerprint(t)


def test_structural_validation_passes():
    row = {
        "question_text": "Which of the following is correct regarding HCF?",
        "option_a": "HCF×LCM=product",
        "option_b": "HCF+LCM=product",
        "option_c": "LCM only",
        "option_d": "None",
        "correct_option": "A",
        "explanation": "For two numbers, HCF times LCM equals the product of the numbers.",
        "difficulty": "medium",
    }
    report = validate_question(row, {"correct": "HCF×LCM=product", "statement": "HCF identity"})
    assert report["passed"] is True
    assert report["quality_score"] >= 0.55


def test_regeneration_exclusions():
    from app.content_pipeline.exclusions import REGENERATION_EXCLUDED_EXAM_CODES, assert_regeneration_allowed

    assert "upsc" in REGENERATION_EXCLUDED_EXAM_CODES
    assert "ssc_cgl" in REGENERATION_EXCLUDED_EXAM_CODES
    try:
        assert_regeneration_allowed("upsc")
        assert False, "expected ValueError"
    except ValueError:
        pass


def test_quality_mode_disables_synthetic_drill():
    import sys
    from pathlib import Path

    scripts = Path(__file__).resolve().parents[2] / "scripts"
    if str(scripts) not in sys.path:
        sys.path.insert(0, str(scripts))
    from data.exams.common.quota_engine import card, fill_topics

    c = card(
        "Math",
        "Algebra",
        "If x+2=5, x=?",
        "3",
        ["2", "4", "5"],
        "x=3.",
        fact="x+2=5 gives x=3",
    )
    catalogue = {"Math": ["Algebra"]}
    legacy = fill_topics([c], catalogue, target=20, allow_synthetic_padding=True)
    quality = fill_topics(
        [c],
        catalogue,
        target=20,
        allow_synthetic_padding=False,
        allow_card_padding=False,
    )
    assert len(quality) < len(legacy)
    assert not any("Syllabus drill" in r["question_text"] for r in quality)


def test_strict_remix_drops_template_variants():
    import sys
    from pathlib import Path

    scripts = Path(__file__).resolve().parents[2] / "scripts"
    if str(scripts) not in sys.path:
        sys.path.insert(0, str(scripts))
    from data.exams.common.quota_engine import card, fill_topics

    c = card(
        "Math",
        "Algebra",
        "If x+2=5, what is x?",
        "3",
        ["2", "4", "5"],
        "Subtract 2 from both sides: x=3.",
        fact="x+2=5 gives x=3",
        related=["Addition is inverted by subtraction."],
    )
    rows = fill_topics(
        [c],
        {"Math": ["Algebra"]},
        target=20,
        allow_synthetic_padding=False,
        allow_card_padding=False,
        strict_remix=True,
    )
    assert len(rows) == 1
    text = rows[0]["question_text"]
    assert "NOT correct" not in text
    assert "best corresponds" not in text
    assert rows[0]["correct_option"] in {"A", "B", "C", "D"}
    opts = [rows[0][k] for k in ("option_a", "option_b", "option_c", "option_d")]
    assert opts[{"A": 0, "B": 1, "C": 2, "D": 3}[rows[0]["correct_option"]]] == "3"


def test_placeholder_option_is_rejected():
    row = {
        "question_text": "Which value completes the identity for two numbers?",
        "option_a": "HCF times LCM equals the product",
        "option_b": "Distractor variant 2 for Number System",
        "option_c": "HCF plus LCM equals the product",
        "option_d": "LCM minus HCF equals the product",
        "correct_option": "A",
        "explanation": "The two-number identity is HCF × LCM = product.",
        "difficulty": "medium",
    }
    report = validate_question(row)
    assert report["passed"] is False
    assert "placeholder_language" in report["fatal"]


def test_inline_arithmetic_rejects_wrong_key():
    row = {
        "question_text": "BODMAS: 3+2×4 = ?",
        "option_a": "20",
        "option_b": "11",
        "option_c": "9",
        "option_d": "14",
        "correct_option": "A",
        "explanation": "Multiplication is done before addition, so 3+8=11.",
        "difficulty": "medium",
    }
    report = validate_question(row)
    assert report["passed"] is False
    assert "arithmetic_mismatch" in report["fatal"]


def test_atom_renderer_does_not_pad_placeholders():
    from app.content_pipeline.generate import render_atom_questions

    rows = render_atom_questions(
        {
            "statement": "The Constitution came into force on 26 January 1950.",
            "correct": "26 January 1950",
            "wrongs": ["15 August 1947", "26 November 1949 as enforcement", "2 October 1947"],
            "explanation": "Adopted 26 Nov 1949; commenced 26 Jan 1950.",
            "related": ["Fundamental Rights are in Part III."],
        },
        subject="Polity",
        topic="Indian Polity & Constitution",
        kind="fact",
        allow_very_hard=False,
        limit=3,
    )
    assert rows
    blob = " ".join(r["question_text"] + r["option_a"] + r["explanation"] for r in rows)
    assert "Not a standard syllabus" not in blob
    assert "26 January 1950" not in rows[0]["question_text"]
    assert "______" in rows[0]["question_text"]


def test_word_problem_is_not_treated_as_bare_arithmetic():
    row = {
        "question_text": "Diagonal of rectangle 3×4 is?",
        "option_a": "6",
        "option_b": "5",
        "option_c": "7",
        "option_d": "12",
        "correct_option": "B",
        "explanation": "Sides 3 and 4 form a 3-4-5 right triangle, so the diagonal is 5.",
        "difficulty": "medium",
    }
    report = validate_question(row)
    assert "arithmetic_mismatch" not in report["fatal"]
    assert report["passed"] is True


def test_giveaway_parenthetical_is_stripped_before_publish():
    from app.content_pipeline.quality_gate import filter_seed_rows

    rows, rejected = filter_seed_rows(
        [
            {
                "subject": "CS",
                "topic": "Computer Networks",
                "question_text": "Which transport protocol is connection-oriented and reliable?",
                "option_a": "Connection-oriented reliable byte stream",
                "option_b": "Unreliable datagram only (that's UDP)",
                "option_c": "Physical encoding",
                "option_d": "A routing protocol like OSPF",
                "correct_option": "A",
                "explanation": "TCP provides a reliable byte stream; UDP is the datagram protocol.",
                "difficulty": "medium",
            }
        ]
    )
    assert rejected == []
    assert "that's" not in rows[0]["option_b"].lower()
    assert rows[0]["option_b"] == "Unreliable datagram only"


def test_coverage_target_scales_with_atoms():
    from app.content_pipeline.inventory import coverage_target

    assert coverage_target(atoms=0, high_value=True) == 4
    assert coverage_target(atoms=3, high_value=True) == 3
    assert coverage_target(atoms=10, high_value=False) == 10


def test_numeric_validation_mismatch_fails():
    row = {
        "question_text": "Evaluate 3+2*4 using BODMAS.",
        "option_a": "20",
        "option_b": "11",
        "option_c": "9",
        "option_d": "14",
        "correct_option": "A",
        "explanation": "Wrong.",
        "difficulty": "medium",
    }
    atom = {"numeric_expr": "3+2*4", "numeric_answer": "11", "correct": "11", "statement": "BODMAS"}
    report = validate_question(row, atom)
    assert report["passed"] is False
    assert "numeric_mismatch" in report["fatal"]

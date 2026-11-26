"""Separate structural checks, deterministic checks, and independent solving.

An LLM key, or the absence of one, never counts as an independent answer check.
"""

from __future__ import annotations

from sqlalchemy.orm import Session

from app.content_pipeline.fingerprints import fingerprint
from app.content_pipeline.llm import check_llm_availability
from app.content_pipeline.validators import validate_question
from app.shared.models import Question, QuestionVerification


def _row(question: Question) -> dict:
    correct = question.correct_option.value if hasattr(question.correct_option, "value") else str(question.correct_option)
    difficulty = question.difficulty.value if hasattr(question.difficulty, "value") else str(question.difficulty)
    return {
        "question_text": question.question_text or "",
        "option_a": question.option_a or "",
        "option_b": question.option_b or "",
        "option_c": question.option_c or "",
        "option_d": question.option_d or "",
        "correct_option": correct,
        "explanation": question.explanation or "",
        "difficulty": difficulty,
    }


def _duplicate(db: Session, question: Question, stem_fingerprint: str) -> bool:
    others = (
        db.query(Question.id, Question.question_text)
        .filter(Question.topic_id == question.topic_id, Question.id != question.id)
        .all()
    )
    for _qid, text in others:
        if fingerprint(text or "") == stem_fingerprint:
            return True
    return False


def apply_verification(db: Session, question: Question) -> QuestionVerification:
    report = validate_question(_row(question), atom=None)
    stages = report.get("stages") or {}
    structural_errors = list(stages.get("structural") or [])
    deterministic_errors = []
    for name in ("logical", "content", "mathematical", "editorial", "adversarial"):
        deterministic_errors.extend(stages.get(name) or [])
    if _duplicate(db, question, report.get("fingerprint") or ""):
        deterministic_errors.append("duplicate_stem")

    if structural_errors:
        structural_status = "fail"
        deterministic_status = "not_run"
        question.quality_state = "rejected"
        question.is_active = False
    elif deterministic_errors:
        structural_status = "pass"
        deterministic_status = "fail"
        question.quality_state = "structurally_valid"
        question.is_active = False
    else:
        structural_status = "pass"
        deterministic_status = "pass"
        if question.quality_state not in {"approved", "legacy_approved"}:
            question.quality_state = "deterministically_validated"
            question.is_active = False

    availability = check_llm_availability()
    if availability.available:
        independent_detail = (
            f"{availability.provider} is configured. No independent solve was executed, "
            "so this question is not answer-verified."
        )
    else:
        independent_detail = availability.detail
    verdict = QuestionVerification(
        question_id=question.id,
        structural_status=structural_status,
        deterministic_status=deterministic_status,
        independent_status="not_run",
        independent_detail=independent_detail,
        source_status="not_run",
        source_detail="No primary-source check was run.",
        code_execution_status="not_applicable",
        code_detail="Question has no program to execute.",
        fatal=structural_errors + deterministic_errors,
    )
    db.add(verdict)
    db.flush()
    return verdict


def latest_verification(db: Session, question: Question) -> QuestionVerification | None:
    return (
        db.query(QuestionVerification)
        .filter(QuestionVerification.question_id == question.id)
        .order_by(QuestionVerification.created_at.desc())
        .first()
    )


def verification_public(row: QuestionVerification) -> dict:
    return {
        "id": str(row.id),
        "structural_status": row.structural_status,
        "deterministic_status": row.deterministic_status,
        "independent_status": row.independent_status,
        "independent_detail": row.independent_detail,
        "source_status": row.source_status,
        "source_detail": row.source_detail,
        "code_execution_status": row.code_execution_status,
        "code_detail": row.code_detail,
        "fatal": list(row.fatal or []),
    }


def can_approve(row: QuestionVerification) -> bool:
    return row.structural_status == "pass" and row.deterministic_status == "pass" and row.independent_status != "fail"

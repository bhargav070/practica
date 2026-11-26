"""Publish, disable, restore, and pin question versions.

Student sessions read published courses only. An in-flight test may still be submitted
after the course is disabled. Edits insert a new question version; they do not rewrite
the snapshot a test already pinned.
"""

from __future__ import annotations

import json
import logging
import re
from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.redis_client import redis_client
from app.shared.models import AdminAuditLog, Exam, PlatformControl, Question, QuestionVersion

logger = logging.getLogger(__name__)

STUDENT_QUALITY = ("approved", "legacy_approved")
_CODE = re.compile(r"^[a-z][a-z0-9_]{1,62}$")
_TRANSITIONS: dict[str, set[str]] = {
    "draft": {"review", "published", "archived"},
    "review": {"draft", "published", "archived"},
    "published": {"disabled", "archived"},
    "disabled": {"published", "archived"},
    "archived": set(),
}
_CACHE_TTL = 300


def pool_criteria():
    return (
        Question.is_active.is_(True),
        Question.withdrawn.is_(False),
        Question.quality_state.in_(STUDENT_QUALITY),
    )


def content_version(db: Session) -> int:
    row = db.get(PlatformControl, 1)
    return int(row.content_version) if row else 1


def kill_switch_on(db: Session) -> bool:
    row = db.get(PlatformControl, 1)
    return bool(row and row.kill_switch)


def _controls(db: Session) -> PlatformControl:
    row = db.get(PlatformControl, 1)
    if row is not None:
        return row
    for pending in db.new:
        if isinstance(pending, PlatformControl) and pending.id == 1:
            return pending
    row = PlatformControl(id=1, content_version=1, kill_switch=False)
    db.add(row)
    db.flush()
    return row


def bump_content_version(db: Session, exam: Exam | None = None) -> int:
    row = _controls(db)
    row.content_version = int(row.content_version or 1) + 1
    if exam is not None:
        exam.content_version = int(exam.content_version or 1) + 1
    db.flush()
    _drop_cache(row.content_version - 1)
    return int(row.content_version)


def _drop_cache(previous: int) -> None:
    client = redis_client()
    if client is None:
        return
    try:
        client.delete(f"practica:catalog:v{previous}")
    except Exception:
        logger.warning("catalog cache delete failed")


def audit(
    db: Session,
    *,
    action: str,
    entity_type: str,
    entity_id: str,
    from_state: str = "",
    to_state: str = "",
    detail: dict | None = None,
) -> None:
    db.add(
        AdminAuditLog(
            actor="admin-api-key",
            action=action,
            entity_type=entity_type,
            entity_id=entity_id,
            from_state=from_state,
            to_state=to_state,
            detail=detail or {},
        )
    )


def transition(db: Session, exam: Exam, to_state: str) -> Exam:
    current = exam.lifecycle_state or "published"
    if current == to_state:
        return exam
    allowed = _TRANSITIONS.get(current, set())
    if to_state not in allowed:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Cannot move a course from {current} to {to_state}",
        )
    exam.lifecycle_state = to_state
    exam.is_live = to_state == "published"
    audit(
        db,
        action=f"course.{to_state}",
        entity_type="exam",
        entity_id=str(exam.id),
        from_state=current,
        to_state=to_state,
        detail={"code": exam.code},
    )
    bump_content_version(db, exam)
    return exam


def assert_sessions_open(db: Session, exam: Exam | None) -> None:
    if kill_switch_on(db):
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="New tests are temporarily paused.",
        )
    state = (exam.lifecycle_state if exam else None) or "published"
    if state != "published":
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="This course is not open for new tests.",
        )


def snapshot_of(question: Question) -> dict:
    correct = question.correct_option.value if hasattr(question.correct_option, "value") else str(question.correct_option)
    return {
        "question_text": question.question_text or "",
        "option_a": question.option_a or "",
        "option_b": question.option_b or "",
        "option_c": question.option_c or "",
        "option_d": question.option_d or "",
        "question_text_hi": question.question_text_hi or "",
        "option_a_hi": question.option_a_hi or "",
        "option_b_hi": question.option_b_hi or "",
        "option_c_hi": question.option_c_hi or "",
        "option_d_hi": question.option_d_hi or "",
        "correct_option": correct,
        "explanation": question.explanation or "",
        "explanation_hi": question.explanation_hi or "",
        "tags": list(question.tags or []),
        "source_type": question.source_type or "",
    }


def ensure_version(db: Session, question: Question) -> QuestionVersion:
    number = int(question.version_no or 1)
    question.version_no = number
    existing = (
        db.query(QuestionVersion)
        .filter(QuestionVersion.question_id == question.id, QuestionVersion.version_no == number)
        .first()
    )
    if existing:
        return existing
    row = QuestionVersion(question_id=question.id, version_no=number, snapshot=snapshot_of(question))
    db.add(row)
    db.flush()
    return row


def pin_versions(db: Session, questions: list[Question]) -> list[str]:
    return [str(ensure_version(db, question).id) for question in questions]


def store_next_version(db: Session, question: Question) -> QuestionVersion:
    """Write a snapshot of the question as it stands now, under a new version number.

    Call ensure_version first, while the row still has the previous text.
    """
    question.version_no = int(question.version_no or 1) + 1
    row = QuestionVersion(
        question_id=question.id,
        version_no=question.version_no,
        snapshot=snapshot_of(question),
    )
    db.add(row)
    db.flush()
    return row


def normalize_code(code: str) -> str:
    cleaned = (code or "").strip().lower()
    if not _CODE.match(cleaned):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Course code must be a lowercase slug")
    return cleaned


def catalog_cache_get(version: int) -> list[dict] | None:
    client = redis_client()
    if client is None:
        return None
    try:
        raw = client.get(f"practica:catalog:v{version}")
    except Exception:
        return None
    if not raw:
        return None
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return None
    return data if isinstance(data, list) else None


def catalog_rebuild_lock() -> bool:
    """True when this request should rebuild. Others wait for the cached payload."""
    client = redis_client()
    if client is None:
        return True
    try:
        return bool(client.set("practica:catalog:rebuild", "1", nx=True, ex=15))
    except Exception:
        return True


def catalog_rebuild_unlock() -> None:
    client = redis_client()
    if client is None:
        return
    try:
        client.delete("practica:catalog:rebuild")
    except Exception:
        logger.warning("catalog rebuild unlock failed")


def catalog_cache_put(version: int, payload: list[dict]) -> None:
    client = redis_client()
    if client is None:
        return
    try:
        client.setex(f"practica:catalog:v{version}", _CACHE_TTL, json.dumps(payload))
    except Exception:
        logger.warning("catalog cache write failed")


def load_version_snapshots(db: Session, version_ids: list[str]) -> dict[str, dict]:
    uuids: list[UUID] = []
    for raw in version_ids:
        try:
            uuids.append(UUID(str(raw)))
        except ValueError:
            continue
    if not uuids:
        return {}
    rows = db.query(QuestionVersion).filter(QuestionVersion.id.in_(uuids)).all()
    return {str(row.id): dict(row.snapshot or {}) for row in rows}

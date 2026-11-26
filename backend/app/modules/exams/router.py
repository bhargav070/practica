import time

from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.catalog.service import (
    catalog_cache_get,
    catalog_cache_put,
    catalog_rebuild_lock,
    catalog_rebuild_unlock,
    content_version,
    kill_switch_on,
    pool_criteria,
)
from app.core.database import get_db
from app.core.deps import get_current_user_optional
from app.core.entitlements import access_levels
from app.core.exam_catalog import HIDDEN_EXAM_CODES, meta_for, sort_key
from app.modules.exams.schemas import ExamResponse
from app.modules.exams.service import ensure_exam_catalogue, list_exams
from app.shared.models import Exam, Question, Subject, Topic, User

router = APIRouter(prefix="/exams", tags=["exams"])

_VISIBLE = ("published", "disabled")


def _catalogue_counts(db: Session) -> tuple[dict[str, int], dict[str, int]]:
    q_rows = (
        db.query(Exam.code, func.count(Question.id))
        .join(Subject, Subject.exam_id == Exam.id)
        .join(Question, Question.subject_id == Subject.id)
        .filter(*pool_criteria())
        .group_by(Exam.code)
        .all()
    )
    t_rows = (
        db.query(Exam.code, func.count(Topic.id))
        .join(Subject, Subject.exam_id == Exam.id)
        .join(Topic, Topic.subject_id == Subject.id)
        .group_by(Exam.code)
        .all()
    )
    return {code: int(n) for code, n in q_rows}, {code: int(n) for code, n in t_rows}


def _cache_fits(cached: list[dict], exams: list[Exam]) -> bool:
    live_ids = {str(exam.id) for exam in exams}
    cached_ids = {row.get("id") for row in cached}
    return cached_ids <= live_ids and (cached or not live_ids)


def _public_catalog(db: Session) -> tuple[list[dict], int, list[Exam]]:
    version = content_version(db)
    exams = list_exams(db)
    cached = catalog_cache_get(version)
    if cached is not None and _cache_fits(cached, exams):
        return cached, version, exams
    if not catalog_rebuild_lock():
        for _ in range(20):
            time.sleep(0.05)
            cached = catalog_cache_get(version)
            if cached is not None and _cache_fits(cached, exams):
                return cached, version, exams
        # The lock holder is still counting. Serve the last good payload if the version moved on,
        # otherwise fall through and count as well rather than wait out the request.
    else:
        try:
            return _build_catalog(db, version, exams)
        finally:
            catalog_rebuild_unlock()
    return _build_catalog(db, version, exams)


def _build_catalog(db: Session, version: int, exams: list[Exam]) -> tuple[list[dict], int, list[Exam]]:
    if not exams:
        ensure_exam_catalogue(db)
        exams = list_exams(db)
    q_counts, t_counts = _catalogue_counts(db)
    payload: list[dict] = []
    for exam in exams:
        code = (exam.code or "").lower()
        state = exam.lifecycle_state or "published"
        if code in HIDDEN_EXAM_CODES or state not in _VISIBLE:
            continue
        info = meta_for(code)
        payload.append(
            {
                "id": str(exam.id),
                "code": exam.code,
                "name": exam.name,
                "description": exam.description or "",
                "is_live": state == "published",
                "lifecycle_state": state,
                "short_label": str(info["short_label"]),
                "category": str(info["category"]),
                "question_count": q_counts.get(exam.code, 0),
                "topic_count": t_counts.get(exam.code, 0),
            }
        )
    payload.sort(key=lambda row: sort_key(row["code"]))
    catalog_cache_put(version, payload)
    return payload, version, exams


@router.get("", response_model=list[ExamResponse])
def get_exams(db: Session = Depends(get_db), user: User | None = Depends(get_current_user_optional)):
    rows, version, exams = _public_catalog(db)
    paused = kill_switch_on(db)
    exams_by_code = {exam.code: exam for exam in exams}
    levels = access_levels(db, user, list(exams_by_code.values()))
    out: list[ExamResponse] = []
    for row in rows:
        exam = exams_by_code.get(row["code"])
        if exam is None:
            continue
        level = levels.get(exam.code, "locked")
        state = row["lifecycle_state"]
        out.append(
            ExamResponse(
                id=row["id"],
                code=row["code"],
                name=row["name"],
                description=row["description"],
                is_live=bool(row["is_live"]) and not paused,
                lifecycle_state=state,
                sessions_open=state == "published" and not paused,
                content_version=version,
                access_level=level,
                is_locked=level == "locked",
                short_label=row["short_label"],
                category=row["category"],
                question_count=row["question_count"],
                topic_count=row["topic_count"],
            )
        )
    return out

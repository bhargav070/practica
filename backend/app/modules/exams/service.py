from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.shared.models import Exam

# Keep UPSC CSE (upsc) live; hide duplicate prelims; mains is coming soon.
_CATALOGUE_DEFAULTS = [
    {
        "code": "upsc",
        "name": "UPSC CSE",
        "description": "UPSC Civil Services Examination — Prelims GS practice catalogue.",
        "is_live": True,
    },
    {
        "code": "upsc_cse_mains",
        "name": "UPSC CSE Mains",
        "description": "Mains answer-writing and GS papers — coming soon.",
        "is_live": False,
    },
    {
        "code": "upsc_cse_prelims",
        "name": "UPSC CSE Prelims",
        "description": "Deprecated duplicate catalogue (hidden).",
        "is_live": False,
    },
]


def ensure_exam_catalogue(db: Session) -> None:
    """Idempotent: retire prelims duplicate, ensure Mains exists as coming soon."""
    changed = False
    for spec in _CATALOGUE_DEFAULTS:
        exam = db.query(Exam).filter(Exam.code == spec["code"]).first()
        if not exam:
            if spec["code"] == "upsc_cse_prelims":
                continue
            try:
                db.add(
                    Exam(
                        code=spec["code"],
                        name=spec["name"],
                        description=spec["description"],
                        is_live=spec["is_live"],
                        lifecycle_state="published" if spec["is_live"] else "disabled",
                    )
                )
                db.flush()
                changed = True
            except IntegrityError:
                db.rollback()
            continue
        if spec["code"] == "upsc_cse_prelims" and exam.is_live:
            exam.is_live = False
            exam.lifecycle_state = "disabled"
            changed = True
        if spec["code"] == "upsc_cse_mains":
            if exam.is_live or exam.lifecycle_state == "published":
                exam.is_live = False
                exam.lifecycle_state = "disabled"
                changed = True
            if not (exam.description or "").strip():
                exam.description = spec["description"]
                changed = True
    if changed:
        db.commit()


def list_exams(db: Session) -> list[Exam]:
    return db.query(Exam).order_by(Exam.created_at.asc()).all()

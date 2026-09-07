from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user_optional
from app.core.entitlements import exam_access_level
from app.modules.exams.schemas import ExamResponse
from app.modules.exams.service import ensure_exam_catalogue, list_exams
from app.shared.models import User

router = APIRouter(prefix="/exams", tags=["exams"])

# Duplicate of UPSC CSE catalogue — hide until we rebuild as a distinct product.
# Shared GK hub is reached via /app/gk, not the exam switcher.
_HIDDEN_EXAM_CODES = {"upsc_cse_prelims", "gk"}


@router.get("", response_model=list[ExamResponse])
def get_exams(db: Session = Depends(get_db), user: User | None = Depends(get_current_user_optional)):
    ensure_exam_catalogue(db)
    exams = list_exams(db)
    out: list[ExamResponse] = []
    for exam in exams:
        if exam.code.lower() in _HIDDEN_EXAM_CODES:
            continue
        level = exam_access_level(db, user, exam)
        out.append(
            ExamResponse(
                id=str(exam.id),
                code=exam.code,
                name=exam.name,
                description=exam.description or "",
                is_live=bool(exam.is_live),
                access_level=level,
                is_locked=level == "locked",
            )
        )
    return out

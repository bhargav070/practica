"""Student recruitment notices and eligibility."""

from datetime import date

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user
from app.notifications.eligibility import assess_notice
from app.shared.models import EligibilityProfile, RecruitmentNotice, RecruitmentPost, User

router = APIRouter(prefix="/recruitment", tags=["recruitment"])


class ProfileUpdate(BaseModel):
    date_of_birth: date | None = None
    degree: str = ""
    discipline: str = ""
    graduation_year: int | None = None
    percentage: float | None = None
    grading_scale: str = ""
    cgpa: float | None = None
    cgpa_scale: float | None = None
    gate_score: int | None = None
    gate_paper: str = ""
    gate_year: int | None = None
    ctet_qualified: bool | None = None
    ctet_paper: str = ""


def _profile_body(row: EligibilityProfile | None) -> dict:
    if row is None:
        return {"date_of_birth": None, "degree": "", "discipline": "", "grading_scale": ""}
    return {
        "date_of_birth": row.date_of_birth.isoformat() if row.date_of_birth else None,
        "degree": row.degree,
        "discipline": row.discipline,
        "graduation_year": row.graduation_year,
        "percentage": row.percentage,
        "grading_scale": row.grading_scale,
        "cgpa": row.cgpa,
        "cgpa_scale": row.cgpa_scale,
        "gate_score": row.gate_score,
        "gate_paper": row.gate_paper,
        "gate_year": row.gate_year,
        "ctet_qualified": row.ctet_qualified,
        "ctet_paper": row.ctet_paper,
    }


def _notice_body(notice: RecruitmentNotice, posts: list[RecruitmentPost]) -> dict:
    return {
        "id": str(notice.id),
        "title": notice.title,
        "organization": notice.organization,
        "advertisement_number": notice.advertisement_number,
        "application_url": notice.application_url,
        "pdf_url": notice.pdf_url,
        "summary": notice.summary,
        "status": notice.status,
        "missing_fields": list(notice.missing_fields or []),
        "posts": [
            {
                "id": str(post.id),
                "title": post.title,
                "degree": post.degree,
                "max_age": post.max_age,
                "age_cutoff": post.age_cutoff.isoformat() if post.age_cutoff else None,
                "min_marks": post.min_marks,
                "marks_scale": post.marks_scale,
                "required_exam": post.required_exam,
                "application_end": post.application_end.isoformat() if post.application_end else None,
            }
            for post in posts
        ],
    }


@router.get("/notices")
def list_notices(db: Session = Depends(get_db), _: User = Depends(get_current_user)):
    rows = db.query(RecruitmentNotice).filter(RecruitmentNotice.status == "published").order_by(RecruitmentNotice.discovered_at.desc()).all()
    return [_notice_body(row, db.query(RecruitmentPost).filter(RecruitmentPost.notice_id == row.id).all()) for row in rows]


@router.get("/profile")
def get_profile(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    row = db.query(EligibilityProfile).filter(EligibilityProfile.user_id == user.id).first()
    return _profile_body(row)


@router.put("/profile")
def put_profile(payload: ProfileUpdate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    row = db.query(EligibilityProfile).filter(EligibilityProfile.user_id == user.id).first()
    if row is None:
        row = EligibilityProfile(user_id=user.id)
        db.add(row)
    for key, value in payload.model_dump().items():
        setattr(row, key, value)
    db.commit()
    db.refresh(row)
    return _profile_body(row)


@router.get("/notices/{notice_id}/eligibility")
def notice_eligibility(notice_id: str, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    from uuid import UUID

    try:
        notice_uuid = UUID(notice_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail="Invalid notice id") from exc
    notice = db.query(RecruitmentNotice).filter(RecruitmentNotice.id == notice_uuid, RecruitmentNotice.status == "published").first()
    if not notice:
        raise HTTPException(status_code=404, detail="Published notice not found")
    posts = db.query(RecruitmentPost).filter(RecruitmentPost.notice_id == notice.id).all()
    profile = db.query(EligibilityProfile).filter(EligibilityProfile.user_id == user.id).first()
    result = assess_notice(profile, posts)
    result["official_notice_authoritative"] = True
    result["notice_id"] = str(notice.id)
    return result

"""Admin registry, review, and publish for recruitment notices."""

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.admin.router import require_admin
from app.core.database import get_db
from app.notifications.discover import ingest_items, parse_feed, seed_sources
from app.notifications.worker import run_discovery
from app.shared.models import RecruitmentNotice, RecruitmentPost, RecruitmentSource

router = APIRouter(prefix="/admin/recruitment", tags=["recruitment-admin"])


class SourceCreate(BaseModel):
    code: str
    name: str
    category: str = "other"
    homepage_url: str = ""
    feed_url: str = ""
    kind: str = "manual"


class PostInput(BaseModel):
    title: str
    degree: str = ""
    min_marks: float | None = None
    marks_scale: str = ""
    min_age: int | None = None
    max_age: int | None = None
    age_cutoff: str | None = None
    age_relaxation_note: str = ""
    required_exam: str = ""
    min_exam_score: int | None = None
    application_end: str | None = None


def _date(value: str | None):
    if not value:
        return None
    from datetime import date

    return date.fromisoformat(value)


@router.post("/sources/seed")
def seed(db: Session = Depends(get_db), _: None = Depends(require_admin)):
    added = seed_sources(db)
    db.commit()
    return {"added": added}


@router.get("/sources")
def list_sources(db: Session = Depends(get_db), _: None = Depends(require_admin)):
    rows = db.query(RecruitmentSource).order_by(RecruitmentSource.code.asc()).all()
    return [
        {
            "id": str(row.id),
            "code": row.code,
            "name": row.name,
            "category": row.category,
            "homepage_url": row.homepage_url,
            "feed_url": row.feed_url,
            "kind": row.kind,
            "is_active": row.is_active,
            "last_error": row.last_error,
            "failure_count": row.failure_count,
        }
        for row in rows
    ]


@router.post("/sources")
def create_source(payload: SourceCreate, db: Session = Depends(get_db), _: None = Depends(require_admin)):
    code = payload.code.strip().lower()
    if db.query(RecruitmentSource.id).filter(RecruitmentSource.code == code).first():
        raise HTTPException(status_code=409, detail="Source already exists")
    if payload.kind not in {"manual", "rss"}:
        raise HTTPException(status_code=400, detail="kind must be manual or rss")
    row = RecruitmentSource(
        code=code,
        name=payload.name.strip(),
        category=payload.category,
        homepage_url=payload.homepage_url.strip(),
        feed_url=payload.feed_url.strip(),
        kind=payload.kind,
    )
    db.add(row)
    db.commit()
    return {"id": str(row.id), "code": row.code}


@router.post("/discover")
def discover_now(db: Session = Depends(get_db), _: None = Depends(require_admin)):
    return run_discovery(db)


@router.get("/review")
def review_queue(db: Session = Depends(get_db), _: None = Depends(require_admin)):
    rows = db.query(RecruitmentNotice).filter(RecruitmentNotice.status == "needs_review").order_by(RecruitmentNotice.discovered_at.desc()).all()
    return [
        {
            "id": str(row.id),
            "title": row.title,
            "application_url": row.application_url,
            "pdf_url": row.pdf_url,
            "missing_fields": list(row.missing_fields or []),
            "status": row.status,
        }
        for row in rows
    ]


@router.post("/notices/{notice_id}/posts")
def add_post(notice_id: str, payload: PostInput, db: Session = Depends(get_db), _: None = Depends(require_admin)):
    notice = db.query(RecruitmentNotice).filter(RecruitmentNotice.id == UUID(notice_id)).first()
    if not notice:
        raise HTTPException(status_code=404, detail="Notice not found")
    post = RecruitmentPost(
        notice_id=notice.id,
        title=payload.title.strip(),
        degree=payload.degree.strip(),
        min_marks=payload.min_marks,
        marks_scale=payload.marks_scale.strip(),
        min_age=payload.min_age,
        max_age=payload.max_age,
        age_cutoff=_date(payload.age_cutoff),
        age_relaxation_note=payload.age_relaxation_note.strip(),
        required_exam=payload.required_exam.strip().upper(),
        min_exam_score=payload.min_exam_score,
        application_end=_date(payload.application_end),
    )
    db.add(post)
    db.commit()
    return {"id": str(post.id)}


@router.post("/notices/{notice_id}/publish")
def publish_notice(notice_id: str, db: Session = Depends(get_db), _: None = Depends(require_admin)):
    from datetime import UTC, datetime

    notice = db.query(RecruitmentNotice).filter(RecruitmentNotice.id == UUID(notice_id)).first()
    if not notice:
        raise HTTPException(status_code=404, detail="Notice not found")
    if not (notice.application_url or notice.pdf_url):
        raise HTTPException(status_code=409, detail="Refusing to publish a notice with no official URL from the source")
    if not notice.title.strip():
        raise HTTPException(status_code=409, detail="Refusing to publish a notice with no title")
    notice.status = "published"
    notice.published_at = datetime.now(UTC)
    db.commit()
    return {"id": str(notice.id), "status": notice.status, "missing_fields": list(notice.missing_fields or [])}


def ingest_xml(db: Session, source: RecruitmentSource, xml_text: str) -> dict:
    return ingest_items(db, source, parse_feed(xml_text))

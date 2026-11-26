import hmac
from uuid import UUID

from fastapi import APIRouter, Depends, Header, HTTPException, status
from sqlalchemy.orm import Session

from app.admin.schemas import (
    AdminQuestionCreate,
    AdminQuestionImport,
    CanonicalLinkRequest,
    CourseCreate,
    EligibilityUpdate,
    KillSwitchUpdate,
)
from app.catalog.service import (
    audit,
    bump_content_version,
    ensure_version,
    normalize_code,
    store_next_version,
    transition,
)
from app.core.config import settings
from app.core.database import get_db
from app.content_pipeline.coverage import matrix
from app.content_pipeline.runner import sync_readiness_version
from app.shared.models import AdminAuditLog, Difficulty, Exam, Option, Question, Subject, Topic

router = APIRouter(prefix="/admin", tags=["admin"])


def require_admin(x_admin_key: str | None = Header(default=None, alias="X-Admin-Key")) -> None:
    expected = (settings.admin_api_key or "").strip()
    provided = (x_admin_key or "").strip()
    if not expected or not provided or not hmac.compare_digest(provided, expected):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Admin authentication required")


def _create_question(db: Session, payload: AdminQuestionCreate):
    if payload.correct_option not in {"A", "B", "C", "D"}:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="correct_option must be A/B/C/D")
    subject_uuid = UUID(payload.subject_id)
    topic_uuid = UUID(payload.topic_id)
    topic = db.query(Topic).filter(Topic.id == topic_uuid).first()
    if not topic:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Topic not found")
    if topic.subject_id != subject_uuid:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="topic_id does not belong to subject_id",
        )
    row = Question(
        subject_id=subject_uuid,
        topic_id=topic_uuid,
        difficulty=Difficulty(payload.difficulty),
        question_text=payload.question_text,
        option_a=payload.option_a,
        option_b=payload.option_b,
        option_c=payload.option_c,
        option_d=payload.option_d,
        correct_option=Option(payload.correct_option),
        explanation=payload.explanation,
        tags=payload.tags,
        source_type=payload.source_type,
        is_active=False,
        quality_state="generated",
        withdrawn=False,
        version_no=1,
    )
    db.add(row)
    db.flush()
    ensure_version(db, row)
    return row


@router.post("/questions/create")
def create_question(
    payload: AdminQuestionCreate, db: Session = Depends(get_db), _: None = Depends(require_admin)
):
    row = _create_question(db, payload)
    db.commit()
    db.refresh(row)
    return {"id": str(row.id)}


@router.post("/questions/import")
def import_questions(
    payload: AdminQuestionImport, db: Session = Depends(get_db), _: None = Depends(require_admin)
):
    for item in payload.items:
        _create_question(db, item)
    db.commit()
    return {"imported": len(payload.items)}


@router.patch("/questions/{question_id}")
def update_question(
    question_id: str,
    payload: AdminQuestionCreate,
    db: Session = Depends(get_db),
    _: None = Depends(require_admin),
):
    question_uuid = UUID(question_id)
    row = db.query(Question).filter(Question.id == question_uuid).first()
    if not row:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Question not found")
    ensure_version(db, row)
    for key, value in payload.model_dump().items():
        if key == "correct_option":
            setattr(row, key, Option(value))
        elif key == "difficulty":
            setattr(row, key, Difficulty(value))
        elif key in {"subject_id", "topic_id"}:
            setattr(row, key, UUID(value))
        else:
            setattr(row, key, value)
    store_next_version(db, row)
    subject = db.query(Topic).filter(Topic.id == row.topic_id).first()
    exam = None
    if subject:
        sub = db.query(Subject).filter(Subject.id == subject.subject_id).first()
        if sub:
            exam = db.query(Exam).filter(Exam.id == sub.exam_id).first()
    audit(
        db,
        action="question.revise",
        entity_type="question",
        entity_id=str(row.id),
        from_state=str(row.version_no - 1),
        to_state=str(row.version_no),
    )
    bump_content_version(db, exam)
    db.add(row)
    db.commit()
    return {"updated": True, "version_no": row.version_no}


@router.get("/content-pipeline/{exam_code}/readiness")
def content_pipeline_readiness(
    exam_code: str, db: Session = Depends(get_db), _: None = Depends(require_admin)
):
    exam = db.query(Exam).filter(Exam.code == exam_code).first()
    if not exam:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Exam not found")
    return sync_readiness_version(db, exam_code)


@router.get("/content-pipeline/{exam_code}/coverage")
def content_pipeline_coverage(
    exam_code: str, db: Session = Depends(get_db), _: None = Depends(require_admin)
):
    exam = db.query(Exam).filter(Exam.code == exam_code).first()
    if not exam:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Exam not found")
    payload = matrix(db, exam_code)
    # Trim leaf list for API payload size
    payload = {**payload, "leaves": (payload.get("leaves") or [])[:200]}
    return payload


def _exam_or_404(db: Session, code: str) -> Exam:
    exam = db.query(Exam).filter(Exam.code == code).first()
    if not exam:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")
    return exam


def _course_body(exam: Exam, db: Session) -> dict:
    from app.catalog.service import content_version

    return {
        "id": str(exam.id),
        "code": exam.code,
        "name": exam.name,
        "description": exam.description or "",
        "lifecycle_state": exam.lifecycle_state,
        "is_live": bool(exam.is_live),
        "content_version": content_version(db),
    }


@router.post("/courses")
def create_course(payload: CourseCreate, db: Session = Depends(get_db), _: None = Depends(require_admin)):
    code = normalize_code(payload.code)
    if db.query(Exam.id).filter(Exam.code == code).first():
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Course code already exists")
    exam = Exam(
        code=code,
        name=payload.name.strip(),
        description=(payload.description or "").strip(),
        is_live=False,
        lifecycle_state="draft",
        content_version=1,
    )
    db.add(exam)
    db.flush()
    audit(db, action="course.create", entity_type="exam", entity_id=str(exam.id), to_state="draft", detail={"code": code})
    bump_content_version(db, exam)
    db.commit()
    db.refresh(exam)
    return _course_body(exam, db)


@router.get("/courses")
def list_courses(db: Session = Depends(get_db), _: None = Depends(require_admin)):
    rows = db.query(Exam).order_by(Exam.code.asc()).all()
    return [_course_body(row, db) for row in rows]


@router.get("/courses/{code}/questions")
def list_course_questions(
    code: str,
    limit: int = 40,
    db: Session = Depends(get_db),
    _: None = Depends(require_admin),
):
    exam = _exam_or_404(db, normalize_code(code))
    capped = min(max(limit, 1), 100)
    rows = (
        db.query(Question, Topic, Subject)
        .join(Topic, Question.topic_id == Topic.id)
        .join(Subject, Topic.subject_id == Subject.id)
        .filter(Subject.exam_id == exam.id)
        .order_by(Question.id.desc())
        .limit(capped)
        .all()
    )
    return [
        {
            "id": str(question.id),
            "subject": subject.name,
            "topic": topic.name,
            "text": (question.question_text or "")[:160],
            "quality_state": question.quality_state,
            "withdrawn": bool(question.withdrawn),
            "is_active": bool(question.is_active),
            "version_no": question.version_no,
        }
        for question, topic, subject in rows
    ]


def _move(db: Session, code: str, to_state: str) -> dict:
    exam = _exam_or_404(db, normalize_code(code))
    transition(db, exam, to_state)
    db.commit()
    db.refresh(exam)
    return _course_body(exam, db)


@router.post("/courses/{code}/review")
def review_course(code: str, db: Session = Depends(get_db), _: None = Depends(require_admin)):
    return _move(db, code, "review")


@router.post("/courses/{code}/publish")
def publish_course(code: str, db: Session = Depends(get_db), _: None = Depends(require_admin)):
    return _move(db, code, "published")


@router.post("/courses/{code}/disable")
def disable_course(code: str, db: Session = Depends(get_db), _: None = Depends(require_admin)):
    return _move(db, code, "disabled")


@router.post("/courses/{code}/restore")
def restore_course(code: str, db: Session = Depends(get_db), _: None = Depends(require_admin)):
    return _move(db, code, "published")


@router.post("/courses/{code}/archive")
def archive_course(code: str, db: Session = Depends(get_db), _: None = Depends(require_admin)):
    return _move(db, code, "archived")


@router.post("/questions/{question_id}/verify")
def verify_question(question_id: str, db: Session = Depends(get_db), _: None = Depends(require_admin)):
    from app.catalog.verification import apply_verification, verification_public

    row = db.query(Question).filter(Question.id == UUID(question_id)).first()
    if not row:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Question not found")
    verdict = apply_verification(db, row)
    db.commit()
    return {"id": str(row.id), "quality_state": row.quality_state, "is_active": row.is_active, "verification": verification_public(verdict)}


@router.post("/questions/{question_id}/approve")
def approve_question(question_id: str, db: Session = Depends(get_db), _: None = Depends(require_admin)):
    from app.catalog.verification import apply_verification, can_approve, verification_public

    row = db.query(Question).filter(Question.id == UUID(question_id)).first()
    if not row:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Question not found")
    if row.withdrawn:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Withdrawn questions must be restored by a new revision")
    verdict = apply_verification(db, row)
    if not can_approve(verdict):
        db.commit()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={
                "message": "Question failed verification and was not published.",
                "verification": verification_public(verdict),
            },
        )
    previous = row.quality_state
    row.quality_state = "approved"
    row.is_active = True
    ensure_version(db, row)
    audit(
        db,
        action="question.approve",
        entity_type="question",
        entity_id=str(row.id),
        from_state=previous,
        to_state="approved",
    )
    topic = db.query(Topic).filter(Topic.id == row.topic_id).first()
    exam = None
    if topic:
        sub = db.query(Subject).filter(Subject.id == topic.subject_id).first()
        if sub:
            exam = db.query(Exam).filter(Exam.id == sub.exam_id).first()
    bump_content_version(db, exam)
    db.commit()
    return {
        "id": str(row.id),
        "quality_state": row.quality_state,
        "is_active": True,
        "verification": verification_public(verdict),
    }


@router.post("/questions/{question_id}/withdraw")
def withdraw_question(question_id: str, db: Session = Depends(get_db), _: None = Depends(require_admin)):
    row = db.query(Question).filter(Question.id == UUID(question_id)).first()
    if not row:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Question not found")
    previous = "withdrawn" if row.withdrawn else row.quality_state
    row.withdrawn = True
    row.is_active = False
    audit(
        db,
        action="question.withdraw",
        entity_type="question",
        entity_id=str(row.id),
        from_state=previous,
        to_state="withdrawn",
    )
    topic = db.query(Topic).filter(Topic.id == row.topic_id).first()
    exam = None
    if topic:
        sub = db.query(Subject).filter(Subject.id == topic.subject_id).first()
        if sub:
            exam = db.query(Exam).filter(Exam.id == sub.exam_id).first()
    bump_content_version(db, exam)
    db.commit()
    return {"id": str(row.id), "withdrawn": True, "is_active": False}


@router.post("/kill-switch")
def set_kill_switch(payload: KillSwitchUpdate, db: Session = Depends(get_db), _: None = Depends(require_admin)):
    from app.catalog.service import _controls

    row = _controls(db)
    row.kill_switch = payload.enabled
    audit(
        db,
        action="platform.kill_switch",
        entity_type="platform",
        entity_id="1",
        to_state="on" if payload.enabled else "off",
    )
    bump_content_version(db)
    db.commit()
    return {"kill_switch": payload.enabled, "content_version": row.content_version}


@router.get("/audit")
def list_audit(db: Session = Depends(get_db), _: None = Depends(require_admin)):
    rows = db.query(AdminAuditLog).order_by(AdminAuditLog.created_at.desc()).limit(100).all()
    return [
        {
            "id": str(row.id),
            "actor": row.actor,
            "action": row.action,
            "entity_type": row.entity_type,
            "entity_id": row.entity_id,
            "from_state": row.from_state,
            "to_state": row.to_state,
            "detail": row.detail,
            "created_at": row.created_at.isoformat(),
        }
        for row in rows
    ]


@router.post("/canonical/link")
def canonical_link(payload: CanonicalLinkRequest, db: Session = Depends(get_db), _: None = Depends(require_admin)):
    from app.catalog.canonical import link_topics

    try:
        topic_ids = [UUID(item) for item in payload.topic_ids]
        result = link_topics(
            db,
            subject_name=payload.subject_name,
            topic_name=payload.topic_name,
            subtopic_name=payload.subtopic_name,
            topic_ids=topic_ids,
            share_existing=payload.share_existing,
        )
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc
    db.commit()
    return result


@router.post("/questions/{question_id}/eligibility")
def question_eligibility(
    question_id: str,
    payload: EligibilityUpdate,
    db: Session = Depends(get_db),
    _: None = Depends(require_admin),
):
    from app.catalog.canonical import set_question_eligibility

    question = db.query(Question).filter(Question.id == UUID(question_id)).first()
    if not question:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Question not found")
    exam = _exam_or_404(db, payload.exam_code.strip().lower())
    try:
        set_question_eligibility(
            db,
            question=question,
            exam=exam,
            status=payload.status.strip().lower(),
            difficulty_band=payload.difficulty_band,
        )
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc
    db.commit()
    return {"question_id": question_id, "exam_code": exam.code, "status": payload.status}


@router.get("/canonical/gaps/{exam_code}")
def canonical_gaps(exam_code: str, db: Session = Depends(get_db), _: None = Depends(require_admin)):
    from app.catalog.canonical import gap_report

    exam = _exam_or_404(db, exam_code.strip().lower())
    return gap_report(db, exam)

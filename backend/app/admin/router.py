from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.admin.schemas import AdminQuestionCreate, AdminQuestionImport
from app.core.database import get_db
from app.shared.models import Difficulty, Option, Question, Topic
from uuid import UUID

router = APIRouter(prefix="/admin", tags=["admin"])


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
    )
    db.add(row)
    return row


@router.post("/questions/create")
def create_question(payload: AdminQuestionCreate, db: Session = Depends(get_db)):
    row = _create_question(db, payload)
    db.commit()
    db.refresh(row)
    return {"id": str(row.id)}


@router.post("/questions/import")
def import_questions(payload: AdminQuestionImport, db: Session = Depends(get_db)):
    for item in payload.items:
        _create_question(db, item)
    db.commit()
    return {"imported": len(payload.items)}


@router.patch("/questions/{question_id}")
def update_question(question_id: str, payload: AdminQuestionCreate, db: Session = Depends(get_db)):
    question_uuid = UUID(question_id)
    row = db.query(Question).filter(Question.id == question_uuid).first()
    if not row:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Question not found")
    for key, value in payload.model_dump().items():
        if key == "correct_option":
            setattr(row, key, Option(value))
        elif key == "difficulty":
            setattr(row, key, Difficulty(value))
        elif key in {"subject_id", "topic_id"}:
            setattr(row, key, UUID(value))
        else:
            setattr(row, key, value)
    db.add(row)
    db.commit()
    return {"updated": True}

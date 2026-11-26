from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user
from app.exams.schemas import ExamResponse, SubjectResponse, TopicResponse
from app.shared.models import Exam, Subject, Topic, User
from uuid import UUID

router = APIRouter(tags=["exams"])


@router.get("/legacy/exams", response_model=list[ExamResponse])
def list_exams(db: Session = Depends(get_db), _: User = Depends(get_current_user)):
    rows = db.query(Exam).order_by(Exam.created_at.asc()).all()
    return [
        ExamResponse(
            id=str(row.id),
            code=row.code,
            name=row.name,
            description=row.description,
            is_live=row.is_live,
        )
        for row in rows
    ]


@router.get("/legacy/subjects", response_model=list[SubjectResponse])
def list_subjects(db: Session = Depends(get_db), _: User = Depends(get_current_user)):
    rows = db.query(Subject).order_by(Subject.name.asc()).all()
    return [SubjectResponse(id=str(row.id), exam_id=str(row.exam_id), name=row.name, description=row.description) for row in rows]


@router.get("/legacy/exams/{exam_id}/subjects", response_model=list[SubjectResponse])
def list_exam_subjects(exam_id: str, db: Session = Depends(get_db), _: User = Depends(get_current_user)):
    try:
        exam_uuid = UUID(exam_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid exam_id")
    rows = db.query(Subject).filter(Subject.exam_id == exam_uuid).order_by(Subject.name.asc()).all()
    return [SubjectResponse(id=str(row.id), exam_id=str(row.exam_id), name=row.name, description=row.description) for row in rows]


@router.get("/legacy/subjects/{subject_id}/topics", response_model=list[TopicResponse])
def list_topics(subject_id: str, db: Session = Depends(get_db), _: User = Depends(get_current_user)):
    try:
        subject_uuid = UUID(subject_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid subject_id")
    rows = db.query(Topic).filter(Topic.subject_id == subject_uuid).order_by(Topic.name.asc()).all()
    return [TopicResponse(id=str(row.id), subject_id=str(row.subject_id), name=row.name) for row in rows]

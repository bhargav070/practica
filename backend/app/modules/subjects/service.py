from sqlalchemy.orm import Session

from app.shared.models import Exam, Subject


def list_subjects(db: Session, exam_code: str = "upsc") -> list[Subject]:
    return (
        db.query(Subject)
        .join(Exam, Subject.exam_id == Exam.id)
        .filter(Exam.code == exam_code)
        .order_by(Subject.order.asc(), Subject.name.asc())
        .all()
    )

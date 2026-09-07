from uuid import UUID

from sqlalchemy.orm import Session

from app.shared.models import Topic


def list_topics_by_subject(db: Session, subject_id: str) -> list[Topic]:
    return (
        db.query(Topic)
        .filter(Topic.subject_id == UUID(subject_id))
        .order_by(Topic.order.asc(), Topic.name.asc())
        .all()
    )

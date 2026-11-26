"""Seed demo user + a small UPSC catalogue for local load tests. Isolated DB only."""

from __future__ import annotations

import os

os.environ.setdefault("DATABASE_URL", "postgresql+psycopg2://postgres:postgres@localhost:5432/practica_test")
os.environ.setdefault("ENVIRONMENT", "test")
os.environ.setdefault("AUTO_CREATE_TABLES", "1")
os.environ.setdefault("PAYMENT_PROVIDER", "mock")
os.environ.setdefault("JWT_SECRET_KEY", "practica-test-jwt-secret-not-for-production")
os.environ.setdefault("RATE_LIMIT_ENABLED", "false")

from app.auth.service import ensure_demo_account
from app.core.database import Base, SessionLocal, engine
from app.shared.models import Difficulty, Exam, Option, Question, Subject, Topic, TopicNote


def main() -> None:
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        ensure_demo_account(db)
        exam = db.query(Exam).filter(Exam.code == "upsc").first()
        if not exam:
            exam = Exam(code="upsc", name="UPSC CSE", description="Prelims", is_live=True)
            db.add(exam)
            db.flush()
        if db.query(Subject).filter(Subject.exam_id == exam.id).first():
            db.commit()
            return
        subject = Subject(exam_id=exam.id, name="History", description="History", order=0)
        db.add(subject)
        db.flush()
        topic = Topic(subject_id=subject.id, name="Ancient India", order=0)
        db.add(topic)
        db.flush()
        db.add(
            TopicNote(
                topic_id=topic.id,
                title="Notes",
                summary="Summary",
                content_blocks=[{"type": "p", "text": "Body"}],
                reading_time_min=3,
            )
        )
        for n in range(20):
            db.add(
                Question(
                    subject_id=subject.id,
                    topic_id=topic.id,
                    difficulty=Difficulty.medium,
                    question_text=f"Load Q{n}?",
                    option_a="A",
                    option_b="B",
                    option_c="C",
                    option_d="D",
                    correct_option=Option.A,
                    explanation="A",
                    tags=["load"],
                    source_type="seed",
                    is_active=True,
                )
            )
        db.commit()
    finally:
        db.close()


if __name__ == "__main__":
    main()

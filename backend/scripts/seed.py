"""
Primary database seed for local/Docker environments.

Completely replaces the question bank (removes Faker filler and prior rows),
then loads curated UPSC-pattern questions mapped to subjects/topics.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from seed_upsc_data import run as seed_catalogue

from app.core.database import SessionLocal, engine
from app.core.schema_compat import ensure_content_schema_compat
from app.core.security import hash_password
from app.shared.models import Exam, Question, Subject, Topic, User
from data.exams.upsc.questions import ALL_QUESTIONS
from seed_content import seed_notes
from seed_questions import seed_question_bank, wipe_question_bank


def ensure_demo_user(db) -> None:
    from app.core.config import settings

    email = settings.demo_account_email.lower()
    user = db.query(User).filter(User.email == email).first()
    if not user:
        legacy = db.query(User).filter(User.email == "demo@upscpractice.ai").first()
        if legacy:
            legacy.email = email
            legacy.password_hash = hash_password(settings.demo_account_password)
            legacy.premium_all_exams = True
            db.add(legacy)
            db.commit()
            return
        db.add(
            User(
                email=email,
                full_name="Demo Aspirant",
                password_hash=hash_password(settings.demo_account_password),
                premium_all_exams=True,
            )
        )
        db.commit()
    else:
        user.premium_all_exams = True
        db.add(user)
        db.commit()


def print_summary(db) -> None:
    exam = db.query(Exam).filter(Exam.code == "upsc").first()
    if not exam:
        print("No upsc exam found.")
        return

    print("\nQuestion distribution (upsc):")
    subjects = db.query(Subject).filter(Subject.exam_id == exam.id).order_by(Subject.order).all()
    total = 0
    for subject in subjects:
        topics = db.query(Topic).filter(Topic.subject_id == subject.id).order_by(Topic.order).all()
        question_count = (
            db.query(Question).filter(Question.subject_id == subject.id, Question.is_active.is_(True)).count()
        )
        total += question_count
        print(f"  {subject.name}: {len(topics)} topics, {question_count} questions")
        for topic in topics:
            tc = db.query(Question).filter(Question.topic_id == topic.id, Question.is_active.is_(True)).count()
            print(f"    - {topic.name}: {tc}")
    print(f"\nTOTAL active questions: {total}")


def run():
    ensure_content_schema_compat(engine)
    db = SessionLocal()
    try:
        ensure_demo_user(db)
        print("Seeding UPSC catalogue…")
        seed_catalogue()

        print("Wiping existing UPSC question bank…")
        wipe_question_bank(db, exam_code="upsc")

        print(f"Loading curated question bank ({len(ALL_QUESTIONS)} source rows)…")
        added = seed_question_bank(db)
        print(f"  questions inserted: {added}")

        print("Seeding chapter notes…")
        notes_added = seed_notes(db)
        print(f"  Chapter notes upserted: {notes_added}")

        print_summary(db)
        print("Seeding complete")
    finally:
        db.close()


if __name__ == "__main__":
    run()

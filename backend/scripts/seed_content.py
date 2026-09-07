"""
Seed UPSC catalogue structure, curated questions, and chapter notes.

Usage:
  cd backend
  python scripts/seed_content.py

This completely replaces the question bank (no Faker filler).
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
from app.shared.models import Question, TopicNote
from seed_questions import seed_question_bank, wipe_question_bank


def seed_notes(db) -> int:
    from app.shared.models import Exam, Subject, Topic
    from data.notes_registry import ALL_NOTES

    exam = db.query(Exam).filter(Exam.code == "upsc").first()
    if not exam:
        return 0

    subjects = {s.name: s for s in db.query(Subject).filter(Subject.exam_id == exam.id).all()}
    topic_index: dict[tuple[str, str], Topic] = {}
    for subj in subjects.values():
        for topic in db.query(Topic).filter(Topic.subject_id == subj.id).all():
            topic_index[(subj.name, topic.name)] = topic

    upserted = 0
    missing = 0
    for (subject_name, topic_name), payload in ALL_NOTES.items():
        topic = topic_index.get((subject_name, topic_name))
        if not topic:
            missing += 1
            continue
        note = db.query(TopicNote).filter(TopicNote.topic_id == topic.id).first()
        if note:
            note.title = payload["title"]
            note.summary = payload["summary"]
            note.content_blocks = payload["content_blocks"]
            note.reading_time_min = payload["reading_time_min"]
        else:
            db.add(
                TopicNote(
                    topic_id=topic.id,
                    title=payload["title"],
                    summary=payload["summary"],
                    content_blocks=payload["content_blocks"],
                    reading_time_min=payload["reading_time_min"],
                )
            )
        upserted += 1
    db.commit()
    if missing:
        print(f"  warning: {missing} note entries skipped (topic not in catalogue)")
    return upserted


def run():
    ensure_content_schema_compat(engine)
    print("Seeding catalogue (exam, subjects, topics)…")
    seed_catalogue()

    db = SessionLocal()
    try:
        print("Wiping existing question bank…")
        wipe_question_bank(db, exam_code="upsc")
        print("Seeding curated UPSC-pattern questions…")
        q_added = seed_question_bank(db)
        n_added = seed_notes(db)
        total_q = db.query(Question).count()
        total_notes = db.query(TopicNote).count()
        print(f"Questions inserted: {q_added} (total questions in DB: {total_q})")
        print(f"Chapter notes upserted: {n_added} (total notes in DB: {total_notes})")
        print("Content seed complete.")
    finally:
        db.close()


if __name__ == "__main__":
    run()

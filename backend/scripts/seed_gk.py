"""
Seed shared GK catalogue, notes, and bilingual questions.

Does NOT wipe or modify UPSC / SSC CGL content.

Usage (from backend/):
  python scripts/seed_gk.py
  python scripts/seed_gk.py --wipe   # wipe only gk questions, then reload

Also seeds current-affairs feed metadata (links only).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from seed_gk_data import SUBJECT_TOPICS, run as seed_gk_catalogue

from app.core.database import SessionLocal, engine
from app.core.schema_compat import ensure_content_schema_compat, ensure_current_affairs_schema
from app.shared.models import Exam, Question, Subject, Topic, TopicNote
from data.exams.gk.content import build_all_notes, build_all_questions
from seed_questions import seed_question_bank, wipe_question_bank

EXAM_CODE = "gk"


def seed_gk_notes(db) -> int:
    exam = db.query(Exam).filter(Exam.code == EXAM_CODE).first()
    if not exam:
        return 0

    subjects = {s.name: s for s in db.query(Subject).filter(Subject.exam_id == exam.id).all()}
    topic_index: dict[tuple[str, str], Topic] = {}
    for subj in subjects.values():
        for topic in db.query(Topic).filter(Topic.subject_id == subj.id).all():
            topic_index[(subj.name, topic.name)] = topic

    upserted = 0
    missing = 0
    for (subject_name, topic_name), payload in build_all_notes().items():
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
        print(f"  warning: {missing} GK note entries skipped (topic not in catalogue)")
    return upserted


def print_summary(db) -> None:
    exam = db.query(Exam).filter(Exam.code == EXAM_CODE).first()
    if not exam:
        print("No gk exam found.")
        return

    catalogue_topics = sum(len(v) for v in SUBJECT_TOPICS.values())
    print(f"\nGK distribution ({catalogue_topics} catalogue topics):")
    total_q = 0
    total_notes = 0
    for subject in db.query(Subject).filter(Subject.exam_id == exam.id).order_by(Subject.order).all():
        topics = db.query(Topic).filter(Topic.subject_id == subject.id).order_by(Topic.order).all()
        q_count = (
            db.query(Question).filter(Question.subject_id == subject.id, Question.is_active.is_(True)).count()
        )
        total_q += q_count
        print(f"  {subject.name}: {len(topics)} topics, {q_count} questions")
        for topic in topics:
            tc = db.query(Question).filter(Question.topic_id == topic.id, Question.is_active.is_(True)).count()
            nc = db.query(TopicNote).filter(TopicNote.topic_id == topic.id).count()
            total_notes += nc
            print(f"    - {topic.name}: {tc}q, {nc} note(s)")
    print(f"\nTOTAL active GK questions: {total_q}")
    print(f"TOTAL GK chapter notes: {total_notes}")


def run(*, wipe: bool = False) -> None:
    ensure_content_schema_compat(engine)
    ensure_current_affairs_schema(engine)
    print("Seeding GK catalogue (subjects/topics)…")
    seed_gk_catalogue()

    db = SessionLocal()
    try:
        if wipe:
            print("Wiping existing GK question bank only…")
            wipe_question_bank(db, exam_code=EXAM_CODE)

        rows = build_all_questions(per_topic_target=45)
        with_hi = sum(1 for r in rows if (r.get("question_text_hi") or "").strip())
        print(f"Loading GK questions ({len(rows)} source rows, {with_hi} with Hindi stems)…")
        added = seed_question_bank(db, rows=rows, exam_code=EXAM_CODE)
        print(f"  questions inserted: {added}")

        print("Seeding GK chapter notes…")
        notes_added = seed_gk_notes(db)
        print(f"  chapter notes upserted: {notes_added}")

        print_summary(db)
        print("GK seed complete (UPSC/SSC untouched).")
    finally:
        db.close()

    try:
        from seed_current_affairs import run as seed_ca

        print("Seeding current-affairs feed (links only)…")
        seed_ca()
    except Exception as exc:
        print(f"  warning: current affairs seed skipped ({exc})")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Seed shared GK hub without touching UPSC/SSC")
    parser.add_argument(
        "--wipe",
        action="store_true",
        help="Delete only gk questions (and related attempt answers) before reload",
    )
    args = parser.parse_args()
    run(wipe=args.wipe)

"""
Append new questions to the existing bank without wiping.

Usage (from backend/):
  python scripts/append_questions.py
  python scripts/append_questions.py --batch2-only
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

from seed_upsc_data import run as seed_catalogue

from app.core.database import SessionLocal, engine
from app.core.schema_compat import ensure_content_schema_compat
from app.shared.models import Exam, Question, Subject, Topic
from data.exams.upsc.questions import ALL_QUESTIONS, BATCH2_QUESTIONS
from seed_questions import seed_question_bank


def print_summary(db) -> None:
    exam = db.query(Exam).filter(Exam.code == "upsc").first()
    if not exam:
        print("No upsc exam found.")
        return
    print("\nQuestion distribution (upsc):")
    total = 0
    for subject in db.query(Subject).filter(Subject.exam_id == exam.id).order_by(Subject.order).all():
        count = db.query(Question).filter(Question.subject_id == subject.id, Question.is_active.is_(True)).count()
        total += count
        print(f"  {subject.name}: {count}")
        for topic in db.query(Topic).filter(Topic.subject_id == subject.id).order_by(Topic.order).all():
            tc = db.query(Question).filter(Question.topic_id == topic.id, Question.is_active.is_(True)).count()
            print(f"    - {topic.name}: {tc}")
    print(f"\nTOTAL active questions: {total}")


def run(*, batch2_only: bool = False) -> None:
    ensure_content_schema_compat(engine)
    print("Ensuring UPSC catalogue…")
    seed_catalogue()

    rows = BATCH2_QUESTIONS if batch2_only else ALL_QUESTIONS
    label = "batch2 only" if batch2_only else "full bank (append-safe)"
    print(f"Appending questions ({label}, {len(rows)} source rows)…")

    db = SessionLocal()
    try:
        before = db.query(Question).filter(Question.is_active.is_(True)).count()
        added = seed_question_bank(db, rows=rows)
        after = db.query(Question).filter(Question.is_active.is_(True)).count()
        print(f"  inserted: {added} (before={before}, after={after})")
        print_summary(db)
        print("Append complete")
    finally:
        db.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Append questions without wiping the bank")
    parser.add_argument(
        "--batch2-only",
        action="store_true",
        help="Insert only scripts/data/exams/upsc/questions/batch2.py questions",
    )
    args = parser.parse_args()
    run(batch2_only=args.batch2_only)

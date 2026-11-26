"""
Seed catalogues, medium-size question banks, and chapter notes for
IBPS Clerk/PO, CTET, SSC CHSL, SSC GD, RRB NTPC, GATE CS, JEE Main, NEET, REET.

Does not wipe UPSC / SSC CGL / GK unless you pass those codes (not in this list).

Usage (from backend/):
  python scripts/seed_exam_pack.py
  python scripts/seed_exam_pack.py --exam jee
  python scripts/seed_exam_pack.py --wipe
  python scripts/seed_exam_pack.py --exam ibps_po --wipe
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

from app.core.database import SessionLocal, engine
from app.core.schema_compat import ensure_content_schema_compat
from app.shared.models import Exam, Question, Subject, Topic, TopicNote
from data.exams.banking_ssc_rail import PACKS as BANKING_PACKS
from data.exams.banking_ssc_rail import build_notes as banking_notes
from data.exams.banking_ssc_rail import build_questions as banking_questions
from data.exams.banking_ssc_rail import seed as seed_banking
from data.exams.gate import build_notes as gate_notes
from data.exams.gate import build_questions as gate_questions
from data.exams.gate import seed as seed_gate
from data.exams.stem import build_jee_notes, build_jee_questions, build_neet_notes, build_neet_questions, seed_jee, seed_neet
from data.exams.teaching import (
    build_ctet_notes,
    build_ctet_questions,
    build_reet_notes,
    build_reet_questions,
    seed_ctet,
    seed_reet,
)
from seed_questions import seed_question_bank, wipe_question_bank

PACK_SEEDERS = {
    **{code: (lambda c=code: seed_banking(c)) for code in BANKING_PACKS},
    "ctet": seed_ctet,
    "reet": seed_reet,
    "gate": seed_gate,
    "jee": seed_jee,
    "neet": seed_neet,
}

PACK_QUESTIONS = {
    **{code: (lambda c=code: banking_questions(c)) for code in BANKING_PACKS},
    "ctet": build_ctet_questions,
    "reet": build_reet_questions,
    "gate": gate_questions,
    "jee": build_jee_questions,
    "neet": build_neet_questions,
}

PACK_NOTES = {
    **{code: (lambda c=code: banking_notes(c)) for code in BANKING_PACKS},
    "ctet": build_ctet_notes,
    "reet": build_reet_notes,
    "gate": gate_notes,
    "jee": build_jee_notes,
    "neet": build_neet_notes,
}


def seed_notes(db, exam_code: str, notes: dict[tuple[str, str], dict]) -> int:
    exam = db.query(Exam).filter(Exam.code == exam_code).first()
    if not exam:
        return 0
    topic_index: dict[tuple[str, str], Topic] = {}
    for subj in db.query(Subject).filter(Subject.exam_id == exam.id).all():
        for topic in db.query(Topic).filter(Topic.subject_id == subj.id).all():
            topic_index[(subj.name, topic.name)] = topic

    upserted = 0
    missing = 0
    for (subject_name, topic_name), payload in notes.items():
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
        print(f"  warning: {missing} note entries skipped (topic not in catalogue) for {exam_code}")
    return upserted


def print_summary(db, exam_code: str) -> None:
    exam = db.query(Exam).filter(Exam.code == exam_code).first()
    if not exam:
        print(f"No {exam_code} exam found.")
        return
    total_q = 0
    total_notes = 0
    print(f"\n{exam.name} ({exam_code}):")
    for subject in db.query(Subject).filter(Subject.exam_id == exam.id).order_by(Subject.order).all():
        topics = db.query(Topic).filter(Topic.subject_id == subject.id).order_by(Topic.order).all()
        q_count = db.query(Question).filter(Question.subject_id == subject.id, Question.is_active.is_(True)).count()
        total_q += q_count
        print(f"  {subject.name}: {len(topics)} topics, {q_count} questions")
        for topic in topics:
            tc = db.query(Question).filter(Question.topic_id == topic.id, Question.is_active.is_(True)).count()
            nc = db.query(TopicNote).filter(TopicNote.topic_id == topic.id).count()
            total_notes += nc
            print(f"    - {topic.name}: {tc}q, {nc} note(s)")
    print(f"  TOTAL questions: {total_q} | notes: {total_notes}")


def run_one(exam_code: str, *, wipe: bool) -> None:
    seeder = PACK_SEEDERS[exam_code]
    print(f"Seeding catalogue {exam_code}…")
    seeder()
    db = SessionLocal()
    try:
        if wipe:
            print(f"Wiping questions for {exam_code}…")
            wipe_question_bank(db, exam_code=exam_code)
        rows = PACK_QUESTIONS[exam_code]()
        print(f"Loading questions ({len(rows)} source rows)…")
        added = seed_question_bank(db, rows=rows, exam_code=exam_code)
        print(f"  questions inserted: {added}")
        notes_n = seed_notes(db, exam_code, PACK_NOTES[exam_code]())
        print(f"  chapter notes upserted: {notes_n}")
        print_summary(db, exam_code)
    finally:
        db.close()


def run(*, exam: str | None = None, wipe: bool = False) -> None:
    ensure_content_schema_compat(engine)
    codes = [exam] if exam else list(PACK_SEEDERS)
    for code in codes:
        run_one(code, wipe=wipe)
    print("Exam pack seed complete (UPSC/SSC CGL/GK untouched).")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Seed IBPS/CTET/CHSL/GD/NTPC/GATE/JEE/NEET/REET packs")
    parser.add_argument("--exam", choices=sorted(PACK_SEEDERS), default=None)
    parser.add_argument("--wipe", action="store_true", help="Wipe only the selected exam(s) questions before reload")
    args = parser.parse_args()
    run(exam=args.exam, wipe=args.wipe)

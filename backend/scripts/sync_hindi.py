"""
Push bilingual (Hindi) fields from exam question banks into the database
without wiping English content. Safe to re-run for any exam_code.

Usage (from backend/):
  python scripts/sync_hindi.py
  python scripts/sync_hindi.py --exam upsc
  python scripts/sync_hindi.py --exam ssc_cgl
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
from data.exams import EXAM_QUESTION_LOADERS, get_exam_questions
from seed_questions import seed_question_bank


def run(exam_codes: list[str]) -> None:
    ensure_content_schema_compat(engine)
    db = SessionLocal()
    try:
        for code in exam_codes:
            rows = get_exam_questions(code)
            with_hi = sum(1 for r in rows if (r.get("question_text_hi") or "").strip())
            print(f"[{code}] source rows={len(rows)} with_hindi_stem={with_hi}")
            added = seed_question_bank(db, rows=rows, exam_code=code)
            print(f"[{code}] inserted_new={added}")
        print("Hindi sync complete")
    finally:
        db.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Sync Hindi fields into DB for exam banks")
    parser.add_argument(
        "--exam",
        choices=[*sorted(EXAM_QUESTION_LOADERS), "all"],
        default="all",
    )
    args = parser.parse_args()
    codes = sorted(EXAM_QUESTION_LOADERS) if args.exam == "all" else [args.exam]
    run(codes)

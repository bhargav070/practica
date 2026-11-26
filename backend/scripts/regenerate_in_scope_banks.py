#!/usr/bin/env python3
"""
Regenerate question banks for all in-scope exams (NOT upsc / ssc_cgl / upsc_cse_prelims).

Usage (from backend/, DATABASE_URL must point at the intended DB):
  python scripts/regenerate_in_scope_banks.py --dry-run
  python scripts/regenerate_in_scope_banks.py --exam ssc_gd
  python scripts/regenerate_in_scope_banks.py --all
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = Path(__file__).resolve().parent
for p in (ROOT, SCRIPTS):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from app.content_pipeline.exclusions import REGENERATION_EXCLUDED_EXAM_CODES
from app.content_pipeline.inventory import build_inventory, export_inventory_csv, export_inventory_json
from app.content_pipeline.llm import check_llm_availability
from app.content_pipeline.regeneration import IN_SCOPE_EXAM_CODES, regenerate_exam, topic_counts
from app.core.database import SessionLocal


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--exam", choices=list(IN_SCOPE_EXAM_CODES), default=None)
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--per-leaf", type=int, default=3)
    parser.add_argument("--max-pipeline", type=int, default=400)
    parser.add_argument(
        "--report-dir",
        default=str(ROOT.parent / "docs" / "content-pipeline" / "regeneration"),
    )
    args = parser.parse_args()
    if not args.all and not args.exam:
        parser.error("Specify --exam or --all")

    codes = list(IN_SCOPE_EXAM_CODES) if args.all else [args.exam]
    llm = check_llm_availability()
    report_dir = Path(args.report_dir)
    report_dir.mkdir(parents=True, exist_ok=True)

    summary = {
        "started_at": datetime.now(UTC).isoformat(),
        "excluded": sorted(REGENERATION_EXCLUDED_EXAM_CODES),
        "llm": llm.__dict__,
        "exams": {},
    }

    db = SessionLocal() if not args.dry_run else None
    try:
        for code in codes:
            print(f"\n=== {code} ===")
            try:
                res = regenerate_exam(
                    db,
                    code,
                    per_leaf=args.per_leaf,
                    max_pipeline_new=args.max_pipeline,
                    dry_run=args.dry_run,
                )
                inv = {}
                counts = {}
                if db is not None:
                    inv = build_inventory(db, code, ensure_import=True)
                    export_inventory_csv(report_dir / f"{code}_coverage.csv", inv)
                    export_inventory_json(report_dir / f"{code}_coverage.json", inv)
                    counts = topic_counts(db, code)
                summary["exams"][code] = {
                    "source_rows": res.source_rows,
                    "accepted_rows": res.accepted_rows,
                    "rejected_rows": res.rejected_rows,
                    "rejection_reasons": res.rejection_reasons,
                    "inserted": res.inserted,
                    "pipeline": res.pipeline,
                    "readiness": res.readiness,
                    "counts": counts,
                    "errors": res.errors,
                    "inventory_blockers": inv.get("blockers"),
                }
                print(
                    f"  source={res.source_rows} accepted={res.accepted_rows} "
                    f"rejected={res.rejected_rows} inserted={res.inserted}"
                )
            except Exception as exc:
                summary["exams"][code] = {"error": str(exc)}
                print(f"  FAILED: {exc}")
    finally:
        if db is not None:
            db.close()

    summary["finished_at"] = datetime.now(UTC).isoformat()
    out = report_dir / "regeneration_summary.json"
    out.write_text(json.dumps(summary, indent=2, default=str), encoding="utf-8")
    print(f"\nWrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

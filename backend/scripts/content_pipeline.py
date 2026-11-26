#!/usr/bin/env python3
"""CLI for the reusable exam content pipeline."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
for p in (ROOT, SCRIPTS):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from app.content_pipeline.runner import execute_stage, report_markdown, run_pipeline, sync_readiness_version
from app.content_pipeline.schema import ensure_pipeline_schema
from app.content_pipeline.states import PipelineStage
from app.core.database import SessionLocal, engine


def _stage(name: str) -> PipelineStage:
    key = name.upper().replace("-", "_")
    return PipelineStage[key]


def main() -> int:
    parser = argparse.ArgumentParser(description="Practica exam content pipeline")
    parser.add_argument("exam_code", help="Exam catalogue code, e.g. ssc_gd")
    parser.add_argument(
        "command",
        choices=[
            "ensure-schema",
            "import-syllabus",
            "audit",
            "notes",
            "attach-legacy",
            "generate",
            "validate",
            "fill-gaps",
            "approve",
            "readiness",
            "report",
            "run-all",
            "run-stage",
        ],
    )
    parser.add_argument("--max-new", type=int, default=120)
    parser.add_argument("--per-leaf", type=int, default=3)
    parser.add_argument("--publish", action="store_true", help="Activate new questions immediately")
    parser.add_argument("--overwrite-notes", action="store_true")
    parser.add_argument("--stage", help="For run-stage, e.g. GENERATE_QUESTIONS")
    parser.add_argument("--out", help="Write report markdown to this path")
    parser.add_argument("--json", action="store_true", help="Print JSON result")
    args = parser.parse_args()

    if args.command == "ensure-schema":
        ensure_pipeline_schema(engine)
        print("Pipeline tables ensured.")
        return 0

    db = SessionLocal()
    try:
        opts = {
            "max_new": args.max_new,
            "per_leaf": args.per_leaf,
            "publish": args.publish,
            "overwrite": args.overwrite_notes,
            "approve": True,
            "allow_very_hard": True,
        }
        result = None
        if args.command == "import-syllabus":
            result = execute_stage(db, args.exam_code, PipelineStage.IMPORT_SYLLABUS, options=opts)
        elif args.command == "audit":
            result = execute_stage(db, args.exam_code, PipelineStage.AUDIT_HIERARCHY, options=opts)
        elif args.command == "notes":
            result = execute_stage(db, args.exam_code, PipelineStage.GENERATE_NOTES, options=opts)
        elif args.command == "attach-legacy":
            from app.content_pipeline.publish import attach_existing_bank

            n = attach_existing_bank(db, args.exam_code)
            result = {"attached": n}
        elif args.command == "generate":
            result = execute_stage(db, args.exam_code, PipelineStage.GENERATE_QUESTIONS, options=opts)
        elif args.command == "validate":
            result = execute_stage(db, args.exam_code, PipelineStage.VALIDATE, options=opts)
        elif args.command == "fill-gaps":
            result = execute_stage(db, args.exam_code, PipelineStage.FILL_GAPS, options=opts)
        elif args.command == "approve":
            result = execute_stage(db, args.exam_code, PipelineStage.QUALITY_AUDIT, options=opts)
        elif args.command == "readiness":
            result = sync_readiness_version(db, args.exam_code)
        elif args.command == "report":
            md = report_markdown(db, args.exam_code)
            if args.out:
                Path(args.out).parent.mkdir(parents=True, exist_ok=True)
                Path(args.out).write_text(md, encoding="utf-8")
                print(f"Wrote {args.out}")
            else:
                print(md)
            return 0
        elif args.command == "run-all":
            ensure_pipeline_schema(engine)
            stages = [
                PipelineStage.IMPORT_SYLLABUS,
                PipelineStage.AUDIT_HIERARCHY,
                PipelineStage.GENERATE_NOTES,
                PipelineStage.GENERATE_QUESTIONS,
                PipelineStage.VALIDATE,
                PipelineStage.COVERAGE_ANALYSIS,
                PipelineStage.FILL_GAPS,
                PipelineStage.QUALITY_AUDIT,
            ]
            result = run_pipeline(db, args.exam_code, stages=stages, options=opts)
        elif args.command == "run-stage":
            if not args.stage:
                parser.error("--stage required")
            result = execute_stage(db, args.exam_code, _stage(args.stage), options=opts)
        if args.json:
            print(json.dumps(result, default=str, indent=2))
        else:
            print(result)
    finally:
        db.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

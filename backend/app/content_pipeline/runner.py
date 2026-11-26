"""Resumable pipeline orchestration — one stage per invocation."""

from __future__ import annotations

from datetime import UTC, datetime
from typing import Any

from sqlalchemy.orm import Session

from app.content_pipeline.coverage import matrix
from app.content_pipeline.ingest import import_from_catalogue, upsert_notes_for_leaves
from app.content_pipeline.models import ContentNode, ContentPipelineRun, ContentSyllabusVersion
from app.content_pipeline.publish import (
    approve_validated,
    attach_existing_bank,
    generate_for_gaps,
    revalidate_exam,
)
from app.content_pipeline.states import CoverageStatus, NodeLevel, PipelineStage, STAGE_ORDER
from app.content_pipeline.ingest import _exam
from app.shared.models import Exam


def _next_stage(stage: PipelineStage) -> PipelineStage:
    idx = STAGE_ORDER.index(stage)
    if idx + 1 >= len(STAGE_ORDER):
        return PipelineStage.DONE
    return STAGE_ORDER[idx + 1]


def audit_hierarchy(db: Session, exam_code: str) -> dict[str, Any]:
    """Flag chapters whose leaves are all thin / gap placeholders."""
    exam = _exam(db, exam_code)
    version = (
        db.query(ContentSyllabusVersion)
        .filter(ContentSyllabusVersion.exam_id == exam.id, ContentSyllabusVersion.is_current.is_(True))
        .first()
    )
    if not version:
        raise ValueError("Import syllabus first.")
    nodes = db.query(ContentNode).filter(ContentNode.syllabus_version_id == version.id).all()
    chapters = [n for n in nodes if n.level == NodeLevel.chapter.value]
    leaves_by_parent: dict[Any, list[ContentNode]] = {}
    for n in nodes:
        if n.level == NodeLevel.subtopic.value and n.parent_id:
            leaves_by_parent.setdefault(n.parent_id, []).append(n)
    thin_chapters = []
    for ch in chapters:
        leaves = leaves_by_parent.get(ch.id, [])
        if not leaves:
            ch.status = CoverageStatus.NEEDS_REVIEW.value
            thin_chapters.append({"chapter": ch.name, "issue": "no_subtopics"})
            continue
        gap_only = all(
            (leaf.extra or {}).get("gap") or leaf.name == "Core examinable ideas" and leaf.status == CoverageStatus.SYLLABUS_IDENTIFIED.value
            for leaf in leaves
        )
        if gap_only:
            ch.status = CoverageStatus.NEEDS_REVIEW.value
            thin_chapters.append({"chapter": ch.name, "issue": "library_atoms_missing"})
    db.commit()
    return {"chapters": len(chapters), "thin_or_gap": thin_chapters}


def sync_readiness_version(db: Session, exam_code: str) -> dict:
    exam = _exam(db, exam_code)
    version = (
        db.query(ContentSyllabusVersion)
        .filter(ContentSyllabusVersion.exam_id == exam.id, ContentSyllabusVersion.is_current.is_(True))
        .first()
    )
    if not version:
        raise ValueError("No syllabus version")
    payload = matrix(db, exam_code)
    version.readiness = payload["readiness"]
    version.readiness_payload = {
        "blockers": payload["blockers"],
        "coverage_pct": payload["coverage_pct"],
        "counts": payload["counts"],
        "updated_at": datetime.now(UTC).isoformat(),
    }
    db.commit()
    return payload


def start_run(db: Session, exam_code: str, *, from_stage: PipelineStage | None = None) -> ContentPipelineRun:
    exam = _exam(db, exam_code)
    version = (
        db.query(ContentSyllabusVersion)
        .filter(ContentSyllabusVersion.exam_id == exam.id, ContentSyllabusVersion.is_current.is_(True))
        .first()
    )
    run = ContentPipelineRun(
        exam_id=exam.id,
        syllabus_version_id=version.id if version else None,
        stage=(from_stage or PipelineStage.IMPORT_SYLLABUS).value,
        status="running",
        cursor={"exam_code": exam_code},
    )
    db.add(run)
    db.commit()
    db.refresh(run)
    return run


def execute_stage(
    db: Session,
    exam_code: str,
    stage: PipelineStage,
    *,
    run: ContentPipelineRun | None = None,
    options: dict[str, Any] | None = None,
) -> dict[str, Any]:
    opts = options or {}
    result: dict[str, Any] = {"stage": stage.value, "exam_code": exam_code}
    if stage == PipelineStage.IMPORT_SYLLABUS:
        ver = import_from_catalogue(
            db,
            exam_code,
            version_label=str(opts.get("version_label") or "2026"),
            source_name=str(opts.get("source_name") or ""),
        )
        result["syllabus_version"] = ver.version_label
    elif stage == PipelineStage.AUDIT_HIERARCHY:
        result["audit"] = audit_hierarchy(db, exam_code)
    elif stage == PipelineStage.GENERATE_NOTES:
        result["notes_upserted"] = upsert_notes_for_leaves(db, exam_code, overwrite=bool(opts.get("overwrite")))
    elif stage == PipelineStage.EXTRACT_ATOMS:
        result["message"] = "Atoms are created during syllabus import from syllabi/library.py"
    elif stage == PipelineStage.COVERAGE_MATRIX:
        result["matrix"] = matrix(db, exam_code)
    elif stage == PipelineStage.GENERATE_QUESTIONS:
        attach = attach_existing_bank(db, exam_code)
        gen = generate_for_gaps(
            db,
            exam_code,
            max_new=int(opts.get("max_new") or 120),
            per_leaf=int(opts.get("per_leaf") or 3),
            publish=bool(opts.get("publish")),
            allow_very_hard=bool(opts.get("allow_very_hard")),
        )
        result["legacy_attached"] = attach
        result["generation"] = gen
    elif stage == PipelineStage.VALIDATE:
        result["validation"] = revalidate_exam(db, exam_code)
    elif stage == PipelineStage.DEDUPE:
        result["message"] = "Dedupe runs at insert time via fingerprints; re-run GENERATE_QUESTIONS idempotently."
    elif stage == PipelineStage.COVERAGE_ANALYSIS:
        result["matrix"] = matrix(db, exam_code)
    elif stage == PipelineStage.FILL_GAPS:
        result["generation"] = generate_for_gaps(
            db,
            exam_code,
            max_new=int(opts.get("max_new") or 80),
            per_leaf=int(opts.get("per_leaf") or 3),
            publish=bool(opts.get("publish")),
            allow_very_hard=bool(opts.get("allow_very_hard", True)),
        )
    elif stage == PipelineStage.QUALITY_AUDIT:
        if opts.get("approve"):
            result["approved"] = approve_validated(db, exam_code)
        result["readiness"] = sync_readiness_version(db, exam_code)
    elif stage == PipelineStage.DONE:
        result["readiness"] = sync_readiness_version(db, exam_code)
    else:
        raise ValueError(f"Unknown stage {stage}")

    if run:
        run.stage = _next_stage(stage).value
        run.items_processed = (run.items_processed or 0) + 1
        run.cursor = {**(run.cursor or {}), "last_result": {k: v for k, v in result.items() if k != "matrix"}}
        run.updated_at = datetime.now(UTC)
        if run.stage == PipelineStage.DONE.value:
            run.status = "completed"
        db.add(run)
        db.commit()
    return result


def run_pipeline(
    db: Session,
    exam_code: str,
    *,
    stages: list[PipelineStage] | None = None,
    options: dict[str, Any] | None = None,
    resume_run_id: str | None = None,
) -> list[dict[str, Any]]:
    run: ContentPipelineRun | None = None
    if resume_run_id:
        run = db.query(ContentPipelineRun).filter(ContentPipelineRun.id == resume_run_id).first()
        if not run:
            raise ValueError("Run not found")
        start = PipelineStage(run.stage)
    else:
        start = (stages or STAGE_ORDER)[0]
        run = start_run(db, exam_code, from_stage=start)
    todo = stages or STAGE_ORDER[STAGE_ORDER.index(start) :]
    out = []
    for st in todo:
        if st == PipelineStage.DONE:
            continue
        out.append(execute_stage(db, exam_code, st, run=run, options=options))
    return out


def report_markdown(db: Session, exam_code: str) -> str:
    payload = matrix(db, exam_code)
    exam = db.query(Exam).filter(Exam.code == exam_code).first()
    lines = [
        f"# Content pipeline report — {exam.name if exam else exam_code}",
        "",
        f"**Syllabus version:** {payload.get('syllabus_version')}",
        f"**Content version:** {payload.get('content_version')}",
        f"**Readiness:** {payload.get('readiness')}",
        "",
        "## Syllabus",
        f"- Subjects: {payload['counts']['subjects']}",
        f"- Chapters: {payload['counts']['chapters']}",
        f"- Subtopics: {payload['counts']['subtopics']}",
        f"- Atoms: {payload['counts']['atoms']}",
        "",
        "## Notes / coverage",
        f"- Notes coverage: {payload['coverage_pct']['notes']}%",
        f"- Atoms coverage: {payload['coverage_pct']['atoms']}%",
        f"- Leaf question coverage: {payload['coverage_pct']['leaf_questions']}%",
        f"- Internal score: {payload['coverage_pct']['score']}",
        "",
        "## Questions",
        f"- Pipeline records: {payload['counts']['pipeline_questions']}",
        f"- Student bank (active, chapter-level): {payload['counts']['student_active_questions']}",
        "",
        "## Blockers",
    ]
    for b in payload.get("blockers") or ["None"]:
        lines.append(f"- {b}")
    gaps = [r for r in payload.get("leaves") or [] if r["leaf_questions"] == 0 or not r["atoms"]][:25]
    if gaps:
        lines.extend(["", "## Sample remaining gaps (first 25)", ""])
        for g in gaps:
            lines.append(
                f"- {g.get('subject')} → {g.get('chapter')} → {g.get('subtopic')} "
                f"(atoms={g['atoms']}, leaf_q={g['leaf_questions']}, notes={g['notes']})"
            )
    lines.append("")
    lines.append(f"_Generated {datetime.now(UTC).isoformat()}_")
    return "\n".join(lines)

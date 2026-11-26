"""Machine-readable syllabus inventory and coverage export."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

from sqlalchemy.orm import Session

from app.content_pipeline.coverage import matrix
from app.content_pipeline.ingest import current_version, import_from_catalogue
from app.content_pipeline.models import ContentAtom, ContentNode, ContentNodeNote, ContentQuestionRecord
from app.content_pipeline.states import NodeLevel, ReviewStatus
from app.shared.models import Exam, Question, Subject, Topic

DEFAULT_TARGETS = {
    "per_subtopic_questions": 3,
    "per_chapter_questions_min": 12,
}


def coverage_target(*, atoms: int, high_value: bool) -> int:
    """One approved question per curated atom.

    This is not official exam weightage. Empty leaves keep a visible unmet
    target. The pipeline does not raise the target above the number of
    curated atoms, because extra items would be template remixes.
    """
    if atoms <= 0:
        return 4 if high_value else 2
    return atoms


def build_inventory(db: Session, exam_code: str, *, ensure_import: bool = True) -> dict[str, Any]:
    exam = db.query(Exam).filter(Exam.code == exam_code).first()
    if not exam:
        raise ValueError(f"Unknown exam {exam_code}")
    if ensure_import:
        if not current_version(db, exam):
            import_from_catalogue(db, exam_code)
    version = current_version(db, exam)
    payload = matrix(db, exam_code)
    rows: list[dict[str, Any]] = []
    if not version:
        return {"exam_code": exam_code, "rows": rows, "summary": {}}

    nodes = db.query(ContentNode).filter(ContentNode.syllabus_version_id == version.id).all()
    by_id = {n.id: n for n in nodes}
    for leaf in [n for n in nodes if n.level == NodeLevel.subtopic.value]:
        parent = by_id.get(leaf.parent_id) if leaf.parent_id else None
        subj_node = by_id.get(parent.parent_id) if parent and parent.parent_id else None
        n_atoms = db.query(ContentAtom).filter(ContentAtom.node_id == leaf.id).count()
        n_leaf_q = (
            db.query(ContentQuestionRecord)
            .filter(ContentQuestionRecord.exam_id == exam.id, ContentQuestionRecord.node_id == leaf.id)
            .count()
        )
        n_approved = (
            db.query(ContentQuestionRecord)
            .filter(
                ContentQuestionRecord.exam_id == exam.id,
                ContentQuestionRecord.node_id == leaf.id,
                ContentQuestionRecord.review_status == ReviewStatus.published.value,
            )
            .count()
        )
        target = coverage_target(atoms=n_atoms, high_value=bool(leaf.high_value))
        has_notes = (
            db.query(ContentNodeNote).filter(ContentNodeNote.node_id == leaf.id).first() is not None
        )
        gap = bool((leaf.extra or {}).get("gap"))
        if gap and parent and parent.topic_id and n_leaf_q == 0:
            chapter_active = (
                db.query(Question)
                .filter(Question.topic_id == parent.topic_id, Question.is_active.is_(True))
                .count()
            )
            n_leaf_q = chapter_active
            n_approved = chapter_active
        if gap or n_atoms <= 0:
            reason = "no_curated_atoms" if n_atoms <= 0 else "curated_subtopics_missing"
            complete = False
        elif not has_notes:
            reason = "missing_notes"
            complete = False
        elif n_approved < target:
            reason = "below_approved_target"
            complete = False
        else:
            reason = ""
            complete = True
        rows.append(
            {
                "exam": exam_code,
                "subject": subj_node.name if subj_node else "",
                "chapter": parent.name if parent else "",
                "subtopic": leaf.name,
                "target_count": target,
                "generated_count": n_leaf_q,
                "approved_count": n_approved,
                "atoms": n_atoms,
                "validation_status": leaf.status,
                "completion_status": "COMPLETE" if complete else "INCOMPLETE",
                "failure_reason": reason,
            }
        )

    # Also catalogue-only topics without pipeline import
    for subj in db.query(Subject).filter(Subject.exam_id == exam.id):
        for topic in db.query(Topic).filter(Topic.subject_id == subj.id):
            if not any(r["chapter"] == topic.name for r in rows):
                rows.append(
                    {
                        "exam": exam_code,
                        "subject": subj.name,
                        "chapter": topic.name,
                        "subtopic": "(not imported)",
                        "target_count": DEFAULT_TARGETS["per_chapter_questions_min"],
                        "generated_count": 0,
                        "approved_count": 0,
                        "atoms": 0,
                        "validation_status": "NOT_STARTED",
                        "completion_status": "INCOMPLETE",
                        "failure_reason": "pipeline_import_missing",
                    }
                )

    return {
        "exam_code": exam_code,
        "readiness": payload.get("readiness"),
        "blockers": payload.get("blockers"),
        "rows": rows,
        "summary": payload.get("counts"),
    }


def export_inventory_csv(path: Path, inventory: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "exam",
        "subject",
        "chapter",
        "subtopic",
        "target_count",
        "generated_count",
        "approved_count",
        "atoms",
        "validation_status",
        "completion_status",
        "failure_reason",
    ]
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for row in inventory.get("rows") or []:
            w.writerow({k: row.get(k, "") for k in fieldnames})


def export_inventory_json(path: Path, inventory: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(inventory, indent=2, default=str), encoding="utf-8")

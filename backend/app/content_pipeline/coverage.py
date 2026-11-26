"""Coverage matrix, readiness score, and gap lists."""

from __future__ import annotations

from collections import Counter, defaultdict

from sqlalchemy.orm import Session

from app.content_pipeline.models import (
    ContentAtom,
    ContentNode,
    ContentNodeNote,
    ContentQuestionRecord,
    ContentSyllabusVersion,
)
from app.content_pipeline.states import CoverageStatus, NodeLevel, ReviewStatus
from app.shared.models import Exam, Question, Subject, Topic


def _version(db: Session, exam: Exam) -> ContentSyllabusVersion | None:
    return (
        db.query(ContentSyllabusVersion)
        .filter(ContentSyllabusVersion.exam_id == exam.id, ContentSyllabusVersion.is_current.is_(True))
        .first()
    )


def matrix(db: Session, exam_code: str) -> dict:
    from app.content_pipeline.inventory import coverage_target

    exam = db.query(Exam).filter(Exam.code == exam_code).first()
    if not exam:
        raise ValueError(exam_code)
    version = _version(db, exam)
    nodes = []
    if version:
        nodes = db.query(ContentNode).filter(ContentNode.syllabus_version_id == version.id).all()
    by_id = {n.id: n for n in nodes}
    leaves = [n for n in nodes if n.level == NodeLevel.subtopic.value]
    notes: set = set()
    if version:
        notes = {
            nid
            for (nid,) in db.query(ContentNodeNote.node_id)
            .join(ContentNode, ContentNode.id == ContentNodeNote.node_id)
            .filter(ContentNode.syllabus_version_id == version.id)
            .all()
        }
    atom_counts = defaultdict(int)
    if leaves:
        for atom in db.query(ContentAtom).filter(ContentAtom.node_id.in_([n.id for n in leaves])).all():
            atom_counts[atom.node_id] += 1
    q_by_node = defaultdict(list)
    q_by_topic = defaultdict(int)
    records = db.query(ContentQuestionRecord).filter(ContentQuestionRecord.exam_id == exam.id).all()
    for rec in records:
        if rec.node_id:
            q_by_node[rec.node_id].append(rec)
    # live student bank by topic
    for subj in db.query(Subject).filter(Subject.exam_id == exam.id):
        for topic in db.query(Topic).filter(Topic.subject_id == subj.id):
            q_by_topic[topic.id] = (
                db.query(Question)
                .filter(Question.topic_id == topic.id, Question.is_active.is_(True))
                .count()
            )

    leaf_rows = []
    status_counter = Counter()
    zero_q_leaves = 0
    below_target = 0
    no_notes = 0
    no_atoms = 0
    for leaf in leaves:
        parent = by_id.get(leaf.parent_id) if leaf.parent_id else None
        node_recs = q_by_node.get(leaf.id, [])
        nq = len(node_recs)
        approved = sum(
            1
            for rec in node_recs
            if rec.review_status in {ReviewStatus.published.value, "approved"}
            and (rec.validation or {}).get("passed", False)
        )
        # inherited chapter bank does NOT count as leaf coverage
        chapter_q = q_by_topic.get(leaf.topic_id, 0) if leaf.topic_id else 0
        n_atoms = atom_counts.get(leaf.id, 0)
        has_notes = leaf.id in notes
        target = coverage_target(atoms=n_atoms, high_value=bool(leaf.high_value))
        gap = bool((leaf.extra or {}).get("gap")) or n_atoms == 0
        meets_target = (not gap) and approved >= target
        if nq == 0:
            zero_q_leaves += 1
        if not meets_target:
            below_target += 1
        if not has_notes:
            no_notes += 1
        if n_atoms == 0:
            no_atoms += 1
        status_counter[leaf.status] += 1
        diffs = Counter(r.cognitive_level for r in q_by_node.get(leaf.id, []))
        types = Counter(r.question_type for r in q_by_node.get(leaf.id, []))
        leaf_rows.append(
            {
                "id": str(leaf.id),
                "subject": by_id.get(parent.parent_id).name if parent and parent.parent_id in by_id else "",
                "chapter": parent.name if parent else "",
                "subtopic": leaf.name,
                "status": leaf.status,
                "atoms": n_atoms,
                "notes": has_notes,
                "leaf_questions": nq,
                "approved_questions": approved,
                "target_count": target,
                "meets_target": meets_target,
                "gap": gap,
                "chapter_questions": chapter_q,
                "difficulty": dict(diffs),
                "types": dict(types),
                "high_value": leaf.high_value,
            }
        )

    blockers = []
    if no_notes:
        blockers.append(f"{no_notes} subtopics have no pipeline notes")
    if no_atoms:
        blockers.append(f"{no_atoms} subtopics have no atomic content")
    if zero_q_leaves:
        blockers.append(f"{zero_q_leaves} subtopics have no leaf-mapped questions (chapter bank does not count)")
    if below_target:
        blockers.append(
            f"{below_target} subtopics are below the curated depth target or have no curated atoms"
        )
    rec_n = len(records)
    unpublished = sum(1 for r in records if r.review_status not in {"approved", "published"})
    failed = sum(1 for r in records if not (r.validation or {}).get("passed", True) and r.validation)
    if unpublished and rec_n:
        blockers.append(f"{unpublished} pipeline questions are not approved/published")
    if failed:
        blockers.append(f"{failed} questions failed validation")

    total_leaves = max(len(leaves), 1)
    notes_pct = round(100 * (len(leaves) - no_notes) / total_leaves)
    atom_pct = round(100 * (len(leaves) - no_atoms) / total_leaves)
    q_pct = round(100 * (len(leaves) - below_target) / total_leaves)
    # Readiness: COMPLETE leaves / total
    complete_leaves = sum(1 for n in leaves if n.status == CoverageStatus.COMPLETE.value)
    syllabus_nodes = len(nodes)
    score = round(
        0.2 * (1 if syllabus_nodes else 0)
        + 0.25 * (notes_pct / 100)
        + 0.25 * (atom_pct / 100)
        + 0.3 * (q_pct / 100),
        3,
    )
    if blockers:
        readiness = "NOT READY"
    elif complete_leaves == len(leaves) and leaves:
        readiness = "READY"
    else:
        readiness = "REVIEW REQUIRED"

    return {
        "exam_code": exam_code,
        "exam_name": exam.name,
        "syllabus_version": version.version_label if version else None,
        "content_version": version.content_version if version else None,
        "counts": {
            "subjects": sum(1 for n in nodes if n.level == NodeLevel.subject.value),
            "chapters": sum(1 for n in nodes if n.level == NodeLevel.chapter.value),
            "subtopics": len(leaves),
            "atoms": int(sum(atom_counts.values())),
            "pipeline_questions": rec_n,
            "student_active_questions": sum(q_by_topic.values()),
        },
        "leaf_status": dict(status_counter),
        "coverage_pct": {"notes": notes_pct, "atoms": atom_pct, "leaf_questions": q_pct, "score": score},
        "readiness": readiness,
        "blockers": blockers,
        "leaves": leaf_rows,
    }


def gap_leaves(matrix_payload: dict, *, need_questions: bool = True) -> list[dict]:
    rows = []
    for row in matrix_payload.get("leaves") or []:
        if row.get("gap"):
            continue
        if need_questions and row["leaf_questions"] < int(row.get("target_count") or 1):
            rows.append(row)
        elif not row["atoms"] or not row["notes"]:
            rows.append(row)
    rows.sort(key=lambda r: (not r["high_value"], r["leaf_questions"], r["atoms"]))
    return rows

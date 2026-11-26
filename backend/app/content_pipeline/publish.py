"""Attach, validate, dedupe, and publish questions without overwriting the live bank blindly."""

from __future__ import annotations

from sqlalchemy.orm import Session

from app.content_pipeline.fingerprints import duplicate_kind, fingerprint, normalize_stem
from app.content_pipeline.generate import render_atom_questions
from app.content_pipeline.ingest import _exam, current_version
from app.content_pipeline.models import ContentAtom, ContentNode, ContentQuestionRecord
from app.content_pipeline.states import CoverageStatus, NodeLevel, ReviewStatus
from app.content_pipeline.validators import validate_question
from app.shared.models import Difficulty, Option, Question, Subject, Topic


def attach_existing_bank(db: Session, exam_code: str) -> int:
    """Map live questions onto CHAPTER nodes (not leaves) — parent ≠ child coverage."""
    exam = _exam(db, exam_code)
    version = current_version(db, exam)
    if not version:
        raise ValueError("Import syllabus first.")
    chapters = {
        n.topic_id: n
        for n in db.query(ContentNode).filter(
            ContentNode.syllabus_version_id == version.id,
            ContentNode.level == NodeLevel.chapter.value,
            ContentNode.topic_id.isnot(None),
        )
    }
    n = 0
    q_ids = []
    for ch in chapters.values():
        q_ids.extend(
            row[0]
            for row in db.query(Question.id)
            .filter(Question.topic_id == ch.topic_id, Question.is_active.is_(True))
            .all()
        )
    existing_recs = {
        row[0]
        for row in db.query(ContentQuestionRecord.question_id)
        .filter(ContentQuestionRecord.exam_id == exam.id)
        .all()
    }
    for q in db.query(Question).filter(Question.id.in_(q_ids)).all() if q_ids else []:
        if q.id in existing_recs:
            continue
        ch = chapters.get(q.topic_id)
        rec = ContentQuestionRecord(
            question_id=q.id,
            exam_id=exam.id,
            node_id=ch.id if ch else None,
            fingerprint=fingerprint(q.question_text),
            normalized_stem=normalize_stem(q.question_text),
            question_type=(q.tags or ["legacy"])[0] if q.tags else "legacy_bank",
            cognitive_level=q.difficulty.value if q.difficulty else "medium",
            quality_score=0.6,
            review_status=ReviewStatus.published.value,
            validation={"passed": True, "stages": {"legacy": []}, "note": "Imported from existing student bank; not leaf-mapped."},
            provenance={"source": "legacy_student_bank", "source_type": q.source_type},
        )
        db.add(rec)
        n += 1
    db.commit()
    return n


def _insert_if_new(
    db: Session,
    *,
    exam,
    leaf: ContentNode,
    atom: ContentAtom | None,
    row: dict,
    review: str,
) -> str:
    """Return inserted | duplicate | invalid."""
    report = validate_question(
        row,
        {
            "statement": atom.statement,
            "correct": atom.correct,
            "explanation": atom.explanation,
            "numeric_expr": atom.numeric_expr,
            "numeric_answer": atom.numeric_answer,
        }
        if atom
        else None,
    )
    if not report["passed"]:
        return "invalid"
    fp = report["fingerprint"]
    # exact fingerprint in this exam
    clash = (
        db.query(ContentQuestionRecord)
        .filter(ContentQuestionRecord.exam_id == exam.id, ContentQuestionRecord.fingerprint == fp)
        .first()
    )
    if clash:
        return "duplicate"
    # semantic vs recent stems on same topic
    topic_qs = db.query(Question).filter(Question.topic_id == leaf.topic_id).all() if leaf.topic_id else []
    for tq in topic_qs:
        kind = duplicate_kind(tq.question_text, row["question_text"])
        if kind in {"exact", "normalized", "semantic", "near_concept"}:
            return "duplicate"
    if not leaf.topic_id:
        return "invalid"
    topic = db.query(Topic).filter(Topic.id == leaf.topic_id).first()
    if not topic:
        return "invalid"
    diff = row.get("difficulty") or "medium"
    if diff == "very_hard":
        diff = "hard"
    q = Question(
        subject_id=topic.subject_id,
        topic_id=topic.id,
        difficulty=Difficulty(diff),
        question_text=row["question_text"],
        option_a=row["option_a"],
        option_b=row["option_b"],
        option_c=row["option_c"],
        option_d=row["option_d"],
        correct_option=Option(row["correct_option"]),
        explanation=row["explanation"],
        tags=list(row.get("tags") or []) + [exam.code, "pipeline", review],
        source_type="pipeline",
        is_active=False,
        quality_state="generated",
    )
    db.add(q)
    db.flush()
    db.add(
        ContentQuestionRecord(
            question_id=q.id,
            exam_id=exam.id,
            node_id=leaf.id,
            atom_id=atom.id if atom else None,
            fingerprint=fp,
            normalized_stem=report["normalized_stem"],
            question_type=row.get("pattern") or "direct_factual",
            cognitive_level=row.get("cognitive_level") or diff,
            quality_score=report["quality_score"],
            review_status=review,
            validation=report,
            provenance={
                "atom_id": str(atom.id) if atom else None,
                "node": leaf.name,
                "syllabus_node_id": str(leaf.id),
                "source_ref": atom.source_ref if atom else "",
            },
        )
    )
    return "inserted"


def generate_for_gaps(
    db: Session,
    exam_code: str,
    *,
    max_new: int = 120,
    per_leaf: int = 3,
    publish: bool = False,
    allow_very_hard: bool = False,
) -> dict:
    from app.content_pipeline.coverage import gap_leaves, matrix

    exam = _exam(db, exam_code)
    version = current_version(db, exam)
    if not version:
        raise ValueError("Import syllabus first.")
    payload = matrix(db, exam_code)
    gaps = gap_leaves(payload)
    review = ReviewStatus.published.value if publish else ReviewStatus.needs_review.value
    stats = {"inserted": 0, "duplicate": 0, "invalid": 0, "leaves": 0}
    for gap in gaps:
        if stats["inserted"] >= max_new:
            break
        leaf = db.query(ContentNode).filter(ContentNode.id == gap["id"]).first()
        if not leaf:
            continue
        atoms = db.query(ContentAtom).filter(ContentAtom.node_id == leaf.id).all()
        parent = db.query(ContentNode).filter(ContentNode.id == leaf.parent_id).first() if leaf.parent_id else None
        subject = db.query(Subject).filter(Subject.id == leaf.subject_id).first() if leaf.subject_id else None
        if (leaf.extra or {}).get("gap"):
            continue
        stats["leaves"] += 1
        made = 0
        for atom in atoms:
            if stats["inserted"] >= max_new or made >= per_leaf:
                break
            rows = render_atom_questions(
                {
                    "statement": atom.statement,
                    "correct": atom.correct,
                    "wrongs": atom.wrongs,
                    "explanation": atom.explanation,
                    "related": atom.related,
                    "false_related": atom.false_related,
                    "prompt": atom.statement,
                    "difficulty_hint": atom.difficulty_hint,
                    "numeric_expr": atom.numeric_expr,
                    "numeric_answer": atom.numeric_answer,
                },
                subject=subject.name if subject else "Subject",
                topic=parent.name if parent else leaf.name,
                kind=atom.kind,
                allow_very_hard=allow_very_hard,
                limit=per_leaf,
            )
            for row in rows:
                if stats["inserted"] >= max_new or made >= per_leaf:
                    break
                result = _insert_if_new(db, exam=exam, leaf=leaf, atom=atom, row=row, review=review)
                stats[result] = stats.get(result, 0) + 1
                if result == "inserted":
                    made += 1
        if made:
            leaf.status = CoverageStatus.QUESTIONS_IN_PROGRESS.value
            if made >= per_leaf:
                leaf.status = CoverageStatus.VALIDATION_REQUIRED.value if not publish else CoverageStatus.VALIDATED.value
    db.commit()
    return stats


def revalidate_exam(db: Session, exam_code: str) -> dict:
    exam = _exam(db, exam_code)
    recs = db.query(ContentQuestionRecord).filter(ContentQuestionRecord.exam_id == exam.id).all()
    passed = failed = 0
    for rec in recs:
        q = db.query(Question).filter(Question.id == rec.question_id).first()
        if not q:
            continue
        atom = db.query(ContentAtom).filter(ContentAtom.id == rec.atom_id).first() if rec.atom_id else None
        row = {
            "question_text": q.question_text,
            "option_a": q.option_a,
            "option_b": q.option_b,
            "option_c": q.option_c,
            "option_d": q.option_d,
            "correct_option": q.correct_option.value,
            "explanation": q.explanation,
            "difficulty": rec.cognitive_level,
        }
        report = validate_question(
            row,
            {
                "statement": atom.statement,
                "correct": atom.correct,
                "explanation": atom.explanation,
                "numeric_expr": atom.numeric_expr,
                "numeric_answer": atom.numeric_answer,
            }
            if atom
            else None,
        )
        rec.validation = report
        rec.quality_score = report["quality_score"]
        if report["passed"]:
            passed += 1
            if rec.review_status == ReviewStatus.draft.value:
                rec.review_status = ReviewStatus.needs_review.value
        else:
            failed += 1
            rec.review_status = ReviewStatus.needs_review.value
            q.is_active = False
    db.commit()
    return {"passed": passed, "failed": failed, "total": passed + failed}


def approve_validated(db: Session, exam_code: str) -> int:
    """Record deterministic validation. Does not put questions in the student pool."""
    from app.catalog.verification import apply_verification

    exam = _exam(db, exam_code)
    n = 0
    recs = (
        db.query(ContentQuestionRecord)
        .filter(ContentQuestionRecord.exam_id == exam.id, ContentQuestionRecord.review_status == ReviewStatus.needs_review.value)
        .all()
    )
    for rec in recs:
        q = db.query(Question).filter(Question.id == rec.question_id).first()
        if not q:
            continue
        verdict = apply_verification(db, q)
        rec.validation = {"verification_id": str(verdict.id), "independent": verdict.independent_status}
        rec.quality_score = 0.9 if verdict.deterministic_status == "pass" else 0.2
        if verdict.deterministic_status == "pass" and verdict.structural_status == "pass":
            rec.review_status = ReviewStatus.needs_review.value
            q.is_active = False
            n += 1
        else:
            rec.review_status = ReviewStatus.rejected.value
            q.is_active = False
    db.commit()
    return n

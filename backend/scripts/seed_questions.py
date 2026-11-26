"""Shared question-bank wipe + load helpers (multi-exam aware)."""

from __future__ import annotations

from app.content_pipeline.fingerprints import normalize_stem
from app.shared.models import AttemptAnswer, Difficulty, Exam, Option, Question, Subject, Topic


def wipe_pipeline_artifacts(db, exam_code: str) -> dict[str, int]:
    """Remove content-pipeline records for an exam (nodes cascade with version wipe)."""
    from app.content_pipeline.models import (
        ContentPipelineRun,
        ContentQuestionRecord,
        ContentSyllabusVersion,
    )

    exam = db.query(Exam).filter(Exam.code == exam_code).first()
    if not exam:
        return {}
    q_del = (
        db.query(ContentQuestionRecord)
        .filter(ContentQuestionRecord.exam_id == exam.id)
        .delete(synchronize_session=False)
    )
    run_del = (
        db.query(ContentPipelineRun).filter(ContentPipelineRun.exam_id == exam.id).delete(synchronize_session=False)
    )
    ver_del = (
        db.query(ContentSyllabusVersion)
        .filter(ContentSyllabusVersion.exam_id == exam.id)
        .delete(synchronize_session=False)
    )
    db.commit()
    return {"question_records": q_del, "pipeline_runs": run_del, "syllabus_versions": ver_del}
from data.exams.upsc.questions import ALL_QUESTIONS


def _opt(value: str) -> Option:
    return Option[value.upper()]


def _diff(value: str) -> Difficulty:
    key = (value or "medium").lower()
    if key not in Difficulty.__members__:
        key = "medium"
    return Difficulty[key]


def wipe_question_bank(db, exam_code: str | None = None) -> int:
    """
    Delete questions. If exam_code is set, only that exam's questions
    (and attempt answers that reference them) are removed.
    """
    if exam_code:
        exam = db.query(Exam).filter(Exam.code == exam_code).first()
        if not exam:
            print(f"  no exam {exam_code!r} to wipe")
            return 0
        subject_ids = [s.id for s in db.query(Subject.id).filter(Subject.exam_id == exam.id).all()]
        if not subject_ids:
            return 0
        q_ids = [q.id for q in db.query(Question.id).filter(Question.subject_id.in_(subject_ids)).all()]
        deleted_answers = 0
        if q_ids:
            deleted_answers = (
                db.query(AttemptAnswer).filter(AttemptAnswer.question_id.in_(q_ids)).delete(synchronize_session=False)
            )
        deleted_questions = db.query(Question).filter(Question.subject_id.in_(subject_ids)).delete(synchronize_session=False)
        db.commit()
        print(f"  wiped exam={exam_code} attempt_answers={deleted_answers}, questions={deleted_questions}")
        return deleted_questions

    deleted_answers = db.query(AttemptAnswer).delete(synchronize_session=False)
    deleted_questions = db.query(Question).delete(synchronize_session=False)
    db.commit()
    print(f"  wiped attempt_answers={deleted_answers}, questions={deleted_questions}")
    return deleted_questions


def seed_question_bank(db, rows: list[dict] | None = None, *, exam_code: str = "upsc") -> int:
    """
    Insert questions for an exam. Skips duplicates (same topic + question_text).
    """
    exam = db.query(Exam).filter(Exam.code == exam_code).first()
    if not exam:
        print(f"No exam {exam_code!r} — run catalogue seed first.")
        return 0

    source_rows = rows if rows is not None else ALL_QUESTIONS

    subjects = {s.name: s for s in db.query(Subject).filter(Subject.exam_id == exam.id).all()}
    topic_index: dict[tuple[str, str], Topic] = {}
    for subj in subjects.values():
        for topic in db.query(Topic).filter(Topic.subject_id == subj.id).all():
            topic_index[(subj.name, topic.name)] = topic

    subject_ids = [s.id for s in subjects.values()]

    added = 0
    updated_hi = 0
    skipped_topic = 0
    skipped_dup = 0
    seen: set[tuple[object, str]] = set()
    seen_norm: set[tuple[object, str]] = set()

    existing_by_key: dict[tuple[object, str], Question] = {}
    if subject_ids:
        for q in db.query(Question).filter(Question.subject_id.in_(subject_ids)).all():
            existing_by_key[(q.topic_id, q.question_text)] = q

    for row in source_rows:
        subject_name = row["subject"]
        topic = topic_index.get((subject_name, row["topic"]))
        if not topic:
            skipped_topic += 1
            continue
        text = row["question_text"]
        key = (topic.id, text)
        norm_key = (topic.id, normalize_stem(text))
        if key in seen or norm_key in seen_norm:
            skipped_dup += 1
            continue
        seen.add(key)
        seen_norm.add(norm_key)

        hi_payload = {
            "question_text_hi": row.get("question_text_hi") or "",
            "option_a_hi": row.get("option_a_hi") or "",
            "option_b_hi": row.get("option_b_hi") or "",
            "option_c_hi": row.get("option_c_hi") or "",
            "option_d_hi": row.get("option_d_hi") or "",
            "explanation_hi": row.get("explanation_hi") or "",
        }

        if key in existing_by_key:
            existing_q = existing_by_key[key]
            # Backfill / refresh Hindi without touching English content
            changed = False
            for field, value in hi_payload.items():
                if value and getattr(existing_q, field, "") != value:
                    setattr(existing_q, field, value)
                    changed = True
            if changed:
                updated_hi += 1
            skipped_dup += 1
            continue

        year = row.get("year") or 0
        pattern = row.get("pattern") or "practice"
        tags = list(row.get("tags") or [])
        tags = [
            exam_code,
            pattern,
            subject_name.lower().replace(" & ", "-").replace(" ", "-"),
            row["topic"].lower().replace(" ", "-"),
            *tags,
        ]
        if year:
            tags.append(f"year-{year}")

        source = "pyq" if pattern == "pyq" else "seed"
        db.add(
            Question(
                subject_id=topic.subject_id,
                topic_id=topic.id,
                difficulty=_diff(row.get("difficulty", "medium")),
                question_text=text,
                option_a=row["option_a"],
                option_b=row["option_b"],
                option_c=row["option_c"],
                option_d=row["option_d"],
                question_text_hi=hi_payload["question_text_hi"],
                option_a_hi=hi_payload["option_a_hi"],
                option_b_hi=hi_payload["option_b_hi"],
                option_c_hi=hi_payload["option_c_hi"],
                option_d_hi=hi_payload["option_d_hi"],
                explanation_hi=hi_payload["explanation_hi"],
                correct_option=_opt(row["correct_option"]),
                explanation=row.get("explanation") or "",
                tags=tags,
                source_type=source,
                is_active=True,
            )
        )
        added += 1
        if added % 200 == 0:
            db.flush()

    db.commit()
    if skipped_topic:
        print(f"  warning: skipped {skipped_topic} rows (missing subject/topic for {exam_code})")
    if skipped_dup:
        print(f"  skipped {skipped_dup} duplicates (already in DB or batch)")
    if updated_hi:
        print(f"  updated Hindi fields on {updated_hi} existing questions")
    return added

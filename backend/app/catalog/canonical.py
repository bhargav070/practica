"""Canonical subjects and exam maps.

A question row is never copied when a second exam reuses it. Reuse happens only
through an explicit topic map plus an eligibility row. Matching names do nothing.
"""

from __future__ import annotations

import re
from uuid import UUID

from sqlalchemy import and_, or_
from sqlalchemy.orm import Session

from app.catalog.service import audit, bump_content_version, pool_criteria
from app.shared.models import (
    CanonicalAlias,
    CanonicalSubject,
    CanonicalSubtopic,
    CanonicalTopic,
    Difficulty,
    Exam,
    ExamTopicMap,
    Question,
    QuestionExamEligibility,
    QuestionSubtopic,
    Subject,
    Topic,
)

_SLUG = re.compile(r"[^a-z0-9]+")


def slugify(name: str) -> str:
    cleaned = _SLUG.sub("_", (name or "").strip().lower()).strip("_")
    return cleaned[:80] or "item"


def _get_or_create_subject(db: Session, name: str) -> CanonicalSubject:
    slug = slugify(name)
    row = db.query(CanonicalSubject).filter(CanonicalSubject.slug == slug).first()
    if row:
        return row
    row = CanonicalSubject(slug=slug, name=name.strip())
    db.add(row)
    db.flush()
    alias = db.query(CanonicalAlias).filter(CanonicalAlias.alias == slug).first()
    if alias is None:
        db.add(CanonicalAlias(alias=slug, subject_id=row.id))
    return row


def _get_or_create_topic(db: Session, subject: CanonicalSubject, name: str) -> CanonicalTopic:
    slug = slugify(name)
    row = (
        db.query(CanonicalTopic)
        .filter(CanonicalTopic.subject_id == subject.id, CanonicalTopic.slug == slug)
        .first()
    )
    if row:
        return row
    row = CanonicalTopic(subject_id=subject.id, slug=slug, name=name.strip())
    db.add(row)
    db.flush()
    alias = db.query(CanonicalAlias).filter(CanonicalAlias.alias == f"{subject.slug}.{slug}").first()
    if alias is None:
        db.add(CanonicalAlias(alias=f"{subject.slug}.{slug}", topic_id=row.id, subject_id=subject.id))
    return row


def _get_or_create_subtopic(db: Session, topic: CanonicalTopic, name: str) -> CanonicalSubtopic | None:
    if not (name or "").strip():
        return None
    slug = slugify(name)
    row = (
        db.query(CanonicalSubtopic)
        .filter(CanonicalSubtopic.topic_id == topic.id, CanonicalSubtopic.slug == slug)
        .first()
    )
    if row:
        return row
    row = CanonicalSubtopic(topic_id=topic.id, slug=slug, name=name.strip())
    db.add(row)
    db.flush()
    return row


def _set_eligibility(
    db: Session,
    *,
    question_id: UUID,
    exam_id: UUID,
    status: str,
    difficulty_band: str = "",
) -> None:
    band = (difficulty_band or "").strip().lower()
    row = (
        db.query(QuestionExamEligibility)
        .filter(
            QuestionExamEligibility.question_id == question_id,
            QuestionExamEligibility.exam_id == exam_id,
        )
        .first()
    )
    if row is None:
        db.add(
            QuestionExamEligibility(
                question_id=question_id,
                exam_id=exam_id,
                status=status,
                difficulty_band=band,
            )
        )
        return
    row.status = status
    row.difficulty_band = band


def link_topics(
    db: Session,
    *,
    subject_name: str,
    topic_name: str,
    subtopic_name: str,
    topic_ids: list[UUID],
    share_existing: bool,
) -> dict:
    if len(topic_ids) < 1:
        raise ValueError("Select at least one exam topic")
    subject = _get_or_create_subject(db, subject_name)
    canonical_topic = _get_or_create_topic(db, subject, topic_name)
    subtopic = _get_or_create_subtopic(db, canonical_topic, subtopic_name)
    topics = db.query(Topic).filter(Topic.id.in_(topic_ids)).all()
    if len(topics) != len(set(topic_ids)):
        raise ValueError("One or more topics were not found")
    subjects = {row.id: row for row in db.query(Subject).filter(Subject.id.in_([t.subject_id for t in topics])).all()}
    exams_touched: set[UUID] = set()
    for topic in topics:
        owner = subjects.get(topic.subject_id)
        if owner is None:
            raise ValueError("Topic is missing its subject")
        exams_touched.add(owner.exam_id)
        existing = db.query(ExamTopicMap).filter(ExamTopicMap.topic_id == topic.id).first()
        if existing is None:
            db.add(
                ExamTopicMap(
                    exam_id=owner.exam_id,
                    topic_id=topic.id,
                    canonical_topic_id=canonical_topic.id,
                )
            )
        else:
            existing.exam_id = owner.exam_id
            existing.canonical_topic_id = canonical_topic.id
    db.flush()

    shared = 0
    if share_existing:
        questions = (
            db.query(Question)
            .filter(Question.topic_id.in_(topic_ids), *pool_criteria())
            .all()
        )
        for question in questions:
            owner = subjects.get(question.subject_id)
            home_exam = owner.exam_id if owner else None
            if subtopic is not None:
                already = (
                    db.query(QuestionSubtopic.id)
                    .filter(
                        QuestionSubtopic.question_id == question.id,
                        QuestionSubtopic.subtopic_id == subtopic.id,
                    )
                    .first()
                )
                if already is None:
                    db.add(QuestionSubtopic(question_id=question.id, subtopic_id=subtopic.id))
            for exam_id in exams_touched:
                if exam_id == home_exam:
                    continue
                _set_eligibility(db, question_id=question.id, exam_id=exam_id, status="suitable")
                shared += 1
    for exam_id in exams_touched:
        exam = db.get(Exam, exam_id)
        bump_content_version(db, exam)
    audit(
        db,
        action="canonical.link",
        entity_type="canonical_topic",
        entity_id=str(canonical_topic.id),
        detail={"topics": [str(item) for item in topic_ids], "shared_eligibility_rows": shared},
    )
    return {
        "canonical_subject": subject.name,
        "canonical_topic": canonical_topic.name,
        "canonical_topic_id": str(canonical_topic.id),
        "subtopic": subtopic.name if subtopic else "",
        "mapped_topics": len(topics),
        "eligibility_rows_written": shared,
    }


def set_question_eligibility(
    db: Session,
    *,
    question: Question,
    exam: Exam,
    status: str,
    difficulty_band: str = "",
) -> None:
    if status not in {"suitable", "unsuitable"}:
        raise ValueError("status must be suitable or unsuitable")
    _set_eligibility(
        db,
        question_id=question.id,
        exam_id=exam.id,
        status=status,
        difficulty_band=difficulty_band,
    )
    audit(
        db,
        action="question.eligibility",
        entity_type="question",
        entity_id=str(question.id),
        to_state=status,
        detail={"exam_code": exam.code, "difficulty_band": difficulty_band},
    )
    bump_content_version(db, exam)


def _eligible_ids(db: Session, exam_id: UUID, canonical_topic_id: UUID) -> set[UUID]:
    mapped_topic_ids = [
        row[0]
        for row in db.query(ExamTopicMap.topic_id)
        .filter(ExamTopicMap.canonical_topic_id == canonical_topic_id)
        .all()
    ]
    if not mapped_topic_ids:
        return set()
    home_subject_ids = [
        row[0]
        for row in db.query(Subject.id).filter(Subject.exam_id == exam_id).all()
    ]
    unsuitable = {
        row[0]
        for row in db.query(QuestionExamEligibility.question_id)
        .filter(
            QuestionExamEligibility.exam_id == exam_id,
            QuestionExamEligibility.status == "unsuitable",
        )
        .all()
    }
    rows = (
        db.query(Question, QuestionExamEligibility.difficulty_band, QuestionExamEligibility.status)
        .outerjoin(
            QuestionExamEligibility,
            and_(
                QuestionExamEligibility.question_id == Question.id,
                QuestionExamEligibility.exam_id == exam_id,
            ),
        )
        .filter(Question.topic_id.in_(mapped_topic_ids), *pool_criteria())
        .all()
    )
    found: set[UUID] = set()
    for question, band, status in rows:
        if question.id in unsuitable or status == "unsuitable":
            continue
        home = question.subject_id in home_subject_ids
        if not home and status != "suitable":
            continue
        if band and str(question.difficulty.value) != band:
            continue
        found.add(question.id)
    return found


def gap_report(db: Session, exam: Exam) -> dict:
    maps = db.query(ExamTopicMap).filter(ExamTopicMap.exam_id == exam.id).all()
    mapped_topic_ids = {row.topic_id for row in maps}
    topics = (
        db.query(Topic)
        .join(Subject, Subject.id == Topic.subject_id)
        .filter(Subject.exam_id == exam.id)
        .order_by(Topic.name.asc())
        .all()
    )
    canonical = {}
    if maps:
        canonical = {
            row.id: row
            for row in db.query(CanonicalTopic)
            .filter(CanonicalTopic.id.in_([item.canonical_topic_id for item in maps]))
            .all()
        }
    by_topic = {row.topic_id: row for row in maps}
    mapped = []
    gaps = []
    for topic in topics:
        link = by_topic.get(topic.id)
        if link is None:
            continue
        canonical_topic = canonical.get(link.canonical_topic_id)
        count = len(_eligible_ids(db, exam.id, link.canonical_topic_id))
        item = {
            "topic_id": str(topic.id),
            "topic_name": topic.name,
            "canonical_topic": canonical_topic.name if canonical_topic else "",
            "eligible_questions": count,
            "gap": count == 0,
        }
        mapped.append(item)
        if count == 0:
            gaps.append(item)
    subtopic_gaps = []
    if maps:
        subtopics = (
            db.query(CanonicalSubtopic)
            .filter(CanonicalSubtopic.topic_id.in_([m.canonical_topic_id for m in maps]))
            .all()
        )
        for subtopic in subtopics:
            linked = {
                row[0]
                for row in db.query(QuestionSubtopic.question_id)
                .filter(QuestionSubtopic.subtopic_id == subtopic.id)
                .all()
            }
            eligible = _eligible_ids(db, exam.id, subtopic.topic_id) & linked
            subtopic_gaps.append(
                {
                    "subtopic_id": str(subtopic.id),
                    "name": subtopic.name,
                    "eligible_questions": len(eligible),
                    "gap": len(eligible) == 0,
                }
            )
    unmapped = [
        {"topic_id": str(topic.id), "topic_name": topic.name}
        for topic in topics
        if topic.id not in mapped_topic_ids
    ]
    return {
        "exam_code": exam.code,
        "mapped_topics": mapped,
        "gaps": gaps,
        "unmapped_topics": unmapped,
        "subtopics": subtopic_gaps,
        "generation": "not_run",
    }


def include_shared(db: Session, home_query, *, exam_id: UUID, topic_ids: list[UUID]):
    """Add explicitly shared questions. No canonical map leaves the home query unchanged."""
    if not topic_ids:
        return home_query
    maps = (
        db.query(ExamTopicMap)
        .filter(ExamTopicMap.exam_id == exam_id, ExamTopicMap.topic_id.in_(topic_ids))
        .all()
    )
    unsuitable = db.query(QuestionExamEligibility.question_id).filter(
        QuestionExamEligibility.exam_id == exam_id,
        QuestionExamEligibility.status == "unsuitable",
    )
    has_unsuitable = (
        db.query(QuestionExamEligibility.id)
        .filter(
            QuestionExamEligibility.exam_id == exam_id,
            QuestionExamEligibility.status == "unsuitable",
        )
        .first()
        is not None
    )
    if not maps and not has_unsuitable:
        return home_query
    if has_unsuitable:
        home_query = home_query.filter(~Question.id.in_(unsuitable))
    if not maps:
        return home_query

    canonical_ids = [row.canonical_topic_id for row in maps]
    sibling_topic_ids = [
        row[0]
        for row in db.query(ExamTopicMap.topic_id).filter(ExamTopicMap.canonical_topic_id.in_(canonical_ids)).all()
    ]
    band_ok = or_(
        QuestionExamEligibility.difficulty_band == "",
        and_(QuestionExamEligibility.difficulty_band == "easy", Question.difficulty == Difficulty.easy),
        and_(QuestionExamEligibility.difficulty_band == "medium", Question.difficulty == Difficulty.medium),
        and_(QuestionExamEligibility.difficulty_band == "hard", Question.difficulty == Difficulty.hard),
    )
    suitable_ids = (
        db.query(Question.id)
        .join(
            QuestionExamEligibility,
            and_(
                QuestionExamEligibility.question_id == Question.id,
                QuestionExamEligibility.exam_id == exam_id,
            ),
        )
        .filter(
            QuestionExamEligibility.status == "suitable",
            Question.topic_id.in_(sibling_topic_ids),
            band_ok,
            *pool_criteria(),
        )
    )
    home_ids = home_query.with_entities(Question.id)
    return db.query(Question).filter(or_(Question.id.in_(home_ids), Question.id.in_(suitable_ids)))

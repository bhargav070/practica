from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.catalog.canonical import include_shared
from app.catalog.service import assert_sessions_open, pin_versions, pool_criteria
from app.core.entitlements import (
    assert_mock_allowed,
    chapter_unlocked_for_index,
    subject_unlocked_for_index,
    user_can_access_exam,
    user_has_full_exam_access,
    user_on_shared_guest_pool,
)
from app.core.exam_patterns import get_mock_template, practice_time_limit_sec
from app.modules.subjects.service import list_subjects
from app.modules.topics.service import list_topics_by_subject
from app.shared.models import AttemptAnswer, Exam, Question, Subject, Test, TestAttempt, Topic, User


def _select_questions(
    db: Session,
    user: User,
    query,
    num_questions: int,
    *,
    exam_id: UUID | None = None,
) -> list[Question]:
    if exam_id and user_on_shared_guest_pool(db, user, exam_id):
        selected = query.order_by(Question.id).limit(num_questions).all()
        if len(selected) < num_questions:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Not enough questions for selected filters")
        return selected

    seen_subquery = (
        db.query(AttemptAnswer.question_id)
        .join(TestAttempt, AttemptAnswer.attempt_id == TestAttempt.id)
        .filter(TestAttempt.user_id == user.id)
        .subquery()
    )

    unseen_questions = query.filter(~Question.id.in_(seen_subquery)).order_by(func.random()).limit(num_questions).all()

    selected_questions = list(unseen_questions)
    if len(selected_questions) < num_questions:
        remaining = num_questions - len(selected_questions)
        selected_ids = {question.id for question in selected_questions}
        refill_query = query
        if selected_ids:
            refill_query = refill_query.filter(~Question.id.in_(selected_ids))
        refill_questions = refill_query.order_by(func.random()).limit(remaining).all()
        selected_questions = selected_questions + refill_questions

    if len(selected_questions) < num_questions:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Not enough questions for selected filters")

    return selected_questions


def generate_test(db: Session, user: User, subject_id: str, topic_ids: list[str], num_questions: int):
    try:
        subject_uuid = UUID(subject_id)
        normalized_topic_ids = [str(UUID(topic_id)) for topic_id in topic_ids] if topic_ids else []
    except ValueError:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid subject_id or topic_ids")

    subject_row = db.query(Subject).filter(Subject.id == subject_uuid).first()
    if not subject_row:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Subject not found")
    if normalized_topic_ids:
        valid_topic_count = (
            db.query(Topic.id)
            .filter(Topic.subject_id == subject_uuid, Topic.id.in_([UUID(topic_id) for topic_id in normalized_topic_ids]))
            .count()
        )
        if valid_topic_count != len(normalized_topic_ids):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="One or more topic_ids do not belong to this subject",
            )
    if not user_can_access_exam(db, user, subject_row.exam_id):
        raise HTTPException(
            status_code=status.HTTP_402_PAYMENT_REQUIRED,
            detail="Purchase access to this catalogue before generating tests.",
        )

    exam = db.query(Exam).filter(Exam.id == subject_row.exam_id).first()
    exam_code = exam.code if exam else "upsc"
    assert_sessions_open(db, exam)

    subjects_ordered = list_subjects(db, exam_code=exam_code)
    subject_index = next((i for i, s in enumerate(subjects_ordered) if s.id == subject_uuid), 999)
    if not subject_unlocked_for_index(db, user, subject_row.exam_id, subject_index):
        raise HTTPException(
            status_code=status.HTTP_402_PAYMENT_REQUIRED,
            detail="Upgrade your plan to unlock this subject.",
        )

    if normalized_topic_ids:
        topics_ordered = list_topics_by_subject(db, subject_id=subject_id)
        topic_index = {str(t.id): i for i, t in enumerate(topics_ordered)}
        for tid in normalized_topic_ids:
            idx = topic_index.get(tid, 999)
            if not chapter_unlocked_for_index(db, user, subject_row.exam_id, idx):
                raise HTTPException(
                    status_code=status.HTTP_402_PAYMENT_REQUIRED,
                    detail="Upgrade your plan to unlock this chapter.",
                )

    query = db.query(Question).filter(Question.subject_id == subject_uuid, *pool_criteria())
    if normalized_topic_ids:
        scope_ids = [UUID(topic_id) for topic_id in normalized_topic_ids]
        query = query.filter(Question.topic_id.in_(scope_ids))
    elif not user_has_full_exam_access(db, user, subject_row.exam_id):
        topics_ordered = list_topics_by_subject(db, subject_id=subject_id)
        scope_ids = [
            t.id for i, t in enumerate(topics_ordered) if chapter_unlocked_for_index(db, user, subject_row.exam_id, i)
        ]
        if not scope_ids:
            raise HTTPException(
                status_code=status.HTTP_402_PAYMENT_REQUIRED,
                detail="Upgrade your plan to unlock chapters for practice.",
            )
        query = query.filter(Question.topic_id.in_(scope_ids))
    else:
        scope_ids = [row.id for row in db.query(Topic.id).filter(Topic.subject_id == subject_uuid).all()]
    query = include_shared(db, query, exam_id=subject_row.exam_id, topic_ids=scope_ids)

    selected_questions = _select_questions(db, user, query, num_questions, exam_id=subject_row.exam_id)

    generated_test = Test(
        user_id=user.id,
        subject_id=subject_uuid,
        topic_id=UUID(normalized_topic_ids[0]) if len(normalized_topic_ids) == 1 else None,
        topic_ids=normalized_topic_ids,
        question_ids=[str(question.id) for question in selected_questions],
        question_version_ids=pin_versions(db, selected_questions),
        time_limit_sec=practice_time_limit_sec(exam_code, num_questions),
        test_kind="practice",
    )
    db.add(generated_test)
    db.commit()
    db.refresh(generated_test)
    return generated_test, selected_questions


def generate_mock_test(db: Session, user: User, exam_code: str, mock_id: str):
    template = get_mock_template(exam_code, mock_id)
    if not template:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Mock test not found")

    exam = db.query(Exam).filter(Exam.code == exam_code).first()
    if not exam:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Exam not found")
    assert_sessions_open(db, exam)
    if not user_can_access_exam(db, user, exam.id):
        raise HTTPException(
            status_code=status.HTTP_402_PAYMENT_REQUIRED,
            detail="Purchase access to this catalogue before generating tests.",
        )
    assert_mock_allowed(db, user, exam.id)

    subject_ids = [row.id for row in db.query(Subject.id).filter(Subject.exam_id == exam.id).all()]
    if not subject_ids:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="No subjects configured for this exam")

    anchor_subject_id = subject_ids[0]
    topic_ids = [row.id for row in db.query(Topic.id).filter(Topic.subject_id.in_(subject_ids)).all()]
    query = db.query(Question).filter(Question.subject_id.in_(subject_ids), *pool_criteria())
    query = include_shared(db, query, exam_id=exam.id, topic_ids=topic_ids)
    selected_questions = _select_questions(db, user, query, template.num_questions, exam_id=exam.id)

    generated_test = Test(
        user_id=user.id,
        subject_id=anchor_subject_id,
        topic_id=None,
        topic_ids=[],
        question_ids=[str(question.id) for question in selected_questions],
        question_version_ids=pin_versions(db, selected_questions),
        time_limit_sec=template.time_limit_sec,
        test_kind="mock",
        mock_template_id=template.id,
    )
    db.add(generated_test)
    db.commit()
    db.refresh(generated_test)
    return generated_test, selected_questions

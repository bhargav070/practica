from collections import defaultdict
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import and_, or_
from sqlalchemy import func as sqla_func
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user
from app.core.entitlements import (
    chapter_unlocked_for_index,
    subject_unlocked_for_index,
    user_can_access_exam,
    user_has_full_exam_access,
)
from app.modules.topics.schemas import TopicResponse
from app.modules.topics.service import list_topics_by_subject
from app.modules.subjects.service import list_subjects
from app.shared.models import AttemptAnswer, Exam, Question, Subject, Test, TestAttempt, User

router = APIRouter(tags=["topics"])


def _non_target_clause():
    return and_(
        or_(Test.test_kind.is_(None), Test.test_kind != "target_set"),
        or_(Test.mock_template_id.is_(None), ~Test.mock_template_id.like("target-%")),
    )


@router.get("/subjects/{subject_id}/topics", response_model=list[TopicResponse])
def get_topics(subject_id: str, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    try:
        subject_uuid = UUID(subject_id)
    except ValueError:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid subject_id")
    subject = db.query(Subject).filter(Subject.id == subject_uuid).first()
    if not subject:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Subject not found")
    if not user_can_access_exam(db, user, subject.exam_id):
        raise HTTPException(status_code=status.HTTP_402_PAYMENT_REQUIRED, detail="No catalogue access.")

    exam_row = db.query(Exam).filter(Exam.id == subject.exam_id).first()
    subjects_ordered = list_subjects(db, exam_code=exam_row.code if exam_row else "upsc")
    subject_index = next((i for i, s in enumerate(subjects_ordered) if s.id == subject_uuid), 0)
    if not subject_unlocked_for_index(db, user, subject.exam_id, subject_index):
        raise HTTPException(
            status_code=status.HTTP_402_PAYMENT_REQUIRED,
            detail="Upgrade your plan to unlock this subject.",
        )

    try:
        topics = list_topics_by_subject(db, subject_id=subject_id)
    except ValueError:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid subject_id")
    if not topics:
        return []

    ids = [t.id for t in topics]
    q_counts = dict(
        db.query(Question.topic_id, sqla_func.count(Question.id))
        .filter(Question.topic_id.in_(ids), Question.is_active.is_(True))
        .group_by(Question.topic_id)
        .all()
    )

    answer_rows = (
        db.query(Question.topic_id, AttemptAnswer.question_id, AttemptAnswer.is_correct)
        .select_from(AttemptAnswer)
        .join(TestAttempt, AttemptAnswer.attempt_id == TestAttempt.id)
        .join(Test, TestAttempt.test_id == Test.id)
        .join(Question, AttemptAnswer.question_id == Question.id)
        .filter(
            TestAttempt.user_id == user.id,
            _non_target_clause(),
            Question.topic_id.in_(ids),
        )
        .all()
    )
    attempted: dict[UUID, set] = defaultdict(set)
    cleared: dict[UUID, set] = defaultdict(set)
    correct: dict[UUID, int] = defaultdict(int)
    total_ans: dict[UUID, int] = defaultdict(int)
    for tid, qid, is_correct in answer_rows:
        attempted[tid].add(qid)
        total_ans[tid] += 1
        if is_correct:
            cleared[tid].add(qid)
            correct[tid] += 1

    full = user_has_full_exam_access(db, user, subject.exam_id)
    return [
        TopicResponse(
            id=str(t.id),
            name=t.name,
            question_count=q_counts.get(t.id, 0),
            difficulty="medium",
            attempted_count=len(attempted.get(t.id, set())),
            progress_pct=round((len(cleared.get(t.id, set())) / q_counts.get(t.id, 0)) * 100, 1)
            if q_counts.get(t.id, 0)
            else 0,
            avg_accuracy_pct=round((correct[t.id] / total_ans[t.id]) * 100, 1) if total_ans.get(t.id) else None,
            is_locked=not (full or chapter_unlocked_for_index(db, user, subject.exam_id, i)),
        )
        for i, t in enumerate(topics)
    ]

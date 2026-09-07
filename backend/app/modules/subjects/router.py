from collections import defaultdict
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import and_, or_
from sqlalchemy import func as sqla_func
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user
from app.core.entitlements import subject_unlocked_for_index, require_exam_uuid_for_code, user_can_access_exam, user_has_full_exam_access
from app.modules.subjects.schemas import SubjectResponse
from app.modules.subjects.service import list_subjects
from app.shared.models import AttemptAnswer, Question, Test, TestAttempt, Topic, User

router = APIRouter(prefix="/subjects", tags=["subjects"])


def _non_target_clause():
    return and_(
        or_(Test.test_kind.is_(None), Test.test_kind != "target_set"),
        or_(Test.mock_template_id.is_(None), ~Test.mock_template_id.like("target-%")),
    )


@router.get("", response_model=list[SubjectResponse])
def get_subjects(
    exam_code: str = Query(default="upsc"),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    try:
        exam_uuid = require_exam_uuid_for_code(db, exam_code)
    except ValueError:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Exam not found")
    if not user_can_access_exam(db, user, exam_uuid):
        raise HTTPException(
            status_code=status.HTTP_402_PAYMENT_REQUIRED,
            detail="This catalogue is locked. Buy a plan to unlock it.",
        )
    subjects = list_subjects(db, exam_code=exam_code)
    if not subjects:
        return []

    ids = [s.id for s in subjects]
    q_rows = dict(
        db.query(Question.subject_id, sqla_func.count(Question.id))
        .filter(Question.subject_id.in_(ids), Question.is_active.is_(True))
        .group_by(Question.subject_id)
        .all()
    )
    t_rows = dict(db.query(Topic.subject_id, sqla_func.count(Topic.id)).filter(Topic.subject_id.in_(ids)).group_by(Topic.subject_id).all())

    # Progress from practice/mock only (exclude target mission sets)
    answer_rows = (
        db.query(Question.subject_id, AttemptAnswer.question_id, AttemptAnswer.is_correct)
        .select_from(AttemptAnswer)
        .join(TestAttempt, AttemptAnswer.attempt_id == TestAttempt.id)
        .join(Test, TestAttempt.test_id == Test.id)
        .join(Question, AttemptAnswer.question_id == Question.id)
        .filter(
            TestAttempt.user_id == user.id,
            _non_target_clause(),
            Question.subject_id.in_(ids),
        )
        .all()
    )
    attempted: dict[UUID, set] = defaultdict(set)
    cleared: dict[UUID, set] = defaultdict(set)
    correct: dict[UUID, int] = defaultdict(int)
    total_ans: dict[UUID, int] = defaultdict(int)
    for sid, qid, is_correct in answer_rows:
        attempted[sid].add(qid)
        total_ans[sid] += 1
        if is_correct:
            cleared[sid].add(qid)
            correct[sid] += 1

    out: list[SubjectResponse] = []
    full = user_has_full_exam_access(db, user, exam_uuid)
    for idx, s in enumerate(subjects):
        total_q = q_rows.get(s.id, 0)
        done = len(attempted.get(s.id, set()))
        cleared_n = len(cleared.get(s.id, set()))
        ans_n = total_ans.get(s.id, 0)
        acc = round((correct[s.id] / ans_n) * 100, 1) if ans_n else None
        out.append(
            SubjectResponse(
                id=str(s.id),
                name=s.name,
                question_count=total_q,
                topic_count=t_rows.get(s.id, 0),
                attempted_count=done,
                progress_pct=round((cleared_n / total_q) * 100, 1) if total_q else 0,
                avg_accuracy_pct=acc,
                is_locked=not (full or subject_unlocked_for_index(db, user, exam_uuid, idx)),
                exam_code=exam_code.lower(),
            )
        )
    return out

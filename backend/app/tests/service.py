from collections import defaultdict
from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.services.streak import update_user_streak
from app.shared.models import AnalyticsSnapshot, AttemptAnswer, Option, Question, Subject, Test, TestAttempt, Topic, User
from app.shared.question_payload import question_public_dict, question_review_dict
from app.tests.schemas import DetailedResult, QuestionItem, SubmitResponse, TargetNavContext, TestCreateResponse, WeakTopicItem


def create_test(db: Session, user_id: str, subject_id: str, topic_id: str, question_count: int) -> TestCreateResponse:
    subject_uuid = UUID(subject_id)
    topic_uuid = UUID(topic_id)
    user_uuid = UUID(user_id)
    seen_subquery = (
        db.query(AttemptAnswer.question_id)
        .join(TestAttempt, AttemptAnswer.attempt_id == TestAttempt.id)
        .join(Test, TestAttempt.test_id == Test.id)
        .filter(TestAttempt.user_id == user_uuid, Test.test_kind != "target_set")
        .subquery()
    )
    candidates = (
        db.query(Question)
        .filter(
            Question.subject_id == subject_uuid,
            Question.topic_id == topic_uuid,
            Question.is_active.is_(True),
            ~Question.id.in_(seen_subquery),
        )
        .order_by(func.random())
        .limit(question_count * 3)
        .all()
    )
    if len(candidates) < question_count:
        extra = (
            db.query(Question)
            .filter(Question.subject_id == subject_uuid, Question.topic_id == topic_uuid, Question.is_active.is_(True))
            .order_by(func.random())
            .limit(question_count * 2)
            .all()
        )
        seen = {item.id for item in candidates}
        candidates.extend([item for item in extra if item.id not in seen])

    if len(candidates) < question_count:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Not enough questions for selected topic")

    selected = candidates[:question_count]
    test = Test(
        user_id=user_uuid,
        subject_id=subject_uuid,
        topic_id=topic_uuid,
        question_ids=[str(q.id) for q in selected],
        test_kind="practice",
    )
    db.add(test)
    db.commit()
    db.refresh(test)
    return TestCreateResponse(
        test_id=str(test.id),
        time_limit_sec=test.time_limit_sec,
        test_kind="practice",
        questions=[QuestionItem(**question_public_dict(q)) for q in selected],
    )


def _subject_meta(db: Session, test: Test) -> tuple[str | None, str | None]:
    if not test.subject_id:
        return None, None
    subject = db.query(Subject).filter(Subject.id == test.subject_id).first()
    if not subject:
        return str(test.subject_id), None
    return str(subject.id), subject.name


def _target_context(db: Session, user: User, test: Test) -> TargetNavContext | None:
    if getattr(test, "test_kind", None) != "target_set":
        return None
    from app.modules.target_practice.service import target_nav_for_test

    raw = target_nav_for_test(db, user, test)
    if not raw:
        return None
    return TargetNavContext(**raw)


def build_attempt_response(db: Session, user: User, attempt: TestAttempt) -> SubmitResponse:
    test = db.query(Test).filter(Test.id == attempt.test_id).first()
    answers = db.query(AttemptAnswer).filter(AttemptAnswer.attempt_id == attempt.id).all()
    answer_map = {str(a.question_id): a for a in answers}

    detailed: list[DetailedResult] = []
    question_order: list[str] = []
    if test and test.question_ids:
        question_order = [str(qid) for qid in test.question_ids]
    else:
        question_order = list(answer_map.keys())

    uuid_list: list[UUID] = []
    for qid in question_order:
        try:
            uuid_list.append(UUID(qid))
        except ValueError:
            continue

    questions = db.query(Question).filter(Question.id.in_(uuid_list)).all() if uuid_list else []
    question_map = {str(q.id): q for q in questions}

    for qid in question_order:
        q = question_map.get(qid)
        ans = answer_map.get(qid)
        if not q:
            # Still surface the row so review isn't blank after a catalogue refresh
            if not ans:
                continue
            detailed.append(
                DetailedResult(
                    question_id=qid,
                    question_text="(Question was refreshed in the catalogue — explanation unavailable)",
                    selected_option=ans.selected_option.value if ans.selected_option else None,
                    is_correct=bool(ans.is_correct),
                    correct_option="?",
                    explanation="",
                )
            )
            continue
        selected = ans.selected_option.value if ans and ans.selected_option else None
        review = question_review_dict(q)
        detailed.append(
            DetailedResult(
                question_id=str(q.id),
                question_text=review["question_text"].strip(),
                option_a=review["option_a"],
                option_b=review["option_b"],
                option_c=review["option_c"],
                option_d=review["option_d"],
                question_text_hi=review["question_text_hi"].strip(),
                option_a_hi=review["option_a_hi"],
                option_b_hi=review["option_b_hi"],
                option_c_hi=review["option_c_hi"],
                option_d_hi=review["option_d_hi"],
                selected_option=selected,
                is_correct=bool(ans.is_correct) if ans else False,
                correct_option=q.correct_option.value,
                explanation=review["explanation"],
                explanation_hi=review["explanation_hi"],
                tags=list(review.get("tags") or []),
                source_type=review.get("source_type") or "",
                year=review.get("year"),
                is_pyq=bool(review.get("is_pyq")),
                appeared_in=review.get("appeared_in") or "",
            )
        )

    subject_id, subject_name = _subject_meta(db, test) if test else (None, None)
    test_kind = (getattr(test, "test_kind", None) or "practice") if test else "practice"

    return SubmitResponse(
        attempt_id=str(attempt.id),
        test_id=str(test.id) if test else None,
        test_kind=test_kind,
        subject_id=subject_id,
        subject_name=subject_name,
        score=attempt.score,
        correct_count=attempt.correct_count,
        incorrect_count=attempt.incorrect_count,
        accuracy_pct=float(attempt.accuracy_pct),
        weak_topics=[],
        detailed=detailed,
        target=_target_context(db, user, test) if test else None,
    )


def submit_test(db: Session, user_id: str, test_id: str, answers: list[dict]) -> SubmitResponse:
    test_uuid = UUID(test_id)
    user_uuid = UUID(user_id)
    test = db.query(Test).filter(Test.id == test_uuid, Test.user_id == user_uuid).first()
    if not test:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Test not found")

    question_uuid_list: list[UUID] = []
    for qid in test.question_ids or []:
        try:
            question_uuid_list.append(UUID(str(qid)))
        except ValueError:
            continue

    questions = db.query(Question).filter(Question.id.in_(question_uuid_list)).all() if question_uuid_list else []
    question_map = {str(q.id): q for q in questions}
    if not question_map:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="This test references questions that no longer exist (catalogue was refreshed). Start a new practice set.",
        )

    answer_by_qid = {str(item.get("question_id")): item for item in answers if item.get("question_id")}

    correct_count = 0
    detailed: list[DetailedResult] = []
    topic_stats = defaultdict(lambda: {"correct": 0, "total": 0})
    attempt = TestAttempt(test_id=test.id, user_id=user_uuid)
    db.add(attempt)
    db.flush()

    for qid in test.question_ids or []:
        q = question_map.get(str(qid))
        if not q:
            continue
        item = answer_by_qid.get(str(qid), {})
        selected = item.get("selected_option")
        is_correct = selected == q.correct_option.value if selected else False
        if is_correct:
            correct_count += 1
        topic_stats[str(q.topic_id)]["total"] += 1
        topic_stats[str(q.topic_id)]["correct"] += 1 if is_correct else 0

        db.add(
            AttemptAnswer(
                attempt_id=attempt.id,
                question_id=q.id,
                selected_option=Option(selected) if selected in {"A", "B", "C", "D"} else None,
                is_correct=is_correct,
                time_spent_sec=int(item.get("time_spent_sec") or 0),
            )
        )
        review = question_review_dict(q)
        detailed.append(
            DetailedResult(
                question_id=str(q.id),
                question_text=review["question_text"].strip(),
                option_a=review["option_a"],
                option_b=review["option_b"],
                option_c=review["option_c"],
                option_d=review["option_d"],
                question_text_hi=review["question_text_hi"].strip(),
                option_a_hi=review["option_a_hi"],
                option_b_hi=review["option_b_hi"],
                option_c_hi=review["option_c_hi"],
                option_d_hi=review["option_d_hi"],
                selected_option=selected if selected in {"A", "B", "C", "D"} else None,
                is_correct=is_correct,
                correct_option=q.correct_option.value,
                explanation=review["explanation"],
                explanation_hi=review["explanation_hi"],
                tags=list(review.get("tags") or []),
                source_type=review.get("source_type") or "",
                year=review.get("year"),
                is_pyq=bool(review.get("is_pyq")),
                appeared_in=review.get("appeared_in") or "",
            )
        )

    total = len(test.question_ids or [])
    incorrect_count = max(total - correct_count, 0)
    accuracy = round((correct_count / total * 100) if total else 0, 2)

    attempt.score = correct_count
    attempt.correct_count = correct_count
    attempt.incorrect_count = incorrect_count
    attempt.accuracy_pct = int(accuracy)

    weak_topics = []
    for t_id, vals in topic_stats.items():
        if vals["total"] == 0 or (vals["correct"] / vals["total"]) >= 0.6:
            continue
        topic_row = db.query(Topic).filter(Topic.id == UUID(t_id)).first()
        subject_row = db.query(Subject).filter(Subject.id == topic_row.subject_id).first() if topic_row else None
        weak_topics.append(
            WeakTopicItem(
                topic_id=t_id,
                topic_name=topic_row.name if topic_row else "Unknown topic",
                subject_id=str(subject_row.id) if subject_row else None,
                subject_name=subject_row.name if subject_row else None,
                accuracy_pct=round((vals["correct"] / vals["total"] * 100) if vals["total"] else 0, 2),
            )
        )
    weak_topics = sorted(weak_topics, key=lambda x: x.accuracy_pct)[:8]

    is_target = getattr(test, "test_kind", None) == "target_set"

    # Keep main Analytics free of target-mission noise (shared question bank).
    if not is_target:
        total_attempts = (
            db.query(TestAttempt)
            .join(Test, TestAttempt.test_id == Test.id)
            .filter(TestAttempt.user_id == user_uuid, Test.test_kind != "target_set")
            .count()
        )
        snapshot = AnalyticsSnapshot(
            user_id=user_uuid,
            overall_accuracy_pct=int(accuracy),
            tests_attempted=total_attempts + 1,
            weak_topics=[item.model_dump() for item in weak_topics],
        )
        db.add(snapshot)

    user = db.query(User).filter(User.id == user_uuid).first()
    if user:
        update_user_streak(db, user)
        if is_target:
            from app.modules.target_practice.service import mark_set_completed

            mark_set_completed(db, user, test.id, accuracy)

    db.commit()
    db.refresh(attempt)

    subject_id, subject_name = _subject_meta(db, test)
    target = _target_context(db, user, test) if user else None

    return SubmitResponse(
        attempt_id=str(attempt.id),
        test_id=str(test.id),
        test_kind=getattr(test, "test_kind", None) or "practice",
        subject_id=subject_id,
        subject_name=subject_name,
        score=correct_count,
        correct_count=correct_count,
        incorrect_count=incorrect_count,
        accuracy_pct=accuracy,
        weak_topics=[] if is_target else weak_topics,
        detailed=detailed,
        target=target,
    )

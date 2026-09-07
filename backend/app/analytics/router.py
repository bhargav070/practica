from collections import defaultdict
from uuid import UUID

from fastapi import APIRouter, Depends
from sqlalchemy import and_, func, or_
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user
from app.shared.models import (
    AnalyticsSnapshot,
    AttemptAnswer,
    Exam,
    Question,
    Subject,
    Test,
    TestAttempt,
    Topic,
    User,
)
from app.users.xp import compute_xp_stats

router = APIRouter(prefix="/analytics", tags=["analytics"])


def _non_target_clause():
    """Practice + mocks only — exclude mission/target sets."""
    return and_(
        or_(Test.test_kind.is_(None), Test.test_kind != "target_set"),
        or_(Test.mock_template_id.is_(None), ~Test.mock_template_id.like("target-%")),
    )


def _live_weak_topics_from_answers(db: Session, user_id: UUID, limit: int = 15) -> list[dict]:
    answer_rows = (
        db.query(
            AttemptAnswer.is_correct,
            Question.topic_id,
            Topic.name,
            Subject.id,
            Subject.name,
            Exam.code,
        )
        .select_from(AttemptAnswer)
        .join(TestAttempt, AttemptAnswer.attempt_id == TestAttempt.id)
        .join(Test, TestAttempt.test_id == Test.id)
        .join(Question, AttemptAnswer.question_id == Question.id)
        .join(Topic, Question.topic_id == Topic.id)
        .join(Subject, Topic.subject_id == Subject.id)
        .join(Exam, Subject.exam_id == Exam.id)
        .filter(TestAttempt.user_id == user_id, _non_target_clause())
        .all()
    )
    stats: dict[str, dict] = {}
    for is_correct, topic_id, topic_name, subject_id, subject_name, exam_code in answer_rows:
        key = str(topic_id)
        row = stats.setdefault(
            key,
            {
                "topic_id": key,
                "topic_name": topic_name,
                "subject_id": str(subject_id),
                "subject_name": subject_name,
                "exam_code": (exam_code or "").lower(),
                "correct": 0,
                "total": 0,
            },
        )
        row["total"] += 1
        if is_correct:
            row["correct"] += 1

    weak = []
    for row in stats.values():
        if row["total"] < 1:
            continue
        acc = round(row["correct"] / row["total"] * 100, 1)
        weak.append(
            {
                "topic_id": row["topic_id"],
                "topic_name": row["topic_name"],
                "subject_id": row["subject_id"],
                "subject_name": row["subject_name"],
                "exam_code": row["exam_code"],
                "accuracy_pct": acc,
                "attempts": row["total"],
            }
        )
    # Lowest accuracy first among attempted topics
    weak.sort(key=lambda x: (x["accuracy_pct"], -x["attempts"]))
    return weak[:limit]


def _weak_topics_from_snapshots(db: Session, user_id: UUID, limit: int = 12) -> list[dict]:
    """Fallback when per-answer rows were lost (e.g. question bank reseed)."""
    snaps = (
        db.query(AnalyticsSnapshot)
        .filter(AnalyticsSnapshot.user_id == user_id)
        .order_by(AnalyticsSnapshot.created_at.desc())
        .limit(40)
        .all()
    )
    merged: dict[str, dict] = {}
    for snap in snaps:
        for item in snap.weak_topics or []:
            topic_name = (item.get("topic_name") or "").strip()
            topic_id = str(item.get("topic_id") or "").strip()
            subject_name = (item.get("subject_name") or "").strip()
            subject_id = item.get("subject_id")
            exam_code = (item.get("exam_code") or "").strip().lower()

            if topic_id and (not topic_name or topic_name == topic_id):
                try:
                    topic = db.query(Topic).filter(Topic.id == UUID(topic_id)).first()
                except ValueError:
                    topic = None
                if topic:
                    topic_name = topic.name
                    if not subject_id or not subject_name:
                        subj = db.query(Subject).filter(Subject.id == topic.subject_id).first()
                        if subj:
                            subject_id = str(subj.id)
                            subject_name = subj.name
                            if not exam_code:
                                exam = db.query(Exam).filter(Exam.id == subj.exam_id).first()
                                exam_code = (exam.code if exam else "").lower()

            if not topic_name or topic_name == topic_id:
                # Skip unresolvable UUID-only labels
                if len(topic_name) >= 32 and "-" in topic_name:
                    continue
                if not topic_name:
                    continue

            key = f"{subject_name}|{topic_name}".lower()
            row = merged.setdefault(
                key,
                {
                    "topic_id": topic_id or key,
                    "topic_name": topic_name,
                    "subject_id": subject_id,
                    "subject_name": subject_name or "Subject",
                    "exam_code": exam_code,
                    "attempts": int(item.get("attempts") or 2),
                    "_samples": 0,
                    "_acc_sum": 0.0,
                },
            )
            row["_samples"] += 1
            row["_acc_sum"] += float(item.get("accuracy_pct") or 0)
            if not row.get("subject_id") and row.get("subject_name"):
                subj = db.query(Subject).filter(Subject.name == row["subject_name"]).first()
                if subj:
                    row["subject_id"] = str(subj.id)
                    if not row.get("exam_code"):
                        exam = db.query(Exam).filter(Exam.id == subj.exam_id).first()
                        row["exam_code"] = (exam.code if exam else "").lower()

    out = []
    for row in merged.values():
        acc = round(row["_acc_sum"] / max(row["_samples"], 1), 1)
        if acc >= 70:
            continue
        out.append(
            {
                "topic_id": row["topic_id"],
                "topic_name": row["topic_name"],
                "subject_id": row.get("subject_id"),
                "subject_name": row["subject_name"],
                "exam_code": row.get("exam_code") or "",
                "accuracy_pct": acc,
                "attempts": row["attempts"],
            }
        )
    out.sort(key=lambda x: (x["accuracy_pct"], -x["attempts"]))
    return out[:limit]


def _resolve_weak_topics(db: Session, user_id: UUID, limit: int = 15) -> list[dict]:
    live = _live_weak_topics_from_answers(db, user_id, limit=limit)
    if live:
        return live
    return _weak_topics_from_snapshots(db, user_id, limit=limit)


def _aggregate_from_attempts(db: Session, user: User) -> dict:
    """
    Build coverage from AttemptAnswer when present; otherwise from TestAttempt + Test metadata.
    Handles reseed cases where answer rows / old question UUIDs were wiped.
    """
    answered_q = (
        db.query(AttemptAnswer.question_id, AttemptAnswer.is_correct, Question.subject_id)
        .join(TestAttempt, AttemptAnswer.attempt_id == TestAttempt.id)
        .join(Test, TestAttempt.test_id == Test.id)
        .join(Question, AttemptAnswer.question_id == Question.id)
        .filter(TestAttempt.user_id == user.id, _non_target_clause())
        .all()
    )

    q_stats: dict[UUID, dict] = {}
    for qid, is_correct, subject_id in answered_q:
        row = q_stats.setdefault(qid, {"correct": 0, "total": 0, "subject_id": subject_id})
        row["total"] += 1
        if is_correct:
            row["correct"] += 1

    subjects = {s.id: s for s in db.query(Subject).all()}
    exams = {e.id: e for e in db.query(Exam).all()}
    q_counts = (
        db.query(Question.subject_id, func.count(Question.id))
        .filter(Question.is_active.is_(True))
        .group_by(Question.subject_id)
        .all()
    )
    total_by_subject = {sid: cnt for sid, cnt in q_counts}

    exam_totals: dict[UUID, int] = {}
    for sid, total in total_by_subject.items():
        subj = subjects.get(sid)
        if subj:
            exam_totals[subj.exam_id] = exam_totals.get(subj.exam_id, 0) + total

    exam_attempted: dict[UUID, set] = defaultdict(set)
    exam_cleared: dict[UUID, set] = defaultdict(set)
    exam_accs: dict[UUID, list[float]] = defaultdict(list)
    subject_attempted: dict[UUID, set] = defaultdict(set)
    subject_cleared: dict[UUID, set] = defaultdict(set)
    subject_acc: dict[UUID, list[float]] = defaultdict(list)
    subject_answer_count: dict[UUID, int] = defaultdict(int)

    if q_stats:
        for qid, stats in q_stats.items():
            sid = stats["subject_id"]
            subj = subjects.get(sid)
            if not subj:
                continue
            exam_attempted[subj.exam_id].add(qid)
            acc = (stats["correct"] / stats["total"] * 100) if stats["total"] else 0
            exam_accs[subj.exam_id].append(acc)
            subject_attempted[sid].add(qid)
            subject_acc[sid].append(acc)
            subject_answer_count[sid] += stats["total"]
            if stats["correct"] > 0:
                exam_cleared[subj.exam_id].add(qid)
                subject_cleared[sid].add(qid)
        questions_answered = len(answered_q)
        unique_questions = len(q_stats)
    else:
        # Fallback: use tests linked to attempts (works even after question reseed)
        rows = (
            db.query(TestAttempt, Test)
            .join(Test, TestAttempt.test_id == Test.id)
            .filter(TestAttempt.user_id == user.id, _non_target_clause())
            .all()
        )
        questions_answered = 0
        for attempt, test in rows:
            sid = test.subject_id
            subj = subjects.get(sid)
            qids = [str(q) for q in (test.question_ids or [])]
            answered_n = (attempt.correct_count or 0) + (attempt.incorrect_count or 0)
            if answered_n <= 0:
                answered_n = len(qids)
            questions_answered += answered_n
            if not subj:
                continue
            for qid in qids:
                exam_attempted[subj.exam_id].add(qid)
                subject_attempted[sid].add(qid)
            # Without per-question correctness, approximate cleared from attempt accuracy
            correct_n = int(attempt.correct_count or 0)
            for qid in qids[:correct_n]:
                exam_cleared[subj.exam_id].add(qid)
                subject_cleared[sid].add(qid)
            subject_answer_count[sid] += answered_n
            subject_acc[sid].append(float(attempt.accuracy_pct or 0))
            exam_accs[subj.exam_id].append(float(attempt.accuracy_pct or 0))
        unique_questions = sum(len(s) for s in exam_attempted.values())

    exam_ids = list(exam_attempted.keys()) or list(exam_totals.keys())
    exam_progress = []
    for exam_id in exam_ids:
        exam = exams.get(exam_id)
        if not exam:
            continue
        total = exam_totals.get(exam_id, 0)
        attempted = len(exam_attempted.get(exam_id, set()))
        cleared = len(exam_cleared.get(exam_id, set()))
        accs = exam_accs.get(exam_id, [])
        exam_progress.append(
            {
                "exam_id": str(exam_id),
                "exam_code": exam.code,
                "exam_name": exam.name,
                "attempted": attempted,
                "cleared": cleared,
                "total": total,
                "pct": round((cleared / total * 100) if total else 0, 1),
                "avg_accuracy_pct": round(sum(accs) / len(accs), 1) if accs else 0,
                "has_activity": attempted > 0,
            }
        )
    exam_progress.sort(key=lambda x: (-x["attempted"], x["exam_name"]))

    subject_rows = []
    for sid, qids in subject_attempted.items():
        subj = subjects.get(sid)
        if not subj:
            continue
        exam = exams.get(subj.exam_id)
        accs = subject_acc.get(sid, [])
        cleared = len(subject_cleared.get(sid, set()))
        total = total_by_subject.get(sid, 0)
        subject_rows.append(
            {
                "subject_id": str(sid),
                "subject_name": subj.name,
                "exam_code": exam.code if exam else "",
                "attempted": len(qids),
                "cleared": cleared,
                "answers": subject_answer_count.get(sid, 0),
                "total": total,
                "pct": round((cleared / total * 100) if total else 0, 1),
                "avg_accuracy_pct": round(sum(accs) / len(accs), 1) if accs else 0,
            }
        )
    subject_rows.sort(key=lambda x: (-x["answers"], -x["attempted"]))

    return {
        "exams": exam_progress,
        "top_subjects": subject_rows[:5],
        "totals": {
            "questions_answered": questions_answered,
            "unique_questions": unique_questions,
            "subjects_touched": len(subject_attempted),
        },
    }


@router.get("/overview")
def overview(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    tests_count = (
        db.query(TestAttempt)
        .join(Test, TestAttempt.test_id == Test.id)
        .filter(TestAttempt.user_id == user.id, _non_target_clause())
        .count()
    )
    avg_rows = (
        db.query(TestAttempt.accuracy_pct)
        .join(Test, TestAttempt.test_id == Test.id)
        .filter(TestAttempt.user_id == user.id, _non_target_clause())
        .all()
    )
    overall = round(sum(r[0] for r in avg_rows) / len(avg_rows), 2) if avg_rows else 0

    answer_count = (
        db.query(func.count(AttemptAnswer.id))
        .join(TestAttempt, AttemptAnswer.attempt_id == TestAttempt.id)
        .join(Test, TestAttempt.test_id == Test.id)
        .filter(TestAttempt.user_id == user.id, _non_target_clause())
        .scalar()
        or 0
    )
    # If answers were wiped, estimate from attempt scores
    if answer_count == 0 and tests_count:
        rows = (
            db.query(TestAttempt.correct_count, TestAttempt.incorrect_count)
            .join(Test, TestAttempt.test_id == Test.id)
            .filter(TestAttempt.user_id == user.id, _non_target_clause())
            .all()
        )
        answer_count = sum((c or 0) + (i or 0) for c, i in rows)

    correct_count = (
        db.query(func.count(AttemptAnswer.id))
        .join(TestAttempt, AttemptAnswer.attempt_id == TestAttempt.id)
        .join(Test, TestAttempt.test_id == Test.id)
        .filter(TestAttempt.user_id == user.id, _non_target_clause(), AttemptAnswer.is_correct.is_(True))
        .scalar()
        or 0
    )
    if correct_count == 0 and tests_count:
        correct_count = (
            db.query(func.coalesce(func.sum(TestAttempt.correct_count), 0))
            .select_from(TestAttempt)
            .join(Test, TestAttempt.test_id == Test.id)
            .filter(TestAttempt.user_id == user.id, _non_target_clause())
            .scalar()
            or 0
        )

    unique_q = (
        db.query(func.count(func.distinct(AttemptAnswer.question_id)))
        .join(TestAttempt, AttemptAnswer.attempt_id == TestAttempt.id)
        .join(Test, TestAttempt.test_id == Test.id)
        .filter(TestAttempt.user_id == user.id, _non_target_clause())
        .scalar()
        or 0
    )
    if unique_q == 0 and tests_count:
        # Count distinct question ids stored on tests for this user's attempts
        tests = (
            db.query(Test.question_ids)
            .join(TestAttempt, TestAttempt.test_id == Test.id)
            .filter(TestAttempt.user_id == user.id, _non_target_clause())
            .all()
        )
        uniq: set[str] = set()
        for (qids,) in tests:
            for qid in qids or []:
                uniq.add(str(qid))
        unique_q = len(uniq)

    xp = compute_xp_stats(db, user)
    weak_topics = _resolve_weak_topics(db, user.id)

    return {
        "overall_accuracy_pct": overall,
        "tests_attempted": tests_count,
        "questions_answered": int(answer_count),
        "unique_questions": int(unique_q),
        "correct_answers": int(correct_count),
        "streak_days": user.streak_count,
        "weak_topics": weak_topics,
        "xp": xp["xp"],
        "stars": xp["stars"],
    }


@router.get("/weak-topics")
def weak_topics(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return {"items": _resolve_weak_topics(db, user.id, limit=30)}


@router.get("/progress")
def practice_progress(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    agg = _aggregate_from_attempts(db, user)

    recent_attempts = (
        db.query(TestAttempt, Test, Subject)
        .join(Test, TestAttempt.test_id == Test.id)
        .outerjoin(Subject, Test.subject_id == Subject.id)
        .filter(TestAttempt.user_id == user.id, _non_target_clause())
        .order_by(TestAttempt.submitted_at.desc())
        .limit(12)
        .all()
    )
    sessions = []
    for attempt, test, subject in recent_attempts:
        qn = (attempt.correct_count or 0) + (attempt.incorrect_count or 0)
        if qn <= 0:
            qn = len(test.question_ids or [])
        sessions.append(
            {
                "attempt_id": str(attempt.id),
                "label": f"{(getattr(test, 'test_kind', None) or 'practice').replace('_', ' ').title()}"
                + (f" - {subject.name}" if subject else ""),
                "subject_name": subject.name if subject else "Mixed",
                "score": attempt.score,
                "correct_count": attempt.correct_count,
                "incorrect_count": attempt.incorrect_count,
                "accuracy_pct": attempt.accuracy_pct,
                "questions": qn,
                "submitted_at": attempt.submitted_at.isoformat() if attempt.submitted_at else "",
            }
        )

    chrono = (
        db.query(TestAttempt)
        .join(Test, TestAttempt.test_id == Test.id)
        .filter(TestAttempt.user_id == user.id, _non_target_clause())
        .order_by(TestAttempt.submitted_at.asc())
        .limit(20)
        .all()
    )
    trend = [{"ix": str(i + 1), "acc": a.accuracy_pct} for i, a in enumerate(chrono)]

    return {
        "exams": agg["exams"],
        "top_subjects": agg["top_subjects"],
        "sessions": sessions,
        "accuracy_trend": trend,
        "totals": agg["totals"],
    }

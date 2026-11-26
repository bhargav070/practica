"""Build time-boxed syllabus-wide practice sets with progressive difficulty."""

from __future__ import annotations

import random
from uuid import UUID

from sqlalchemy.orm.attributes import flag_modified
from fastapi import HTTPException, status
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.catalog.service import assert_sessions_open, pin_versions, pool_criteria
from app.core.entitlements import assert_mission_exercise_allowed
from app.core.exam_patterns import practice_time_limit_sec
from app.shared.models import (
    AttemptAnswer,
    Difficulty,
    Exam,
    Question,
    Subject,
    TargetPracticePlan,
    Test,
    TestAttempt,
    Topic,
    User,
)

# Questions per set by pace
PACE_Q = {"slow": 20, "moderate": 30, "fast": 40}
# How aggressively difficulty ramps (fraction of timeline spent mostly-easy)
PACE_EASY_FRAC = {"slow": 0.55, "moderate": 0.4, "fast": 0.25}

# Score required to unlock the next set (strictly greater than this)
UNLOCK_THRESHOLD_PCT = 90.0

_PLAN_ADJECTIVES = [
    "Iron",
    "Silent",
    "Rapid",
    "Steady",
    "Bright",
    "Nova",
    "Summit",
    "Pulse",
    "Forge",
    "Clarity",
    "Apex",
    "Horizon",
    "Momentum",
    "Focus",
    "Stride",
    "Volt",
]
_PLAN_NOUNS = [
    "Sprint",
    "Ascent",
    "Drill",
    "Campaign",
    "Orbit",
    "Gauntlet",
    "Circuit",
    "Quest",
    "Relay",
    "Protocol",
    "Charge",
    "Marathon",
    "Blitz",
    "Arc",
    "Ladder",
    "Mission",
]


def generate_plan_name(exam_code: str, pace: str) -> str:
    adj = random.choice(_PLAN_ADJECTIVES)
    noun = random.choice(_PLAN_NOUNS)
    exam = (exam_code or "exam").upper()
    pace_tag = {"slow": "Steady", "moderate": "Balanced", "fast": "Turbo"}.get(pace, "Balanced")
    return f"{adj} {noun} · {exam} {pace_tag}"


def _difficulty_mix(set_index: int, total_sets: int, pace: str) -> dict[str, float]:
    """Return weights for easy/medium/hard for a given set (0-based)."""
    progress = set_index / max(total_sets - 1, 1)
    easy_end = PACE_EASY_FRAC.get(pace, 0.4)

    if progress <= easy_end:
        t = progress / max(easy_end, 0.01)
        return {"easy": 0.75 - 0.35 * t, "medium": 0.2 + 0.25 * t, "hard": 0.05 + 0.1 * t}

    mid = easy_end + (1 - easy_end) * 0.5
    if progress <= mid:
        t = (progress - easy_end) / max(mid - easy_end, 0.01)
        return {"easy": 0.4 - 0.25 * t, "medium": 0.45 + 0.1 * t, "hard": 0.15 + 0.15 * t}

    t = (progress - mid) / max(1 - mid, 0.01)
    return {"easy": max(0.1, 0.15 - 0.05 * t), "medium": 0.4 - 0.1 * t, "hard": min(0.55, 0.45 + 0.1 * t)}


def _counts_from_weights(weights: dict[str, float], total: int) -> dict[str, int]:
    raw = {k: int(round(v * total)) for k, v in weights.items()}
    diff = total - sum(raw.values())
    # Adjust medium first
    raw["medium"] = max(0, raw.get("medium", 0) + diff)
    return raw


def build_sets_config(days_left: int, pace: str) -> list[dict]:
    q_per = PACE_Q.get(pace, 30)
    # One set every day for moderate; slow = every other day-ish; fast = up to 1.5/day capped
    if pace == "slow":
        total_sets = max(3, (days_left + 1) // 2)
    elif pace == "fast":
        total_sets = min(days_left * 2, max(days_left, 5), 60)
    else:
        total_sets = max(3, min(days_left, 45))

    sets: list[dict] = []
    for i in range(total_sets):
        weights = _difficulty_mix(i, total_sets, pace)
        counts = _counts_from_weights(weights, q_per)
        sets.append(
            {
                "set_index": i,
                "label": f"Set {i + 1}",
                "num_questions": q_per,
                "difficulty_mix": counts,
                "status": "pending",
                "test_id": None,
                "accuracy_pct": None,
                "attempts": 0,
            }
        )
    if sets:
        sets[0]["status"] = "ready"
    return sets


def create_plan(db: Session, user: User, exam_code: str, days_left: int, pace: str) -> TargetPracticePlan:
    exam = db.query(Exam).filter(Exam.code == exam_code.lower()).first()
    if not exam:
        raise HTTPException(status_code=404, detail="Exam not found")
    # Free users may create a mission plan; starting sets requires paid/premium for this exam.

    # Archive previous active plans for this exam
    for old in (
        db.query(TargetPracticePlan)
        .filter(
            TargetPracticePlan.user_id == user.id,
            TargetPracticePlan.exam_id == exam.id,
            TargetPracticePlan.status == "active",
        )
        .all()
    ):
        old.status = "archived"

    sets = build_sets_config(days_left, pace)
    plan = TargetPracticePlan(
        user_id=user.id,
        exam_id=exam.id,
        days_left=days_left,
        pace=pace,
        plan_name=generate_plan_name(exam.code, pace),
        total_sets=len(sets),
        current_set_index=0,
        sets_config=sets,
        status="active",
    )
    db.add(plan)
    db.commit()
    db.refresh(plan)
    return plan


def end_plan(db: Session, user: User, plan_id: str) -> TargetPracticePlan:
    try:
        plan_uuid = UUID(plan_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid plan_id")

    plan = (
        db.query(TargetPracticePlan)
        .filter(TargetPracticePlan.id == plan_uuid, TargetPracticePlan.user_id == user.id)
        .first()
    )
    if not plan:
        raise HTTPException(status_code=404, detail="Plan not found")
    if plan.status != "active":
        raise HTTPException(status_code=400, detail="Plan is not active")

    plan.status = "ended"
    db.add(plan)
    db.commit()
    db.refresh(plan)
    return plan


def plan_to_response(db: Session, plan: TargetPracticePlan) -> dict:
    exam = db.query(Exam).filter(Exam.id == plan.exam_id).first()
    sets = list(plan.sets_config or [])
    completed = sum(1 for s in sets if s.get("status") == "completed")
    attempted = sum(1 for s in sets if s.get("status") in {"completed", "attempted", "in_progress"})
    total = max(plan.total_sets or len(sets), 1)
    scores = [float(s["accuracy_pct"]) for s in sets if s.get("accuracy_pct") is not None]
    return {
        "plan_id": str(plan.id),
        "exam_code": exam.code if exam else "",
        "plan_name": getattr(plan, "plan_name", None) or "Mission Plan",
        "days_left": plan.days_left,
        "pace": plan.pace,
        "total_sets": plan.total_sets,
        "current_set_index": plan.current_set_index,
        "sets": sets,
        "progress_pct": round((completed / total) * 100, 1),
        "sets_completed": completed,
        "sets_attempted": attempted,
        "avg_accuracy_pct": round(sum(scores) / len(scores), 1) if scores else None,
        "unlock_threshold_pct": UNLOCK_THRESHOLD_PCT,
        "status": plan.status,
    }


def get_active_plan(db: Session, user: User, exam_code: str | None = None) -> TargetPracticePlan | None:
    q = db.query(TargetPracticePlan).filter(
        TargetPracticePlan.user_id == user.id,
        TargetPracticePlan.status == "active",
    )
    if exam_code:
        exam = db.query(Exam).filter(Exam.code == exam_code.lower()).first()
        if not exam:
            return None
        q = q.filter(TargetPracticePlan.exam_id == exam.id)
    return q.order_by(TargetPracticePlan.created_at.desc()).first()


def _pick_by_difficulty(
    db: Session,
    subject_ids: list[UUID],
    difficulty: Difficulty,
    limit: int,
    exclude: set[UUID],
) -> list[Question]:
    if limit <= 0:
        return []
    query = db.query(Question).filter(
        Question.subject_id.in_(subject_ids),
        *pool_criteria(),
        Question.difficulty == difficulty,
    )
    if exclude:
        query = query.filter(~Question.id.in_(exclude))
    return list(query.order_by(func.random()).limit(limit).all())


def _previous_unlocked(sets: list[dict], set_index: int) -> bool:
    if set_index <= 0:
        return True
    return sets[set_index - 1].get("status") == "completed"


def start_set(db: Session, user: User, plan_id: str, set_index: int):
    try:
        plan_uuid = UUID(plan_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid plan_id")

    plan = (
        db.query(TargetPracticePlan)
        .filter(TargetPracticePlan.id == plan_uuid, TargetPracticePlan.user_id == user.id)
        .first()
    )
    if not plan:
        raise HTTPException(status_code=404, detail="Plan not found")
    if plan.status != "active":
        raise HTTPException(status_code=400, detail="Plan is not active")

    assert_mission_exercise_allowed(db, user, plan.exam_id)

    sets = list(plan.sets_config or [])
    if set_index < 0 or set_index >= len(sets):
        raise HTTPException(status_code=400, detail="Invalid set_index")

    entry = sets[set_index]
    status_val = entry.get("status")
    if status_val == "completed":
        raise HTTPException(
            status_code=400,
            detail=f"Set already cleared (≥{int(UNLOCK_THRESHOLD_PCT)}%). Move to the next set.",
        )
    if status_val not in {"ready", "in_progress", "attempted"}:
        raise HTTPException(status_code=400, detail="This set is locked. Clear the previous set first.")
    if not _previous_unlocked(sets, set_index):
        raise HTTPException(
            status_code=400,
            detail=f"Score above {int(UNLOCK_THRESHOLD_PCT)}% on the previous set to unlock this one.",
        )

    exam = db.query(Exam).filter(Exam.id == plan.exam_id).first()
    if not exam:
        raise HTTPException(status_code=404, detail="Exam not found")
    assert_sessions_open(db, exam)

    subjects = db.query(Subject).filter(Subject.exam_id == exam.id).order_by(Subject.order.asc()).all()
    if not subjects:
        raise HTTPException(status_code=400, detail="No subjects for this exam")

    subject_ids = [s.id for s in subjects]
    mix = entry.get("difficulty_mix") or {"easy": 10, "medium": 10, "hard": 5}
    selected: list[Question] = []
    used: set[UUID] = set()

    # Proportionally pull from each subject while respecting difficulty quotas
    for diff_name, count in (("easy", mix.get("easy", 0)), ("medium", mix.get("medium", 0)), ("hard", mix.get("hard", 0))):
        difficulty = Difficulty(diff_name)
        per_subject = max(1, count // max(len(subject_ids), 1)) if count else 0
        remaining = count
        for sid in subject_ids:
            take = min(per_subject, remaining)
            batch = _pick_by_difficulty(db, [sid], difficulty, take, used)
            selected.extend(batch)
            used.update(q.id for q in batch)
            remaining -= len(batch)
        if remaining > 0:
            batch = _pick_by_difficulty(db, subject_ids, difficulty, remaining, used)
            selected.extend(batch)
            used.update(q.id for q in batch)

    # Fill shortfall with any difficulty
    needed = entry["num_questions"] - len(selected)
    if needed > 0:
        fill_q = db.query(Question).filter(Question.subject_id.in_(subject_ids), *pool_criteria())
        if used:
            fill_q = fill_q.filter(~Question.id.in_(used))
        fill = fill_q.order_by(func.random()).limit(needed).all()
        selected.extend(fill)

    if len(selected) < max(5, entry["num_questions"] // 2):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Not enough questions across the syllabus for this set. Seed more content first.",
        )

    selected = selected[: entry["num_questions"]]
    test = Test(
        user_id=user.id,
        subject_id=subject_ids[0],
        topic_id=None,
        topic_ids=[],
        question_ids=[str(q.id) for q in selected],
        question_version_ids=pin_versions(db, selected),
        time_limit_sec=practice_time_limit_sec(exam.code, len(selected)),
        test_kind="target_set",
        mock_template_id=f"target-{plan.id}-{set_index}",
    )
    db.add(test)
    db.flush()

    history = list(entry.get("test_ids") or [])
    history.append(str(test.id))
    entry["status"] = "in_progress"
    entry["test_id"] = str(test.id)
    entry["test_ids"] = history
    sets[set_index] = entry
    plan.sets_config = sets
    flag_modified(plan, "sets_config")
    plan.current_set_index = set_index
    db.add(plan)
    db.commit()
    db.refresh(test)

    return test, selected, plan


def mark_set_completed(db: Session, user: User, test_id: UUID, accuracy_pct: float) -> None:
    """Hook after submit — record attempt; unlock next only if score > 90%."""
    plans = (
        db.query(TargetPracticePlan)
        .filter(TargetPracticePlan.user_id == user.id, TargetPracticePlan.status == "active")
        .all()
    )
    tid = str(test_id)
    for plan in plans:
        sets = list(plan.sets_config or [])
        changed = False
        for i, entry in enumerate(sets):
            history = [str(x) for x in (entry.get("test_ids") or [])]
            if entry.get("test_id") != tid and tid not in history:
                continue

            attempts = int(entry.get("attempts") or 0) + 1
            entry["attempts"] = attempts
            # Keep best score across retries
            prev = entry.get("accuracy_pct")
            if prev is None or accuracy_pct > float(prev):
                entry["accuracy_pct"] = accuracy_pct
            best = float(entry["accuracy_pct"])
            cleared = best > UNLOCK_THRESHOLD_PCT

            if cleared:
                entry["status"] = "completed"
                if i + 1 < len(sets) and sets[i + 1].get("status") == "pending":
                    sets[i + 1]["status"] = "ready"
                plan.current_set_index = min(i + 1, len(sets) - 1)
            else:
                # Keep set retryable; do not unlock next
                entry["status"] = "attempted"
                plan.current_set_index = i

            sets[i] = entry
            changed = True
            break

        if changed:
            plan.sets_config = sets
            flag_modified(plan, "sets_config")
            if all(s.get("status") == "completed" for s in sets):
                plan.status = "completed"
            db.add(plan)
            return


def target_nav_for_test(db: Session, user: User, test: Test) -> dict | None:
    """Return target-plan navigation context for a target_set test, if any."""
    if getattr(test, "test_kind", None) != "target_set":
        return None

    tid = str(test.id)
    plans = (
        db.query(TargetPracticePlan)
        .filter(TargetPracticePlan.user_id == user.id)
        .order_by(TargetPracticePlan.created_at.desc())
        .limit(20)
        .all()
    )
    for plan in plans:
        sets = list(plan.sets_config or [])
        for i, entry in enumerate(sets):
            history = [str(x) for x in (entry.get("test_ids") or [])]
            if entry.get("test_id") != tid and tid not in history:
                continue
            acc = entry.get("accuracy_pct")
            unlocked = entry.get("status") == "completed" and (acc is not None and float(acc) > UNLOCK_THRESHOLD_PCT)
            next_idx = None
            if unlocked and i + 1 < len(sets):
                nxt = sets[i + 1]
                if nxt.get("status") in {"ready", "attempted", "in_progress", "pending"}:
                    # pending only if we just unlocked it to ready — after mark it should be ready
                    next_idx = int(nxt.get("set_index", i + 1))
            return {
                "plan_id": str(plan.id),
                "plan_name": getattr(plan, "plan_name", None) or "Mission Plan",
                "set_index": i,
                "set_label": entry.get("label") or f"Set {i + 1}",
                "set_status": entry.get("status"),
                "unlocked_next": bool(unlocked and next_idx is not None),
                "next_set_index": next_idx,
                "unlock_threshold_pct": UNLOCK_THRESHOLD_PCT,
                "plan_status": plan.status,
            }
    return None


def plan_analytics(db: Session, user: User, plan_id: str) -> dict:
    """Progress + weak topics derived from attempts on this plan's target sets."""
    try:
        plan_uuid = UUID(plan_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid plan_id")

    plan = (
        db.query(TargetPracticePlan)
        .filter(TargetPracticePlan.id == plan_uuid, TargetPracticePlan.user_id == user.id)
        .first()
    )
    if not plan:
        raise HTTPException(status_code=404, detail="Plan not found")

    sets = list(plan.sets_config or [])
    test_ids: list[UUID] = []
    seen: set[str] = set()
    for entry in sets:
        candidates = list(entry.get("test_ids") or [])
        if entry.get("test_id"):
            candidates.append(str(entry["test_id"]))
        for tid in candidates:
            if not tid or tid in seen:
                continue
            seen.add(tid)
            try:
                test_ids.append(UUID(str(tid)))
            except ValueError:
                continue

    weak: list[dict] = []
    if test_ids:
        answer_rows = (
            db.query(AttemptAnswer.is_correct, Question.topic_id, Topic.name, Subject.id, Subject.name)
            .select_from(AttemptAnswer)
            .join(TestAttempt, AttemptAnswer.attempt_id == TestAttempt.id)
            .join(Question, AttemptAnswer.question_id == Question.id)
            .join(Topic, Question.topic_id == Topic.id)
            .join(Subject, Topic.subject_id == Subject.id)
            .filter(TestAttempt.user_id == user.id, TestAttempt.test_id.in_(test_ids))
            .all()
        )
        stats: dict[str, dict] = {}
        for is_correct, topic_id, topic_name, subject_id, subject_name in answer_rows:
            key = str(topic_id)
            row = stats.setdefault(
                key,
                {
                    "topic_id": key,
                    "topic_name": topic_name,
                    "subject_id": str(subject_id),
                    "subject_name": subject_name,
                    "correct": 0,
                    "total": 0,
                },
            )
            row["total"] += 1
            if is_correct:
                row["correct"] += 1

        for row in stats.values():
            if row["total"] < 1:
                continue
            acc = round(row["correct"] / row["total"] * 100, 1)
            wrong = row["total"] - row["correct"]
            if wrong < 1 and acc >= 70:
                continue
            if acc >= 75 and wrong < 2:
                continue
            weak.append(
                {
                    "topic_id": row["topic_id"],
                    "topic_name": row["topic_name"],
                    "subject_id": row["subject_id"],
                    "subject_name": row["subject_name"],
                    "accuracy_pct": acc,
                    "attempts": row["total"],
                    "wrong_count": wrong,
                }
            )
        weak.sort(key=lambda x: (x["accuracy_pct"], -x["wrong_count"], -x["attempts"]))
        weak = weak[:10]

    completed = sum(1 for s in sets if s.get("status") == "completed")
    attempted = sum(1 for s in sets if s.get("status") in {"completed", "attempted", "in_progress"})
    total = max(plan.total_sets or len(sets), 1)
    scores = [float(s["accuracy_pct"]) for s in sets if s.get("accuracy_pct") is not None]
    streak = 0
    for s in sets:
        if s.get("status") == "completed":
            streak += 1
        else:
            break

    return {
        "plan_id": str(plan.id),
        "plan_name": getattr(plan, "plan_name", None) or "Mission Plan",
        "progress_pct": round((completed / total) * 100, 1),
        "sets_completed": completed,
        "sets_attempted": attempted,
        "total_sets": total,
        "avg_accuracy_pct": round(sum(scores) / len(scores), 1) if scores else None,
        "clear_streak": streak,
        "unlock_threshold_pct": UNLOCK_THRESHOLD_PCT,
        "weak_topics": weak,
        "next_set_index": next(
            (s.get("set_index") for s in sets if s.get("status") in {"ready", "attempted", "in_progress"}),
            None,
        ),
    }

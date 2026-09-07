"""XP and star ranking derived from practice activity."""

from __future__ import annotations

from uuid import UUID

from sqlalchemy.orm import Session

from app.shared.models import AttemptAnswer, TestAttempt, User


def compute_xp_stats(db: Session, user: User) -> dict:
    attempts = db.query(TestAttempt).filter(TestAttempt.user_id == user.id).all()
    answers = (
        db.query(AttemptAnswer)
        .join(TestAttempt, AttemptAnswer.attempt_id == TestAttempt.id)
        .filter(TestAttempt.user_id == user.id)
        .all()
    )

    if answers:
        questions_answered = len(answers)
        correct = sum(1 for a in answers if a.is_correct)
    else:
        # Fallback when answer rows were lost after a catalogue reseed
        questions_answered = sum((a.correct_count or 0) + (a.incorrect_count or 0) for a in attempts)
        correct = sum((a.correct_count or 0) for a in attempts)

    xp = questions_answered * 10 + correct * 5

    for attempt in attempts:
        if attempt.accuracy_pct >= 85:
            xp += 100
        elif attempt.accuracy_pct >= 70:
            xp += 50
        elif attempt.accuracy_pct >= 50:
            xp += 20
        else:
            xp += 5

    stars = _stars_for_xp(xp)
    avg_acc = round((correct / questions_answered * 100) if questions_answered else 0, 1)

    return {
        "xp": xp,
        "stars": stars,
        "next_star_xp": _next_star_threshold(stars),
        "questions_answered": questions_answered,
        "correct_answers": correct,
        "tests_completed": len(attempts),
        "avg_accuracy_pct": avg_acc,
        "star_title": _star_title(stars),
    }


def _stars_for_xp(xp: int) -> int:
    thresholds = [0, 200, 600, 1500, 3500, 7000]
    level = 0
    for i, t in enumerate(thresholds):
        if xp >= t:
            level = i
    return min(level, 5)


def _next_star_threshold(stars: int) -> int | None:
    thresholds = [0, 200, 600, 1500, 3500, 7000]
    if stars >= 5:
        return None
    return thresholds[stars + 1]


def _star_title(stars: int) -> str:
    return {
        0: "Newcomer",
        1: "Apprentice",
        2: "Regular",
        3: "Dedicated",
        4: "Scholar",
        5: "Master",
    }.get(stars, "Newcomer")


def default_avatar_data_url(full_name: str) -> str:
    """Deterministic SVG avatar from initials (no external dependency)."""
    parts = [p for p in (full_name or "U").split() if p]
    initials = "".join(p[0].upper() for p in parts[:2]) or "U"
    # Stable hue from name
    hue = sum(ord(c) for c in full_name) % 360
    bg = f"hsl({hue} 45% 42%)"
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128">'
        f'<rect width="128" height="128" rx="64" fill="{bg}"/>'
        f'<text x="64" y="72" text-anchor="middle" font-family="Inter,Arial,sans-serif" '
        f'font-size="48" font-weight="700" fill="#fff">{initials}</text></svg>'
    )
    import base64

    b64 = base64.b64encode(svg.encode("utf-8")).decode("ascii")
    return f"data:image/svg+xml;base64,{b64}"

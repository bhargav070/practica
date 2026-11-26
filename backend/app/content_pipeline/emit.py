"""Emit student-bank MCQ dicts without importing the UPSC question package."""

from __future__ import annotations

from typing import Any


def mcq(
    *,
    subject: str,
    topic: str,
    difficulty: str,
    question_text: str,
    options: tuple[str, str, str, str],
    correct: str,
    explanation: str,
    pattern: str,
    tags: list[str] | None = None,
) -> dict[str, Any]:
    a, b, c, d = options
    letter = correct.upper()
    return {
        "subject": subject,
        "topic": topic,
        "difficulty": "hard" if difficulty == "very_hard" else difficulty,
        "cognitive_level": difficulty,
        "question_text": question_text,
        "option_a": a,
        "option_b": b,
        "option_c": c,
        "option_d": d,
        "correct_option": letter,
        "explanation": explanation,
        "pattern": pattern,
        "tags": tags or [],
        "year": 0,
        "question_text_hi": "",
        "option_a_hi": "",
        "option_b_hi": "",
        "option_c_hi": "",
        "option_d_hi": "",
        "explanation_hi": "",
    }

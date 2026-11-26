"""Quality gates for seed rows and batch publication."""

from __future__ import annotations

import re
from typing import Any

from app.content_pipeline.editorial import repair_seed_row
from app.content_pipeline.validators import validate_question

_LOW_QUALITY_STEM = re.compile(
    r"syllabus drill|practice set \d+|drill \d+ —|distractor variant|not applicable for",
    re.I,
)


def is_banned_stem(text: str) -> bool:
    return bool(_LOW_QUALITY_STEM.search(text or ""))


def validate_seed_row(row: dict[str, Any]) -> dict[str, Any]:
    """Structural + editorial gate for catalogue MCQ dicts before DB insert."""
    mapped = {
        "question_text": row.get("question_text") or "",
        "option_a": row.get("option_a") or "",
        "option_b": row.get("option_b") or "",
        "option_c": row.get("option_c") or "",
        "option_d": row.get("option_d") or "",
        "correct_option": row.get("correct_option") or "",
        "explanation": row.get("explanation") or "",
        "difficulty": row.get("difficulty") or "medium",
    }
    report = validate_question(mapped, atom=None)
    if is_banned_stem(mapped["question_text"]):
        report["passed"] = False
        report.setdefault("fatal", []).append("banned_low_quality_stem")
    tags = row.get("tags") or []
    if any("remix-syllabus-drill" in str(t) for t in tags):
        report["passed"] = False
        report.setdefault("fatal", []).append("synthetic_syllabus_drill_tag")
    return report


def filter_seed_rows(rows: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    accepted: list[dict[str, Any]] = []
    rejected: list[dict[str, Any]] = []
    for row in rows:
        repaired = repair_seed_row(row)
        report = validate_seed_row(repaired)
        if report["passed"]:
            accepted.append(repaired)
        else:
            rejected.append({**repaired, "_rejection": report})
    return accepted, rejected

"""UPSC Prelims question bank — curated static + CA-pattern MCQs (EN + HI)."""

from __future__ import annotations

from pathlib import Path

from . import (
    batch2,
    chapter_fill,
    current_affairs,
    economy,
    environment,
    facts_expander,
    geography,
    history,
    polity,
    science,
)
from . import quota_fill
from .hi_enrich import enrich_from_path
from .patterns import expand_to_topics

_HI_BANK = Path(__file__).resolve().parent / "hi_bank.json"


def _legacy_pyq() -> list[dict]:
    """Import older paraphrased PYQ seed rows if present."""
    try:
        from data.upsc_pyq import ALL_PYQ
    except Exception:
        return []
    out = []
    for row in ALL_PYQ:
        item = {
            "subject": row["subject"],
            "topic": row["topic"],
            "difficulty": row.get("difficulty", "medium"),
            "question_text": row["question_text"],
            "option_a": row["option_a"],
            "option_b": row["option_b"],
            "option_c": row["option_c"],
            "option_d": row["option_d"],
            "correct_option": row["correct_option"],
            "explanation": row.get("explanation", ""),
            "year": row.get("year", 0),
            "pattern": "pyq",
            "tags": ["pyq"],
            "extra_topics": [],
        }
        out.append(item)
    return out


def _expand(rows: list[dict], *, expand_cross_topic: bool) -> list[dict]:
    if not expand_cross_topic:
        return rows
    expanded: list[dict] = []
    for row in rows:
        expanded.extend(expand_to_topics(row))
    return expanded


def build_all_questions(*, expand_cross_topic: bool = True) -> list[dict]:
    raw: list[dict] = []
    for mod in (
        polity,
        history,
        geography,
        economy,
        environment,
        science,
        current_affairs,
        facts_expander,
        chapter_fill,
        batch2,
        quota_fill,
    ):
        raw.extend(mod.build())
    raw.extend(_legacy_pyq())
    raw = enrich_from_path(raw, _HI_BANK)
    return _expand(raw, expand_cross_topic=expand_cross_topic)


def build_batch2_questions(*, expand_cross_topic: bool = True) -> list[dict]:
    """Only the appendable second set (for docs / selective seeding)."""
    rows = enrich_from_path(batch2.build(), _HI_BANK)
    return _expand(rows, expand_cross_topic=expand_cross_topic)


ALL_QUESTIONS = build_all_questions()
BATCH2_QUESTIONS = build_batch2_questions()

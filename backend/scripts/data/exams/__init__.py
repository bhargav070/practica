"""
Multi-exam content registry.

Layout (add new courses here without touching other exams):
  data/exams/<exam_code>/questions/   — MCQ bank + optional hi_bank.json
  data/exams/<exam_code>/notes/       — chapter notes (optional)

Register every exam in EXAM_QUESTION_LOADERS. Seed/sync scripts iterate
this map so new courses plug in with one entry.
"""

from __future__ import annotations

from functools import lru_cache
from typing import Callable

from data.exams.gk.content import build_all_questions as build_all_gk_questions
from data.exams.ssc_cgl.questions import build_all_ssc_questions
from data.exams.upsc.questions import build_all_questions, build_batch2_questions
from data.exams.banking_ssc_rail import all_codes as banking_codes
from data.exams.banking_ssc_rail import build_questions as banking_questions
from data.exams.gate import build_questions as build_gate_questions
from data.exams.stem import build_jee_questions, build_neet_questions
from data.exams.teaching import build_ctet_questions, build_reet_questions

EXAM_QUESTION_LOADERS: dict[str, Callable[[], list[dict]]] = {
    "upsc": build_all_questions,
    "ssc_cgl": build_all_ssc_questions,
    "gk": build_all_gk_questions,
    "ctet": build_ctet_questions,
    "reet": build_reet_questions,
    "gate": build_gate_questions,
    "jee": build_jee_questions,
    "neet": build_neet_questions,
}
for _code in banking_codes():
    EXAM_QUESTION_LOADERS[_code] = (lambda c=_code: banking_questions(c))


def get_exam_questions(exam_code: str) -> list[dict]:
    loader = EXAM_QUESTION_LOADERS.get(exam_code)
    if not loader:
        raise KeyError(f"Unknown exam_code {exam_code!r}. Known: {sorted(EXAM_QUESTION_LOADERS)}")
    return loader()


@lru_cache(maxsize=16)
def get_exam_questions_cached(exam_code: str) -> tuple[dict, ...]:
    """Cached immutable snapshot for repeated reads within one process."""
    return tuple(get_exam_questions(exam_code))


def list_exam_codes() -> list[str]:
    return sorted(EXAM_QUESTION_LOADERS)


# Convenience re-exports (UPSC / SSC) — prefer get_exam_questions(code) for new code
def _upsc() -> list[dict]:
    return build_all_questions()


def _ssc() -> list[dict]:
    return build_all_ssc_questions()


ALL_QUESTIONS = None  # lazy; use get_exam_questions("upsc")
BATCH2_QUESTIONS = None
ALL_SSC_QUESTIONS = None


def __getattr__(name: str):
    """Lazy module attributes so importing the registry stays cheap at scale."""
    global ALL_QUESTIONS, BATCH2_QUESTIONS, ALL_SSC_QUESTIONS
    if name == "ALL_QUESTIONS":
        ALL_QUESTIONS = build_all_questions()
        return ALL_QUESTIONS
    if name == "BATCH2_QUESTIONS":
        BATCH2_QUESTIONS = build_batch2_questions()
        return BATCH2_QUESTIONS
    if name == "ALL_SSC_QUESTIONS":
        ALL_SSC_QUESTIONS = build_all_ssc_questions()
        return ALL_SSC_QUESTIONS
    raise AttributeError(name)


__all__ = [
    "ALL_QUESTIONS",
    "BATCH2_QUESTIONS",
    "ALL_SSC_QUESTIONS",
    "EXAM_QUESTION_LOADERS",
    "build_all_questions",
    "build_batch2_questions",
    "build_all_ssc_questions",
    "get_exam_questions",
    "get_exam_questions_cached",
    "list_exam_codes",
]

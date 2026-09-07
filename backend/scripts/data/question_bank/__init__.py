"""Compatibility shim — UPSC bank now lives at data.exams.upsc.questions."""

from data.exams.upsc.questions import (  # noqa: F401
    ALL_QUESTIONS,
    BATCH2_QUESTIONS,
    build_all_questions,
    build_batch2_questions,
)

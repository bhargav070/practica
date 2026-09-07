"""SSC CGL study notes — all subjects merged into ALL_SSC_NOTES."""

from __future__ import annotations

from data.exams.ssc_cgl.notes.paper1_english import PAPER1_ENGLISH_NOTES
from data.exams.ssc_cgl.notes.paper1_ga import PAPER1_GA_NOTES
from data.exams.ssc_cgl.notes.paper1_quant import PAPER1_QUANT_NOTES
from data.exams.ssc_cgl.notes.paper1_reasoning import PAPER1_REASONING_NOTES
from data.exams.ssc_cgl.notes.paper2_computer import PAPER2_COMPUTER_NOTES
from data.exams.ssc_cgl.notes.paper2_english import PAPER2_ENGLISH_NOTES
from data.exams.ssc_cgl.notes.paper2_finance import PAPER2_FINANCE_NOTES
from data.exams.ssc_cgl.notes.paper2_ga import PAPER2_GA_NOTES
from data.exams.ssc_cgl.notes.paper2_math import PAPER2_MATH_NOTES
from data.exams.ssc_cgl.notes.paper2_reasoning import PAPER2_REASONING_NOTES
from data.exams.ssc_cgl.notes.paper2_statistics import PAPER2_STATISTICS_NOTES

SUBJECT_NOTE_MAP: dict[str, dict] = {
    "Paper 1 - Reasoning": PAPER1_REASONING_NOTES,
    "Paper 1 - General Awareness": PAPER1_GA_NOTES,
    "Paper 1 - Quantitative Aptitude": PAPER1_QUANT_NOTES,
    "Paper 1 - English": PAPER1_ENGLISH_NOTES,
    "Paper 2 - Mathematical Abilities": PAPER2_MATH_NOTES,
    "Paper 2 - Reasoning": PAPER2_REASONING_NOTES,
    "Paper 2 - English": PAPER2_ENGLISH_NOTES,
    "Paper 2 - General Awareness": PAPER2_GA_NOTES,
    "Paper 2 - Computer Knowledge": PAPER2_COMPUTER_NOTES,
    "Paper 2 - Statistics": PAPER2_STATISTICS_NOTES,
    "Paper 2 - Finance & Economics": PAPER2_FINANCE_NOTES,
}


def _merge() -> dict[tuple[str, str], dict]:
    entries: dict[tuple[str, str], dict] = {}
    for subject_name, notes_by_topic in SUBJECT_NOTE_MAP.items():
        for topic_name, payload in notes_by_topic.items():
            entries[(subject_name, topic_name)] = payload
    return entries


ALL_SSC_NOTES: dict[tuple[str, str], dict] = _merge()

__all__ = ["ALL_SSC_NOTES", "SUBJECT_NOTE_MAP"]

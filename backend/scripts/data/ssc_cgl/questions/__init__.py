"""Compatibility: questions package."""
from data.exams.ssc_cgl.questions import ALL_SSC_QUESTIONS, build_all_ssc_questions
from data.exams.ssc_cgl.questions import paper1, paper1_extra, paper2, paper2_extra

__all__ = [
    "ALL_SSC_QUESTIONS",
    "build_all_ssc_questions",
    "paper1",
    "paper1_extra",
    "paper2",
    "paper2_extra",
]

"""SSC CGL question bank — Paper 1 + Paper 2 modules (EN + HI)."""

from __future__ import annotations

from pathlib import Path

from data.exams.upsc.questions.hi_enrich import enrich_from_path

from . import paper1, paper1_extra, paper2, paper2_extra, quota_fill

_HI_BANK = Path(__file__).resolve().parent / "hi_bank.json"


def build_all_ssc_questions() -> list[dict]:
    rows: list[dict] = []
    for mod in (paper1, paper1_extra, paper2, paper2_extra, quota_fill):
        rows.extend(mod.build())
    return enrich_from_path(rows, _HI_BANK)


ALL_SSC_QUESTIONS = build_all_ssc_questions()

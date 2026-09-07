"""SSC CGL quota fill — expand curated cards to ≥100 questions per chapter."""

from __future__ import annotations

from seed_ssc_cgl_data import SUBJECT_TOPICS

from data.exams.common.quota_engine import fill_topics

from .generated_quota_cards import build_cards


def build() -> list[dict]:
    return fill_topics(build_cards(), SUBJECT_TOPICS, target=100)

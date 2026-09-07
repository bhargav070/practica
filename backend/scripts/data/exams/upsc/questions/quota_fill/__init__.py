"""UPSC quota fill — expand curated cards to ≥100 questions per chapter."""

from __future__ import annotations

from seed_upsc_data import SUBJECT_TOPICS

from data.exams.common.quota_engine import fill_topics

from .generated_cards import build_cards as generated_cards

try:
    from .cards_polity_a import build_cards as polity_extra
except Exception:  # pragma: no cover
    def polity_extra():
        return []


def build() -> list[dict]:
    cards = []
    cards.extend(generated_cards())
    cards.extend(polity_extra())
    return fill_topics(cards, SUBJECT_TOPICS, target=100)

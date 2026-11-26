"""Shared aptitude building blocks."""

from data.exams.common.aptitude.english_ga import (
    BANKING_TOPICS,
    COMPUTER_TOPICS,
    ENGLISH_TOPICS,
    GA_TOPICS,
    banking_cards,
    computer_cards,
    english_cards,
    ga_static_cards,
)
from data.exams.common.aptitude.notes import aptitude_notes
from data.exams.common.aptitude.quant import QUANT_TOPICS, quant_cards
from data.exams.common.aptitude.reasoning import REASONING_TOPICS, reasoning_cards
from data.exams.common.pack import filter_topics, retarget

__all__ = [
    "BANKING_TOPICS",
    "COMPUTER_TOPICS",
    "ENGLISH_TOPICS",
    "GA_TOPICS",
    "QUANT_TOPICS",
    "REASONING_TOPICS",
    "aptitude_notes",
    "banking_cards",
    "computer_cards",
    "english_cards",
    "ga_static_cards",
    "quant_cards",
    "reasoning_cards",
    "subject_cards",
]


def subject_cards(subject: str, topics: list[str], factories) -> list[dict]:
    cards: list[dict] = []
    wanted = set(topics)
    for factory in factories:
        cards.extend(filter_topics(factory(), wanted))
    return retarget(cards, subject)

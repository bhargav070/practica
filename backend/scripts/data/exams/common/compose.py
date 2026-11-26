"""Compose a full exam pack from shared aptitude banks + extras."""

from __future__ import annotations

from typing import Callable, Iterable

from data.exams.common.aptitude import aptitude_notes, subject_cards
from data.exams.common.notes_builder import ensure_notes_for_catalogue, merge_subject_notes
from data.exams.common.pack import build_pack_questions, seed_catalogue

Factory = Callable[[], list[dict]]


def compose_cards(
    subject_topics: dict[str, list[str]],
    subject_factories: dict[str, list[Factory]],
    extra_cards: Iterable[dict] | None = None,
) -> list[dict]:
    cards: list[dict] = []
    for subject, topics in subject_topics.items():
        factories = subject_factories.get(subject) or []
        if factories:
            cards.extend(subject_cards(subject, topics, factories))
    if extra_cards:
        cards.extend(list(extra_cards))
    return cards


def compose_notes(
    subject_topics: dict[str, list[str]],
    exam_name: str,
    extra_notes: dict[tuple[str, str], dict] | None = None,
    extra_by_topic: dict[str, dict] | None = None,
) -> dict[tuple[str, str], dict]:
    shared = aptitude_notes()
    if extra_by_topic:
        shared = {**shared, **extra_by_topic}
    mapping: dict[str, dict] = {}
    for subject, topics in subject_topics.items():
        mapping[subject] = {t: shared[t] for t in topics if t in shared}
    merged = merge_subject_notes(mapping)
    if extra_notes:
        merged.update(extra_notes)
    return ensure_notes_for_catalogue(merged, subject_topics, exam_name=exam_name)


def compose_questions(
    subject_topics: dict[str, list[str]],
    subject_factories: dict[str, list[Factory]],
    *,
    extra_cards: Iterable[dict] | None = None,
    extras_mcq: Iterable[dict] | None = None,
    target: int = 40,
    quality_mode: bool = False,
) -> list[dict]:
    cards = compose_cards(subject_topics, subject_factories, extra_cards)
    return build_pack_questions(
        subject_topics, cards, extras=extras_mcq, target=target, quality_mode=quality_mode
    )


def run_catalogue(
    *,
    exam_code: str,
    exam_name: str,
    exam_description: str,
    subjects: list[str],
    subject_topics: dict[str, list[str]],
) -> None:
    seed_catalogue(
        exam_code=exam_code,
        exam_name=exam_name,
        exam_description=exam_description,
        subjects=subjects,
        subject_topics=subject_topics,
    )

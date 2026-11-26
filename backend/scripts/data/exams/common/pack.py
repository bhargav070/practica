"""Generic catalogue + question-bank builders for new exam packs."""

from __future__ import annotations

from typing import Any, Callable, Iterable

from data.exams.common.quota_engine import card as make_card
from data.exams.common.quota_engine import fill_topics

MEDIUM_TARGET = 40


def card(
    subject: str,
    topic: str,
    difficulty: str,
    prompt: str,
    correct: str,
    wrongs: tuple[str, str, str] | list[str],
    explanation: str,
    *,
    fact: str | None = None,
    related: list[str] | None = None,
    false_related: list[str] | None = None,
    year: int | None = None,
    exam_tag: str | None = None,
) -> dict[str, Any]:
    w = list(wrongs)
    while len(w) < 3:
        w.append(f"Not applicable for {topic}")
    return make_card(
        subject,
        topic,
        prompt,
        correct,
        w[:3],
        explanation,
        fact=fact or prompt,
        difficulty=difficulty,
        year=year,
        exam_tag=exam_tag,
        related=related,
        false_related=false_related,
    )


def retarget(cards: Iterable[dict[str, Any]], subject: str) -> list[dict[str, Any]]:
    out = []
    for c in cards:
        row = dict(c)
        row["subject"] = subject
        out.append(row)
    return out


def filter_topics(cards: Iterable[dict[str, Any]], topics: set[str]) -> list[dict[str, Any]]:
    return [c for c in cards if c.get("topic") in topics]


def build_pack_questions(
    catalogue: dict[str, list[str]],
    cards: Iterable[dict[str, Any]],
    *,
    extras: Iterable[dict[str, Any]] | None = None,
    target: int = MEDIUM_TARGET,
    quality_mode: bool = False,
) -> list[dict[str, Any]]:
    extra_rows = list(extras or [])
    fill_kw = {"target": target}
    if quality_mode:
        fill_kw.update(
            {
                "allow_synthetic_padding": False,
                "allow_card_padding": False,
                "strict_remix": True,
            }
        )
    filled = fill_topics(list(cards), catalogue, **fill_kw)
    # Prefer extras first so curated numericals are not sliced away if fill_topics over-emits.
    by_key: dict[tuple[str, str], list[dict[str, Any]]] = {}
    for row in extra_rows + filled:
        key = (row["subject"], row["topic"])
        by_key.setdefault(key, []).append(row)

    out: list[dict[str, Any]] = []
    seen: set[tuple[str, str, str]] = set()
    for subject, topics in catalogue.items():
        for topic in topics:
            rows = by_key.get((subject, topic), [])
            for row in rows:
                text = row.get("question_text") or ""
                k = (subject, topic, text)
                if k in seen:
                    continue
                seen.add(k)
                out.append(row)
    return out


def seed_catalogue(
    *,
    exam_code: str,
    exam_name: str,
    exam_description: str,
    subjects: list[str],
    subject_topics: dict[str, list[str]],
    subject_description: Callable[[str], str] | None = None,
) -> None:
    from app.core.database import SessionLocal
    from app.shared.models import Exam, Subject, Topic

    db = SessionLocal()
    try:
        exam = db.query(Exam).filter(Exam.code == exam_code).first()
        if not exam:
            exam = Exam(
                code=exam_code,
                name=exam_name,
                description=exam_description,
                is_live=True,
            )
            db.add(exam)
            db.flush()
        else:
            exam.name = exam_name
            exam.description = exam_description
            exam.is_live = True

        subjects_by_name: dict[str, Subject] = {}
        for index, subject_name in enumerate(subjects, start=1):
            subject = db.query(Subject).filter(Subject.exam_id == exam.id, Subject.name == subject_name).first()
            desc = (
                subject_description(subject_name)
                if subject_description
                else f"{exam_name} — {subject_name}"
            )
            if not subject:
                subject = Subject(
                    exam_id=exam.id,
                    name=subject_name,
                    description=desc,
                    order=index,
                )
                db.add(subject)
                db.flush()
            else:
                subject.order = index
                subject.description = desc
            subjects_by_name[subject_name] = subject

        for subject_name, topic_names in subject_topics.items():
            subject = subjects_by_name[subject_name]
            for index, topic_name in enumerate(topic_names, start=1):
                topic = db.query(Topic).filter(Topic.subject_id == subject.id, Topic.name == topic_name).first()
                if not topic:
                    db.add(Topic(subject_id=subject.id, name=topic_name, order=index))
                else:
                    topic.order = index

        db.commit()
        print(f"{exam_name} catalogue seed complete ({len(subjects)} subjects)")
    finally:
        db.close()

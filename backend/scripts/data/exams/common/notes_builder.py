"""Build detailed chapter notes from structured syllabus specs."""

from __future__ import annotations

from typing import Any, Iterable

from data.notes_lib import bullets, callout, h, note, revise, steps, story, table, trick


def chapter_note(
    title: str,
    summary: str,
    minutes: int,
    why: str,
    sections: list[tuple[str, list[str]]],
    *,
    formulas: list[list[str]] | None = None,
    formula_headers: tuple[str, str] = ("Item", "Formula / rule"),
    method: list[str] | None = None,
    tricks: list[tuple[str, str]] | None = None,
    warnings: list[str] | None = None,
    checklist: list[str] | None = None,
    extra_blocks: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    blocks: list[dict[str, Any]] = [story(why)]
    for heading, items in sections:
        blocks.append(h(heading))
        blocks.append(bullets(items))
    if formulas:
        blocks.append(h("Formulas & memory hooks"))
        blocks.append(table(list(formula_headers), formulas))
    if method:
        blocks.append(h("How to attempt in the exam"))
        blocks.append(steps(method))
    if tricks:
        for t_title, t_text in tricks:
            blocks.append(trick(t_title, t_text))
    if warnings:
        for w in warnings:
            blocks.append(callout(w, "warning"))
    if extra_blocks:
        blocks.extend(extra_blocks)
    items = checklist or [heading for heading, _ in sections[:5]]
    blocks.extend(revise(items))
    return note(title, summary, minutes, blocks)


def notes_from_specs(specs: dict[str, dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """specs[topic] = kwargs for chapter_note (title optional; defaults to topic)."""
    out: dict[str, dict[str, Any]] = {}
    for topic, spec in specs.items():
        payload = dict(spec)
        title = payload.pop("title", topic)
        summary = payload.pop("summary")
        minutes = int(payload.pop("minutes", 14))
        why = payload.pop("why")
        sections = payload.pop("sections")
        out[topic] = chapter_note(title, summary, minutes, why, sections, **payload)
    return out


def merge_subject_notes(mapping: dict[str, dict[str, dict]]) -> dict[tuple[str, str], dict]:
    entries: dict[tuple[str, str], dict] = {}
    for subject_name, by_topic in mapping.items():
        for topic_name, payload in by_topic.items():
            entries[(subject_name, topic_name)] = payload
    return entries


def retarget_notes(by_topic: dict[str, dict], subject: str) -> dict[tuple[str, str], dict]:
    return {(subject, topic): payload for topic, payload in by_topic.items()}


def ensure_notes_for_catalogue(
    notes: dict[tuple[str, str], dict],
    catalogue: dict[str, list[str]],
    *,
    exam_name: str,
) -> dict[tuple[str, str], dict]:
    """Fill any missing (subject, topic) with a still-useful syllabus note."""
    filled = dict(notes)
    for subject, topics in catalogue.items():
        for topic in topics:
            if (subject, topic) in filled:
                continue
            filled[(subject, topic)] = chapter_note(
                f"{topic} — {exam_name}",
                f"Core {exam_name} coverage for {topic} under {subject}.",
                12,
                f"{topic} is a standard {exam_name} chapter. Treat definitions, exceptions, and typical MCQ traps as first-class revision items.",
                [
                    (
                        "What to master",
                        [
                            f"Definitions and standard terminology used in {topic}.",
                            "One worked method (or classification scheme) you can apply under time pressure.",
                            "Common distractors: near-synonyms, swapped formulas, and out-of-syllabus lookalikes.",
                        ],
                    ),
                    (
                        "Practice plan",
                        [
                            "Do mixed easy→hard sets; mark every guess.",
                            "Rewrite one page of formulas / facts from memory after a timed drill.",
                            f"Link {topic} to neighbouring chapters in {subject}.",
                        ],
                    ),
                ],
                checklist=[f"Definitions in {topic}", "One method + two traps", "Timed mixed set"],
            )
    return filled

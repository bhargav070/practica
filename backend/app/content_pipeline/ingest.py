"""Import a hierarchical syllabus into pipeline tables (idempotent)."""

from __future__ import annotations

from typing import Any

from sqlalchemy.orm import Session

from app.content_pipeline.fingerprints import fingerprint
from app.content_pipeline.knowledge import notes_from_atoms, slugify
from app.content_pipeline.models import (
    ContentAtom,
    ContentNode,
    ContentNodeNote,
    ContentSyllabusVersion,
)
from app.content_pipeline.states import CoverageStatus, NodeLevel
from app.content_pipeline.syllabi.library import subtopics_for
from app.shared.models import Exam, Subject, Topic, TopicNote


def _exam(db: Session, code: str) -> Exam:
    exam = db.query(Exam).filter(Exam.code == code).first()
    if not exam:
        raise ValueError(f"Exam {code!r} is not in the catalogue. Seed the exam first.")
    return exam


def current_version(db: Session, exam: Exam) -> ContentSyllabusVersion | None:
    return (
        db.query(ContentSyllabusVersion)
        .filter(ContentSyllabusVersion.exam_id == exam.id, ContentSyllabusVersion.is_current.is_(True))
        .first()
    )


def _get_or_create_version(db: Session, exam: Exam, label: str, source: str) -> ContentSyllabusVersion:
    row = (
        db.query(ContentSyllabusVersion)
        .filter(ContentSyllabusVersion.exam_id == exam.id, ContentSyllabusVersion.version_label == label)
        .first()
    )
    if row:
        row.is_current = True
        row.source_name = source or row.source_name
        db.query(ContentSyllabusVersion).filter(
            ContentSyllabusVersion.exam_id == exam.id,
            ContentSyllabusVersion.id != row.id,
        ).update({ContentSyllabusVersion.is_current: False})
        return row
    db.query(ContentSyllabusVersion).filter(ContentSyllabusVersion.exam_id == exam.id).update(
        {ContentSyllabusVersion.is_current: False}
    )
    row = ContentSyllabusVersion(
        exam_id=exam.id,
        version_label=label,
        content_version=f"{label}.1",
        source_name=source,
        is_current=True,
        readiness="NOT_READY",
    )
    db.add(row)
    db.flush()
    return row


def _node(
    db: Session,
    *,
    exam: Exam,
    version: ContentSyllabusVersion,
    parent: ContentNode | None,
    level: str,
    name: str,
    order: int,
    subject_id=None,
    topic_id=None,
    high_value: bool = False,
    source_ref: str = "",
) -> ContentNode:
    slug = slugify(name)
    q = db.query(ContentNode).filter(
        ContentNode.syllabus_version_id == version.id,
        ContentNode.slug == slug,
        ContentNode.level == level,
    )
    if parent:
        q = q.filter(ContentNode.parent_id == parent.id)
    else:
        q = q.filter(ContentNode.parent_id.is_(None))
    row = q.first()
    if row:
        row.name = name
        row.order = order
        row.subject_id = subject_id or row.subject_id
        row.topic_id = topic_id or row.topic_id
        row.high_value = high_value or row.high_value
        if source_ref:
            row.source_ref = source_ref
        if row.status == CoverageStatus.NOT_STARTED.value:
            row.status = CoverageStatus.SYLLABUS_IDENTIFIED.value
        return row
    row = ContentNode(
        exam_id=exam.id,
        syllabus_version_id=version.id,
        parent_id=parent.id if parent else None,
        level=level,
        name=name,
        slug=slug,
        order=order,
        subject_id=subject_id,
        topic_id=topic_id,
        status=CoverageStatus.SYLLABUS_IDENTIFIED.value,
        high_value=high_value,
        source_ref=source_ref,
    )
    db.add(row)
    db.flush()
    return row


def _upsert_atom(db: Session, node: ContentNode, spec: dict[str, Any]) -> ContentAtom:
    fp = fingerprint(spec["statement"] + "|" + spec.get("correct", ""))
    row = (
        db.query(ContentAtom)
        .filter(ContentAtom.node_id == node.id, ContentAtom.fingerprint == fp)
        .first()
    )
    payload = dict(
        kind=spec.get("kind") or "fact",
        statement=spec["statement"],
        correct=spec.get("correct") or "",
        wrongs=list(spec.get("wrongs") or []),
        explanation=spec.get("explanation") or "",
        related=list(spec.get("related") or []),
        false_related=list(spec.get("false_related") or []),
        numeric_expr=spec.get("numeric_expr") or "",
        numeric_answer=spec.get("numeric_answer") or "",
        source_ref=spec.get("source_ref") or "",
        difficulty_hint=spec.get("difficulty_hint") or "medium",
        fingerprint=fp,
    )
    if row:
        for k, v in payload.items():
            setattr(row, k, v)
        return row
    row = ContentAtom(node_id=node.id, **payload)
    db.add(row)
    db.flush()
    return row


def import_from_catalogue(
    db: Session,
    exam_code: str,
    *,
    version_label: str = "2026",
    source_name: str = "Official-pattern syllabus map + Practica topic catalogue",
) -> ContentSyllabusVersion:
    """Build Exam→Subject→Chapter(topic)→Subtopic→atoms from live catalogue + library."""
    exam = _exam(db, exam_code)
    version = _get_or_create_version(db, exam, version_label, source_name)
    root = _node(db, exam=exam, version=version, parent=None, level=NodeLevel.exam.value, name=exam.name, order=0)
    subjects = db.query(Subject).filter(Subject.exam_id == exam.id).order_by(Subject.order, Subject.name).all()
    for si, subject in enumerate(subjects, start=1):
        s_node = _node(
            db,
            exam=exam,
            version=version,
            parent=root,
            level=NodeLevel.subject.value,
            name=subject.name,
            order=si,
            subject_id=subject.id,
        )
        topics = db.query(Topic).filter(Topic.subject_id == subject.id).order_by(Topic.order, Topic.name).all()
        for ti, topic in enumerate(topics, start=1):
            ch = _node(
                db,
                exam=exam,
                version=version,
                parent=s_node,
                level=NodeLevel.chapter.value,
                name=topic.name,
                order=ti,
                subject_id=subject.id,
                topic_id=topic.id,
                high_value=True,
            )
            subs = subtopics_for(topic.name)
            if not subs:
                # Note headings ("How to attempt") are study aids, not syllabus units.
                # Do not invent a practice question to fill the gap.
                subs = [
                    {
                        "name": "Syllabus not decomposed",
                        "high_value": True,
                        "atoms": [],
                        "_gap": True,
                        "limitation": (
                            f"No curated subtopics in syllabi/library.py for {topic.name!r}. "
                            "Official topic is recorded; questions are not fabricated to fill it."
                        ),
                    }
                ]
            for ui, sub in enumerate(subs, start=1):
                leaf = _node(
                    db,
                    exam=exam,
                    version=version,
                    parent=ch,
                    level=NodeLevel.subtopic.value,
                    name=sub["name"],
                    order=ui,
                    subject_id=subject.id,
                    topic_id=topic.id,
                    high_value=bool(sub.get("high_value")),
                )
                atoms = list(sub.get("atoms") or [])
                for spec in atoms:
                    spec = dict(spec)
                    spec.setdefault("prompt", spec.get("statement"))
                    _upsert_atom(db, leaf, spec)
                if sub.get("_gap") or not atoms:
                    leaf.extra = {
                        **(leaf.extra or {}),
                        "gap": True,
                        "limitation": sub.get("limitation")
                        or "Subtopic has no curated atoms, so it is not treated as covered.",
                    }
                    leaf.status = CoverageStatus.SYLLABUS_IDENTIFIED.value
                elif leaf.status in {
                    CoverageStatus.NOT_STARTED.value,
                    CoverageStatus.SYLLABUS_IDENTIFIED.value,
                }:
                    leaf.status = CoverageStatus.ATOMIC_CONTENT_COMPLETE.value
            if any((sub.get("atoms") for sub in subs)):
                if ch.status in {CoverageStatus.NOT_STARTED.value, CoverageStatus.SYLLABUS_IDENTIFIED.value}:
                    ch.status = CoverageStatus.ATOMIC_CONTENT_COMPLETE.value
    db.commit()
    return version


def upsert_notes_for_leaves(db: Session, exam_code: str, *, overwrite: bool = False) -> int:
    exam = _exam(db, exam_code)
    version = current_version(db, exam)
    if not version:
        raise ValueError("Import syllabus first.")
    leaves = (
        db.query(ContentNode)
        .filter(ContentNode.syllabus_version_id == version.id, ContentNode.level == NodeLevel.subtopic.value)
        .all()
    )
    n = 0
    for leaf in leaves:
        existing = db.query(ContentNodeNote).filter(ContentNodeNote.node_id == leaf.id).first()
        if existing and not overwrite:
            if leaf.status == CoverageStatus.ATOMIC_CONTENT_COMPLETE.value:
                leaf.status = CoverageStatus.NOTES_COMPLETE.value
            continue
        atoms = db.query(ContentAtom).filter(ContentAtom.node_id == leaf.id).all()
        parent = db.query(ContentNode).filter(ContentNode.id == leaf.parent_id).first() if leaf.parent_id else None
        payload = notes_from_atoms(
            leaf.name,
            exam.name,
            [
                {
                    "kind": a.kind,
                    "statement": a.statement,
                    "correct": a.correct,
                    "explanation": a.explanation,
                }
                for a in atoms
            ],
            parent=parent.name if parent else "",
        )
        if existing:
            existing.title = payload["title"]
            existing.summary = payload["summary"]
            existing.content_blocks = payload["content_blocks"]
            existing.reading_time_min = payload["reading_time_min"]
        else:
            db.add(
                ContentNodeNote(
                    node_id=leaf.id,
                    title=payload["title"],
                    summary=payload["summary"],
                    content_blocks=payload["content_blocks"],
                    reading_time_min=payload["reading_time_min"],
                )
            )
        if atoms:
            leaf.status = CoverageStatus.NOTES_COMPLETE.value
        else:
            leaf.status = CoverageStatus.NOTES_IN_PROGRESS.value
        n += 1
    db.commit()
    return n


def hydrate_atoms_from_cards(
    db: Session,
    exam_code: str,
    cards: list[dict[str, Any]],
) -> int:
    """Attach curated fact cards as atoms on chapter subtopic leaves (by topic name)."""
    exam = _exam(db, exam_code)
    version = current_version(db, exam)
    if not version:
        raise ValueError("Import syllabus first.")
    chapters = {
        n.name: n
        for n in db.query(ContentNode).filter(
            ContentNode.syllabus_version_id == version.id,
            ContentNode.level == NodeLevel.chapter.value,
        )
    }
    n = 0
    by_topic: dict[str, list[dict]] = {}
    for c in cards:
        topic = c.get("topic") or ""
        by_topic.setdefault(topic, []).append(c)

    for topic_name, topic_cards in by_topic.items():
        ch = chapters.get(topic_name)
        if not ch:
            continue
        leaves = (
            db.query(ContentNode)
            .filter(
                ContentNode.parent_id == ch.id,
                ContentNode.level == NodeLevel.subtopic.value,
            )
            .order_by(ContentNode.order)
            .all()
        )
        if not leaves:
            continue
        for i, card in enumerate(topic_cards):
            leaf = leaves[i % len(leaves)]
            spec = {
                "kind": "fact",
                "statement": card.get("fact") or card.get("prompt") or "",
                "correct": card.get("correct") or "",
                "wrongs": list(card.get("wrongs") or []),
                "explanation": card.get("explanation") or "",
                "related": list(card.get("related") or []),
                "false_related": list(card.get("false_related") or []),
                "difficulty_hint": card.get("difficulty") or "medium",
                "source_ref": "seed_fact_card",
            }
            if spec["statement"] and spec["correct"]:
                _upsert_atom(db, leaf, spec)
                n += 1
    db.commit()
    return n

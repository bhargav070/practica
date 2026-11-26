"""Helpers: slugs, atom dicts, note assembly from atoms."""

from __future__ import annotations

import re
from typing import Any

from app.shared.notes_lib import bullets, callout, h, note, revise, story, table

_SLUG = re.compile(r"[^a-z0-9]+")


def slugify(name: str) -> str:
    s = _SLUG.sub("-", (name or "").lower()).strip("-")
    return (s or "node")[:240]


def atom(
    kind: str,
    statement: str,
    correct: str,
    wrongs: list[str],
    explanation: str,
    *,
    related: list[str] | None = None,
    false_related: list[str] | None = None,
    prompt: str | None = None,
    numeric_expr: str = "",
    numeric_answer: str = "",
    source_ref: str = "",
    difficulty_hint: str = "medium",
) -> dict[str, Any]:
    w = [str(item).strip() for item in wrongs if str(item).strip()]
    return {
        "kind": kind,
        "statement": statement,
        "correct": correct,
        "wrongs": w[:3],
        "explanation": explanation,
        "related": related or [],
        "false_related": false_related or [],
        "prompt": prompt,
        "numeric_expr": numeric_expr,
        "numeric_answer": numeric_answer,
        "source_ref": source_ref,
        "difficulty_hint": difficulty_hint,
    }


def notes_from_atoms(node_name: str, exam_name: str, atoms: list[dict[str, Any]], *, parent: str = "") -> dict[str, Any]:
    facts = [a["statement"] for a in atoms if a.get("statement")]
    formulas = [
        [a.get("correct") or "—", a["statement"]]
        for a in atoms
        if a.get("kind") == "formula"
    ]
    traps = [a["statement"] for a in atoms if a.get("kind") == "exception"]
    blocks = [
        story(
            f"{node_name} is a tracked syllabus node for {exam_name}. "
            "Master the atoms below; parent coverage does not substitute for this leaf."
        ),
        h("Learning objectives"),
        bullets(
            [
                f"Recall the core claim of each atom under {node_name}.",
                "State the usual exam trap / exception in one line.",
                "Apply the idea to a four-option MCQ without extra assumptions.",
            ]
        ),
        h("Atomic content"),
        bullets(facts[:18] or [f"Syllabus node '{node_name}' is identified; atoms still thin — mark as gap."]),
    ]
    if formulas:
        blocks += [h("Formulas / rules"), table(["Result", "When it applies"], formulas)]
    if traps:
        blocks.append(callout("Exceptions: " + "; ".join(traps[:4]), "warning"))
    if parent:
        blocks.append(callout(f"Parent node: {parent}. Covering the parent is not sufficient.", "info"))
    blocks.extend(
        revise(
            [
                f"Atoms in {node_name}",
                "One trap / exception",
                "One worked method if numerical",
            ]
        )
    )
    return note(
        f"{node_name} — {exam_name}",
        f"Canonical notes for syllabus node '{node_name}'.",
        max(8, min(18, 6 + len(atoms))),
        blocks,
    )

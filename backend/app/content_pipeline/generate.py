"""Coverage-driven question generation from atomic knowledge.

Only strategies that can be justified from the atom are emitted. Missing
distractors are not padded with placeholder options.
"""

from __future__ import annotations

from typing import Any

from app.content_pipeline.editorial import is_placeholder_text, stable_rotation
from app.content_pipeline.emit import mcq
from app.content_pipeline.states import QuestionStrategy
from app.content_pipeline.variety import strategies_for


def _usable(text: str) -> bool:
    s = (text or "").strip()
    return bool(s) and not is_placeholder_text(s)


def _distinct(items: list[str]) -> list[str]:
    out: list[str] = []
    seen: set[str] = set()
    for item in items:
        s = str(item).strip()
        key = s.lower()
        if not _usable(s) or key in seen:
            continue
        seen.add(key)
        out.append(s)
    return out


def _opts(correct: str, wrongs: list[str]) -> tuple[tuple[str, str, str, str], str] | None:
    clean = [w for w in _distinct(wrongs) if w.lower() != correct.strip().lower()]
    if not _usable(correct) or len(clean) < 3:
        return None
    items = [correct.strip(), clean[0], clean[1], clean[2]]
    rot = stable_rotation(correct + clean[0])
    items = items[rot:] + items[:rot]
    letter = "ABCD"[items.index(correct.strip())]
    return (items[0], items[1], items[2], items[3]), letter


def _direct_stem(atom: dict[str, Any], topic: str) -> str | None:
    """Build a stem that asks for the answer without printing it."""
    correct = str(atom.get("correct") or "").strip()
    prompt = str(atom.get("prompt") or "").strip()
    statement = str(atom.get("statement") or "").strip().rstrip(".")
    if prompt and prompt != statement and "?" in prompt and (len(correct) < 8 or correct.lower() not in prompt.lower()):
        return prompt
    if statement and correct and correct.lower() in statement.lower():
        idx = statement.lower().find(correct.lower())
        blanked = (statement[:idx] + "______" + statement[idx + len(correct) :]).strip()
        if "______" in blanked and blanked.replace("_", "").strip():
            return blanked + "?"
    if statement and correct and correct.lower() not in statement.lower():
        return f"Which option correctly states the result of this rule for {topic}?\n{statement}."
    return None


def render_atom_questions(
    atom: dict[str, Any],
    *,
    subject: str,
    topic: str,
    kind: str,
    allow_very_hard: bool,
    limit: int = 3,
) -> list[dict[str, Any]]:
    strategies = strategies_for(kind=kind, subject_name=subject, allow_hard=allow_very_hard)
    fact = str(atom.get("statement") or "").rstrip(".")
    correct = str(atom.get("correct") or "").strip()
    wrongs = list(atom.get("wrongs") or [])
    expl = str(atom.get("explanation") or "").strip() or fact
    related = _distinct(list(atom.get("related") or []))
    false_rel = _distinct(list(atom.get("false_related") or []))
    diff_cycle = ["easy", "medium", "hard", "very_hard"] if allow_very_hard else ["easy", "medium", "hard"]
    out: list[dict[str, Any]] = []
    direct_stem = _direct_stem(atom, topic)
    packed = _opts(correct, wrongs)
    ar_answer = str(atom.get("ar_answer") or "").upper()
    ar_reason = str(atom.get("reason") or "").strip()
    for i, strat in enumerate(strategies):
        diff = atom.get("difficulty_hint") or diff_cycle[i % len(diff_cycle)]
        if strat in {QuestionStrategy.direct_factual, QuestionStrategy.numerical, QuestionStrategy.application, QuestionStrategy.conceptual, QuestionStrategy.exception_based}:
            if not packed or not direct_stem:
                continue
            opts, letter = packed
            shown = "medium" if strat == QuestionStrategy.numerical and diff == "easy" else diff
            out.append(
                mcq(
                    subject=subject,
                    topic=topic,
                    difficulty=shown,
                    question_text=direct_stem,
                    options=opts,
                    correct=letter,
                    explanation=expl,
                    pattern=strat.value,
                    tags=["pipeline", strat.value],
                )
            )
        elif strat == QuestionStrategy.incorrect_statement:
            def _sentence(text: str) -> bool:
                return len(text) >= 12 and " " in text

            truths = [t for t in _distinct([correct, *related]) if _sentence(t)]
            falses = [f for f in _distinct(false_rel) if _sentence(f)]
            falses = [f for f in falses if f.lower() not in {t.lower() for t in truths}]
            if len(truths) < 3 or not falses:
                continue
            bad = falses[0]
            statements = [bad, truths[0], truths[1], truths[2]]
            if len({s.lower() for s in statements}) < 4:
                continue
            opts = tuple(statements)
            letter = "ABCD"[opts.index(bad)]
            out.append(
                mcq(
                    subject=subject,
                    topic=topic,
                    difficulty=diff_cycle[(i + 1) % len(diff_cycle)],
                    question_text=f"With reference to {topic}, which one of the following is NOT correct?",
                    options=opts,  # type: ignore[arg-type]
                    correct=letter,
                    explanation=f"The other three statements match the approved atom. The incorrect one does not. {expl}",
                    pattern=strat.value,
                    tags=["pipeline", strat.value],
                )
            )
        elif strat == QuestionStrategy.multi_statement:
            if len(related) < 2 or not false_rel:
                continue
            s1, s2, s3 = related[0], related[1], false_rel[0]
            if len({s1.lower(), s2.lower(), s3.lower()}) < 3:
                continue
            out.append(
                mcq(
                    subject=subject,
                    topic=topic,
                    difficulty="medium",
                    question_text=(
                        f"Consider the following statements about {topic}:\n"
                        f"1. {s1}\n2. {s2}\n3. {s3}\nWhich of the above is/are correct?"
                    ),
                    options=("1 and 2 only", "2 and 3 only", "1 and 3 only", "1, 2 and 3"),
                    correct="A",
                    explanation=f"Statements 1 and 2 are recorded as true for this atom; statement 3 is recorded as false. {expl}",
                    pattern=strat.value,
                    tags=["pipeline", strat.value],
                )
            )
        elif strat == QuestionStrategy.assertion_reason:
            if ar_answer not in {"A", "B", "C", "D"} or not ar_reason or not fact:
                continue
            out.append(
                mcq(
                    subject=subject,
                    topic=topic,
                    difficulty="medium",
                    question_text=f"Assertion (A): {fact}.\nReason (R): {ar_reason}",
                    options=(
                        "Both A and R are true and R is the correct explanation of A",
                        "Both A and R are true but R is not the correct explanation of A",
                        "A is true but R is false",
                        "A is false but R is true",
                    ),
                    correct=ar_answer,
                    explanation=expl,
                    pattern=strat.value,
                    tags=["pipeline", strat.value],
                )
            )
    # unique stems
    seen: set[str] = set()
    unique: list[dict[str, Any]] = []
    for row in out:
        t = row["question_text"]
        if t in seen:
            continue
        seen.add(t)
        unique.append(row)
    return unique[:limit]

"""
Expand curated fact cards into UPSC/SSC-pattern MCQs until each chapter
has at least TARGET unique English stems.

Remix rules (when volume is short):
  - direct MCQ
  - "which is correct / incorrect" stem twists
  - which_statements / how_many from neighbouring facts
  - assertion–reason pairs
  - PYQ year tags preserved on variants when source is pyq
"""

from __future__ import annotations

from typing import Any, Iterable

from app.content_pipeline.editorial import is_placeholder_text, stable_rotation
from data.exams.upsc.questions.patterns import (
    assertion_reason,
    direct,
    how_many_statements,
    which_statements,
)

TARGET = 100
DIFFS = ("easy", "medium", "hard")

# Fact card shape:
# {
#   "subject": str, "topic": str,
#   "fact": str,              # short claim / answer-facing fact
#   "correct": str,           # correct option text for direct form
#   "wrongs": [str, str, str],
#   "explanation": str,
#   "year": int | None,       # Prelims/CGL appearance year if PYQ-derived
#   "exam_tag": str | None,   # e.g. "UPSC CSE Prelims" / "SSC CGL"
#   "related": [str, ...],    # optional true statements for multi-statement remix
#   "false_related": [str, ...]
# }


def _tags_for(card: dict[str, Any], *, remix: str) -> list[str]:
    tags: list[str] = [f"remix-{remix}"]
    year = card.get("year") or 0
    if year:
        tags.extend(["pyq", f"year-{year}"])
        exam = card.get("exam_tag") or "previous-paper"
        tags.append(f"appeared-{str(exam).lower().replace(' ', '-')}-{year}")
    return tags


def _pyq_expl(card: dict[str, Any], base: str) -> str:
    year = card.get("year") or 0
    exam = card.get("exam_tag")
    if year and exam:
        return f"{base} [Appeared in {exam} {year} — practice paraphrase/variant.]"
    if year:
        return f"{base} [Previous-year style — year {year}.]"
    return base


def _rotate(correct: str, wrongs: list[str], salt: str) -> tuple[tuple[str, str, str, str], str]:
    opts = [correct, wrongs[0], wrongs[1], wrongs[2]]
    rot = stable_rotation(salt)
    opts = opts[rot:] + opts[:rot]
    return tuple(opts), "ABCD"[opts.index(correct)]  # type: ignore[return-value]


def _clean_wrongs(correct: str, wrongs: list[str]) -> list[str]:
    out: list[str] = []
    seen = {correct.strip().lower()}
    for raw in wrongs:
        text = str(raw).strip()
        key = text.lower()
        if not text or key in seen or is_placeholder_text(text):
            continue
        seen.add(key)
        out.append(text)
    return out


def _expand_strict(card: dict[str, Any]) -> list[dict[str, Any]]:
    """One defensible direct item, plus a statement set only when every line is sourced."""
    correct = str(card.get("correct") or "").strip()
    wrongs = _clean_wrongs(correct, list(card.get("wrongs") or []))
    prompt = str(card.get("prompt") or "").strip()
    if len(wrongs) < 3 or not prompt or is_placeholder_text(prompt):
        return []
    if len(correct) >= 8 and correct.lower() in prompt.lower():
        return []
    topic = card["topic"]
    subject = card["subject"]
    diff = card.get("difficulty") or "medium"
    year = card.get("year") or None
    expl = _pyq_expl(card, card["explanation"])
    opts, letter = _rotate(correct, wrongs[:3], prompt + "strict")
    row = direct(subject, topic, diff, prompt, opts, letter, expl, year=year)
    row["tags"] = list(row.get("tags") or []) + _tags_for(card, remix="strict-direct")
    if year:
        row["pattern"] = "pyq"
        row["year"] = year
    out = [row]

    related = [str(s).strip() for s in (card.get("related") or []) if str(s).strip() and not is_placeholder_text(str(s))]
    false_rel = [
        str(s).strip() for s in (card.get("false_related") or []) if str(s).strip() and not is_placeholder_text(str(s))
    ]
    if len(related) >= 2 and false_rel and len({related[0].lower(), related[1].lower(), false_rel[0].lower()}) == 3:
        out.append(
            _tag_row(
                card,
                which_statements(
                    subject,
                    topic,
                    "medium",
                    f"Consider the following statements about {topic}:",
                    [related[0], related[1], false_rel[0]],
                    [0, 1],
                    f"Statements 1 and 2 are recorded as true; statement 3 is recorded as false. {expl}",
                    year=year,
                ),
                "strict-which",
            )
        )
    return out


def _tag_row(card: dict[str, Any], row: dict[str, Any], remix: str) -> dict[str, Any]:
    row["tags"] = list(row.get("tags") or []) + _tags_for(card, remix=remix)
    year = card.get("year") or 0
    if year:
        row["pattern"] = "pyq"
        row["year"] = year
        if "pyq" not in row["tags"]:
            row["tags"].append("pyq")
    return row


def expand_card(
    card: dict[str, Any],
    siblings: list[dict[str, Any]],
    *,
    idx: int,
    strict: bool = False,
) -> list[dict[str, Any]]:
    """Produce stems from one fact card. strict=True refuses template padding."""
    if strict:
        return _expand_strict(card)
    out: list[dict[str, Any]] = []
    fact = card["fact"].rstrip(".")
    correct = card["correct"]
    wrongs = list(card["wrongs"])
    topic = card["topic"]
    subject = card["subject"]
    diff = card.get("difficulty") or DIFFS[idx % 3]
    year = card.get("year") or None
    expl = _pyq_expl(card, card["explanation"])

    def _tag(row: dict[str, Any], remix: str) -> dict[str, Any]:
        row["tags"] = list(row.get("tags") or []) + _tags_for(card, remix=remix)
        if year:
            row["pattern"] = "pyq"
            row["year"] = year
            if "pyq" not in row["tags"]:
                row["tags"].append("pyq")
        return row

    # 1) Direct
    if card.get("prompt"):
        stem1 = card["prompt"]
    else:
        stem1 = f"{fact} — identify the correct completion/option:"
    opts, letter = _rotate(correct, wrongs, stem1 + "d1")
    out.append(_tag(direct(subject, topic, diff, stem1, opts, letter, expl, year=year), "base"))

    # 2) Incorrect / exception twist
    stem2 = f"With reference to {topic}, which one of the following is NOT correct?"
    bad = wrongs[idx % 3]
    true_alts = [
        correct,
        (card.get("related") or [None])[0] or f"{fact} is a standard syllabus point",
        (siblings[(idx + 1) % max(len(siblings), 1)]["correct"] if siblings else wrongs[(idx + 1) % 3]),
    ]
    statements = []
    for s in [bad, true_alts[0], true_alts[1], true_alts[2]]:
        if s and s not in statements:
            statements.append(s)
    while len(statements) < 4:
        statements.append(f"Distractor variant {len(statements)} for {topic}")
    opts2 = tuple(statements[:4])
    letter2 = "ABCD"[opts2.index(bad)]
    out.append(
        _tag(
            direct(
                subject, topic, DIFFS[(idx + 1) % 3], stem2, opts2, letter2,
                f"The incorrect statement is identified. {expl}",
                year=year,
            ),
            "not-correct",
        )
    )

    # 3) which_statements from related truths
    related = list(card.get("related") or [])
    false_rel = list(card.get("false_related") or [])
    if len(related) >= 1:
        s1 = related[0]
        s2 = related[1] if len(related) > 1 else correct
        s3 = false_rel[0] if false_rel else wrongs[0]
        out.append(
            _tag(
                which_statements(
                    subject, topic, DIFFS[(idx + 2) % 3],
                    f"Consider the following statements about {topic}:",
                    [s1, s2, s3],
                    [0, 1],
                    f"Statements 1 and 2 are correct; 3 is not. {expl}",
                    year=year,
                ),
                "which",
            )
        )
    else:
        out.append(
            _tag(
                which_statements(
                    subject, topic, DIFFS[(idx + 2) % 3],
                    f"With reference to '{fact}', consider:",
                    [
                        correct,
                        f"{topic} is part of the standard exam syllabus coverage",
                        wrongs[0],
                    ],
                    [0, 1],
                    f"First two align with standard coverage; third is incorrect. {expl}",
                    year=year,
                ),
                "which-fallback",
            )
        )

    # 4) how_many
    stmts = [
        correct,
        related[0] if related else f"{fact} is examined in objective papers",
        wrongs[1],
        false_rel[0] if false_rel else wrongs[2],
    ]
    out.append(
        _tag(
            how_many_statements(
                subject, topic, "hard",
                f"Which of the following statements about {topic} is/are correct?",
                stmts,
                2,
                f"Exactly two statements are correct. {expl}",
                year=year,
            ),
            "how-many",
        )
    )

    # 5) assertion–reason
    reason = related[0] if related else card["explanation"]
    out.append(
        _tag(
            assertion_reason(
                subject, topic, "medium",
                fact if fact.endswith(".") else fact + ".",
                reason if str(reason).endswith(".") else str(reason) + ".",
                "A" if related else "B",
                f"Both concern {topic}. {expl}",
                year=year,
            ),
            "ar",
        )
    )

    # 6) Paraphrase stem
    stem6 = f"In the context of {topic}, '{fact}' best corresponds to which option?"
    opts6, letter6 = _rotate(correct, wrongs, stem6)
    out.append(_tag(direct(subject, topic, diff, stem6, opts6, letter6, expl, year=year), "paraphrase"))

    return out


def fill_topics(
    cards: Iterable[dict[str, Any]],
    catalogue: dict[str, list[str]],
    *,
    target: int = TARGET,
    allow_synthetic_padding: bool = True,
    allow_card_padding: bool = True,
    strict_remix: bool = False,
    max_card_pad_rounds: int | None = None,
) -> list[dict[str, Any]]:
    """Expand cards and pad with further remixes until each catalogue topic hits target."""
    by_key: dict[tuple[str, str], list[dict[str, Any]]] = {}
    for c in cards:
        key = (c["subject"], c["topic"])
        by_key.setdefault(key, []).append(c)

    # Ensure empty lists for catalogue topics with no cards
    for subject, topics in catalogue.items():
        for topic in topics:
            by_key.setdefault((subject, topic), [])

    all_rows: list[dict[str, Any]] = []
    for (subject, topic), topic_cards in sorted(by_key.items(), key=lambda x: (x[0][0], x[0][1])):
        if subject not in catalogue or topic not in catalogue.get(subject, []):
            # Still emit if card exists (forward-compatible), but catalogue seed must match
            pass

        expanded: list[dict[str, Any]] = []
        for i, card in enumerate(topic_cards):
            expanded.extend(expand_card(card, topic_cards, idx=i, strict=strict_remix))

        # Deduplicate by question_text within topic
        seen: set[str] = set()
        unique: list[dict[str, Any]] = []
        for row in expanded:
            text = row["question_text"]
            if text in seen:
                continue
            seen.add(text)
            unique.append(row)

        # Pad by re-twisting cards with variant stems until target (optional)
        pad_i = 0
        pad_limit = max_card_pad_rounds if max_card_pad_rounds is not None else target * 8
        while allow_card_padding and len(unique) < target and topic_cards:
            card = topic_cards[pad_i % len(topic_cards)]
            pad_i += 1
            variant_n = pad_i
            fact = card["fact"].rstrip(".")
            stem = (
                f"[Practice set {variant_n}] Regarding {topic}: "
                f"which option correctly reflects — {fact}?"
            )
            if stem in seen:
                stem = (
                    f"Drill {variant_n} — {topic}: "
                    f"Choose the correct statement related to: {fact} "
                    f"(variant {variant_n})."
                )
            if stem in seen:
                continue
            opts, letter = _rotate(card["correct"], list(card["wrongs"]), stem)
            year = card.get("year") or None
            row = direct(
                subject, topic,
                DIFFS[variant_n % 3],
                stem, opts, letter,
                _pyq_expl(card, card["explanation"]),
                year=year,
                tags=_tags_for(card, remix=f"pad-{variant_n}"),
            )
            if year:
                row["pattern"] = "pyq"
            seen.add(stem)
            unique.append(row)
            if pad_i > pad_limit:
                break

        # If still short (no cards), synthesize syllabus-awareness drills (legacy — disabled in quality mode)
        synth_i = 0
        while allow_synthetic_padding and len(unique) < target:
            synth_i += 1
            stem = (
                f"Syllabus drill {synth_i}: '{topic}' under {subject} — "
                f"which statement is most appropriate for exam preparation?"
            )
            if stem in seen:
                stem = f"{stem} (form {synth_i})"
            correct = f"Core concepts of '{topic}' are part of the standard objective syllabus"
            wrongs = [
                f"'{topic}' is never asked in any competitive exam",
                "Only memorising dates without concepts is always sufficient alone",
                "Syllabus chapters can be skipped entirely without risk",
            ]
            opts, letter = _rotate(correct, wrongs, stem)
            row = direct(
                subject, topic, DIFFS[synth_i % 3], stem, opts, letter,
                f"'{topic}' is a catalogue chapter — practise concept clarity and elimination.",
                tags=["remix-syllabus-drill", f"pad-{synth_i}"],
            )
            seen.add(stem)
            unique.append(row)
            if synth_i > target * 2:
                break

        all_rows.extend(unique[: max(target, len(unique))])

    return all_rows


def card(
    subject: str,
    topic: str,
    prompt: str,
    correct: str,
    wrongs: list[str],
    explanation: str,
    *,
    fact: str | None = None,
    difficulty: str = "medium",
    year: int | None = None,
    exam_tag: str | None = None,
    related: list[str] | None = None,
    false_related: list[str] | None = None,
) -> dict[str, Any]:
    """Helper to build a fact card."""
    return {
        "subject": subject,
        "topic": topic,
        "prompt": prompt,
        "stem": prompt,
        "fact": fact or prompt,
        "correct": correct,
        "wrongs": wrongs[:3],
        "explanation": explanation,
        "difficulty": difficulty,
        "year": year,
        "exam_tag": exam_tag,
        "related": related or [],
        "false_related": false_related or [],
    }

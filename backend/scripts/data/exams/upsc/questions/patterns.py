"""Helpers to emit UPSC Prelims-style bilingual (EN + HI) MCQ dicts (A–D only schema)."""

from __future__ import annotations

from copy import deepcopy
from typing import Any


# Official-style Hindi for fixed Prelims option templates (UPSC Hindi papers).
_HI_HOW_MANY_2 = ("केवल एक", "दोनों", "कोई नहीं", "निर्धारित नहीं किया जा सकता")
_HI_HOW_MANY_3 = ("केवल एक", "केवल दो", "तीनों", "कोई नहीं")
_HI_HOW_MANY_4 = ("केवल एक", "केवल दो", "केवल तीन", "चारों")
_HI_WHICH_2 = ("केवल 1", "केवल 2", "1 और 2 दोनों", "न तो 1 और न ही 2")
_HI_WHICH_3 = ("केवल 1 और 2", "केवल 2 और 3", "केवल 1 और 3", "1, 2 और 3")
_HI_AR_OPTS = (
    "A और R दोनों सत्य हैं और R, A की सही व्याख्या है",
    "A और R दोनों सत्य हैं, किन्तु R, A की सही व्याख्या नहीं है",
    "A सत्य है, किन्तु R असत्य है",
    "A असत्य है, किन्तु R सत्य है",
)


def _base(
    *,
    subject: str,
    topic: str,
    difficulty: str,
    question_text: str,
    option_a: str,
    option_b: str,
    option_c: str,
    option_d: str,
    correct_option: str,
    explanation: str,
    year: int | None = None,
    pattern: str = "direct",
    tags: list[str] | None = None,
    extra_topics: list[str] | None = None,
    question_text_hi: str = "",
    option_a_hi: str = "",
    option_b_hi: str = "",
    option_c_hi: str = "",
    option_d_hi: str = "",
    explanation_hi: str = "",
) -> dict[str, Any]:
    return {
        "subject": subject,
        "topic": topic,
        "difficulty": difficulty,
        "question_text": question_text,
        "option_a": option_a,
        "option_b": option_b,
        "option_c": option_c,
        "option_d": option_d,
        "correct_option": correct_option.upper(),
        "explanation": explanation,
        "question_text_hi": question_text_hi or "",
        "option_a_hi": option_a_hi or "",
        "option_b_hi": option_b_hi or "",
        "option_c_hi": option_c_hi or "",
        "option_d_hi": option_d_hi or "",
        "explanation_hi": explanation_hi or "",
        "year": year or 0,
        "pattern": pattern,
        "tags": tags or [],
        "extra_topics": extra_topics or [],
    }


def direct(
    subject: str,
    topic: str,
    difficulty: str,
    question_text: str,
    options: tuple[str, str, str, str],
    correct: str,
    explanation: str,
    *,
    year: int | None = None,
    extra_topics: list[str] | None = None,
    tags: list[str] | None = None,
    question_text_hi: str = "",
    options_hi: tuple[str, str, str, str] | None = None,
    explanation_hi: str = "",
) -> dict[str, Any]:
    a, b, c, d = options
    ah = bh = ch = dh = ""
    if options_hi:
        ah, bh, ch, dh = options_hi
    return _base(
        subject=subject,
        topic=topic,
        difficulty=difficulty,
        question_text=question_text,
        option_a=a,
        option_b=b,
        option_c=c,
        option_d=d,
        correct_option=correct,
        explanation=explanation,
        year=year,
        pattern="direct",
        tags=tags,
        extra_topics=extra_topics,
        question_text_hi=question_text_hi,
        option_a_hi=ah,
        option_b_hi=bh,
        option_c_hi=ch,
        option_d_hi=dh,
        explanation_hi=explanation_hi,
    )


def how_many_statements(
    subject: str,
    topic: str,
    difficulty: str,
    stem: str,
    statements: list[str],
    correct_count: int,
    explanation: str,
    *,
    year: int | None = None,
    extra_topics: list[str] | None = None,
    labels: tuple[str, ...] | None = None,
    stem_hi: str = "",
    statements_hi: list[str] | None = None,
    explanation_hi: str = "",
) -> dict[str, Any]:
    """Recent UPSC pattern: 'How many of the above statements are correct?'"""
    n = len(statements)
    lines = "\n".join(f"{i + 1}. {s}" for i, s in enumerate(statements))
    q = f"{stem}\n\n{lines}\n\nHow many of the above statements are correct?"

    q_hi = ""
    if stem_hi and statements_hi and len(statements_hi) == n:
        lines_hi = "\n".join(f"{i + 1}. {s}" for i, s in enumerate(statements_hi))
        q_hi = f"{stem_hi}\n\n{lines_hi}\n\nउपर्युक्त कथनों में से कितने सही हैं?"

    if n == 2:
        opts = ("Only one", "Both", "None", "Cannot be determined")
        opts_hi = _HI_HOW_MANY_2
        mapping = {0: "C", 1: "A", 2: "B"}
        correct = mapping.get(correct_count, "A")
    elif n == 3:
        opts = ("Only one", "Only two", "All three", "None")
        opts_hi = _HI_HOW_MANY_3
        mapping = {0: "D", 1: "A", 2: "B", 3: "C"}
        correct = mapping.get(correct_count, "A")
    else:
        opts = ("Only one", "Only two", "Only three", "All four")
        opts_hi = _HI_HOW_MANY_4
        mapping = {1: "A", 2: "B", 3: "C", 4: "D"}
        correct = mapping.get(correct_count, "A")
        if correct_count == 0:
            correct = "A"
    return _base(
        subject=subject,
        topic=topic,
        difficulty=difficulty,
        question_text=q,
        option_a=opts[0],
        option_b=opts[1],
        option_c=opts[2],
        option_d=opts[3],
        correct_option=correct,
        explanation=explanation,
        year=year,
        pattern="how_many",
        extra_topics=extra_topics,
        tags=["how-many-correct"],
        question_text_hi=q_hi,
        option_a_hi=opts_hi[0] if q_hi else "",
        option_b_hi=opts_hi[1] if q_hi else "",
        option_c_hi=opts_hi[2] if q_hi else "",
        option_d_hi=opts_hi[3] if q_hi else "",
        explanation_hi=explanation_hi,
    )


def which_statements(
    subject: str,
    topic: str,
    difficulty: str,
    stem: str,
    statements: list[str],
    correct_indices: list[int],
    explanation: str,
    *,
    year: int | None = None,
    extra_topics: list[str] | None = None,
    stem_hi: str = "",
    statements_hi: list[str] | None = None,
    explanation_hi: str = "",
) -> dict[str, Any]:
    """Classic '1 and 2 only' / '2 and 3 only' pattern."""
    lines = "\n".join(f"{i + 1}. {s}" for i, s in enumerate(statements))
    q = f"{stem}\n\n{lines}\n\nWhich of the statements given above is/are correct?"

    q_hi = ""
    if stem_hi and statements_hi and len(statements_hi) == len(statements):
        lines_hi = "\n".join(f"{i + 1}. {s}" for i, s in enumerate(statements_hi))
        q_hi = f"{stem_hi}\n\n{lines_hi}\n\nउपर्युक्त कथनों में से कौन-सा/से सही है/हैं?"

    sset = set(correct_indices)
    n = len(statements)
    opts_hi = ("", "", "", "")
    if n == 2:
        opts = ("1 only", "2 only", "Both 1 and 2", "Neither 1 nor 2")
        opts_hi = _HI_WHICH_2
        if sset == {0}:
            ans = "A"
        elif sset == {1}:
            ans = "B"
        elif sset == {0, 1}:
            ans = "C"
        else:
            ans = "D"
    else:
        opts = ("1 and 2 only", "2 and 3 only", "1 and 3 only", "1, 2 and 3")
        opts_hi = _HI_WHICH_3
        if sset == {0, 1}:
            ans = "A"
        elif sset == {1, 2}:
            ans = "B"
        elif sset == {0, 2}:
            ans = "C"
        elif sset == {0, 1, 2}:
            ans = "D"
        elif sset == {0}:
            opts = ("1 only", "2 and 3 only", "1 and 3 only", "1, 2 and 3")
            opts_hi = ("केवल 1", "केवल 2 और 3", "केवल 1 और 3", "1, 2 और 3")
            ans = "A"
        elif sset == {1}:
            opts = ("1 only", "2 only", "1 and 3 only", "1, 2 and 3")
            opts_hi = ("केवल 1", "केवल 2", "केवल 1 और 3", "1, 2 और 3")
            ans = "B"
        elif sset == {2}:
            opts = ("1 and 2 only", "3 only", "1 and 3 only", "1, 2 and 3")
            opts_hi = ("केवल 1 और 2", "केवल 3", "केवल 1 और 3", "1, 2 और 3")
            ans = "B"
        else:
            ans = "A"
    return _base(
        subject=subject,
        topic=topic,
        difficulty=difficulty,
        question_text=q,
        option_a=opts[0],
        option_b=opts[1],
        option_c=opts[2],
        option_d=opts[3],
        correct_option=ans,
        explanation=explanation,
        year=year,
        pattern="which_statements",
        extra_topics=extra_topics,
        tags=["statement-based"],
        question_text_hi=q_hi,
        option_a_hi=opts_hi[0] if q_hi else "",
        option_b_hi=opts_hi[1] if q_hi else "",
        option_c_hi=opts_hi[2] if q_hi else "",
        option_d_hi=opts_hi[3] if q_hi else "",
        explanation_hi=explanation_hi,
    )


def match_list(
    subject: str,
    topic: str,
    difficulty: str,
    stem: str,
    list_i: list[str],
    list_ii: list[str],
    correct_mapping: list[int],
    option_codes: list[str],
    correct_option: str,
    explanation: str,
    *,
    year: int | None = None,
    extra_topics: list[str] | None = None,
    stem_hi: str = "",
    list_i_hi: list[str] | None = None,
    list_ii_hi: list[str] | None = None,
    explanation_hi: str = "",
) -> dict[str, Any]:
    """
    Match List-I with List-II.
    correct_mapping[i] = index in list_ii for list_i[i]
    option_codes: four option strings like 'A-2, B-1, C-4, D-3'
    """
    left = "\n".join(f"A. {x}" if i == 0 else f"{chr(65 + i)}. {x}" for i, x in enumerate(list_i))
    right = "\n".join(f"{i + 1}. {x}" for i, x in enumerate(list_ii))
    q = (
        f"{stem}\n\nList-I\n{left}\n\nList-II\n{right}\n\n"
        "Select the correct answer using the code given below:"
    )

    q_hi = ""
    if stem_hi and list_i_hi and list_ii_hi and len(list_i_hi) == len(list_i) and len(list_ii_hi) == len(list_ii):
        left_hi = "\n".join(f"{chr(65 + i)}. {x}" for i, x in enumerate(list_i_hi))
        right_hi = "\n".join(f"{i + 1}. {x}" for i, x in enumerate(list_ii_hi))
        q_hi = (
            f"{stem_hi}\n\nसूची-I\n{left_hi}\n\nसूची-II\n{right_hi}\n\n"
            "नीचे दिए गए कूट का प्रयोग कर सही उत्तर चुनिए:"
        )

    a, b, c, d = (option_codes + ["—"] * 4)[:4]
    return _base(
        subject=subject,
        topic=topic,
        difficulty=difficulty,
        question_text=q,
        option_a=a,
        option_b=b,
        option_c=c,
        option_d=d,
        correct_option=correct_option,
        explanation=explanation,
        year=year,
        pattern="match",
        extra_topics=extra_topics,
        tags=["match-the-following"],
        question_text_hi=q_hi,
        # Match codes (A-1, B-2…) stay identical in both languages
        option_a_hi=a if q_hi else "",
        option_b_hi=b if q_hi else "",
        option_c_hi=c if q_hi else "",
        option_d_hi=d if q_hi else "",
        explanation_hi=explanation_hi,
    )


def assertion_reason(
    subject: str,
    topic: str,
    difficulty: str,
    assertion: str,
    reason: str,
    correct_option: str,
    explanation: str,
    *,
    year: int | None = None,
    extra_topics: list[str] | None = None,
    assertion_hi: str = "",
    reason_hi: str = "",
    explanation_hi: str = "",
) -> dict[str, Any]:
    """
    Standard AR codes:
    A — Both true, R explains A
    B — Both true, R does not explain A
    C — A true, R false
    D — A false, R true
    """
    q = (
        f"Assertion (A): {assertion}\n"
        f"Reason (R): {reason}\n\n"
        "Select the correct answer:"
    )
    q_hi = ""
    if assertion_hi and reason_hi:
        q_hi = (
            f"अभिकथन (A): {assertion_hi}\n"
            f"कारण (R): {reason_hi}\n\n"
            "सही उत्तर चुनिए:"
        )
    return _base(
        subject=subject,
        topic=topic,
        difficulty=difficulty,
        question_text=q,
        option_a="Both A and R are true and R is the correct explanation of A",
        option_b="Both A and R are true but R is not the correct explanation of A",
        option_c="A is true but R is false",
        option_d="A is false but R is true",
        correct_option=correct_option,
        explanation=explanation,
        year=year,
        pattern="assertion_reason",
        extra_topics=extra_topics,
        tags=["assertion-reason"],
        question_text_hi=q_hi,
        option_a_hi=_HI_AR_OPTS[0] if q_hi else "",
        option_b_hi=_HI_AR_OPTS[1] if q_hi else "",
        option_c_hi=_HI_AR_OPTS[2] if q_hi else "",
        option_d_hi=_HI_AR_OPTS[3] if q_hi else "",
        explanation_hi=explanation_hi,
    )


def expand_to_topics(row: dict[str, Any] | None) -> list[dict[str, Any]]:
    """Duplicate a question into extra_topics (same subject) for cross-chapter practice."""
    if not row:
        return []
    out = [deepcopy(row)]
    for t in row.get("extra_topics") or []:
        if t == row["topic"]:
            continue
        clone = deepcopy(row)
        clone["topic"] = t
        clone["tags"] = list(clone.get("tags") or []) + ["cross-topic"]
        out.append(clone)
    return out

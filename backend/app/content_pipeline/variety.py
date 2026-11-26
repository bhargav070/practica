"""Select question strategies by atom kind and subject — never force every type."""

from __future__ import annotations

from app.content_pipeline.states import AtomKind, QuestionStrategy

_DEFAULT = [
    QuestionStrategy.direct_factual,
    QuestionStrategy.incorrect_statement,
    QuestionStrategy.multi_statement,
]

_BY_KIND: dict[str, list[QuestionStrategy]] = {
    AtomKind.fact.value: [
        QuestionStrategy.direct_factual,
        QuestionStrategy.incorrect_statement,
        QuestionStrategy.multi_statement,
        QuestionStrategy.exception_based,
    ],
    AtomKind.rule.value: [
        QuestionStrategy.direct_factual,
        QuestionStrategy.application,
        QuestionStrategy.assertion_reason,
        QuestionStrategy.conceptual,
    ],
    AtomKind.formula.value: [
        QuestionStrategy.numerical,
        QuestionStrategy.direct_factual,
        QuestionStrategy.application,
        QuestionStrategy.incorrect_statement,
    ],
    AtomKind.exception.value: [
        QuestionStrategy.exception_based,
        QuestionStrategy.incorrect_statement,
        QuestionStrategy.conceptual,
    ],
    AtomKind.example.value: [
        QuestionStrategy.application,
        QuestionStrategy.scenario,
        QuestionStrategy.direct_factual,
    ],
    AtomKind.comparison.value: [
        QuestionStrategy.comparison,
        QuestionStrategy.classification,
        QuestionStrategy.incorrect_statement,
    ],
    AtomKind.chronology.value: [
        QuestionStrategy.chronology,
        QuestionStrategy.direct_factual,
        QuestionStrategy.incorrect_statement,
    ],
}

_SUBJECT_EXTRA: dict[str, list[QuestionStrategy]] = {
    "reasoning": [QuestionStrategy.classification, QuestionStrategy.elimination],
    "quant": [QuestionStrategy.numerical, QuestionStrategy.application],
    "mathematics": [QuestionStrategy.numerical, QuestionStrategy.application],
    "english": [QuestionStrategy.application, QuestionStrategy.exception_based],
    "polity": [QuestionStrategy.assertion_reason, QuestionStrategy.multi_statement],
    "history": [QuestionStrategy.chronology, QuestionStrategy.cause_effect],
    "science": [QuestionStrategy.conceptual, QuestionStrategy.application],
    "computer": [QuestionStrategy.direct_factual, QuestionStrategy.classification],
    "pedagogy": [QuestionStrategy.scenario, QuestionStrategy.conceptual],
    "gate": [QuestionStrategy.application, QuestionStrategy.numerical, QuestionStrategy.conceptual],
    "physics": [QuestionStrategy.numerical, QuestionStrategy.application],
    "chemistry": [QuestionStrategy.direct_factual, QuestionStrategy.application],
    "biology": [QuestionStrategy.direct_factual, QuestionStrategy.exception_based],
}


def strategies_for(*, kind: str, subject_name: str, allow_hard: bool) -> list[QuestionStrategy]:
    out = list(_BY_KIND.get(kind, _DEFAULT))
    key = subject_name.lower()
    for token, extra in _SUBJECT_EXTRA.items():
        if token in key:
            for s in extra:
                if s not in out:
                    out.append(s)
    if not allow_hard:
        out = [s for s in out if s not in {QuestionStrategy.numerical} or "math" in key or "quant" in key or kind == AtomKind.formula.value]
    return out[:4]

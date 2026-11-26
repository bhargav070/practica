"""Coverage and review enumerations for the content pipeline."""

from __future__ import annotations

import enum


class NodeLevel(str, enum.Enum):
    exam = "exam"
    subject = "subject"
    section = "section"
    chapter = "chapter"
    topic = "topic"
    subtopic = "subtopic"


class CoverageStatus(str, enum.Enum):
    NOT_STARTED = "NOT_STARTED"
    SYLLABUS_IDENTIFIED = "SYLLABUS_IDENTIFIED"
    NOTES_IN_PROGRESS = "NOTES_IN_PROGRESS"
    NOTES_COMPLETE = "NOTES_COMPLETE"
    ATOMIC_CONTENT_COMPLETE = "ATOMIC_CONTENT_COMPLETE"
    QUESTIONS_IN_PROGRESS = "QUESTIONS_IN_PROGRESS"
    QUESTIONS_COMPLETE = "QUESTIONS_COMPLETE"
    VALIDATION_REQUIRED = "VALIDATION_REQUIRED"
    VALIDATED = "VALIDATED"
    NEEDS_REVIEW = "NEEDS_REVIEW"
    COMPLETE = "COMPLETE"


class ReviewStatus(str, enum.Enum):
    draft = "draft"
    needs_review = "needs_review"
    approved = "approved"
    rejected = "rejected"
    published = "published"


class PipelineStage(str, enum.Enum):
    IMPORT_SYLLABUS = "IMPORT_SYLLABUS"
    AUDIT_HIERARCHY = "AUDIT_HIERARCHY"
    GENERATE_NOTES = "GENERATE_NOTES"
    EXTRACT_ATOMS = "EXTRACT_ATOMS"
    COVERAGE_MATRIX = "COVERAGE_MATRIX"
    GENERATE_QUESTIONS = "GENERATE_QUESTIONS"
    VALIDATE = "VALIDATE"
    DEDUPE = "DEDUPE"
    COVERAGE_ANALYSIS = "COVERAGE_ANALYSIS"
    FILL_GAPS = "FILL_GAPS"
    QUALITY_AUDIT = "QUALITY_AUDIT"
    DONE = "DONE"


STAGE_ORDER = list(PipelineStage)


class CognitiveLevel(str, enum.Enum):
    easy = "easy"
    medium = "medium"
    hard = "hard"
    very_hard = "very_hard"


class AtomKind(str, enum.Enum):
    fact = "fact"
    rule = "rule"
    formula = "formula"
    exception = "exception"
    example = "example"
    comparison = "comparison"
    chronology = "chronology"


class QuestionStrategy(str, enum.Enum):
    direct_factual = "direct_factual"
    conceptual = "conceptual"
    application = "application"
    numerical = "numerical"
    multi_statement = "multi_statement"
    assertion_reason = "assertion_reason"
    exception_based = "exception_based"
    incorrect_statement = "incorrect_statement"
    classification = "classification"
    comparison = "comparison"
    cause_effect = "cause_effect"
    scenario = "scenario"
    elimination = "elimination"
    match_list = "match_list"
    chronology = "chronology"
    data_interpretation = "data_interpretation"
    pyq_pattern = "pyq_pattern"

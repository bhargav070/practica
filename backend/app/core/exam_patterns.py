"""Exam timing and mock-test catalogue patterns."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ExamTiming:
    seconds_per_question: int
    full_mock_questions: int
    full_mock_time_sec: int


EXAM_TIMING: dict[str, ExamTiming] = {
    # UPSC CSE Prelims GS Paper I: 100 questions, 2 hours
    "upsc": ExamTiming(seconds_per_question=72, full_mock_questions=100, full_mock_time_sec=7200),
    # SSC CGL Tier-I: 100 questions, 60 minutes (~36s/Q)
    "ssc_cgl": ExamTiming(seconds_per_question=36, full_mock_questions=100, full_mock_time_sec=3600),
}

DEFAULT_TIMING = ExamTiming(seconds_per_question=72, full_mock_questions=100, full_mock_time_sec=7200)


@dataclass(frozen=True)
class MockTemplate:
    id: str
    exam_code: str
    name: str
    num_questions: int
    time_limit_sec: int
    description: str


def timing_for_exam(exam_code: str) -> ExamTiming:
    return EXAM_TIMING.get(exam_code, DEFAULT_TIMING)


def practice_time_limit_sec(exam_code: str, num_questions: int) -> int:
    timing = timing_for_exam(exam_code)
    return num_questions * timing.seconds_per_question


def mock_catalogue(exam_code: str) -> list[MockTemplate]:
    timing = timing_for_exam(exam_code)
    if exam_code == "upsc":
        labels = [
            ("Full Mock #1", "Simulates UPSC Prelims — mixed subjects, exam timing."),
            ("Full Mock #2", "Second full-length paper with a fresh random mix."),
            ("Full Mock #3", "Third full-length paper — all topics, exam pattern."),
        ]
        return [
            MockTemplate(
                id=f"upsc-full-mock-{index}",
                exam_code=exam_code,
                name=f"UPSC Prelims — {title}",
                num_questions=timing.full_mock_questions,
                time_limit_sec=timing.full_mock_time_sec,
                description=description,
            )
            for index, (title, description) in enumerate(labels, start=1)
        ]

    if exam_code == "ssc_cgl":
        labels = [
            ("Tier-I Full Mock #1", "Simulates SSC CGL Paper 1 (Tier-I) - 100 Q, 60 minutes."),
            ("Tier-I Full Mock #2", "Second Tier-I paper with a fresh random mix."),
            ("Tier-I Full Mock #3", "Third Tier-I paper - all Paper 1 modules."),
        ]
        return [
            MockTemplate(
                id=f"ssc-cgl-tier1-mock-{index}",
                exam_code=exam_code,
                name=f"SSC CGL - {title}",
                num_questions=timing.full_mock_questions,
                time_limit_sec=timing.full_mock_time_sec,
                description=description,
            )
            for index, (title, description) in enumerate(labels, start=1)
        ]

    return []


def get_mock_template(exam_code: str, mock_id: str) -> MockTemplate | None:
    return next((item for item in mock_catalogue(exam_code) if item.id == mock_id), None)

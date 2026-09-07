"""
SSC CGL exam catalogue — Paper 1 (Tier-I) and Paper 2 (Tier-II modules).

Exam code: ssc_cgl
Does not modify the UPSC catalogue.
"""

from __future__ import annotations

from app.core.database import SessionLocal
from app.shared.models import Exam, Subject, Topic

EXAM_CODE = "ssc_cgl"
EXAM_NAME = "SSC CGL"
EXAM_DESCRIPTION = "Staff Selection Commission - Combined Graduate Level (Tier-I Paper 1 & Tier-II Paper 2 modules)"

# Ordered subjects: Paper 1 first, then Paper 2
SSC_CGL_SUBJECTS: list[str] = [
    # —— Paper 1 (Tier-I) ——
    "Paper 1 - Reasoning",
    "Paper 1 - General Awareness",
    "Paper 1 - Quantitative Aptitude",
    "Paper 1 - English",
    # —— Paper 2 (Tier-II Paper-I + post-specific Papers II/III) ——
    "Paper 2 - Mathematical Abilities",
    "Paper 2 - Reasoning",
    "Paper 2 - English",
    "Paper 2 - General Awareness",
    "Paper 2 - Computer Knowledge",
    "Paper 2 - Statistics",
    "Paper 2 - Finance & Economics",
]

SUBJECT_TOPICS: dict[str, list[str]] = {
    "Paper 1 - Reasoning": [
        "Analogies & Classification",
        "Coding-Decoding",
        "Series (Number & Alphabet)",
        "Blood Relations",
        "Direction Sense",
        "Syllogism & Venn Diagrams",
        "Seating & Puzzles",
        "Non-Verbal Reasoning",
        "Statement & Conclusion",
        # Missed earlier vs common Tier-I maps
        "Ranking Ordering & Alphabet Test",
        "Clock Calendar & Dice",
    ],
    "Paper 1 - General Awareness": [
        "Indian History",
        "Geography",
        "Indian Polity & Constitution",
        "Economy",
        "General Science",
        "Static GK",
        "Current Affairs",
        "Computer Awareness Basics",
    ],
    "Paper 1 - Quantitative Aptitude": [
        "Number System & Simplification",
        "Percentage Ratio Average",
        "Profit Loss & Discount",
        "SI CI & Partnership",
        "Time Work & Pipes",
        "Time Speed Distance",
        "Algebra",
        "Geometry & Mensuration",
        "Trigonometry",
        "Data Interpretation",
        "Mixture Alligation & Averages Advanced",
        "Boat Stream & Races",
    ],
    "Paper 1 - English": [
        "Grammar Basics",
        "Error Spotting & Sentence Improvement",
        "Vocabulary (Synonyms Antonyms)",
        "Idioms & One Word Substitution",
        "Voice & Narration",
        "Cloze Test & Para Jumbles",
        "Reading Comprehension",
        "Spelling & Fill in the Blanks",
    ],
    "Paper 2 - Mathematical Abilities": [
        "Advanced Arithmetic",
        "Advanced Algebra",
        "Advanced Geometry & Mensuration",
        "Trigonometry & Heights Distances",
        "Data Interpretation Advanced",
        "Elementary Statistics",
    ],
    "Paper 2 - Reasoning": [
        "Advanced Verbal Reasoning",
        "Advanced Non-Verbal",
        "Critical Reasoning",
        "Complex Puzzles",
    ],
    "Paper 2 - English": [
        "Advanced Grammar",
        "Advanced Vocabulary",
        "Passage & Cloze Advanced",
        "Sentence Rearrangement",
    ],
    "Paper 2 - General Awareness": [
        "Static GK Deep Dive",
        "Science & Tech Awareness",
        "Economy & Schemes",
        "Current Affairs Deep Dive",
    ],
    "Paper 2 - Computer Knowledge": [
        "Computer Basics & Generations",
        "Hardware & Software",
        "MS Office",
        "Networking & Internet",
        "Cyber Security & Shortcuts",
    ],
    "Paper 2 - Statistics": [
        "Collection & Presentation of Data",
        "Measures of Central Tendency",
        "Measures of Dispersion",
        "Correlation & Regression",
        "Probability & Distributions",
        "Sampling & Hypothesis Testing",
        "Index Numbers & Time Series",
    ],
    "Paper 2 - Finance & Economics": [
        "Fundamental Principles of Accounting",
        "Financial Accounting",
        "Basic Concepts of Economics",
        "Indian Economy",
        "Finance Commission & Budget Basics",
    ],
}


def run() -> None:
    db = SessionLocal()
    try:
        exam = db.query(Exam).filter(Exam.code == EXAM_CODE).first()
        if not exam:
            exam = Exam(
                code=EXAM_CODE,
                name=EXAM_NAME,
                description=EXAM_DESCRIPTION,
                is_live=True,
            )
            db.add(exam)
            db.flush()
        else:
            exam.name = EXAM_NAME
            exam.description = EXAM_DESCRIPTION
            exam.is_live = True

        subjects_by_name: dict[str, Subject] = {}
        for index, subject_name in enumerate(SSC_CGL_SUBJECTS, start=1):
            subject = db.query(Subject).filter(Subject.exam_id == exam.id, Subject.name == subject_name).first()
            if not subject:
                paper = "Paper 1 (Tier-I)" if subject_name.startswith("Paper 1") else "Paper 2 (Tier-II)"
                subject = Subject(
                    exam_id=exam.id,
                    name=subject_name,
                    description=f"SSC CGL {paper} — {subject_name.split(' - ', 1)[-1]}",
                    order=index,
                )
                db.add(subject)
                db.flush()
            else:
                subject.order = index
            subjects_by_name[subject_name] = subject

        for subject_name, topic_names in SUBJECT_TOPICS.items():
            subject = subjects_by_name[subject_name]
            for index, topic_name in enumerate(topic_names, start=1):
                topic = db.query(Topic).filter(Topic.subject_id == subject.id, Topic.name == topic_name).first()
                if not topic:
                    topic = Topic(subject_id=subject.id, name=topic_name, order=index)
                    db.add(topic)
                else:
                    topic.order = index

        db.commit()
        print(f"SSC CGL catalogue seed complete ({len(SSC_CGL_SUBJECTS)} subjects)")
    finally:
        db.close()


if __name__ == "__main__":
    import sys
    from pathlib import Path

    ROOT = Path(__file__).resolve().parents[1]
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    run()

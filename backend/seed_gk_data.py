"""Seed shared cross-exam General Knowledge catalogue (exam.code = gk)."""

from __future__ import annotations

from app.core.database import SessionLocal
from app.shared.models import Exam, Subject, Topic

GK_SUBJECTS: list[tuple[str, str]] = [
    ("Rajasthan GK", "State-specific history, geography, polity, economy & culture"),
    ("India GK", "National static GK — polity facts, geography, culture, schemes"),
    ("World GK", "World geography, organisations, reports & IR basics"),
    ("Static Misc GK", "Awards, books, sports, days, firsts & superlatives"),
]

SUBJECT_TOPICS: dict[str, list[str]] = {
    "Rajasthan GK": [
        "Prehistoric & Sources of History",
        "Major Dynasties & Administration",
        "Freedom Prajamandal & Integration",
        "Art Architecture Forts & Monuments",
        "Folk Arts Music Dance & Handicrafts",
        "Language Literature & Dialects",
        "Fairs Festivals Customs & Folk Deities",
        "Physiography Aravalli Thar & Plateaus",
        "Climate & Rainfall",
        "Rivers Lakes & Irrigation",
        "Soils Vegetation Biodiversity & Wildlife",
        "Minerals & Industries",
        "Agriculture & Livestock",
        "Population Tribes Urbanization & Tourism",
        "Political & Administrative System",
        "Panchayati Raj & ULBs",
        "State Commissions & Bodies",
        "Economy Budget Schemes & Infrastructure",
        "Rajasthan Current Snapshot",
    ],
    "India GK": [
        "Constitution at a Glance",
        "Union & State Organs Fact Sheets",
        "Constitutional & Non-Constitutional Bodies",
        "National Symbols Capitals States & UTs",
        "Census & Demographics",
        "Physical India Mountains Rivers Soils Climate",
        "Resources Crops Industries & Transport",
        "Freedom Struggle Timeline & Personalities",
        "Art & Culture Quick Facts",
        "Economy Snapshot Budget RBI & Schemes",
        "Science Space & Defence Highlights",
        "Environment Parks Biospheres & Ramsar",
    ],
    "World GK": [
        "Continents Oceans & Major Landforms",
        "World Climates & Vegetation",
        "International Organisations HQ & Reports",
        "Straits Canals & Borders",
        "Major Rivers & Mountains",
        "Global Indices & Reports",
        "Contemporary World Hotspots",
    ],
    "Static Misc GK": [
        "Awards & Honours",
        "Books & Authors",
        "Sports",
        "Important Days",
        "Superlatives & Firsts in India",
    ],
}


def run() -> None:
    db = SessionLocal()
    try:
        exam = db.query(Exam).filter(Exam.code == "gk").first()
        if not exam:
            exam = Exam(
                code="gk",
                name="General Knowledge",
                description="Shared GK hub for all competitive exams — Rajasthan, India, World & Misc",
                is_live=True,
            )
            db.add(exam)
            db.flush()
        else:
            exam.name = "General Knowledge"
            exam.description = (
                "Shared GK hub for all competitive exams — Rajasthan, India, World & Misc"
            )
            exam.is_live = True

        subjects_by_name: dict[str, Subject] = {}
        for index, (subject_name, description) in enumerate(GK_SUBJECTS, start=1):
            subject = (
                db.query(Subject)
                .filter(Subject.exam_id == exam.id, Subject.name == subject_name)
                .first()
            )
            if not subject:
                subject = Subject(
                    exam_id=exam.id,
                    name=subject_name,
                    description=description,
                    order=index,
                )
                db.add(subject)
                db.flush()
            else:
                subject.order = index
                subject.description = description
            subjects_by_name[subject_name] = subject

        for subject_name, topic_names in SUBJECT_TOPICS.items():
            subject = subjects_by_name[subject_name]
            for index, topic_name in enumerate(topic_names, start=1):
                topic = (
                    db.query(Topic)
                    .filter(Topic.subject_id == subject.id, Topic.name == topic_name)
                    .first()
                )
                if not topic:
                    db.add(Topic(subject_id=subject.id, name=topic_name, order=index))
                else:
                    topic.order = index

        db.commit()
        print("GK catalogue seed complete (exam.code=gk)")
    finally:
        db.close()


if __name__ == "__main__":
    run()

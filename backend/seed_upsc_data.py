from app.core.database import SessionLocal
from app.shared.models import Exam, Subject, Topic

UPSC_SUBJECTS = [
    "Polity",
    "History",
    "Geography",
    "Economy",
    "Environment",
    "Science & Tech",
    "Current Affairs",
]

SUBJECT_TOPICS: dict[str, list[str]] = {
    "Polity": [
        "Historical Background",
        "Making of Constitution",
        "Salient Features",
        "Preamble",
        "Citizenship",
        "Fundamental Rights",
        "DPSP",
        "Fundamental Duties",
        "Amendment of Constitution",
        "Basic Structure",
        "Parliament",
        "President",
        "Prime Minister",
        "Council of Ministers",
        "Judiciary",
        "Federalism",
        "Emergency Provisions",
        "Constitutional Bodies",
        # Missed earlier vs standard Laxmikanth / Prelims GS map
        "Local Government",
        "State Executive",
        "State Legislature",
        "Centre-State Relations",
        "Elections",
        "Official Language",
        "Non-Constitutional Bodies",
        "Rights Issues and Governance",
    ],
    "History": [
        "Ancient India",
        "Medieval India",
        "Modern India",
        "Art and Culture",
        "World History",
        "Post-Independence India",
    ],
    "Geography": [
        "Physical Geography",
        "Indian Geography",
        "World Geography",
        "Climate and Vegetation",
        "Economic Geography",
        "Oceanography",
        "Population and Settlement",
        "Resources and Agriculture",
    ],
    "Economy": [
        "National Income",
        "Banking and Finance",
        "Fiscal Policy",
        "Monetary Policy",
        "External Sector",
        "Agriculture and Food",
        "Industry and Infrastructure",
        "Inflation and Employment",
        "Inclusive Growth",
        "Budget and Planning",
    ],
    "Environment": [
        "Ecology Basics",
        "Biodiversity",
        "Climate Change",
        "Environmental Acts",
        "Pollution",
        "Conservation and Protected Areas",
        "International Conventions",
    ],
    "Science & Tech": [
        "Physics",
        "Chemistry",
        "Biology",
        "Space and Defence",
        "IT and Innovations",
        "Biotechnology",
        "Health and Diseases",
        "Energy",
    ],
    "Current Affairs": [
        "National",
        "International",
        "Economy",
        "Science and Technology",
        "Environment",
        "Schemes and Governance",
        "Awards Sports and Misc GK",
    ],
}


def run():
    db = SessionLocal()
    try:
        exam = db.query(Exam).filter(Exam.code == "upsc").first()
        if not exam:
            exam = Exam(code="upsc", name="UPSC CSE", description="UPSC Civil Services Examination", is_live=True)
            db.add(exam)
            db.flush()

        subjects_by_name: dict[str, Subject] = {}
        for index, subject_name in enumerate(UPSC_SUBJECTS, start=1):
            subject = db.query(Subject).filter(Subject.exam_id == exam.id, Subject.name == subject_name).first()
            if not subject:
                subject = Subject(
                    exam_id=exam.id,
                    name=subject_name,
                    description=f"{subject_name} practice",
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
        print("UPSC catalogue seed complete")
    finally:
        db.close()


if __name__ == "__main__":
    run()

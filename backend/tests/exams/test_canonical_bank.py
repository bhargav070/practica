"""Shared question rows across exams that explicitly share a canonical topic."""

from uuid import UUID

from app.shared.models import Difficulty, Exam, Option, Question, Subject, Topic

ADMIN = {"X-Admin-Key": "test-admin-api-key"}


def _pair(db, catalogue):
    cgl = catalogue["ssc"]
    cgl_subject = catalogue["ssc_subject"]
    chsl = Exam(code="ssc_chsl", name="SSC CHSL", description="", is_live=True, lifecycle_state="published")
    db.add(chsl)
    db.flush()
    chsl_subject = Subject(exam_id=chsl.id, name="Maths", description="", order=0)
    db.add(chsl_subject)
    db.flush()
    cgl_percent = Topic(subject_id=cgl_subject.id, name="Percentage", order=1)
    chsl_percent = Topic(subject_id=chsl_subject.id, name="Percentages", order=0)
    chsl_algebra = Topic(subject_id=chsl_subject.id, name="Algebra", order=1)
    db.add_all([cgl_percent, chsl_percent, chsl_algebra])
    db.flush()
    shared = Question(
        subject_id=cgl_subject.id,
        topic_id=cgl_percent.id,
        difficulty=Difficulty.medium,
        question_text="A shared percentage stem",
        option_a="10",
        option_b="20",
        option_c="30",
        option_d="40",
        correct_option=Option.A,
        explanation="10",
        tags=[],
        source_type="seed",
        is_active=True,
        quality_state="legacy_approved",
    )
    local = Question(
        subject_id=chsl_subject.id,
        topic_id=chsl_algebra.id,
        difficulty=Difficulty.easy,
        question_text="An algebra stem that stays on CHSL",
        option_a="x",
        option_b="y",
        option_c="z",
        option_d="w",
        correct_option=Option.B,
        explanation="y",
        tags=[],
        source_type="seed",
        is_active=True,
        quality_state="legacy_approved",
    )
    db.add_all([shared, local])
    db.commit()
    return {
        "cgl_percent": cgl_percent,
        "chsl_percent": chsl_percent,
        "chsl_algebra": chsl_algebra,
        "chsl_subject": chsl_subject,
        "shared": shared,
    }


def test_one_question_row_is_reused_and_syllabus_is_filtered(client, premium_user, catalogue, db):
    bank = _pair(db, catalogue)
    before = db.query(Question).count()
    linked = client.post(
        "/api/v1/admin/canonical/link",
        headers=ADMIN,
        json={
            "subject_name": "Quantitative Aptitude",
            "topic_name": "Percentage",
            "subtopic_name": "Basic percentage",
            "topic_ids": [str(bank["cgl_percent"].id), str(bank["chsl_percent"].id)],
            "share_existing": True,
        },
    )
    assert linked.status_code == 200, linked.text
    assert db.query(Question).count() == before

    reused = client.post(
        "/api/v1/tests/create",
        headers=premium_user["headers"],
        json={
            "subject_id": str(bank["chsl_subject"].id),
            "topic_ids": [str(bank["chsl_percent"].id)],
            "num_questions": 1,
        },
    )
    assert reused.status_code == 200, reused.text
    assert reused.json()["questions"][0]["id"] == str(bank["shared"].id)

    other = client.post(
        "/api/v1/tests/create",
        headers=premium_user["headers"],
        json={
            "subject_id": str(bank["chsl_subject"].id),
            "topic_ids": [str(bank["chsl_algebra"].id)],
            "num_questions": 1,
        },
    )
    assert other.status_code == 200, other.text
    assert other.json()["questions"][0]["id"] != str(bank["shared"].id)

    report = client.get("/api/v1/admin/canonical/gaps/ssc_chsl", headers=ADMIN)
    assert report.status_code == 200, report.text
    body = report.json()
    percentage = next(row for row in body["mapped_topics"] if row["topic_name"] == "Percentages")
    assert percentage["gap"] is False
    assert percentage["eligible_questions"] == 1
    assert body["unmapped_topics"][0]["topic_name"] == "Algebra"
    assert body["generation"] == "not_run"
    assert any(row["gap"] is False and row["name"] == "Basic percentage" for row in body["subtopics"])


def test_unsuitable_eligibility_hides_a_shared_question(client, premium_user, catalogue, db):
    bank = _pair(db, catalogue)
    client.post(
        "/api/v1/admin/canonical/link",
        headers=ADMIN,
        json={
            "subject_name": "Quantitative Aptitude",
            "topic_name": "Percentage",
            "topic_ids": [str(bank["cgl_percent"].id), str(bank["chsl_percent"].id)],
            "share_existing": True,
        },
    )
    blocked = client.post(
        f"/api/v1/admin/questions/{bank['shared'].id}/eligibility",
        headers=ADMIN,
        json={"exam_code": "ssc_chsl", "status": "unsuitable", "difficulty_band": ""},
    )
    assert blocked.status_code == 200, blocked.text
    created = client.post(
        "/api/v1/tests/create",
        headers=premium_user["headers"],
        json={
            "subject_id": str(bank["chsl_subject"].id),
            "topic_ids": [str(bank["chsl_percent"].id)],
            "num_questions": 1,
        },
    )
    assert created.status_code == 400


def test_same_subject_name_does_not_share_without_a_map(client, premium_user, catalogue, db):
    bank = _pair(db, catalogue)
    created = client.post(
        "/api/v1/tests/create",
        headers=premium_user["headers"],
        json={
            "subject_id": str(bank["chsl_subject"].id),
            "topic_ids": [str(bank["chsl_percent"].id)],
            "num_questions": 1,
        },
    )
    assert created.status_code == 400
    assert db.query(Question).filter(Question.id == bank["shared"].id).count() == 1

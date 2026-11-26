"""Deterministic verification is not independent solving, and neither is auto-publish."""

ADMIN = {"X-Admin-Key": "test-admin-api-key"}


def _create(client, catalogue, explanation: str, stem: str):
    subject = catalogue["upsc_subjects"][0]
    topics = client.get(f"/api/v1/subjects/{subject.id}/topics", headers={"X-Admin-Key": "test-admin-api-key"})
    # topics require a student; use the catalogue session directly
    from app.core.database import SessionLocal
    from app.shared.models import Topic

    db = SessionLocal()
    try:
        topic = db.query(Topic).filter(Topic.subject_id == subject.id).first()
        topic_id = str(topic.id)
    finally:
        db.close()
    created = client.post(
        "/api/v1/admin/questions/create",
        headers=ADMIN,
        json={
            "subject_id": str(subject.id),
            "topic_id": topic_id,
            "difficulty": "medium",
            "question_text": stem,
            "option_a": "10",
            "option_b": "20",
            "option_c": "30",
            "option_d": "40",
            "correct_option": "A",
            "explanation": explanation,
        },
    )
    assert created.status_code == 200, created.text
    return created.json()["id"], str(subject.id), topic_id


def test_failed_check_cannot_be_approved_or_served(client, paid_upsc_user, catalogue):
    qid, subject_id, topic_id = _create(client, catalogue, "no", "Is this explanation long enough to pass?")
    verified = client.post(f"/api/v1/admin/questions/{qid}/verify", headers=ADMIN)
    assert verified.status_code == 200, verified.text
    body = verified.json()
    assert body["is_active"] is False
    assert body["quality_state"] == "structurally_valid"
    assert body["verification"]["deterministic_status"] == "fail"
    assert body["verification"]["independent_status"] == "not_run"
    assert body["verification"]["source_status"] == "not_run"
    detail = body["verification"]["independent_detail"].lower()
    assert "not" in detail or "no llm" in detail or "curated" in detail

    rejected = client.post(f"/api/v1/admin/questions/{qid}/approve", headers=ADMIN)
    assert rejected.status_code == 409
    started = client.post(
        "/api/v1/tests/create",
        headers=paid_upsc_user["headers"],
        json={"subject_id": subject_id, "topic_ids": [topic_id], "num_questions": 5},
    )
    assert started.status_code == 200
    assert qid not in {row["id"] for row in started.json()["questions"]}


def test_deterministic_pass_stays_unpublished_until_approval(client, paid_upsc_user, catalogue):
    qid, subject_id, topic_id = _create(
        client,
        catalogue,
        "Ten is correct because the ratio simplifies to one tenth of the whole.",
        "What is one tenth of one hundred?",
    )
    verified = client.post(f"/api/v1/admin/questions/{qid}/verify", headers=ADMIN)
    assert verified.status_code == 200, verified.text
    assert verified.json()["quality_state"] == "deterministically_validated"
    assert verified.json()["is_active"] is False
    assert verified.json()["verification"]["independent_status"] == "not_run"
    assert verified.json()["verification"]["source_status"] == "not_run"
    assert verified.json()["verification"]["code_execution_status"] == "not_applicable"

    hidden = client.post(
        "/api/v1/tests/create",
        headers=paid_upsc_user["headers"],
        json={"subject_id": subject_id, "topic_ids": [topic_id], "num_questions": 5},
    )
    assert qid not in {row["id"] for row in hidden.json()["questions"]}

    approved = client.post(f"/api/v1/admin/questions/{qid}/approve", headers=ADMIN)
    assert approved.status_code == 200, approved.text
    assert approved.json()["quality_state"] == "approved"
    assert approved.json()["verification"]["independent_status"] == "not_run"

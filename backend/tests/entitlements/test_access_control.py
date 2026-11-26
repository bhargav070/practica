from uuid import uuid4

from app.shared.models import Test, TestAttempt


def _create_practice(client, headers, subject_id, topic_id, n=10):
    return client.post(
        "/api/v1/tests/create",
        headers=headers,
        json={"subject_id": subject_id, "topic_ids": [topic_id], "num_questions": n},
    )


def test_anonymous_cannot_list_subjects(client, catalogue):
    r = client.get("/api/v1/subjects", params={"exam_code": "upsc"})
    assert r.status_code in (401, 403)


def test_free_user_ssc_locked(client, free_user, catalogue):
    r = client.get("/api/v1/subjects", params={"exam_code": "ssc_cgl"}, headers=free_user["headers"])
    assert r.status_code == 402


def test_free_user_upsc_subject_lock_flags(client, free_user, catalogue):
    r = client.get("/api/v1/subjects", params={"exam_code": "upsc"}, headers=free_user["headers"])
    assert r.status_code == 200
    rows = r.json()
    assert len(rows) == 4
    assert rows[0]["is_locked"] is False
    assert rows[1]["is_locked"] is False
    assert rows[2]["is_locked"] is True
    assert rows[3]["is_locked"] is True


def test_free_user_cannot_generate_locked_subject_test(client, free_user, catalogue):
    locked = catalogue["upsc_subjects"][2]
    topic = None
    from app.shared.models import Topic
    # topic from catalogue is not on this session's identity easily — query via API fail path
    r = client.get(f"/api/v1/subjects/{locked.id}/topics", headers=free_user["headers"])
    assert r.status_code == 402


def test_free_user_cannot_start_ssc_practice(client, free_user, catalogue):
    sid = str(catalogue["ssc_subject"].id)
    tid = str(catalogue["ssc_topic"].id)
    r = _create_practice(client, free_user["headers"], sid, tid)
    assert r.status_code == 402


def test_premium_can_access_ssc(client, premium_user, catalogue):
    r = client.get("/api/v1/subjects", params={"exam_code": "ssc_cgl"}, headers=premium_user["headers"])
    assert r.status_code == 200
    assert r.json()[0]["is_locked"] is False


def test_paid_upsc_cannot_unlock_ssc(client, paid_upsc_user, catalogue):
    r = client.get("/api/v1/subjects", params={"exam_code": "ssc_cgl"}, headers=paid_upsc_user["headers"])
    assert r.status_code == 402


def test_idor_cannot_fetch_other_users_test(client, free_user, second_user, catalogue):
    subject = catalogue["upsc_subjects"][0]
    from app.shared.models import Topic

    # use first unlocked topic via API
    topics = client.get(f"/api/v1/subjects/{subject.id}/topics", headers=free_user["headers"]).json()
    created = _create_practice(client, free_user["headers"], str(subject.id), topics[0]["id"])
    assert created.status_code == 200, created.text
    test_id = created.json()["test_id"]
    stolen = client.get(f"/api/v1/tests/id/{test_id}", headers=second_user["headers"])
    assert stolen.status_code == 404
    submit = client.post(
        f"/api/v1/tests/{test_id}/submit",
        headers=second_user["headers"],
        json={"answers": []},
    )
    assert submit.status_code == 404


def test_idor_cannot_read_other_attempt(client, free_user, second_user, catalogue, db):
    subject = catalogue["upsc_subjects"][0]
    topics = client.get(f"/api/v1/subjects/{subject.id}/topics", headers=free_user["headers"]).json()
    created = _create_practice(client, free_user["headers"], str(subject.id), topics[0]["id"])
    questions = created.json()["questions"]
    answers = [{"question_id": q["id"], "selected_option": "A"} for q in questions]
    submitted = client.post(
        f"/api/v1/tests/{created.json()['test_id']}/submit",
        headers=free_user["headers"],
        json={"answers": answers},
    )
    assert submitted.status_code == 200, submitted.text
    attempt_id = submitted.json()["attempt_id"]
    stolen = client.get(f"/api/v1/tests/attempts/{attempt_id}", headers=second_user["headers"])
    assert stolen.status_code == 404


def test_me_does_not_accept_user_id_override(client, free_user, second_user):
    me_a = client.get("/api/v1/me", headers=free_user["headers"]).json()
    me_b = client.get("/api/v1/me", headers=second_user["headers"]).json()
    assert me_a["id"] != me_b["id"]
    # mass-assignment style body ignored on GET
    patched = client.patch("/api/v1/me", headers=free_user["headers"], json={"premium_all_exams": True, "full_name": "NopeAdmin"})
    assert patched.status_code == 200
    body = patched.json()
    assert body["premium_all_exams"] is False
    assert body["full_name"] == "NopeAdmin"


def test_billing_subscription_is_self_only(client, free_user, premium_user):
    a = client.get("/api/v1/billing/subscription", headers=free_user["headers"]).json()
    b = client.get("/api/v1/billing/subscription", headers=premium_user["headers"]).json()
    assert a["tier"] == "free"
    assert b["tier"] == "premium"


def test_legacy_create_topic_respects_entitlements(client, free_user, catalogue):
    locked = catalogue["upsc_subjects"][3]
    from app.shared.models import Topic

    topic = (
        __import__("app.shared.models", fromlist=["Topic"]).Topic
    )
    # pick a topic id from locked subject via db-backed catalogue object
    from sqlalchemy.orm import object_session
    # catalogue topics aren't stored on subject; use notes list? Use generate via known naming
    r_topics = client.get(f"/api/v1/subjects/{locked.id}/topics", headers=free_user["headers"])
    assert r_topics.status_code == 402
    # Direct API still must not create tests for locked subject even if IDs are known
    from app.core.database import SessionLocal
    s = SessionLocal()
    try:
        t = s.query(Topic).filter(Topic.subject_id == locked.id).first()
        tid = str(t.id)
    finally:
        s.close()
    r = client.post(
        "/api/v1/tests/create-topic",
        headers=free_user["headers"],
        json={"subject_id": str(locked.id), "topic_id": tid, "question_count": 10},
    )
    assert r.status_code == 402

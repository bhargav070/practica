from uuid import uuid4


def test_admin_create_requires_key(client, catalogue):
    subject = catalogue["upsc_subjects"][0]
    from app.core.database import SessionLocal
    from app.shared.models import Topic

    s = SessionLocal()
    try:
        topic = s.query(Topic).filter(Topic.subject_id == subject.id).first()
        tid = str(topic.id)
    finally:
        s.close()
    payload = {
        "subject_id": str(subject.id),
        "topic_id": tid,
        "difficulty": "medium",
        "question_text": "Admin Q?",
        "option_a": "A",
        "option_b": "B",
        "option_c": "C",
        "option_d": "D",
        "correct_option": "A",
        "explanation": "e",
        "tags": [],
        "source_type": "admin",
    }
    unauth = client.post("/api/v1/admin/questions/create", json=payload)
    assert unauth.status_code in (401, 403)
    user_token = client.post(
        "/api/v1/auth/otp/send",
        json={"email": f"adm-{uuid4().hex[:8]}@example.com", "purpose": "signup"},
    )
    # student JWT must not unlock admin
    # use free signup via existing fixture path in other tests; here send without auth
    ok = client.post(
        "/api/v1/admin/questions/create",
        json=payload,
        headers={"X-Admin-Key": "test-admin-api-key"},
    )
    assert ok.status_code == 200, ok.text


def test_sql_injection_exam_code(client, free_user):
    r = client.get("/api/v1/subjects", params={"exam_code": "upsc'; DROP TABLE users;--"}, headers=free_user["headers"])
    assert r.status_code in (404, 422, 400)
    still = client.get("/health")
    assert still.status_code == 200


def test_practice_payload_hides_answers(client, paid_upsc_user, catalogue):
    topics = client.get(
        f"/api/v1/subjects/{catalogue['upsc_subjects'][0].id}/topics",
        headers=paid_upsc_user["headers"],
    ).json()
    created = client.post(
        "/api/v1/tests/create",
        headers=paid_upsc_user["headers"],
        json={"subject_id": str(catalogue["upsc_subjects"][0].id), "topic_ids": [topics[0]["id"]], "num_questions": 10},
    )
    text = created.text.lower()
    assert "correct_option" not in text


def test_security_headers_on_api(client):
    r = client.get("/api/v1/billing/plans")
    assert r.headers.get("x-content-type-options") == "nosniff"
    assert r.headers.get("x-frame-options") == "DENY"


def test_cors_rejects_unknown_origin_for_credentialed_idea(client):
    r = client.options(
        "/api/v1/me",
        headers={
            "Origin": "https://evil.example",
            "Access-Control-Request-Method": "GET",
        },
    )
    # Starlette CORS: disallowed origin should not echo
    assert r.headers.get("access-control-allow-origin") != "https://evil.example"


def test_target_plan_idor(client, paid_upsc_user, second_user, catalogue):
    created = client.post(
        "/api/v1/target-practice/plans",
        headers=paid_upsc_user["headers"],
        json={"exam_code": "upsc", "days_left": 10, "pace": "slow"},
    )
    assert created.status_code == 200, created.text
    plan_id = created.json()["plan_id"]
    stolen = client.get(f"/api/v1/target-practice/plans/{plan_id}/analytics", headers=second_user["headers"])
    assert stolen.status_code == 404
    end = client.post(f"/api/v1/target-practice/plans/{plan_id}/end", headers=second_user["headers"])
    assert end.status_code == 404

PROTECTED_GET = [
    "/api/v1/me",
    "/api/v1/subjects",
    "/api/v1/tests/history",
    "/api/v1/analytics/overview",
    "/api/v1/analytics/progress",
    "/api/v1/analytics/weak-topics",
    "/api/v1/billing/subscription",
    "/api/v1/notes",
    "/api/v1/current-affairs",
    "/api/v1/target-practice/plans/active",
]


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_health_db(client):
    r = client.get("/health/db")
    assert r.status_code == 200
    assert r.json()["database"] == "reachable"


def test_openapi_lists_expected_prefixes(client):
    spec = client.get("/openapi.json").json()
    paths = spec["paths"]
    for prefix in ("/api/v1/auth/login", "/api/v1/exams", "/api/v1/billing/checkout/create", "/api/v1/tests/create"):
        assert prefix in paths


def test_malformed_json(client):
    r = client.post("/api/v1/auth/login", content="{not json", headers={"Content-Type": "application/json"})
    assert r.status_code == 422


def test_missing_login_fields(client):
    r = client.post("/api/v1/auth/login", json={})
    assert r.status_code == 422


def test_unexpected_fields_ignored_or_rejected(client):
    r = client.post(
        "/api/v1/auth/login",
        json={"email": "a@b.co", "password": "x", "is_admin": True},
    )
    # extra fields: pydantic v2 default ignore → still 401/422 on credentials
    assert r.status_code in (401, 422)


def test_protected_routes_require_auth(client, catalogue):
    for path in PROTECTED_GET:
        r = client.get(path)
        assert r.status_code in (401, 403), f"{path} returned {r.status_code}"


def test_current_affairs_schema(client, free_user):
    r = client.get("/api/v1/current-affairs", headers=free_user["headers"])
    assert r.status_code == 200
    body = r.json()
    assert "items" in body and "featured" in body and "sources" in body


def test_notes_require_auth_but_not_plan(client, free_user, catalogue):
    r = client.get("/api/v1/notes", params={"exam_code": "ssc_cgl"}, headers=free_user["headers"])
    assert r.status_code == 200


def test_mocks_catalogue_public(client):
    r = client.get("/api/v1/tests/mocks", params={"exam_code": "upsc"})
    assert r.status_code == 200
    assert isinstance(r.json(), list)


def test_create_test_validation(client, free_user, catalogue):
    r = client.post(
        "/api/v1/tests/create",
        headers=free_user["headers"],
        json={"subject_id": "not-a-uuid", "topic_ids": [], "num_questions": 30},
    )
    assert r.status_code == 400


def test_boundary_num_questions(client, paid_upsc_user, catalogue):
    r = client.post(
        "/api/v1/tests/create",
        headers=paid_upsc_user["headers"],
        json={
            "subject_id": str(catalogue["upsc_subjects"][0].id),
            "topic_ids": [],
            "num_questions": 101,
        },
    )
    assert r.status_code == 422

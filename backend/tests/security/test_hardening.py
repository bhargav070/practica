from uuid import uuid4


def test_legacy_catalogue_requires_auth(client, catalogue):
    assert client.get("/api/v1/legacy/exams").status_code in (401, 403)
    assert client.get("/api/v1/legacy/subjects").status_code in (401, 403)


def test_legacy_catalogue_ok_when_logged_in(client, free_user, catalogue):
    r = client.get("/api/v1/legacy/exams", headers=free_user["headers"])
    assert r.status_code == 200
    assert isinstance(r.json(), list)


def test_rate_limit_login(client, monkeypatch, catalogue):
    from app.core import rate_limit as rl

    monkeypatch.setattr(rl.settings, "rate_limit_enabled", True)
    monkeypatch.setattr(rl, "_allow_redis", lambda *a, **k: None)
    hits = []
    for _ in range(12):
        hits.append(
            client.post("/api/v1/auth/login", json={"email": "a@example.com", "password": "WrongPass1!"}).status_code
        )
    assert 429 in hits


def test_otp_debug_hidden_in_production(client, monkeypatch):
    from app.auth import router as auth_router
    from app.auth import email_otp as otp_mod

    class _DummyRedis:
        def setex(self, *args, **kwargs):
            return True

    monkeypatch.setattr(auth_router.settings, "environment", "production")
    monkeypatch.setattr(otp_mod.settings, "environment", "production")
    monkeypatch.setattr(otp_mod, "_redis", lambda: _DummyRedis())
    email = f"prod-otp-hide-{uuid4().hex[:8]}@example.com"
    r = client.post("/api/v1/auth/otp/send", json={"email": email, "purpose": "signup"})
    assert r.status_code == 200, r.text
    assert r.json().get("debug_otp") in (None, "")


def test_mock_confirm_forbidden_in_production(client, free_user, monkeypatch):
    from app.billing import router as billing_router

    created = client.post(
        "/api/v1/billing/checkout/create",
        headers=free_user["headers"],
        json={"purpose": "purchase", "sku": "exam_all"},
    )
    assert created.status_code == 200
    monkeypatch.setattr(billing_router.settings, "environment", "production")
    r = client.post("/api/v1/billing/checkout/mock-confirm", json={"checkout_id": created.json()["checkout_id"]})
    assert r.status_code == 403


def test_admin_fails_closed_without_key(client, monkeypatch, catalogue):
    from app.admin import router as admin_router

    monkeypatch.setattr(admin_router.settings, "admin_api_key", "")
    r = client.post(
        "/api/v1/admin/questions/create",
        json={
            "subject_id": str(catalogue["upsc_subjects"][0].id),
            "topic_id": str(catalogue["upsc_subjects"][0].id),
            "difficulty": "medium",
            "question_text": "x?",
            "option_a": "A",
            "option_b": "B",
            "option_c": "C",
            "option_d": "D",
            "correct_option": "A",
            "explanation": "e",
            "tags": [],
            "source_type": "admin",
        },
        headers={"X-Admin-Key": "anything"},
    )
    assert r.status_code in (401, 403)

"""Readiness includes the database and Redis, and each request gets an id."""

import json
import logging

from fastapi.testclient import TestClient


def test_ready_reports_database_redis_and_no_queue(client: TestClient):
    response = client.get("/health/ready")
    assert response.status_code == 200, response.text
    body = response.json()
    assert body["database"] == "reachable"
    assert body["redis"] in {"reachable", "unreachable"}
    assert body["queue"] == {"configured": False, "depth": None}
    assert response.headers["x-request-id"]


def test_request_log_is_one_json_line(client: TestClient, caplog):
    with caplog.at_level(logging.INFO, logger="practica.access"):
        response = client.get("/health", headers={"X-Request-ID": "ready-check-1"})
    assert response.headers["x-request-id"] == "ready-check-1"
    records = [json.loads(item.message) for item in caplog.records if item.name == "practica.access"]
    match = next(row for row in records if row["path"] == "/health")
    assert match["request_id"] == "ready-check-1"
    assert match["method"] == "GET"
    assert match["status"] == 200
    assert "duration_ms" in match

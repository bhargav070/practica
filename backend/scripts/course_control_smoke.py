"""Draft, publish, and disable one throwaway course on a running API.

Does not change UPSC or SSC CGL. Archives the throwaway course when finished.

    python scripts/course_control_smoke.py --host http://127.0.0.1:8000
"""

from __future__ import annotations

import argparse
import sys
import uuid

import httpx
from sqlalchemy import create_engine, text


CODE = "launch_drill"


def _need(response: httpx.Response, label: str, status: int) -> dict | list:
    if response.status_code != status:
        print(f"{label} expected {status} got {response.status_code}: {response.text[:400]}", file=sys.stderr)
        raise SystemExit(1)
    if not response.content:
        return {}
    return response.json()


def _seed_one_question(database_url: str, exam_id: str) -> str:
    engine = create_engine(database_url)
    subject_id = str(uuid.uuid4())
    topic_id = str(uuid.uuid4())
    question_id = str(uuid.uuid4())
    try:
        with engine.begin() as conn:
            conn.execute(
                text(
                    """
                    INSERT INTO subjects (id, exam_id, name, description, "order", created_at)
                    VALUES (:id, :exam_id, 'Launch drill', '', 0, NOW())
                    """
                ),
                {"id": subject_id, "exam_id": exam_id},
            )
            conn.execute(
                text(
                    """
                    INSERT INTO topics (id, subject_id, name, "order", created_at)
                    VALUES (:id, :subject_id, 'One item', 0, NOW())
                    """
                ),
                {"id": topic_id, "subject_id": subject_id},
            )
            conn.execute(
                text(
                    """
                    INSERT INTO questions (
                        id, subject_id, topic_id, difficulty, question_text,
                        option_a, option_b, option_c, option_d, correct_option, explanation,
                        tags, source_type, is_active, quality_state, withdrawn, version_no, created_at
                    )
                    VALUES (
                        :id, :subject_id, :topic_id, 'easy', 'Launch drill question',
                        'One', 'Two', 'Three', 'Four', 'A', 'The first option is the keyed answer for this drill.',
                        '[]', 'drill', true, 'legacy_approved', false, 1, NOW()
                    )
                    """
                ),
                {"id": question_id, "subject_id": subject_id, "topic_id": topic_id},
            )
    finally:
        engine.dispose()
    return subject_id


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="http://127.0.0.1:8000")
    parser.add_argument("--admin-key", default="local-dev-admin-key")
    parser.add_argument("--email", default="demo@practica.app")
    parser.add_argument("--password", default="Demo@12345")
    parser.add_argument(
        "--database-url",
        default="postgresql+psycopg2://postgres:postgres@localhost:5432/upsc_practice_ai",
    )
    args = parser.parse_args()
    admin = {"X-Admin-Key": args.admin_key}
    with httpx.Client(base_url=args.host, timeout=30.0) as client:
        login = _need(
            client.post("/api/v1/auth/login", json={"email": args.email, "password": args.password}),
            "login",
            200,
        )
        student = {"Authorization": f"Bearer {login['access_token']}"}
        create = client.post(
            "/api/v1/admin/courses",
            headers=admin,
            json={"code": CODE, "name": "Launch drill", "description": "Temporary course for the launch check"},
        )
        if create.status_code == 409:
            courses = _need(client.get("/api/v1/admin/courses", headers=admin), "admin courses", 200)
            created = next((row for row in courses if row.get("code") == CODE), None)
            if not created:
                print(create.text[:400], file=sys.stderr)
                raise SystemExit(1)
        else:
            created = _need(create, "create draft", 200)
        state = created.get("lifecycle_state")
        if state == "draft":
            listing = _need(client.get("/api/v1/exams", headers=student), "public list", 200)
            if any(row.get("code") == CODE for row in listing):
                print("Draft course was visible", file=sys.stderr)
                raise SystemExit(1)
            published = _need(client.post(f"/api/v1/admin/courses/{CODE}/publish", headers=admin), "publish", 200)
            if not published.get("is_live"):
                print(published, file=sys.stderr)
                raise SystemExit(1)
        elif state != "published":
            print(f"{CODE} is {state}; expected draft or published", file=sys.stderr)
            raise SystemExit(1)
        listing = _need(client.get("/api/v1/exams", headers=student), "public list after publish", 200)
        row = next((item for item in listing if item.get("code") == CODE), None)
        if not row or not row.get("sessions_open"):
            print("Published course was not open", file=sys.stderr)
            raise SystemExit(1)
        subject_id = _seed_one_question(args.database_url, created["id"])
        started = _need(
            client.post(
                "/api/v1/tests/create",
                headers=student,
                json={"subject_id": subject_id, "topic_ids": [], "num_questions": 1},
            ),
            "start while published",
            200,
        )
        _need(client.post(f"/api/v1/admin/courses/{CODE}/disable", headers=admin), "disable", 200)
        blocked = client.post(
            "/api/v1/tests/create",
            headers=student,
            json={"subject_id": subject_id, "topic_ids": [], "num_questions": 1},
        )
        if blocked.status_code != 409:
            print(f"disable did not block a new test: {blocked.status_code} {blocked.text[:300]}", file=sys.stderr)
            raise SystemExit(1)
        question_id = started["questions"][0]["id"]
        submitted = _need(
            client.post(
                f"/api/v1/tests/{started['test_id']}/submit",
                headers=student,
                json={"answers": [{"question_id": question_id, "selected_option": "A"}]},
            ),
            "submit in-flight",
            200,
        )
        if not submitted.get("attempt_id"):
            print("in-flight submit was not stored", file=sys.stderr)
            raise SystemExit(1)
        _need(client.post(f"/api/v1/admin/courses/{CODE}/archive", headers=admin), "archive", 200)
        listing = _need(client.get("/api/v1/exams", headers=student), "public list after archive", 200)
        if any(item.get("code") == CODE for item in listing):
            print("Archived course was still visible", file=sys.stderr)
            raise SystemExit(1)
    print(f"{CODE} stayed hidden as a draft, blocked new tests when disabled, and the in-flight attempt was stored.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

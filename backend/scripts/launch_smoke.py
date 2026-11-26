"""Student smoke path against a running API. Does not change course lifecycle.

    python scripts/launch_smoke.py --host http://127.0.0.1:8000
"""

from __future__ import annotations

import argparse
import sys

import httpx


def _check(response: httpx.Response, label: str) -> dict | list:
    if response.status_code >= 400:
        print(f"{label} failed {response.status_code}: {response.text[:300]}", file=sys.stderr)
        raise SystemExit(1)
    return response.json()


def _practice(client: httpx.Client, headers: dict, exam_code: str) -> None:
    subjects = _check(client.get("/api/v1/subjects", params={"exam_code": exam_code}, headers=headers), f"{exam_code} subjects")
    if not subjects:
        print(f"{exam_code} has no subjects", file=sys.stderr)
        raise SystemExit(1)
    subject_id = subjects[0]["id"]
    created = _check(
        client.post(
            "/api/v1/tests/create",
            headers=headers,
            json={"subject_id": subject_id, "topic_ids": [], "num_questions": 3},
        ),
        f"{exam_code} create",
    )
    test_id = created["test_id"]
    questions = created["questions"]
    if len(questions) != 3 or any("correct_option" in row for row in questions):
        print(f"{exam_code} question payload is wrong", file=sys.stderr)
        raise SystemExit(1)
    submitted = _check(
        client.post(
            f"/api/v1/tests/{test_id}/submit",
            headers=headers,
            json={"answers": [{"question_id": row["id"], "selected_option": "A"} for row in questions]},
        ),
        f"{exam_code} submit",
    )
    attempt_id = submitted.get("attempt_id")
    if not attempt_id or "score" not in submitted:
        print(f"{exam_code} submit did not store a result", file=sys.stderr)
        raise SystemExit(1)
    stored = _check(client.get(f"/api/v1/tests/attempts/{attempt_id}", headers=headers), f"{exam_code} result")
    if stored.get("attempt_id") != attempt_id:
        print(f"{exam_code} stored result does not match", file=sys.stderr)
        raise SystemExit(1)
    print(f"{exam_code} test {test_id} attempt {attempt_id} score={stored.get('score')}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="http://127.0.0.1:8000")
    parser.add_argument("--email", default="demo@practica.app")
    parser.add_argument("--password", default="Demo@12345")
    args = parser.parse_args()
    with httpx.Client(base_url=args.host, timeout=60.0) as client:
        ready = _check(client.get("/health/ready"), "ready")
        if ready.get("status") != "ok":
            print(f"readiness is {ready}", file=sys.stderr)
            raise SystemExit(1)
        login = _check(
            client.post("/api/v1/auth/login", json={"email": args.email, "password": args.password}),
            "login",
        )
        headers = {"Authorization": f"Bearer {login['access_token']}"}
        exams = _check(client.get("/api/v1/exams", headers=headers), "exams")
        by_code = {row["code"]: row for row in exams}
        for code in ("upsc", "ssc_cgl"):
            row = by_code.get(code)
            if not row or not row.get("sessions_open"):
                print(f"{code} is missing or not open: {row}", file=sys.stderr)
                raise SystemExit(1)
            _practice(client, headers, code)
    print("Smoke passed for UPSC and SSC CGL.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""
Standalone backend smoke tester for UPSC Practice AI.

Usage examples:
  python scripts/test_backend_service.py
  python scripts/test_backend_service.py --base-url http://localhost:8000
  python scripts/test_backend_service.py --token <ACCESS_TOKEN>
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request


def call_api(method: str, url: str, token: str | None = None, payload: dict | None = None) -> tuple[int, dict | list | str]:
    body = None
    headers = {"Accept": "application/json"}
    if payload is not None:
        body = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    if token:
        headers["Authorization"] = f"Bearer {token}"

    request = urllib.request.Request(url=url, method=method, data=body, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            raw = response.read().decode("utf-8")
            return response.status, json.loads(raw) if raw else {}
    except urllib.error.HTTPError as error:
        raw = error.read().decode("utf-8")
        try:
            payload = json.loads(raw) if raw else {}
        except json.JSONDecodeError:
            payload = raw
        return error.code, payload
    except urllib.error.URLError as error:
        return 0, str(error)


def print_result(name: str, status_code: int, payload: dict | list | str):
    print(f"\n[{name}] status={status_code}")
    if isinstance(payload, (dict, list)):
        print(json.dumps(payload, indent=2))
    else:
        print(payload)


def main():
    parser = argparse.ArgumentParser(description="Standalone backend service tester")
    parser.add_argument("--base-url", default="http://localhost:8000", help="Backend host URL")
    parser.add_argument("--token", default=None, help="Optional JWT token for protected routes")
    args = parser.parse_args()

    api_base = f"{args.base_url.rstrip('/')}/api/v1"
    any_failure = False

    status, payload = call_api("GET", f"{args.base_url.rstrip('/')}/health")
    print_result("health", status, payload)
    any_failure = any_failure or status != 200

    status, payload = call_api("GET", f"{args.base_url.rstrip('/')}/health/db")
    print_result("health_db", status, payload)
    any_failure = any_failure or status not in {200, 503}

    status, payload = call_api("GET", f"{api_base}/subjects?exam_code=upsc")
    print_result("subjects", status, payload)
    if status == 200 and isinstance(payload, list) and payload:
        subject_id = payload[0]["id"]
        topics_status, topics_payload = call_api("GET", f"{api_base}/subjects/{subject_id}/topics")
        print_result("topics_by_subject", topics_status, topics_payload)
        any_failure = any_failure or topics_status not in {200, 404}
    elif status == 503:
        print("\nDatabase unavailable. Start PostgreSQL, apply migration, seed data, then re-run.")
    else:
        any_failure = True

    if args.token and status == 200 and isinstance(payload, list) and payload:
        subject_id = payload[0]["id"]
        test_status, test_payload = call_api(
            "POST",
            f"{api_base}/tests/create",
            token=args.token,
            payload={"subject_id": subject_id, "topic_ids": [], "num_questions": 10},
        )
        print_result("create_test", test_status, test_payload)
        any_failure = any_failure or test_status not in {200, 400, 401, 503}
    elif not args.token:
        print("\nSkipping /tests/create check (no token provided).")

    if any_failure:
        print("\nBackend smoke test completed with failures.")
        sys.exit(1)

    print("\nBackend smoke test completed successfully.")


if __name__ == "__main__":
    main()

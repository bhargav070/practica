"""Measure mixed-API latency locally. Does not hit Razorpay or Google.

Usage (from backend/, with API running on :8000 and demo user seeded):

    python scripts/perf_measure.py --host http://127.0.0.1:8000 --users 10,25,50 --duration 15

Writes JSON to stdout and optionally --out path.
"""

from __future__ import annotations

import argparse
import json
import statistics
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone

import httpx


JOURNEY = [
    ("GET", "/health"),
    ("GET", "/api/v1/exams"),
    ("GET", "/api/v1/subjects?exam_code=upsc"),
    ("GET", "/api/v1/me"),
    ("GET", "/api/v1/analytics/overview"),
    ("GET", "/api/v1/current-affairs"),
    ("GET", "/api/v1/billing/subscription"),
]


def percentile(values: list[float], p: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    k = (len(ordered) - 1) * p
    f = int(k)
    c = min(f + 1, len(ordered) - 1)
    if f == c:
        return ordered[f]
    return ordered[f] + (ordered[c] - ordered[f]) * (k - f)


def worker(host: str, token: str, seconds: float) -> list[tuple[str, float, int]]:
    headers = {"Authorization": f"Bearer {token}"}
    rows: list[tuple[str, float, int]] = []
    deadline = time.perf_counter() + seconds
    with httpx.Client(base_url=host, timeout=10.0) as client:
        while time.perf_counter() < deadline:
            for method, path in JOURNEY:
                t0 = time.perf_counter()
                try:
                    resp = client.request(method, path, headers=headers)
                    status = resp.status_code
                except httpx.HTTPError:
                    status = 0
                rows.append((path, (time.perf_counter() - t0) * 1000, status))
    return rows


def login(host: str, email: str, password: str) -> str:
    with httpx.Client(base_url=host, timeout=30.0) as client:
        resp = client.post("/api/v1/auth/login", json={"email": email, "password": password})
        resp.raise_for_status()
        return resp.json()["access_token"]


def run_level(host: str, token: str, users: int, duration: float) -> dict:
    t0 = time.perf_counter()
    samples: list[tuple[str, float, int]] = []
    with ThreadPoolExecutor(max_workers=users) as pool:
        futs = [pool.submit(worker, host, token, duration) for _ in range(users)]
        for fut in as_completed(futs):
            samples.extend(fut.result())
    elapsed = time.perf_counter() - t0
    latencies = [ms for _, ms, status in samples if status]
    errors = sum(1 for _, _, status in samples if status == 0 or status >= 400)
    timeouts = sum(1 for _, _, status in samples if status == 0)
    total = len(samples) or 1
    by_path: dict[str, list[float]] = {}
    for path, ms, status in samples:
        if status:
            by_path.setdefault(path.split("?", 1)[0], []).append(ms)
    return {
        "concurrent_users": users,
        "duration_sec": round(elapsed, 2),
        "requests": len(samples),
        "requests_per_sec": round(len(samples) / elapsed, 2) if elapsed else 0,
        "p50_ms": round(percentile(latencies, 0.50), 2),
        "p95_ms": round(percentile(latencies, 0.95), 2),
        "p99_ms": round(percentile(latencies, 0.99), 2),
        "error_rate_pct": round(100.0 * errors / total, 3),
        "timeout_rate_pct": round(100.0 * timeouts / total, 3),
        "mean_ms": round(statistics.mean(latencies), 2) if latencies else None,
        "paths": {
            path: {"p50_ms": round(percentile(vals, 0.50), 1), "p95_ms": round(percentile(vals, 0.95), 1), "n": len(vals)}
            for path, vals in sorted(by_path.items())
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="http://127.0.0.1:8000")
    parser.add_argument("--users", default="10,25,50")
    parser.add_argument("--duration", type=float, default=15)
    parser.add_argument("--email", default="demo@practica.app")
    parser.add_argument("--password", default="Demo@12345")
    parser.add_argument("--out", default="")
    args = parser.parse_args()
    token = login(args.host, args.email, args.password)
    results = []
    for raw in args.users.split(","):
        n = int(raw.strip())
        level = run_level(args.host, token, n, args.duration)
        results.append(level)
        print(
            f"users={level['concurrent_users']} rps={level['requests_per_sec']} "
            f"p95={level['p95_ms']} errors={level['error_rate_pct']}",
            flush=True,
        )
    payload = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "host": args.host,
        "journey": [p for _, p in JOURNEY],
        "levels": results,
    }
    text = json.dumps(payload, indent=2)
    print(text)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()

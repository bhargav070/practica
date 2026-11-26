"""Mixed-workload Locust scenarios for Practica.

Run against a dedicated environment (never production payments):

    locust -f locustfile.py --headless -u 10 -r 2 -t 30s --host http://127.0.0.1:8000

Environment:
    LOADTEST_EMAIL / LOADTEST_PASSWORD  (defaults to demo account)
"""

from __future__ import annotations

import os
import random

from locust import HttpUser, between, task

EMAIL = os.environ.get("LOADTEST_EMAIL", "demo@practica.app")
PASSWORD = os.environ.get("LOADTEST_PASSWORD", "Demo@12345")


class StudentUser(HttpUser):
    wait_time = between(0.5, 2.0)

    def on_start(self):
        self.token = None
        with self.client.post(
            "/api/v1/auth/login",
            json={"email": EMAIL, "password": PASSWORD},
            name="POST /auth/login",
            catch_response=True,
        ) as resp:
            if resp.status_code == 200:
                self.token = resp.json().get("access_token")
            else:
                resp.failure(f"login {resp.status_code}")
        self.headers = {"Authorization": f"Bearer {self.token}"} if self.token else {}

    @task(4)
    def health(self):
        self.client.get("/health", name="GET /health")

    @task(5)
    def exams(self):
        self.client.get("/api/v1/exams", headers=self.headers, name="GET /exams")

    @task(5)
    def subjects(self):
        self.client.get("/api/v1/subjects", params={"exam_code": "upsc"}, headers=self.headers, name="GET /subjects")

    @task(3)
    def me(self):
        self.client.get("/api/v1/me", headers=self.headers, name="GET /me")

    @task(2)
    def analytics(self):
        self.client.get("/api/v1/analytics/overview", headers=self.headers, name="GET /analytics/overview")

    @task(2)
    def current_affairs(self):
        self.client.get("/api/v1/current-affairs", headers=self.headers, name="GET /current-affairs")

    @task(2)
    def notes(self):
        self.client.get("/api/v1/notes", params={"exam_code": "upsc"}, headers=self.headers, name="GET /notes")

    @task(1)
    def mocks(self):
        self.client.get("/api/v1/tests/mocks", params={"exam_code": random.choice(["upsc", "ssc_cgl"])}, name="GET /tests/mocks")

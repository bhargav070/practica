"""Test environment bootstrap.

Must set process environment *before* importing the FastAPI app so the
SQLAlchemy engine, JWT secret, and payment provider bind to the isolated
`practica_test` database — never the developer/production database.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path
from uuid import uuid4

# ---------------------------------------------------------------------------
# Isolate from backend/.env before any app import
# ---------------------------------------------------------------------------
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

TEST_DB_NAME = os.environ.get("PRACTICA_TEST_DB", "practica_test")
TEST_DB_ADMIN = os.environ.get(
    "PRACTICA_TEST_ADMIN_URL",
    "postgresql+psycopg2://postgres:postgres@localhost:5432/postgres",
)
TEST_DATABASE_URL = os.environ.get(
    "PRACTICA_TEST_DATABASE_URL",
    f"postgresql+psycopg2://postgres:postgres@localhost:5432/{TEST_DB_NAME}",
)

_TEST_ENV = {
    "DATABASE_URL": TEST_DATABASE_URL,
    "AUTO_CREATE_TABLES": "1",
    "ENVIRONMENT": "test",
    "PAYMENT_PROVIDER": "mock",
    "JWT_SECRET_KEY": "practica-test-jwt-secret-not-for-production",
    "EMAIL_PROVIDER": "console",
    "GOOGLE_OAUTH_CLIENT_ID": "test-google-client-id.apps.googleusercontent.com",
    "GOOGLE_OAUTH_CLIENT_SECRET": "test-google-client-secret",
    "RAZORPAY_KEY_ID": "",
    "RAZORPAY_KEY_SECRET": "",
    "RAZORPAY_WEBHOOK_SECRET": "whsec_test_practica",
    "ADMIN_API_KEY": "test-admin-api-key",
    "CORS_ORIGINS": '["http://localhost:8080","http://127.0.0.1:8080"]',
    "FREE_TIER_EXAM_CODES": "upsc,gk",
    "DEV_BYPASS_ENTITLEMENTS": "false",
    "RATE_LIMIT_ENABLED": "false",
    "REDIS_URL": os.environ.get("REDIS_URL", "redis://localhost:6379/15"),
}
for key, value in _TEST_ENV.items():
    os.environ[key] = value


def _ensure_database(admin_url: str, db_name: str) -> None:
    from sqlalchemy import create_engine, text

    engine = create_engine(admin_url, isolation_level="AUTOCOMMIT")
    with engine.connect() as conn:
        exists = conn.execute(
            text("SELECT 1 FROM pg_database WHERE datname = :n"),
            {"n": db_name},
        ).scalar()
        if not exists:
            conn.execute(text(f'CREATE DATABASE "{db_name}"'))
    engine.dispose()


_ensure_database(TEST_DB_ADMIN, TEST_DB_NAME)

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402
from sqlalchemy.orm import Session  # noqa: E402

from app.core.database import Base, SessionLocal, engine, get_db  # noqa: E402
from app.core.entitlements import grant_exam_id  # noqa: E402
from app.core.security import hash_password  # noqa: E402
from app.main import app  # noqa: E402
from app.shared.models import (  # noqa: E402
    Difficulty,
    Exam,
    Option,
    Question,
    Subject,
    Topic,
    TopicNote,
    User,
)


@pytest.fixture(scope="session", autouse=True)
def _create_schema():
    Base.metadata.create_all(bind=engine)
    yield


@pytest.fixture
def db() -> Session:
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture(autouse=True)
def _truncate(db: Session):
    """Wipe application tables between tests. Does not drop the database."""
    yield
    db.rollback()
    for table in reversed(Base.metadata.sorted_tables):
        db.execute(table.delete())
    db.commit()


@pytest.fixture
def client(db: Session):
    def _override():
        try:
            yield db
        finally:
            pass

    app.dependency_overrides[get_db] = _override
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


# ---------------------------------------------------------------------------
# Catalogue factory
# ---------------------------------------------------------------------------
def _q(subject_id, topic_id, n: int, correct: str = "A") -> Question:
    return Question(
        subject_id=subject_id,
        topic_id=topic_id,
        difficulty=Difficulty.medium,
        question_text=f"Q{n} stem?",
        option_a="A-right" if correct == "A" else "A",
        option_b="B-right" if correct == "B" else "B",
        option_c="C",
        option_d="D",
        correct_option=Option(correct),
        explanation=f"Because {correct}",
        tags=["seed"],
        source_type="seed",
        is_active=True,
    )


@pytest.fixture
def catalogue(db: Session) -> dict:
    """UPSC (free-tier peek), SSC (locked), GK (shared full access)."""
    upsc = Exam(code="upsc", name="UPSC CSE", description="Prelims", is_live=True)
    ssc = Exam(code="ssc_cgl", name="SSC CGL", description="CGL", is_live=True)
    gk = Exam(code="gk", name="General Knowledge", description="GK hub", is_live=True)
    db.add_all([upsc, ssc, gk])
    db.flush()

    upsc_subjects: list[Subject] = []
    for i, name in enumerate(["History", "Polity", "Geography", "Economy"]):
        s = Subject(exam_id=upsc.id, name=name, description=name, order=i)
        db.add(s)
        db.flush()
        upsc_subjects.append(s)
        for t_i in range(5):
            topic = Topic(subject_id=s.id, name=f"{name} Chapter {t_i + 1}", order=t_i)
            db.add(topic)
            db.flush()
            note = TopicNote(
                topic_id=topic.id,
                title=f"{topic.name} notes",
                summary="Summary",
                content_blocks=[{"type": "p", "text": "Body"}],
                reading_time_min=3,
            )
            db.add(note)
            for qn in range(12):
                db.add(_q(s.id, topic.id, qn, correct="A" if qn % 2 == 0 else "B"))

    ssc_sub = Subject(exam_id=ssc.id, name="Quant", description="QA", order=0)
    db.add(ssc_sub)
    db.flush()
    ssc_topic = Topic(subject_id=ssc_sub.id, name="Algebra", order=0)
    db.add(ssc_topic)
    db.flush()
    for qn in range(12):
        db.add(_q(ssc_sub.id, ssc_topic.id, qn))

    gk_sub = Subject(exam_id=gk.id, name="GK Mix", description="mix", order=0)
    db.add(gk_sub)
    db.flush()
    gk_topic = Topic(subject_id=gk_sub.id, name="Facts", order=0)
    db.add(gk_topic)
    db.flush()
    for qn in range(12):
        db.add(_q(gk_sub.id, gk_topic.id, qn))

    db.commit()
    db.refresh(upsc)
    return {
        "upsc": upsc,
        "ssc": ssc,
        "gk": gk,
        "upsc_subjects": upsc_subjects,
        "ssc_subject": ssc_sub,
        "ssc_topic": ssc_topic,
        "gk_subject": gk_sub,
        "gk_topic": gk_topic,
    }


def _signup(client: TestClient, email: str, password: str = "Testpass1!", full_name: str = "Test User") -> dict:
    signup = client.post(
        "/api/v1/auth/signup",
        json={
            "email": email,
            "full_name": full_name,
            "password": password,
        },
    )
    assert signup.status_code == 200, signup.text
    return signup.json()


@pytest.fixture
def free_user(client, catalogue) -> dict:
    tokens = _signup(client, f"free-{uuid4().hex[:10]}@example.com")
    return {"tokens": tokens, "headers": {"Authorization": f"Bearer {tokens['access_token']}"}}


@pytest.fixture
def premium_user(client, db: Session, catalogue) -> dict:
    tokens = _signup(client, f"prem-{uuid4().hex[:10]}@example.com", full_name="Premium User")
    from jose import jwt
    from app.core.config import settings

    sub = jwt.decode(tokens["access_token"], settings.jwt_secret_key, algorithms=[settings.jwt_algorithm])["sub"]
    user = db.query(User).filter(User.id == sub).first()
    user.premium_all_exams = True
    db.add(user)
    db.commit()
    return {"tokens": tokens, "headers": {"Authorization": f"Bearer {tokens['access_token']}"}, "user": user}


@pytest.fixture
def paid_upsc_user(client, db: Session, catalogue) -> dict:
    tokens = _signup(client, f"paid-{uuid4().hex[:10]}@example.com", full_name="Paid User")
    from jose import jwt
    from app.core.config import settings

    sub = jwt.decode(tokens["access_token"], settings.jwt_secret_key, algorithms=[settings.jwt_algorithm])["sub"]
    user = db.query(User).filter(User.id == sub).first()
    grant_exam_id(db, user, catalogue["upsc"].id)
    db.commit()
    return {"tokens": tokens, "headers": {"Authorization": f"Bearer {tokens['access_token']}"}, "user": user}


@pytest.fixture
def second_user(client, catalogue) -> dict:
    tokens = _signup(client, f"other-{uuid4().hex[:10]}@example.com", full_name="User B")
    return {"tokens": tokens, "headers": {"Authorization": f"Bearer {tokens['access_token']}"}}


def auth_header(tokens: dict) -> dict:
    return {"Authorization": f"Bearer {tokens['access_token']}"}

"""Alembic history/heads/upgrade against a dedicated throwaway database.

Never points at the developer `upsc_practice_ai` database.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest
from sqlalchemy import create_engine, text

ROOT = Path(__file__).resolve().parents[2]
ALEMBIC_DB = os.environ.get("PRACTICA_ALEMBIC_TEST_DB", "practica_alembic_test")
ADMIN_URL = os.environ.get(
    "PRACTICA_TEST_ADMIN_URL",
    "postgresql+psycopg2://postgres:postgres@localhost:5432/postgres",
)
ALEMBIC_URL = f"postgresql+psycopg2://postgres:postgres@localhost:5432/{ALEMBIC_DB}"


def _run(args: list[str], env: dict) -> subprocess.CompletedProcess:
    return subprocess.run(
        args,
        cwd=str(ROOT),
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )


@pytest.fixture(scope="module")
def alembic_env():
    engine = create_engine(ADMIN_URL, isolation_level="AUTOCOMMIT")
    with engine.connect() as conn:
        conn.execute(text(f'DROP DATABASE IF EXISTS "{ALEMBIC_DB}" WITH (FORCE)'))
        conn.execute(text(f'CREATE DATABASE "{ALEMBIC_DB}"'))
    engine.dispose()
    env = os.environ.copy()
    env["DATABASE_URL"] = ALEMBIC_URL
    env["AUTO_CREATE_TABLES"] = "0"
    env["ENVIRONMENT"] = "test"
    yield env


def test_alembic_heads(alembic_env):
    proc = _run([sys.executable, "-m", "alembic", "heads"], alembic_env)
    assert proc.returncode == 0, proc.stderr
    assert "20261104_0011" in proc.stdout
    assert proc.stdout.count("(head)") == 1


def test_alembic_history_includes_baseline_and_password_hash(alembic_env):
    proc = _run([sys.executable, "-m", "alembic", "history"], alembic_env)
    assert proc.returncode == 0, proc.stderr
    assert "20260914_0000" in proc.stdout
    assert "20260913_0006" in proc.stdout


def test_alembic_upgrade_head_on_empty_database(alembic_env):
    up = _run([sys.executable, "-m", "alembic", "upgrade", "head"], alembic_env)
    assert up.returncode == 0, up.stdout + up.stderr
    cur = _run([sys.executable, "-m", "alembic", "current"], alembic_env)
    assert cur.returncode == 0, cur.stderr
    assert "20261104_0011" in cur.stdout

    engine = create_engine(ALEMBIC_URL)
    with engine.connect() as conn:
        tables = {row[0] for row in conn.execute(text("SELECT tablename FROM pg_tables WHERE schemaname='public'"))}
        nullable = conn.execute(
            text(
                """
                SELECT is_nullable
                FROM information_schema.columns
                WHERE table_name = 'users' AND column_name = 'password_hash'
                """
            )
        ).scalar()
    engine.dispose()
    assert "users" in tables
    assert "exams" in tables
    assert "checkout_sessions" in tables
    assert "platform_controls" in tables
    assert "recruitment_notices" in tables
    assert nullable == "YES"

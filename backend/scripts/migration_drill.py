"""Upgrade a copy of a student database and prove student rows did not change.

The source database is only read. Alembic runs against the copy. The copy is dropped
at the end. This does not upgrade the database you pass as --url.

    python scripts/migration_drill.py --url postgresql+psycopg2://postgres:postgres@localhost:5432/upsc_practice_ai
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import sqlalchemy as sa
from sqlalchemy import create_engine, text

from backup_database import (
    _admin_engine,
    _drop_database,
    _ident,
    _run_client,
    dump_database,
    find_tool,
    libpq_parts,
)

STUDENT_TABLES = (
    "users",
    "tests",
    "test_attempts",
    "attempt_answers",
    "questions",
    "user_exam_entitlements",
    "subscriptions",
    "payments",
    "checkout_sessions",
)


def snapshot(url: str) -> dict:
    engine = create_engine(url)
    try:
        with engine.connect() as conn:
            tables = set(
                conn.execute(text("SELECT tablename FROM pg_tables WHERE schemaname = 'public'")).scalars()
            )
            versions = []
            if "alembic_version" in tables:
                versions = list(conn.execute(text("SELECT version_num FROM alembic_version ORDER BY version_num")).scalars())
            counts: dict[str, int | None] = {}
            digests: dict[str, str | None] = {}
            for table in STUDENT_TABLES:
                if table not in tables:
                    counts[table] = None
                    digests[table] = None
                    continue
                _ident(table)
                counts[table] = int(conn.execute(text(f'SELECT COUNT(*) FROM "{table}"')).scalar() or 0)
                columns = {col["name"] for col in sa.inspect(engine).get_columns(table)}
                if "id" not in columns:
                    digests[table] = None
                    continue
                digests[table] = conn.execute(
                    text(f"""SELECT md5(coalesce(string_agg(id::text, ',' ORDER BY id::text), '')) FROM "{table}" """)
                ).scalar()
    finally:
        engine.dispose()
    return {"alembic": versions, "counts": counts, "digests": digests}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Alembic upgrade on a copy; student rows must stay put")
    parser.add_argument("--url", required=True)
    parser.add_argument("--copy-name", default="practica_migration_drill")
    args = parser.parse_args(argv)
    parts = libpq_parts(args.url)
    source_name = _ident(parts["dbname"])
    copy_name = _ident(args.copy_name)
    if copy_name == source_name:
        print("Refusing to upgrade the source database", file=sys.stderr)
        return 2

    before = snapshot(args.url)
    print(f"source={source_name} alembic={before['alembic'] or ['(none)']}")
    for table, count in before["counts"].items():
        print(f"  {table}={count if count is not None else 'absent'}")

    admin = _admin_engine(parts)
    handle = tempfile.NamedTemporaryFile(prefix="practica-drill-", suffix=".dump", delete=False)
    handle.close()
    dump_path = Path(handle.name)
    copy_url = args.url.replace(f"/{source_name}", f"/{copy_name}", 1)
    try:
        dump_database(args.url, dump_path)
        _drop_database(admin, copy_name)
        with admin.connect() as conn:
            conn.execute(text(f'CREATE DATABASE "{copy_name}"'))
        restore_file = str(dump_path) if find_tool("pg_restore") else f"/backup/{dump_path.name}"
        _run_client(
            "pg_restore",
            ["--no-owner", "--no-acl", "--dbname", copy_name, restore_file],
            parts,
            workdir=None if find_tool("pg_restore") else dump_path.parent,
        )
        restored = snapshot(copy_url)
        if restored["counts"] != before["counts"] or restored["digests"] != before["digests"]:
            print("Restored copy does not match the source", file=sys.stderr)
            return 1
        env = os.environ.copy()
        env["DATABASE_URL"] = copy_url
        env["AUTO_CREATE_TABLES"] = "0"
        upgrade = subprocess.run(
            [sys.executable, "-m", "alembic", "upgrade", "head"],
            cwd=str(Path(__file__).resolve().parents[1]),
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        if upgrade.returncode != 0:
            print(upgrade.stdout + upgrade.stderr, file=sys.stderr)
            return 1
        after = snapshot(copy_url)
        print(f"copy_after_upgrade alembic={after['alembic']}")
        changed = [
            table
            for table in STUDENT_TABLES
            if before["counts"].get(table) != after["counts"].get(table) or before["digests"].get(table) != after["digests"].get(table)
        ]
        if changed:
            print("Student rows changed: " + ", ".join(changed), file=sys.stderr)
            for table in changed:
                print(f"  {table} count {before['counts'].get(table)} -> {after['counts'].get(table)}", file=sys.stderr)
            return 1
        if "20261104_0011" not in after["alembic"]:
            print(f"Copy is not at head: {after['alembic']}", file=sys.stderr)
            return 1
        print("Student row counts and ids matched after upgrade to 20261104_0011. Source was not modified.")
        return 0
    finally:
        _drop_database(admin, copy_name)
        admin.dispose()
        if dump_path.exists():
            dump_path.unlink()


if __name__ == "__main__":
    raise SystemExit(main())

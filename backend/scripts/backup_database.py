"""Dump PostgreSQL and prove the dump by restoring it onto a separate database.

The source database is only read. The copy is created, restored, compared, and dropped.

    python scripts/backup_database.py dump --out practica.dump
    python scripts/backup_database.py verify-copy --copy-name practica_backup_check

`verify-copy` writes a temporary dump, restores it, and checks public table row counts.
It does not replace the source database.
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import unquote, urlparse

from sqlalchemy import create_engine, text


def libpq_parts(url: str) -> dict[str, str]:
    raw = url.replace("postgresql+psycopg2://", "postgresql://").replace("postgresql+psycopg://", "postgresql://")
    parsed = urlparse(raw)
    name = (parsed.path or "").lstrip("/")
    if not name or not parsed.hostname:
        raise ValueError("DATABASE_URL must be a PostgreSQL URL with a database name")
    return {
        "user": unquote(parsed.username or ""),
        "password": unquote(parsed.password or ""),
        "host": parsed.hostname,
        "port": str(parsed.port or 5432),
        "dbname": name,
    }


def find_tool(name: str) -> str | None:
    found = shutil.which(name)
    if found:
        return found
    if os.name == "nt":
        for version in ("18", "17", "16", "15", "14"):
            candidate = Path(rf"C:\Program Files\PostgreSQL\{version}\bin\{name}.exe")
            if candidate.exists():
                return str(candidate)
    return None


def _run_client(tool_name: str, args: list[str], parts: dict[str, str], workdir: Path | None = None) -> None:
    """Run a Postgres client locally, or through the postgres:16 image when it is not installed."""
    local = find_tool(tool_name)
    if local:
        subprocess.run([local, *args], check=True, env=_pg_env(parts))
        return
    if not shutil.which("docker"):
        raise RuntimeError(f"{tool_name} was not found, and Docker is not available to run postgres:16")
    host = "host.docker.internal" if parts["host"] in {"localhost", "127.0.0.1"} else parts["host"]
    command = [
        "docker",
        "run",
        "--rm",
        "--add-host",
        "host.docker.internal:host-gateway",
        "-e",
        f"PGPASSWORD={parts['password']}",
        "-e",
        f"PGUSER={parts['user']}",
    ]
    if workdir is not None:
        command.extend(["-v", f"{workdir}:/backup"])
    command.extend(
        [
            "postgres:16",
            tool_name,
            "--host",
            host,
            "--port",
            parts["port"],
            "--username",
            parts["user"],
            *args,
        ]
    )
    try:
        subprocess.run(command, check=True)
    except subprocess.CalledProcessError as exc:
        raise RuntimeError(f"{tool_name} failed with exit code {exc.returncode}") from None


def _ident(name: str) -> str:
    if not name.replace("_", "").isalnum():
        raise ValueError(f"Unsafe database name: {name}")
    return name


def _admin_engine(parts: dict[str, str]):
    user = parts["user"]
    password = parts["password"]
    auth = user if not password else f"{user}:{password}"
    url = f"postgresql+psycopg2://{auth}@{parts['host']}:{parts['port']}/postgres"
    return create_engine(url, isolation_level="AUTOCOMMIT")


def _pg_env(parts: dict[str, str]) -> dict[str, str]:
    env = os.environ.copy()
    env["PGHOST"] = parts["host"]
    env["PGPORT"] = parts["port"]
    env["PGUSER"] = parts["user"]
    if parts["password"]:
        env["PGPASSWORD"] = parts["password"]
    return env


def public_counts(url: str) -> dict[str, int]:
    engine = create_engine(url)
    counts: dict[str, int] = {}
    try:
        with engine.connect() as conn:
            tables = conn.execute(
                text("SELECT tablename FROM pg_tables WHERE schemaname = 'public' ORDER BY tablename")
            ).scalars()
            for table in tables:
                _ident(table)
                counts[table] = int(conn.execute(text(f'SELECT COUNT(*) FROM "{table}"')).scalar() or 0)
    finally:
        engine.dispose()
    return counts


def dump_database(url: str, out: Path) -> None:
    parts = libpq_parts(url)
    out.parent.mkdir(parents=True, exist_ok=True)
    dump_file = str(out) if find_tool("pg_dump") else f"/backup/{out.name}"
    _run_client(
        "pg_dump",
        ["--format=custom", "--no-owner", "--file", dump_file, parts["dbname"]],
        parts,
        workdir=None if find_tool("pg_dump") else out.parent,
    )


def _drop_database(admin, name: str) -> None:
    _ident(name)
    with admin.connect() as conn:
        conn.execute(
            text("SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname = :n AND pid <> pg_backend_pid()"),
            {"n": name},
        )
        exists = conn.execute(text("SELECT 1 FROM pg_database WHERE datname = :n"), {"n": name}).scalar()
        if exists:
            conn.execute(text(f'DROP DATABASE "{name}"'))


def verify_copy(url: str, copy_name: str, dump_path: Path | None = None) -> dict:
    """Restore a dump onto `copy_name` and compare public row counts with the source."""
    parts = libpq_parts(url)
    source_name = _ident(parts["dbname"])
    copy_name = _ident(copy_name)
    if copy_name == source_name:
        raise ValueError("The copy name must be a different database from the source")
    if not find_tool("pg_dump") and not shutil.which("docker"):
        raise RuntimeError("pg_dump and pg_restore were not found, and Docker is not available")

    admin = _admin_engine(parts)
    owned_dump = dump_path is None
    if dump_path is None:
        handle = tempfile.NamedTemporaryFile(prefix="practica-", suffix=".dump", delete=False)
        handle.close()
        dump_path = Path(handle.name)
    try:
        if owned_dump:
            dump_database(url, dump_path)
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
        source_counts = public_counts(url)
        copy_url = url.replace(f"/{source_name}", f"/{copy_name}", 1)
        copy_counts = public_counts(copy_url)
        mismatched = sorted(
            name for name in set(source_counts) | set(copy_counts) if source_counts.get(name) != copy_counts.get(name)
        )
        return {
            "source": source_name,
            "copy": copy_name,
            "tables": len(source_counts),
            "matched": not mismatched,
            "mismatched": mismatched,
        }
    finally:
        _drop_database(admin, copy_name)
        admin.dispose()
        if owned_dump and dump_path.exists():
            dump_path.unlink()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Back up Practica PostgreSQL and optionally restore onto a copy")
    parser.add_argument("command", choices=("dump", "verify-copy"))
    parser.add_argument("--url", default=os.environ.get("DATABASE_URL", ""))
    parser.add_argument("--out", default="practica.dump")
    parser.add_argument("--copy-name", default="practica_backup_check")
    args = parser.parse_args(argv)
    if not args.url:
        print("Set DATABASE_URL or pass --url", file=sys.stderr)
        return 2
    try:
        if args.command == "dump":
            dump_database(args.url, Path(args.out))
            print(f"Wrote {args.out}")
            return 0
        result = verify_copy(args.url, args.copy_name)
    except (RuntimeError, ValueError, subprocess.CalledProcessError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print(
        f"Restored {result['tables']} tables from {result['source']} onto {result['copy']}; "
        f"matched={result['matched']}"
    )
    if result["mismatched"]:
        print("Mismatched tables: " + ", ".join(result["mismatched"]), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""Run recruitment discovery outside the student request path.

  python -m app.notifications.worker
"""

from __future__ import annotations

import logging
from datetime import UTC, datetime
from urllib.error import URLError
from urllib.request import Request, urlopen

from app.core.database import SessionLocal
from app.notifications.discover import close_expired, ingest_items, parse_feed
from app.shared.models import RecruitmentSource

logger = logging.getLogger(__name__)


def fetch_feed(url: str, timeout: int = 20) -> str:
    request = Request(url, headers={"User-Agent": "PracticaRecruitment/1.0 (public feed metadata)"})
    with urlopen(request, timeout=timeout) as response:
        return response.read().decode("utf-8", errors="replace")


def run_discovery(db, *, today=None, fetcher=fetch_feed) -> dict:
    today = today or datetime.now(UTC).date()
    summary = {"sources": 0, "created": 0, "updated": 0, "unchanged": 0, "failed": 0, "closed": 0}
    sources = db.query(RecruitmentSource).filter(RecruitmentSource.is_active.is_(True), RecruitmentSource.kind == "rss").all()
    for source in sources:
        summary["sources"] += 1
        if not (source.feed_url or "").strip():
            source.last_error = "RSS source has no feed URL."
            source.failure_count = int(source.failure_count or 0) + 1
            summary["failed"] += 1
            continue
        try:
            xml_text = fetcher(source.feed_url)
            items = parse_feed(xml_text)
            stats = ingest_items(db, source, items)
        except (URLError, TimeoutError, OSError, ValueError) as exc:
            source.last_error = str(exc)[:500]
            source.last_checked_at = datetime.now(UTC)
            source.failure_count = int(source.failure_count or 0) + 1
            summary["failed"] += 1
            logger.warning("recruitment source %s failed: %s", source.code, source.last_error)
            continue
        summary["created"] += stats["created"]
        summary["updated"] += stats["updated"]
        summary["unchanged"] += stats["unchanged"]
    summary["closed"] = close_expired(db, today)
    db.commit()
    return summary


def main() -> None:
    logging.basicConfig(level=logging.INFO)
    db = SessionLocal()
    try:
        print(run_discovery(db))
    finally:
        db.close()


if __name__ == "__main__":
    main()

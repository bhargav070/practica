"""Daily Current Affairs ingest — metadata + outbound URLs only.

Never stores full article HTML. Run once each morning (IST) via cron.

Usage (from backend/):
  python -m app.workers.current_affairs_ingest
  python -m app.workers.current_affairs_ingest --dry-run
"""

from __future__ import annotations

import argparse
import re
import uuid
from datetime import UTC, date, datetime, timedelta
from email.utils import parsedate_to_datetime
from urllib.error import URLError
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

from app.core.database import SessionLocal, engine
from app.core.schema_compat import ensure_current_affairs_schema
from app.shared.models import CurrentAffairsItem

# Official / explainer feeds. Titles + links only.
FEEDS: list[dict[str, str]] = [
    {"url": "https://pib.gov.in/RssMain.aspx?ModId=6&Lang=1&Regid=3", "source": "PIB", "category": "national", "region": "national"},
    {"url": "https://prsindia.org/theprsblog?format=feed&type=rss", "source": "PRS", "category": "national", "region": "national"},
    {"url": "https://www.downtoearth.org.in/rss.xml", "source": "Down To Earth", "category": "environment", "region": "national"},
    {"url": "https://news.un.org/feed/subscribe/en/news/all/rss.xml", "source": "UN News", "category": "international", "region": "world"},
    {"url": "https://www.who.int/rss-feeds/news-english.xml", "source": "WHO", "category": "science", "region": "world"},
    {"url": "https://www.imf.org/en/News/RSS", "source": "IMF", "category": "economy", "region": "world"},
    {"url": "https://www.isro.gov.in/rss.xml", "source": "ISRO", "category": "science", "region": "national"},
]

RELEVANT = re.compile(
    r"scheme|bill|act|cabinet|parliament|supreme court|rbi|budget|climate|"
    r"biodiversity|wetland|ramsar|unesco|who|imf|wto|isro|defence|space|"
    r"rajasthan|panchayat|election|index|report|treaty|summit|gdp|inflation|"
    r"wildlife|national park|mission|policy|commission|constitution",
    re.I,
)
NOISE = re.compile(
    r"celebrity|bollywood|cricket score|horoscope|fashion week|gossip",
    re.I,
)

WHY_TEMPLATE = (
    "Map this headline to static GK (body / scheme / map / convention) before memorising names. "
    "Read the original, then revise the matching GK Journey topic."
)


def _fetch(url: str, timeout: int = 20) -> str:
    req = Request(url, headers={"User-Agent": "PracticaCA/1.0 (exam-prep metadata ingest)"})
    with urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


def _parse_rss(xml_text: str) -> list[dict]:
    items: list[dict] = []
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError:
        return items
    channel_items = root.findall(".//item")
    if not channel_items:
        # Atom
        ns = {"a": "http://www.w3.org/2005/Atom"}
        for entry in root.findall(".//{http://www.w3.org/2005/Atom}entry"):
            title = (entry.findtext("{http://www.w3.org/2005/Atom}title") or "").strip()
            link_el = entry.find("{http://www.w3.org/2005/Atom}link")
            link = (link_el.get("href") if link_el is not None else "") or ""
            summary = (entry.findtext("{http://www.w3.org/2005/Atom}summary") or "")[:400]
            updated = entry.findtext("{http://www.w3.org/2005/Atom}updated") or ""
            pub = None
            if updated:
                try:
                    pub = datetime.fromisoformat(updated.replace("Z", "+00:00")).date()
                except ValueError:
                    pub = None
            if title and link:
                items.append({"title": title, "url": link, "summary": summary, "published_on": pub})
        return items

    for node in channel_items:
        title = (node.findtext("title") or "").strip()
        link = (node.findtext("link") or "").strip()
        desc = (node.findtext("description") or "")
        desc = re.sub(r"<[^>]+>", " ", desc)
        desc = re.sub(r"\s+", " ", desc).strip()[:400]
        pub = None
        raw_date = node.findtext("pubDate") or node.findtext("date") or ""
        if raw_date:
            try:
                pub = parsedate_to_datetime(raw_date).date()
            except (TypeError, ValueError, OverflowError):
                pub = None
        if title and link:
            items.append({"title": title, "url": link, "summary": desc, "published_on": pub})
    return items


def _is_relevant(title: str, summary: str) -> bool:
    blob = f"{title} {summary}"
    if NOISE.search(blob):
        return False
    return bool(RELEVANT.search(blob))


def ingest(*, dry_run: bool = False, max_per_feed: int = 8) -> int:
    ensure_current_affairs_schema(engine)
    cutoff = date.today() - timedelta(days=120)
    inserted = 0
    db = SessionLocal()
    try:
        for feed in FEEDS:
            try:
                xml_text = _fetch(feed["url"])
            except (URLError, TimeoutError, OSError) as exc:
                print(f"  skip feed {feed['source']}: {exc}")
                continue
            rows = _parse_rss(xml_text)[: max_per_feed * 3]
            kept = 0
            for row in rows:
                if kept >= max_per_feed:
                    break
                if not _is_relevant(row["title"], row["summary"]):
                    continue
                if dry_run:
                    print(f"  [dry] {feed['source']}: {row['title'][:80]}")
                    kept += 1
                    continue
                existing = db.query(CurrentAffairsItem).filter(CurrentAffairsItem.url == row["url"]).first()
                if existing:
                    continue
                db.add(
                    CurrentAffairsItem(
                        id=uuid.uuid4(),
                        title=row["title"][:400],
                        summary=row["summary"] or row["title"],
                        why_exam_relevant=WHY_TEMPLATE,
                        url=row["url"],
                        source_name=feed["source"],
                        category=feed["category"],
                        region=feed["region"],
                        published_on=row["published_on"] or date.today(),
                        is_featured=False,
                        is_active=True,
                        created_at=datetime.now(UTC),
                    )
                )
                kept += 1
                inserted += 1
            db.commit()

        # Archive old non-featured items from the "today" surface (keep row, mark inactive).
        stale = (
            db.query(CurrentAffairsItem)
            .filter(
                CurrentAffairsItem.is_featured.is_(False),
                CurrentAffairsItem.published_on.is_not(None),
                CurrentAffairsItem.published_on < cutoff,
                CurrentAffairsItem.is_active.is_(True),
            )
            .all()
        )
        for item in stale:
            item.is_active = False
        db.commit()
        print(f"ingest complete inserted={inserted} archived={len(stale)} dry_run={dry_run}")
        return inserted
    finally:
        db.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Ingest CA RSS metadata (no article bodies)")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--max-per-feed", type=int, default=8)
    args = parser.parse_args()
    ingest(dry_run=args.dry_run, max_per_feed=args.max_per_feed)


if __name__ == "__main__":
    main()

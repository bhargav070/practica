"""Recruitment discovery. Stores only values present in the feed. Never fills gaps."""

from __future__ import annotations

import hashlib
import logging
from datetime import UTC, datetime
from xml.etree import ElementTree as ET

from sqlalchemy.orm import Session

from app.shared.models import RecruitmentNotice, RecruitmentNoticeVersion, RecruitmentSource

logger = logging.getLogger(__name__)

_MISSING = ["advertisement_number", "vacancies", "qualifications", "age_limit", "deadline", "fee"]

OFFICIAL_SOURCES: list[dict[str, str]] = [
    {"code": "upsc", "name": "UPSC", "category": "central", "homepage_url": "https://upsc.gov.in/"},
    {"code": "ssc", "name": "SSC", "category": "central", "homepage_url": "https://ssc.gov.in/"},
    {"code": "ibps", "name": "IBPS", "category": "banking", "homepage_url": "https://www.ibps.in/"},
    {"code": "sbi", "name": "SBI Careers", "category": "banking", "homepage_url": "https://sbi.co.in/web/careers"},
    {"code": "rbi", "name": "RBI", "category": "banking", "homepage_url": "https://www.rbi.org.in/"},
    {"code": "nta", "name": "NTA", "category": "central", "homepage_url": "https://nta.ac.in/"},
    {"code": "employment_news", "name": "Employment News", "category": "central", "homepage_url": "https://employmentnews.gov.in/"},
    {"code": "isro", "name": "ISRO", "category": "research", "homepage_url": "https://www.isro.gov.in/"},
    {"code": "drdo", "name": "DRDO", "category": "defence", "homepage_url": "https://www.drdo.gov.in/"},
    {"code": "barc", "name": "BARC", "category": "research", "homepage_url": "https://barc.gov.in/"},
    {"code": "ctet", "name": "CTET", "category": "teaching", "homepage_url": "https://ctet.nic.in/"},
    {"code": "kvs", "name": "KVS", "category": "teaching", "homepage_url": "https://kvsangathan.nic.in/"},
    {"code": "nvs", "name": "NVS", "category": "teaching", "homepage_url": "https://navodaya.gov.in/"},
    {"code": "rrb", "name": "Railway Recruitment Boards", "category": "central", "homepage_url": "https://indianrailways.gov.in/"},
]


def seed_sources(db: Session) -> int:
    added = 0
    for spec in OFFICIAL_SOURCES:
        if db.query(RecruitmentSource.id).filter(RecruitmentSource.code == spec["code"]).first():
            continue
        db.add(RecruitmentSource(**spec, kind="manual", feed_url="", is_active=True))
        added += 1
    db.flush()
    return added


def parse_feed(xml_text: str) -> list[dict]:
    """Read title and link only. Dates are kept when the feed includes them."""
    items: list[dict] = []
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError:
        return items
    for node in root.findall(".//item"):
        title = (node.findtext("title") or "").strip()
        link = (node.findtext("link") or "").strip()
        summary = (node.findtext("description") or "").strip()[:500]
        if title and link:
            items.append({"title": title, "link": link, "summary": summary})
    if items:
        return items
    atom = "{http://www.w3.org/2005/Atom}"
    for entry in root.findall(f".//{atom}entry"):
        title = (entry.findtext(f"{atom}title") or "").strip()
        link_el = entry.find(f"{atom}link")
        link = (link_el.get("href") if link_el is not None else "") or ""
        summary = (entry.findtext(f"{atom}summary") or "").strip()[:500]
        if title and link:
            items.append({"title": title, "link": link, "summary": summary})
    return items


def _hash(title: str, link: str) -> str:
    return hashlib.sha256(f"{title}\n{link}".encode()).hexdigest()


def ingest_items(db: Session, source: RecruitmentSource, items: list[dict]) -> dict:
    created = 0
    updated = 0
    unchanged = 0
    for item in items:
        link = (item.get("link") or "").strip()
        title = (item.get("title") or "").strip()
        if not link or not title:
            continue
        pdf_url = link if link.lower().split("?", 1)[0].endswith(".pdf") else ""
        digest = _hash(title, link)
        existing = (
            db.query(RecruitmentNotice)
            .filter(RecruitmentNotice.source_id == source.id, RecruitmentNotice.application_url == link)
            .first()
        )
        if existing is None:
            db.add(
                RecruitmentNotice(
                    source_id=source.id,
                    title=title,
                    organization=source.name,
                    application_url=link,
                    pdf_url=pdf_url,
                    summary=item.get("summary") or "",
                    content_hash=digest,
                    status="needs_review",
                    missing_fields=list(_MISSING),
                )
            )
            created += 1
            continue
        if existing.content_hash == digest:
            unchanged += 1
            continue
        db.add(
            RecruitmentNoticeVersion(
                notice_id=existing.id,
                title=existing.title,
                application_url=existing.application_url,
                pdf_url=existing.pdf_url,
                summary=existing.summary,
            )
        )
        existing.title = title
        existing.summary = item.get("summary") or existing.summary
        existing.content_hash = digest
        existing.status = "needs_review"
        existing.published_at = None
        updated += 1
    source.last_checked_at = datetime.now(UTC)
    source.last_error = ""
    source.failure_count = 0
    db.flush()
    return {"created": created, "updated": updated, "unchanged": unchanged}


def close_expired(db: Session, today) -> int:
    """Close published notices whose stored end date is past. Does not invent a date."""
    from app.shared.models import RecruitmentPost

    closed = 0
    notices = db.query(RecruitmentNotice).filter(RecruitmentNotice.status == "published").all()
    for notice in notices:
        ends = [
            row.application_end
            for row in db.query(RecruitmentPost).filter(RecruitmentPost.notice_id == notice.id).all()
            if row.application_end is not None
        ]
        if ends and max(ends) < today:
            notice.status = "closed"
            closed += 1
    db.flush()
    return closed

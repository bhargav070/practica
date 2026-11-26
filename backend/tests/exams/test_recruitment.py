"""Discovery stores only feed fields. Eligibility does not invent conversions."""

from datetime import date

from app.notifications.discover import ingest_items, parse_feed, seed_sources
from app.notifications.worker import run_discovery
from app.shared.models import RecruitmentNotice, RecruitmentNoticeVersion, RecruitmentSource

ADMIN = {"X-Admin-Key": "test-admin-api-key"}
FEED = """<?xml version="1.0"?>
<rss><channel>
<item>
  <title>SSC CGL 2026 notice</title>
  <link>https://ssc.gov.in/notice-1</link>
  <description>Official link only.</description>
</item>
</channel></rss>
"""
FEED_CHANGED = FEED.replace("SSC CGL 2026 notice", "SSC CGL 2026 notice corrected")


def test_feed_discovery_is_idempotent_and_does_not_invent_fields(db):
    source = RecruitmentSource(code="ssc_feed", name="SSC", category="central", homepage_url="https://ssc.gov.in/", feed_url="https://example.test/rss", kind="rss")
    db.add(source)
    db.flush()
    first = ingest_items(db, source, parse_feed(FEED))
    second = ingest_items(db, source, parse_feed(FEED))
    db.commit()
    assert first["created"] == 1
    assert second["unchanged"] == 1
    notice = db.query(RecruitmentNotice).one()
    assert notice.status == "needs_review"
    assert notice.advertisement_number == ""
    assert "deadline" in notice.missing_fields
    assert "qualifications" in notice.missing_fields
    assert notice.application_url == "https://ssc.gov.in/notice-1"


def test_student_sees_notice_only_after_publish_and_change_returns_it_to_review(client, free_user, db):
    source = RecruitmentSource(code="ssc_live", name="SSC", category="central", homepage_url="https://ssc.gov.in/", kind="rss", feed_url="https://example.test/rss")
    db.add(source)
    db.flush()
    ingest_items(db, source, parse_feed(FEED))
    db.commit()
    hidden = client.get("/api/v1/recruitment/notices", headers=free_user["headers"])
    assert hidden.status_code == 200
    assert hidden.json() == []
    notice = db.query(RecruitmentNotice).one()
    published = client.post(f"/api/v1/admin/recruitment/notices/{notice.id}/publish", headers=ADMIN)
    assert published.status_code == 200, published.text
    visible = client.get("/api/v1/recruitment/notices", headers=free_user["headers"])
    assert len(visible.json()) == 1
    assert visible.json()[0]["application_url"] == "https://ssc.gov.in/notice-1"

    ingest_items(db, source, parse_feed(FEED_CHANGED))
    db.commit()
    assert db.query(RecruitmentNoticeVersion).count() == 1
    again = client.get("/api/v1/recruitment/notices", headers=free_user["headers"])
    assert again.json() == []
    assert db.query(RecruitmentNotice).one().status == "needs_review"


def test_incomplete_profile_is_not_hidden_and_cgpa_is_not_converted(client, free_user, db):
    source = RecruitmentSource(code="gate_src", name="BARC", category="research", homepage_url="https://barc.gov.in/", kind="manual")
    db.add(source)
    db.flush()
    notice = RecruitmentNotice(
        source_id=source.id,
        title="BARC OCES",
        organization="BARC",
        application_url="https://barc.gov.in/oces",
        status="published",
        missing_fields=[],
        content_hash="abc",
    )
    db.add(notice)
    db.flush()
    from app.shared.models import RecruitmentPost

    db.add(
        RecruitmentPost(
            notice_id=notice.id,
            title="Scientific Officer",
            degree="B.Tech",
            max_age=26,
            age_cutoff=date(2026, 8, 1),
            min_marks=60,
            marks_scale="percentage",
            required_exam="GATE",
            min_exam_score=500,
        )
    )
    db.commit()
    unknown = client.get(f"/api/v1/recruitment/notices/{notice.id}/eligibility", headers=free_user["headers"])
    assert unknown.status_code == 200, unknown.text
    assert unknown.json()["outcome"] == "potentially_eligible"
    assert unknown.json()["official_notice_authoritative"] is True

    saved = client.put(
        "/api/v1/recruitment/profile",
        headers=free_user["headers"],
        json={"date_of_birth": "2005-01-01", "degree": "B.Tech", "cgpa": 8.0, "cgpa_scale": 10, "grading_scale": "cgpa", "gate_score": 400},
    )
    assert saved.status_code == 200, saved.text
    judged = client.get(f"/api/v1/recruitment/notices/{notice.id}/eligibility", headers=free_user["headers"])
    states = {item["condition"]: item["state"] for item in judged.json()["posts"][0]["conditions"]}
    assert states["marks"] == "unknown"
    assert states["gate"] == "fail"
    assert states["age"] == "pass"
    assert judged.json()["outcome"] == "likely_ineligible"


def test_worker_records_source_failure_and_continues(db):
    bad = RecruitmentSource(code="bad", name="Bad", category="other", homepage_url="https://example.test/", feed_url="https://example.test/rss", kind="rss", is_active=True)
    db.add(bad)
    db.commit()

    def explode(_url):
        raise TimeoutError("timed out")

    summary = run_discovery(db, fetcher=explode)
    assert summary["failed"] == 1
    db.refresh(bad)
    assert bad.failure_count == 1
    assert "timed out" in bad.last_error


def test_seed_registry_is_admin_data(client):
    first = client.post("/api/v1/admin/recruitment/sources/seed", headers=ADMIN)
    second = client.post("/api/v1/admin/recruitment/sources/seed", headers=ADMIN)
    assert first.status_code == 200
    assert second.json()["added"] == 0
    codes = {row["code"] for row in client.get("/api/v1/admin/recruitment/sources", headers=ADMIN).json()}
    assert {"upsc", "ssc", "ibps", "isro", "drdo", "ctet", "kvs"} <= codes

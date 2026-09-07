"""Seed curated Current Affairs articles + trusted sources library."""

from __future__ import annotations

import uuid
from datetime import UTC, date, datetime

from app.core.database import SessionLocal, engine
from app.core.schema_compat import ensure_current_affairs_schema
from app.shared.models import CurrentAffairsItem, CurrentAffairsSource

SOURCES = [
    {
        "name": "Press Information Bureau (PIB)",
        "url": "https://pib.gov.in/",
        "blurb": "Official Government of India releases — schemes, appointments, missions.",
        "category": "national",
        "sort_order": 1,
    },
    {
        "name": "PRS Legislative Research",
        "url": "https://prsindia.org/",
        "blurb": "Bills, Acts, Parliament trackers — best bridge from news to polity.",
        "category": "national",
        "sort_order": 2,
    },
    {
        "name": "The Hindu — Explained",
        "url": "https://www.thehindu.com/opinion/explained/",
        "blurb": "Concept explainers that map well to Prelims static syllabus.",
        "category": "national",
        "sort_order": 3,
    },
    {
        "name": "Indian Express — Explained",
        "url": "https://indianexpress.com/section/explained/",
        "blurb": "Clear explainers on economy, polity, science and world affairs.",
        "category": "national",
        "sort_order": 4,
    },
    {
        "name": "Down To Earth",
        "url": "https://www.downtoearth.org.in/",
        "blurb": "Environment, climate, biodiversity and rural livelihoods.",
        "category": "environment",
        "sort_order": 5,
    },
    {
        "name": "UN News",
        "url": "https://news.un.org/en/",
        "blurb": "Multilateral diplomacy, SDGs, climate and peacekeeping.",
        "category": "international",
        "sort_order": 6,
    },
    {
        "name": "WHO Newsroom",
        "url": "https://www.who.int/news-room",
        "blurb": "Global health, disease outbreaks and public-health programmes.",
        "category": "science",
        "sort_order": 7,
    },
    {
        "name": "IMF News",
        "url": "https://www.imf.org/en/News",
        "blurb": "Global economy, surveillance reports and financial architecture.",
        "category": "economy",
        "sort_order": 8,
    },
    {
        "name": "World Bank News",
        "url": "https://www.worldbank.org/en/news",
        "blurb": "Development finance, poverty and infrastructure briefs.",
        "category": "economy",
        "sort_order": 9,
    },
    {
        "name": "Rajasthan DIPR / Official Portal",
        "url": "https://rajasthan.gov.in/",
        "blurb": "State schemes, cabinets, departments — essential for RPSC.",
        "category": "rajasthan",
        "sort_order": 10,
    },
    {
        "name": "ISRO",
        "url": "https://www.isro.gov.in/",
        "blurb": "Missions, launches and space applications — Prelims S&T staple.",
        "category": "science",
        "sort_order": 11,
    },
    {
        "name": "Ministry of External Affairs — Media",
        "url": "https://www.mea.gov.in/",
        "blurb": "India’s diplomatic statements, visits and multilateral positions.",
        "category": "international",
        "sort_order": 12,
    },
]

ITEMS = [
    {
        "title": "Understanding India’s Budget documents",
        "summary": "How the Union Budget is structured — Annual Financial Statement, demands for grants, and Finance Bill.",
        "why_exam_relevant": "Maps to Economy (Budget & Planning) and Polity (Parliament’s money powers).",
        "url": "https://prsindia.org/budget",
        "source_name": "PRS Legislative Research",
        "category": "economy",
        "region": "national",
        "published_on": date(2026, 2, 1),
        "is_featured": True,
    },
    {
        "title": "PIB — How to read official government releases",
        "summary": "Official press releases are the cleanest source for scheme names, ministries and factual announcements.",
        "why_exam_relevant": "Schemes & Governance CA — avoid relying only on social media forwards.",
        "url": "https://pib.gov.in/",
        "source_name": "Press Information Bureau",
        "category": "schemes",
        "region": "national",
        "published_on": date(2026, 7, 15),
        "is_featured": True,
    },
    {
        "title": "Climate change & biodiversity explainers",
        "summary": "Track COP outcomes, species listings and conservation programmes with science-backed reporting.",
        "why_exam_relevant": "Environment ecology, biodiversity and international conventions.",
        "url": "https://www.downtoearth.org.in/",
        "source_name": "Down To Earth",
        "category": "environment",
        "region": "national",
        "published_on": date(2026, 6, 20),
        "is_featured": True,
    },
    {
        "title": "UN system news for Prelims",
        "summary": "SDG updates, Security Council, climate and humanitarian briefs from the United Nations.",
        "why_exam_relevant": "International organisations, reports and India’s multilateral positions.",
        "url": "https://news.un.org/en/",
        "source_name": "UN News",
        "category": "international",
        "region": "world",
        "published_on": date(2026, 7, 1),
        "is_featured": True,
    },
    {
        "title": "WHO — global health updates",
        "summary": "Disease priorities, vaccine programmes and international health regulations.",
        "why_exam_relevant": "Science & Tech / Health CA; often linked to schemes like immunisation.",
        "url": "https://www.who.int/news-room",
        "source_name": "WHO",
        "category": "science",
        "region": "world",
        "published_on": date(2026, 5, 12),
        "is_featured": False,
    },
    {
        "title": "ISRO missions & space applications",
        "summary": "Launch calendars, satellite applications for agriculture, disaster and navigation.",
        "why_exam_relevant": "Space & Defence highlights — frequent Prelims/S&T questions.",
        "url": "https://www.isro.gov.in/",
        "source_name": "ISRO",
        "category": "science",
        "region": "national",
        "published_on": date(2026, 4, 18),
        "is_featured": True,
    },
    {
        "title": "IMF surveillance & world economic outlook",
        "summary": "Global growth forecasts, financial stability and India’s external sector context.",
        "why_exam_relevant": "Economy + International organisations (IMF HQ, functions, reports).",
        "url": "https://www.imf.org/en/Publications/WEO",
        "source_name": "IMF",
        "category": "economy",
        "region": "world",
        "published_on": date(2026, 4, 1),
        "is_featured": False,
    },
    {
        "title": "World Bank development briefs",
        "summary": "Poverty, human capital and infrastructure financing updates.",
        "why_exam_relevant": "Development indicators & multilateral development banks.",
        "url": "https://www.worldbank.org/en/news",
        "source_name": "World Bank",
        "category": "economy",
        "region": "world",
        "published_on": date(2026, 3, 22),
        "is_featured": False,
    },
    {
        "title": "The Hindu Explained — concept deep dives",
        "summary": "Long-form explainers that connect a day’s headline to the static syllabus.",
        "why_exam_relevant": "Best daily habit for mapping news → Laxmikanth / maps / Budget.",
        "url": "https://www.thehindu.com/opinion/explained/",
        "source_name": "The Hindu",
        "category": "national",
        "region": "national",
        "published_on": date(2026, 8, 1),
        "is_featured": True,
    },
    {
        "title": "Indian Express Explained",
        "summary": "Accessible explainers across polity, economy, science and world affairs.",
        "why_exam_relevant": "Use alongside PIB for dual verification of facts.",
        "url": "https://indianexpress.com/section/explained/",
        "source_name": "Indian Express",
        "category": "national",
        "region": "national",
        "published_on": date(2026, 8, 1),
        "is_featured": False,
    },
    {
        "title": "Rajasthan government portal — schemes & departments",
        "summary": "Official state site for cabinets, departments and citizen schemes.",
        "why_exam_relevant": "RPSC Rajasthan GK & Rajasthan Current Affairs — primary source.",
        "url": "https://rajasthan.gov.in/",
        "source_name": "Government of Rajasthan",
        "category": "rajasthan",
        "region": "rajasthan",
        "published_on": date(2026, 7, 28),
        "is_featured": True,
    },
    {
        "title": "MEA media centre — India’s diplomacy",
        "summary": "Official positions on neighbourhood, Indo-Pacific and multilateral forums.",
        "why_exam_relevant": "International relations CA with India-centric framing.",
        "url": "https://www.mea.gov.in/",
        "source_name": "Ministry of External Affairs",
        "category": "international",
        "region": "national",
        "published_on": date(2026, 6, 10),
        "is_featured": False,
    },
    {
        "title": "UNESCO — culture & education briefs",
        "summary": "World Heritage, education reports and cultural conventions.",
        "why_exam_relevant": "Art & Culture + International organisations (UNESCO Paris).",
        "url": "https://www.unesco.org/en/news",
        "source_name": "UNESCO",
        "category": "international",
        "region": "world",
        "published_on": date(2026, 5, 5),
        "is_featured": False,
    },
    {
        "title": "WTO trade news",
        "summary": "Dispute settlement, agriculture negotiations and trade facilitation updates.",
        "why_exam_relevant": "Economy external sector + WTO (Geneva) organisation facts.",
        "url": "https://www.wto.org/english/news_e/news_e.htm",
        "source_name": "WTO",
        "category": "economy",
        "region": "world",
        "published_on": date(2026, 4, 8),
        "is_featured": False,
    },
    {
        "title": "NITI Aayog publications",
        "summary": "Indices, strategy papers and cooperative federalism reports.",
        "why_exam_relevant": "Governance, indices and scheme evaluation frameworks.",
        "url": "https://www.niti.gov.in/",
        "source_name": "NITI Aayog",
        "category": "schemes",
        "region": "national",
        "published_on": date(2026, 3, 1),
        "is_featured": False,
    },
    {
        "title": "RBI press releases & monetary policy",
        "summary": "MPC decisions, circulars and financial inclusion updates.",
        "why_exam_relevant": "Banking & monetary policy — Prelims economy staple.",
        "url": "https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx",
        "source_name": "Reserve Bank of India",
        "category": "economy",
        "region": "national",
        "published_on": date(2026, 6, 6),
        "is_featured": True,
    },
    {
        "title": "Ministry of Environment — protected areas & notifications",
        "summary": "Wildlife, pollution norms and environmental clearances.",
        "why_exam_relevant": "Environment Acts, protected areas and climate policy.",
        "url": "https://moef.gov.in/",
        "source_name": "MoEFCC",
        "category": "environment",
        "region": "national",
        "published_on": date(2026, 5, 20),
        "is_featured": False,
    },
    {
        "title": "Sports Authority / major events calendar habit",
        "summary": "Track Olympics, Asian Games, Commonwealth and national awards via official sites.",
        "why_exam_relevant": "Awards & Sports Misc GK — verify winners from primary sources.",
        "url": "https://yas.gov.in/",
        "source_name": "Ministry of Youth Affairs & Sports",
        "category": "awards-sports",
        "region": "national",
        "published_on": date(2026, 2, 15),
        "is_featured": False,
    },
    {
        "title": "Census & demographic data portals",
        "summary": "Official demographic statistics for literacy, sex ratio and urbanisation.",
        "why_exam_relevant": "Census & Demographics India GK — always prefer census.gov.in numbers.",
        "url": "https://censusindia.gov.in/",
        "source_name": "Census of India",
        "category": "national",
        "region": "national",
        "published_on": date(2026, 1, 10),
        "is_featured": False,
    },
    {
        "title": "NASA / global science for context (cross-check with ISRO)",
        "summary": "Global space science context — always pair with Indian mission facts for exams.",
        "why_exam_relevant": "World S&T awareness; Prelims still prioritises ISRO/DRDO facts.",
        "url": "https://www.nasa.gov/news/",
        "source_name": "NASA",
        "category": "science",
        "region": "world",
        "published_on": date(2026, 7, 4),
        "is_featured": False,
    },
]


def run() -> None:
    ensure_current_affairs_schema(engine)
    db = SessionLocal()
    try:
        now = datetime.now(UTC)
        sources_upserted = 0
        for row in SOURCES:
            existing = db.query(CurrentAffairsSource).filter(CurrentAffairsSource.url == row["url"]).first()
            if existing:
                existing.name = row["name"]
                existing.blurb = row["blurb"]
                existing.category = row["category"]
                existing.sort_order = row["sort_order"]
                existing.is_active = True
            else:
                db.add(
                    CurrentAffairsSource(
                        id=uuid.uuid4(),
                        name=row["name"],
                        url=row["url"],
                        blurb=row["blurb"],
                        category=row["category"],
                        sort_order=row["sort_order"],
                        is_active=True,
                        created_at=now,
                    )
                )
            sources_upserted += 1

        items_upserted = 0
        for row in ITEMS:
            existing = db.query(CurrentAffairsItem).filter(CurrentAffairsItem.url == row["url"]).first()
            if existing:
                existing.title = row["title"]
                existing.summary = row["summary"]
                existing.why_exam_relevant = row["why_exam_relevant"]
                existing.source_name = row["source_name"]
                existing.category = row["category"]
                existing.region = row["region"]
                existing.published_on = row["published_on"]
                existing.is_featured = row["is_featured"]
                existing.is_active = True
            else:
                db.add(
                    CurrentAffairsItem(
                        id=uuid.uuid4(),
                        title=row["title"],
                        summary=row["summary"],
                        why_exam_relevant=row["why_exam_relevant"],
                        url=row["url"],
                        source_name=row["source_name"],
                        category=row["category"],
                        region=row["region"],
                        published_on=row["published_on"],
                        is_featured=row["is_featured"],
                        is_active=True,
                        created_at=now,
                    )
                )
            items_upserted += 1

        db.commit()
        print(f"Current affairs seed complete: sources={sources_upserted}, items={items_upserted}")
    finally:
        db.close()


if __name__ == "__main__":
    run()

from __future__ import annotations

from sqlalchemy.orm import Session

from app.shared.models import CurrentAffairsItem, CurrentAffairsSource

CA_CATEGORIES = [
    "national",
    "international",
    "economy",
    "science",
    "environment",
    "schemes",
    "rajasthan",
    "awards-sports",
]


def list_items(
    db: Session,
    *,
    category: str | None = None,
    region: str | None = None,
    featured_only: bool = False,
    limit: int = 40,
) -> list[CurrentAffairsItem]:
    q = db.query(CurrentAffairsItem).filter(CurrentAffairsItem.is_active.is_(True))
    if category:
        q = q.filter(CurrentAffairsItem.category == category.lower())
    if region:
        q = q.filter(CurrentAffairsItem.region == region.lower())
    if featured_only:
        q = q.filter(CurrentAffairsItem.is_featured.is_(True))
    return (
        q.order_by(
            CurrentAffairsItem.is_featured.desc(),
            CurrentAffairsItem.published_on.desc().nullslast(),
            CurrentAffairsItem.created_at.desc(),
        )
        .limit(max(1, min(limit, 100)))
        .all()
    )


def list_sources(db: Session) -> list[CurrentAffairsSource]:
    return (
        db.query(CurrentAffairsSource)
        .filter(CurrentAffairsSource.is_active.is_(True))
        .order_by(CurrentAffairsSource.sort_order.asc(), CurrentAffairsSource.name.asc())
        .all()
    )


def item_to_dict(row: CurrentAffairsItem) -> dict:
    return {
        "id": str(row.id),
        "title": row.title,
        "summary": row.summary or "",
        "why_exam_relevant": row.why_exam_relevant or "",
        "url": row.url,
        "source_name": row.source_name or "",
        "category": row.category,
        "region": row.region,
        "published_on": row.published_on,
        "is_featured": bool(row.is_featured),
    }


def source_to_dict(row: CurrentAffairsSource) -> dict:
    return {
        "id": str(row.id),
        "name": row.name,
        "url": row.url,
        "blurb": row.blurb or "",
        "category": row.category,
        "sort_order": row.sort_order,
    }

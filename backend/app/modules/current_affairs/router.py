from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user
from app.modules.current_affairs import service as ca_service
from app.modules.current_affairs.schemas import CurrentAffairsFeedResponse
from app.shared.models import User

router = APIRouter(prefix="/current-affairs", tags=["current-affairs"])


@router.get("", response_model=CurrentAffairsFeedResponse)
def get_current_affairs_feed(
    category: str | None = Query(default=None),
    region: str | None = Query(default=None),
    limit: int = Query(default=40, ge=1, le=100),
    db: Session = Depends(get_db),
    _user: User = Depends(get_current_user),
):
    items = ca_service.list_items(db, category=category, region=region, limit=limit)
    featured = ca_service.list_items(db, featured_only=True, limit=8)
    sources = ca_service.list_sources(db)
    return CurrentAffairsFeedResponse(
        items=[ca_service.item_to_dict(r) for r in items],
        featured=[ca_service.item_to_dict(r) for r in featured],
        sources=[ca_service.source_to_dict(r) for r in sources],
        categories=ca_service.CA_CATEGORIES,
    )

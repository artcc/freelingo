from uuid import UUID

from fastapi import APIRouter, Depends, Request, Response, status
from pydantic import BaseModel, ConfigDict, Field
from redis.asyncio import Redis
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.deps import get_redis, require_admin
from app.core.limiter import limiter
from app.models.user import User
from app.schemas.auth import SUPPORTED_LANGUAGES
from app.schemas.marketing import MarketingCampaignCreate, MarketingLocale
from app.services import marketing_campaign_service as campaigns

router = APIRouter(prefix="/api/admin/marketing", tags=["admin"])


class MarketingSendRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    locales: list[MarketingLocale] = Field(min_length=1, max_length=len(SUPPORTED_LANGUAGES))


@router.get("/audience", response_model=campaigns.MarketingAudience)
@limiter.limit("60/minute")
async def get_audience(
    request: Request, _admin: User = Depends(require_admin), db: AsyncSession = Depends(get_db)
):
    return await campaigns.audience(db)


@router.post("/campaigns", response_model=campaigns.MarketingCampaignStatus)
@limiter.limit("10/minute")
async def prepare_campaign(
    request: Request,
    data: MarketingCampaignCreate,
    admin: User = Depends(require_admin),
    db: AsyncSession = Depends(get_db),
    redis: Redis = Depends(get_redis),
):
    return await campaigns.create_campaign(redis, db, admin.id, data)


@router.get("/campaigns/{id}", response_model=campaigns.MarketingCampaignStatus)
@limiter.limit("60/minute")
async def get_campaign(
    request: Request,
    id: UUID,
    admin: User = Depends(require_admin),
    redis: Redis = Depends(get_redis),
):
    return await campaigns.campaign_status(redis, admin.id, id)


@router.delete("/campaigns/{id}", status_code=status.HTTP_204_NO_CONTENT)
@limiter.limit("10/minute")
async def discard_preparation(
    request: Request,
    id: UUID,
    admin: User = Depends(require_admin),
    redis: Redis = Depends(get_redis),
) -> Response:
    await campaigns.discard_preparation(redis, admin.id, id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post("/campaigns/{id}/send", response_model=campaigns.MarketingCampaignStatus)
@limiter.limit("10/minute")
async def send_campaign(
    request: Request,
    id: UUID,
    data: MarketingSendRequest,
    admin: User = Depends(require_admin),
    redis: Redis = Depends(get_redis),
):
    return await campaigns.start_campaign(redis, admin.id, id, data.locales)

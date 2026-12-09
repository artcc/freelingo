"""Temporary, admin-owned snapshots and single-worker SMTP dispatch."""

import asyncio
import json
import logging
from collections import defaultdict
from typing import Literal
from uuid import UUID, uuid4

from email_validator import EmailNotValidError, validate_email
from fastapi import HTTPException
from pydantic import BaseModel
from redis.asyncio import Redis
from redis.exceptions import RedisError, WatchError
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.models.user import User
from app.schemas.auth import SUPPORTED_LANGUAGES
from app.schemas.marketing import MarketingCampaignCreate
from app.services.marketing_email_service import (
    MarketingRecipientError,
    MarketingTransportError,
    send_marketing_email,
)
from app.utils.redis import redis_client

logger = logging.getLogger(__name__)
_CAMPAIGN_TTL = 3600
_LEASE_TTL = 120
_SMTP_TIMEOUT = 60
_SEND_INTERVAL = 0.2
_ACTIVE = "marketing:active"
_workers: set[asyncio.Task] = set()


class MarketingAudience(BaseModel):
    opted_in: int
    total: int
    email_enabled: bool


class MarketingLot(BaseModel):
    total: int = 0
    accepted: int = 0
    failed: int = 0
    status: Literal["pending", "sending", "sent", "stopped"] = "pending"


class MarketingCampaignStatus(BaseModel):
    id: UUID
    lots: dict[str, MarketingLot]
    running: bool = False
    stopped: bool = False


async def audience(db: AsyncSession) -> MarketingAudience:
    opted_in_count = func.count().filter(User.marketing_email_opt_in.is_(True))
    query = select(opted_in_count, func.count()).select_from(User)
    opted_in, total = (await db.execute(query)).one()
    return MarketingAudience(opted_in=opted_in, total=total, email_enabled=settings.EMAIL_ENABLED)


def _key(admin_id: int, campaign_id: UUID) -> str:
    return f"marketing:{admin_id}:{campaign_id}"


async def create_campaign(
    redis: Redis, db: AsyncSession, admin_id: int, data: MarketingCampaignCreate
) -> MarketingCampaignStatus:
    state = MarketingCampaignStatus(id=uuid4(), lots={})
    recipients: dict[str, list[str]] = defaultdict(list)
    rows = await db.execute(
        select(User.native_language, User.email)
        .where(User.marketing_email_opt_in.is_(True))
        .order_by(User.id)
    )
    for language, email in rows:
        locale = language if language in SUPPORTED_LANGUAGES else "en"
        lot = state.lots.setdefault(locale, MarketingLot())
        lot.total += 1
        try:
            address = validate_email(email or "", check_deliverability=False)
        except EmailNotValidError:
            lot.failed += 1
        else:
            recipients[locale].append(address.normalized)

    fields = {"status": state.model_dump_json()}
    for locale in state.lots:
        fields[locale] = json.dumps(
            {**data.translations[locale].model_dump(), "recipients": recipients[locale]}
        )
    key = _key(admin_id, state.id)
    try:
        async with redis.pipeline() as pipe:
            pipe.hset(key, mapping=fields)
            pipe.expire(key, _CAMPAIGN_TTL)
            await pipe.execute()
    except RedisError:
        # Redis can include the entire failing HSET command in a pipeline exception.
        raise HTTPException(503, "Campaign storage unavailable") from None
    return state


def _stored_status(raw: str | None) -> MarketingCampaignStatus:
    if raw is None:
        raise HTTPException(404, "Campaign not found")
    return MarketingCampaignStatus.model_validate_json(raw)


def _state(fields: list[str | None], owner: str | None) -> MarketingCampaignStatus:
    raw, in_flight = fields
    state = _stored_status(raw)
    if state.running and not (owner or "").startswith(f"{state.id}:"):
        # Taking a lot's snapshot and marking it as sending are one Redis transaction.
        if in_flight:
            state.lots[in_flight].failed += 1
        for lot in state.lots.values():
            if lot.status == "sending":
                lot.status = "stopped"
        state.running = False
        state.stopped = True
    return state


async def campaign_status(
    redis: Redis, admin_id: int, campaign_id: UUID
) -> MarketingCampaignStatus:
    async with redis.pipeline() as pipe:
        pipe.hmget(_key(admin_id, campaign_id), ["status", "in_flight"])
        pipe.get(_ACTIVE)
        return _state(*await pipe.execute())


async def discard_preparation(redis: Redis, admin_id: int, campaign_id: UUID) -> None:
    key = _key(admin_id, campaign_id)
    try:
        async with redis.pipeline() as pipe:
            await pipe.watch(key)
            state = _stored_status(await pipe.hget(key, "status"))
            if (
                state.running
                or state.stopped
                or any(lot.status != "pending" for lot in state.lots.values())
            ):
                raise HTTPException(409, "Campaign delivery has already started")
            pipe.multi()
            pipe.delete(key)
            await pipe.execute()
    except WatchError:
        raise HTTPException(409, "Campaign changed before it could be discarded") from None


async def start_campaign(
    redis: Redis, admin_id: int, campaign_id: UUID, locales: list[str]
) -> MarketingCampaignStatus:
    key = _key(admin_id, campaign_id)
    token = f"{campaign_id}:{uuid4()}"
    try:
        async with redis.pipeline() as pipe:
            await pipe.watch(key, _ACTIVE)
            owner = await pipe.get(_ACTIVE)
            state = _state(await pipe.hmget(key, ["status", "in_flight"]), owner)
            if not settings.EMAIL_ENABLED:
                raise HTTPException(503, "Email delivery is disabled")
            selected = set(locales)
            if not selected or len(selected) != len(locales) or selected.difference(state.lots):
                raise HTTPException(422, "Select distinct campaign lots")
            unavailable = any(state.lots[locale].status != "pending" for locale in locales)
            if owner or unavailable:
                raise HTTPException(409, "A send is active or a selected lot is unavailable")
            state.running = True
            state.stopped = False
            pipe.multi()
            pipe.set(_ACTIVE, token, ex=_LEASE_TTL)
            pipe.hset(key, mapping={"status": state.model_dump_json(), "in_flight": ""})
            pipe.expire(key, _CAMPAIGN_TTL)
            await pipe.execute()
    except WatchError:
        raise HTTPException(409, "Campaign or active send changed") from None

    task = asyncio.create_task(_deliver(key, token, state.model_copy(deep=True), locales))
    _workers.add(task)
    task.add_done_callback(_workers.discard)
    return state


class _LeaseLost(Exception):
    pass


async def _checkpoint(
    redis: Redis,
    key: str,
    token: str,
    state: MarketingCampaignStatus,
    *,
    take: str | None = None,
    in_flight: str | None = None,
) -> str | None:
    """Fence progress writes and remove each selected address list as it enters the worker."""
    async with redis.pipeline() as pipe:
        await pipe.watch(_ACTIVE)
        if await pipe.get(_ACTIVE) != token:
            raise _LeaseLost
        pipe.multi()
        if take:
            pipe.hget(key, take)
            pipe.hdel(key, take)
        pipe.hset(key, mapping={"status": state.model_dump_json(), "in_flight": in_flight or ""})
        pipe.expire(key, _CAMPAIGN_TTL)
        if state.running:
            pipe.expire(_ACTIVE, _LEASE_TTL)
        else:
            pipe.delete(_ACTIVE)
        result = await pipe.execute()
        return result[0] if take else None


async def _send_lot(
    redis: Redis, key: str, token: str, state: MarketingCampaignStatus, locale: str, raw: str
) -> None:
    lot = state.lots[locale]
    payload = json.loads(raw)
    for address in payload["recipients"]:
        # Also delay the first message: separate lots, requests and processes share this bound.
        await asyncio.sleep(_SEND_INTERVAL)
        if not settings.EMAIL_ENABLED:
            raise MarketingTransportError("Email delivery is disabled")
        # A delayed Redis response must not authorize SMTP beyond the renewed lease.
        async with asyncio.timeout(10):
            await _checkpoint(redis, key, token, state, in_flight=locale)
        try:
            async with asyncio.timeout(_SMTP_TIMEOUT):
                await send_marketing_email(address, locale, payload["subject"], payload["body"])
        except MarketingRecipientError:
            lot.failed += 1
        except Exception, asyncio.CancelledError:
            # Not confirmed accepted; it is unsafe to retry this address even on a timeout.
            lot.failed += 1
            raise
        else:
            lot.accepted += 1


async def _deliver(
    key: str, token: str, state: MarketingCampaignStatus, locales: list[str]
) -> None:
    try:
        async with redis_client() as redis:
            for locale in locales:
                lot = state.lots[locale]
                lot.status = "sending"
                raw = await _checkpoint(redis, key, token, state, take=locale)
                try:
                    if raw is None:
                        raise RuntimeError("Missing marketing lot snapshot")
                    await _send_lot(redis, key, token, state, locale, raw)
                    lot.status = "sent"
                finally:
                    if lot.status == "sending":
                        lot.status = "stopped"
                        state.stopped = True
                        state.running = False
                        await _checkpoint(redis, key, token, state)
            state.running = False
            await _checkpoint(redis, key, token, state)
    except MarketingTransportError, TimeoutError, RedisError, _LeaseLost:
        logger.warning("Marketing dispatch interrupted for campaign %s", state.id)
    except Exception:
        # A provider exception may contain a recipient address; never log exception text.
        logger.error("Unexpected marketing dispatch failure for campaign %s", state.id)

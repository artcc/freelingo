"""Billing endpoints — Stripe Checkout, Customer Portal, and webhook handler.

This router is only registered in main.py when STRIPE_ENABLED=true.
The webhook endpoint verifies the Stripe signature before processing any event.
"""

from __future__ import annotations

from datetime import UTC, datetime
from typing import Literal

import stripe
from fastapi import APIRouter, Depends, HTTPException, Request, status
from pydantic import BaseModel
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.app_logger import get_logger
from app.core.config import settings
from app.core.database import get_db
from app.core.deps import get_current_user
from app.core.limiter import limiter
from app.models.billing_webhook import StripeWebhookReceipt
from app.models.user import User
from app.services import revenuecat_service, stripe_checkout_service
from app.services.subscription_service import apply_subscription_quotas, is_subscribed

router = APIRouter(prefix="/api/billing", tags=["billing"])
logger = get_logger(__name__)

STRIPE_SUBSCRIPTION_STATUSES = {
    "active",
    "canceled",
    "incomplete",
    "incomplete_expired",
    "past_due",
    "paused",
    "trialing",
    "unpaid",
}


def _stripe_client() -> None:
    """Set the Stripe API key (called once at router registration time)."""
    stripe.api_key = settings.STRIPE_SECRET_KEY


def _sget(obj: object, key: str, default=None):
    """Get a field from a Stripe event object or a plain dict (test mocks).

    In production, Stripe SDK v15+ returns StripeObject instances that no longer
    inherit from dict — use getattr(). In tests, construct_event is mocked to
    return plain Python dicts — use .get(). This helper handles both.
    """
    if isinstance(obj, dict):
        return obj.get(key, default)
    return getattr(obj, key, default)


def _normalize_subscription_status(status_value: object, fallback: str = "none") -> str:
    if not isinstance(status_value, str):
        return fallback
    if status_value in STRIPE_SUBSCRIPTION_STATUSES:
        return status_value
    logger.warning("[billing] Unknown Stripe subscription status received: %s", status_value)
    return fallback


# ── Request schemas ──────────────────────────────────────────────────────────


class CheckoutRequest(BaseModel):
    plan: Literal["monthly", "yearly"]


# ── Endpoints ────────────────────────────────────────────────────────────────


@router.post("/checkout")
@limiter.limit("60/minute")
async def create_checkout_session(
    request: Request,
    body: CheckoutRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Create a Stripe Checkout Session for the selected plan.

    Uses get_current_user (not require_subscription) so unsubscribed users
    can start a new subscription.
    """
    if revenuecat_service.revenuecat_enabled():
        try:
            await revenuecat_service.sync_user(db, current_user.id)
            await revenuecat_service.sync_customer_attributes(db, current_user.id)
            await db.commit()
        except revenuecat_service.RevenueCatError:
            await db.rollback()
            raise HTTPException(
                status_code=503, detail="RevenueCat synchronization failed"
            ) from None
    if is_subscribed(current_user, settings.STRIPE_ENABLED):
        raise HTTPException(status_code=409, detail="subscription_already_active")

    price_id = (
        settings.STRIPE_PRICE_MONTHLY if body.plan == "monthly" else settings.STRIPE_PRICE_YEARLY
    )
    if not price_id:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Stripe prices not configured",
        )

    try:
        return {"url": await stripe_checkout_service.create_checkout(db, current_user.id, price_id)}
    except stripe_checkout_service.CheckoutConflict as exc:
        await db.rollback()
        raise HTTPException(status_code=409, detail=str(exc)) from None
    except stripe.StripeError:
        await db.rollback()
        raise HTTPException(status_code=503, detail="Stripe billing unavailable") from None


@router.post("/portal")
@limiter.limit("60/minute")
async def create_portal_session(
    request: Request,
    current_user: User = Depends(get_current_user),
) -> dict:
    """Create a Stripe Customer Portal session for subscription management."""
    if revenuecat_service.revenuecat_enabled():
        try:
            management_url = await revenuecat_service.get_management_url(current_user.id)
        except revenuecat_service.RevenueCatError:
            if not current_user.stripe_customer_id:
                raise HTTPException(
                    status_code=503, detail="Billing management unavailable"
                ) from None
            logger.warning("[billing] RevenueCat management unavailable; using Stripe portal")
        else:
            if management_url:
                return {"url": management_url}
    if not current_user.stripe_customer_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No active subscription found",
        )

    try:
        session = await stripe.billing_portal.Session.create_async(
            customer=current_user.stripe_customer_id,
            return_url=f"{settings.STRIPE_BASE_URL}/settings/plan",
        )
    except stripe.StripeError:
        raise HTTPException(status_code=503, detail="Stripe billing unavailable") from None
    return {"url": session.url}


@router.post("/webhook")
@limiter.limit("200/minute")
async def stripe_webhook(
    request: Request,
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Handle Stripe webhook events.

    Security: Stripe signature is verified before any event data is processed.
    Returns HTTP 200 only after successful processing; transient processing
    failures return 500 so Stripe can retry the event.
    """
    payload = await request.body()
    sig_header = request.headers.get("stripe-signature", "")

    try:
        event = stripe.Webhook.construct_event(payload, sig_header, settings.STRIPE_WEBHOOK_SECRET)
    except ValueError:
        logger.warning("[billing] Webhook invalid payload")
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid payload")
    except stripe.SignatureVerificationError:
        logger.warning("[billing] Webhook invalid signature")
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid signature")

    event_type: str = event["type"]
    logger.info("[billing] Stripe event received: %s", event_type)

    if event_type not in {
        "checkout.session.completed",
        "customer.subscription.updated",
        "customer.subscription.deleted",
        "invoice.payment_failed",
    }:
        return {"received": True}
    event_id = _sget(event, "id")
    if not isinstance(event_id, str) or not event_id or len(event_id) > 255:
        raise HTTPException(status_code=400, detail="Invalid event ID")
    db.add(StripeWebhookReceipt(event_id=event_id))
    try:
        await db.flush()
    except IntegrityError:
        await db.rollback()
        if await db.get(StripeWebhookReceipt, event_id) is not None:
            return {"received": True}
        raise

    try:
        if event_type == "checkout.session.completed":
            await _handle_checkout_completed(db, event["data"]["object"])
        elif event_type == "customer.subscription.updated":
            await _handle_subscription_updated(db, event["data"]["object"])
        elif event_type == "customer.subscription.deleted":
            await _handle_subscription_deleted(db, event["data"]["object"])
        elif event_type == "invoice.payment_failed":
            await _handle_payment_failed(db, event["data"]["object"])
        await db.commit()
    except Exception as exc:  # noqa: BLE001
        logger.error("[billing] Error processing event %s (%s)", event_type, type(exc).__name__)
        await db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Webhook processing failed",
        ) from exc

    return {"received": True}


# ── Event handlers ───────────────────────────────────────────────────────────


def _subscription_period_end(sub: object) -> datetime | None:
    """Extract current_period_end from a Stripe Subscription object.

    In Stripe API >=2025-03-31 (SDK v12+), current_period_end moved from the
    Subscription root to each SubscriptionItem. We try both locations.
    Uses _sget so it works with both StripeObject (production) and plain dicts
    (test mocks).
    """
    period_end = _sget(sub, "current_period_end")
    if period_end is None:
        items = _sget(sub, "items")
        if items is not None:
            data = _sget(items, "data") or []
            if data:
                period_end = _sget(data[0], "current_period_end")
    if period_end is not None:
        return datetime.fromtimestamp(int(period_end), UTC).replace(tzinfo=None)
    logger.warning(
        "[billing] Could not determine current_period_end for subscription %s",
        _sget(sub, "id"),
    )
    return None


def _invoice_subscription_id(invoice: object) -> str | None:
    """Extract the related subscription ID from legacy and current Invoice shapes."""
    subscription_id = _sget(invoice, "subscription")
    if subscription_id:
        return subscription_id

    parent = _sget(invoice, "parent")
    if not parent:
        return None
    subscription_details = _sget(parent, "subscription_details")
    if not subscription_details:
        return None
    return _sget(subscription_details, "subscription")


async def _get_user_by_customer_id(db: AsyncSession, customer_id: str) -> User | None:
    result = await db.execute(
        select(User)
        .where(User.stripe_customer_id == customer_id)
        .with_for_update()
        .execution_options(populate_existing=True)
    )
    return result.scalar_one_or_none()


def _subscription_event_is_current(
    user: User,
    event_subscription_id: str | None,
    event_type: str,
    *,
    bind_if_missing: bool = False,
) -> bool:
    """Return False when a webhook belongs to an older subscription.

    Existing users may not have stripe_subscription_id yet, so events without a
    stored id remain accepted for compatibility. Once the current subscription
    is known, events for any other subscription are ignored.
    """
    if not event_subscription_id:
        return True
    if user.stripe_subscription_id:
        if user.stripe_subscription_id == event_subscription_id:
            return True
        logger.info(
            "[billing] Ignoring stale %s for user %s - event subscription=%s current=%s",
            event_type,
            user.id,
            event_subscription_id,
            user.stripe_subscription_id,
        )
        return False
    if bind_if_missing:
        user.stripe_subscription_id = event_subscription_id
    return True


async def _handle_checkout_completed(db: AsyncSession, session: object) -> None:
    customer_id: str | None = _sget(session, "customer")
    subscription_id: str | None = _sget(session, "subscription")
    if not customer_id:
        return

    user = await _get_user_by_customer_id(db, customer_id)
    if not user:
        # Try to link by metadata (customer may have been created before storing the ID)
        metadata = _sget(session, "metadata") or {}
        user_id_str: str | None = _sget(metadata, "user_id")
        if user_id_str:
            user = await db.scalar(
                select(User)
                .where(User.id == int(user_id_str))
                .with_for_update()
                .execution_options(populate_existing=True)
            )
            if user:
                if user.stripe_customer_id and user.stripe_customer_id != customer_id:
                    return  # A late session from an old Customer must not rebind the account.
                user.stripe_customer_id = customer_id

    if not user:
        logger.warning(
            "[billing] checkout.session.completed — no user found for customer %s",
            customer_id,
        )
        return

    if not subscription_id:
        logger.warning(
            "[billing] checkout.session.completed missing subscription for customer %s",
            customer_id,
        )
        return

    # Determine current status and period end from Stripe before granting access.
    sub = await stripe.Subscription.retrieve_async(subscription_id)

    if _sget(sub, "status") == "trialing" or _sget(sub, "trial_start") is not None:
        user.trial_used = True
    if user.stripe_subscription_id and user.stripe_subscription_id != subscription_id:
        # A replay of an earlier checkout must not replace the current binding,
        # even if the old session was completed before its webhook was delivered.
        if _sget(sub, "status") in ("canceled", "incomplete_expired"):
            return
        current = await stripe.Subscription.retrieve_async(user.stripe_subscription_id)
        if _sget(current, "status") not in ("canceled", "incomplete_expired"):
            return
    user.stripe_subscription_id = subscription_id
    await _apply_stripe_snapshot(db, user, sub)


async def _apply_stripe_snapshot(db: AsyncSession, user: User, subscription: object) -> None:
    if (
        _sget(subscription, "status") == "trialing"
        or _sget(subscription, "trial_start") is not None
    ):
        user.trial_used = True
    if revenuecat_service.revenuecat_enabled():
        return
    was_active = is_subscribed(user, True)
    user.revenuecat_synced_at = None
    stripe_status = _sget(subscription, "status")
    user.subscription_status = _normalize_subscription_status(
        stripe_status, user.subscription_status
    )
    # A fallback to the previous status does not confirm a Stripe subscription.
    if isinstance(stripe_status, str) and stripe_status in STRIPE_SUBSCRIPTION_STATUSES:
        user.subscription_provider = "stripe" if stripe_status in ("active", "trialing") else None
    cancel_at = _sget(subscription, "cancel_at")
    user.cancel_at_period_end = user.subscription_status != "canceled" and (
        bool(_sget(subscription, "cancel_at_period_end", False)) or cancel_at not in (None, 0)
    )
    ends_at = _subscription_period_end(subscription)
    if ends_at is not None:
        user.subscription_ends_at = ends_at
    if not was_active and is_subscribed(user, True):
        await apply_subscription_quotas(user, db, commit=False)


async def _handle_subscription_updated(db: AsyncSession, subscription: object) -> None:
    customer_id: str | None = _sget(subscription, "customer")
    if not customer_id:
        return

    user = await _get_user_by_customer_id(db, customer_id)
    if not user:
        return

    event_subscription_id: str | None = _sget(subscription, "id")
    if not _subscription_event_is_current(
        user,
        event_subscription_id,
        "customer.subscription.updated",
        bind_if_missing=True,
    ):
        return

    if revenuecat_service.revenuecat_enabled():
        return
    if not event_subscription_id:
        raise ValueError("Subscription update missing subscription ID")
    current = await stripe.Subscription.retrieve_async(event_subscription_id)
    await _apply_stripe_snapshot(db, user, current)


async def _handle_subscription_deleted(db: AsyncSession, subscription: object) -> None:
    customer_id: str | None = _sget(subscription, "customer")
    if not customer_id:
        return

    user = await _get_user_by_customer_id(db, customer_id)
    if not user:
        return

    event_subscription_id: str | None = _sget(subscription, "id")
    if not _subscription_event_is_current(
        user,
        event_subscription_id,
        "customer.subscription.deleted",
    ):
        return

    if revenuecat_service.revenuecat_enabled():
        return
    if not event_subscription_id:
        raise ValueError("Subscription deletion missing subscription ID")
    current = await stripe.Subscription.retrieve_async(event_subscription_id)
    await _apply_stripe_snapshot(db, user, current)


async def _handle_payment_failed(db: AsyncSession, invoice: object) -> None:
    customer_id: str | None = _sget(invoice, "customer")
    if not customer_id:
        return

    user = await _get_user_by_customer_id(db, customer_id)
    if not user:
        return

    event_subscription_id = _invoice_subscription_id(invoice)
    if not event_subscription_id:
        return  # An unrelated one-off invoice must not change subscription access.
    if not _subscription_event_is_current(
        user,
        event_subscription_id,
        "invoice.payment_failed",
    ):
        return

    if revenuecat_service.revenuecat_enabled():
        return
    current = await stripe.Subscription.retrieve_async(event_subscription_id)
    await _apply_stripe_snapshot(db, user, current)

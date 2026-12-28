"""Reconcile a single Premium entitlement in the account's billing environment."""

from __future__ import annotations

import asyncio
from datetime import UTC, datetime
from urllib.parse import urlsplit

import httpx
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.app_logger import get_logger
from app.core.config import settings
from app.models.user import User
from app.schemas.revenuecat import RevenueCatCustomerInfo, RevenueCatEvent, RevenueCatSubscription
from app.services.subscription_service import apply_subscription_quotas

_API_URL = "https://api.revenuecat.com/v1"
_PROVIDER_BY_STORE = {"app_store": "apple", "play_store": "android", "stripe": "stripe"}
logger = get_logger(__name__)

# A language-based reporting convention, not a customer's verified country.
_COUNTRY_ESTIMATES = {
    "en": "GB",
    "es": "ES",
    "fr": "FR",
    "pt": "PT",
    "de": "DE",
    "it": "IT",
    "ru": "RU",
    "nl": "NL",
    "pl": "PL",
    "ro": "RO",
    "tr": "TR",
    "sv": "SE",
    "da": "DK",
    "fi": "FI",
    "hr": "HR",
}


class RevenueCatError(Exception):
    """Provider/configuration failure; never contains credentials or response bodies."""


def revenuecat_enabled() -> bool:
    return settings.STRIPE_ENABLED and settings.REVENUECAT_ENABLED


async def sync_customer_attributes(db: AsyncSession, user_id: int) -> None:
    """Send current profile metadata best-effort; the caller releases the user lock."""
    if not revenuecat_enabled():
        return
    user = await db.scalar(
        select(User)
        .where(User.id == user_id)
        .with_for_update()
        .execution_options(populate_existing=True)
    )
    if user is None:
        return
    country = _COUNTRY_ESTIMATES.get(user.native_language, "")
    updated_at_ms = int(datetime.now(UTC).timestamp() * 1000)
    values = {
        "$displayName": user.display_name,
        "$email": user.email or "",
        "native_language": user.native_language,
        "country_estimate": country,
        "country_estimate_source": "native_language" if country else "",
    }
    body = {
        "attributes": {
            key: {"value": value, "updated_at_ms": updated_at_ms} for key, value in values.items()
        }
    }
    try:
        settings.validate_revenuecat()
        async with asyncio.timeout(3), httpx.AsyncClient(timeout=2) as client:
            response = await client.post(
                f"{_API_URL}/subscribers/{user.id}/attributes",
                headers={"Authorization": f"Bearer {settings.REVENUECAT_API_KEY}"},
                json=body,
            )
            response.raise_for_status()
    except (httpx.HTTPError, TimeoutError, ValueError) as exc:
        # Exceptions and provider bodies can contain profile data and credentials.
        logger.warning("[revenuecat] Customer attributes sync failed (%s)", type(exc).__name__)


async def _request(
    method: str, path: str, *, import_body: dict[str, str] | None = None
) -> RevenueCatCustomerInfo:
    try:
        settings.validate_revenuecat()
    except ValueError:
        raise RevenueCatError("RevenueCat configuration is incomplete") from None

    key = settings.REVENUECAT_API_KEY
    headers = {}
    if import_body is not None:
        key = settings.REVENUECAT_STRIPE_PUBLIC_API_KEY
        if not key:
            raise RevenueCatError("RevenueCat Stripe import key is not configured")
        headers["X-Platform"] = "stripe"
    headers["Authorization"] = f"Bearer {key}"

    try:
        async with asyncio.timeout(10), httpx.AsyncClient(timeout=8) as client:
            response = await client.request(
                method, f"{_API_URL}{path}", headers=headers, json=import_body
            )
            response.raise_for_status()
            return RevenueCatCustomerInfo.model_validate(response.json())
    except (httpx.HTTPError, TimeoutError, ValueError) as exc:
        logger.warning(
            "revenuecat.request_failed",
            operation="stripe_import" if import_body is not None else "customer_info",
            error=type(exc).__name__,
            http_status=(
                exc.response.status_code if isinstance(exc, httpx.HTTPStatusError) else None
            ),
        )
        raise RevenueCatError("RevenueCat request failed or returned invalid data") from None


async def get_customer_info(user_id: int) -> RevenueCatCustomerInfo:
    return await _request("GET", f"/subscribers/{user_id}")


def _uses_apple_sandbox(user_id: int) -> bool:
    return (
        settings.REVENUECAT_ENVIRONMENT == "PRODUCTION"
        and user_id in settings.REVENUECAT_SANDBOX_USER_IDS
    )


def _accepts_event(user_id: int, event: RevenueCatEvent) -> bool:
    # Transfers can omit transaction fields. Always verify the subscription on the V1 read.
    if _uses_apple_sandbox(user_id):
        return event.environment in (None, "SANDBOX") and event.store in (None, "APP_STORE")
    return event.environment in (None, settings.REVENUECAT_ENVIRONMENT)


def _is_apple_sandbox_subscription(subscription: RevenueCatSubscription | None) -> bool:
    return (
        subscription is not None and subscription.is_sandbox and subscription.store == "app_store"
    )


def event_user_ids(event: RevenueCatEvent) -> list[int]:
    """Resolve canonical account IDs, including both sides of transfers/redemptions."""
    identifiers = [event.app_user_id, event.original_app_user_id]
    for values in (
        event.aliases,
        event.transferred_from,
        event.transferred_to,
        event.redeemed_from,
        event.redeemed_by,
    ):
        identifiers.extend(values or [])
    user_ids = sorted(
        {
            int(value)
            for value in identifiers
            if value
            and value.isascii()
            and value.isdecimal()
            and len(value) <= 10
            and 0 < int(value) <= 2_147_483_647
            and str(int(value)) == value
        }
    )
    accepted = [user_id for user_id in user_ids if _accepts_event(user_id, event)]
    if len(accepted) < len(user_ids):
        environment = event.environment
        logger.info(
            "revenuecat.webhook_filtered",
            reason="environment_or_store_mismatch",
            environment=environment if environment in {None, "SANDBOX", "PRODUCTION"} else "other",
            accepted=len(accepted),
            skipped=len(user_ids) - len(accepted),
        )
    return accepted


def _access_state(
    info: RevenueCatCustomerInfo, user_id: int
) -> tuple[str, datetime | None, bool, str | None]:
    subscriber = info.subscriber
    entitlement = subscriber.entitlements.get(settings.REVENUECAT_ENTITLEMENT_ID)
    if entitlement is None:
        return "none", None, False, None

    subscription = subscriber.subscriptions.get(entitlement.product_identifier)
    sandbox = settings.REVENUECAT_ENVIRONMENT == "SANDBOX"
    apple_sandbox = _uses_apple_sandbox(user_id)
    if apple_sandbox:
        environment_matches = _is_apple_sandbox_subscription(subscription)
    elif subscription is not None:
        environment_matches = subscription.is_sandbox == sandbox
    else:
        purchases = subscriber.non_subscriptions.get(entitlement.product_identifier, [])
        environment_matches = any(purchase.is_sandbox == sandbox for purchase in purchases)

    ends_at = entitlement.expires_date
    if ends_at is not None and entitlement.grace_period_expires_date is not None:
        ends_at = max(ends_at, entitlement.grace_period_expires_date)

    # V1 can aggregate sandbox and production purchases on one customer. Never let
    # a mismatched snapshot grant or revoke access in this deployment.
    if not environment_matches:
        store = subscription.store if subscription else None
        if store not in {None, "test_store"} and store not in _PROVIDER_BY_STORE:
            store = "other"
        logger.warning(
            "revenuecat.entitlement_mismatch",
            expected="APPLE_SANDBOX" if apple_sandbox else settings.REVENUECAT_ENVIRONMENT,
            subscription_sandbox=subscription.is_sandbox if subscription else None,
            store=store,
            expired=ends_at is not None and ends_at <= datetime.now(UTC),
        )
        raise RevenueCatError("Entitlement has no purchase in the configured environment")

    if ends_at is not None:
        ends_at = ends_at.astimezone(UTC).replace(tzinfo=None)

    active = ends_at is None or ends_at > datetime.now(UTC).replace(tzinfo=None)
    if not active:
        # A historic billing issue does not prove that the store can still
        # recover this subscription. Checkout verifies billing recovery live.
        return "canceled", ends_at, False, None

    status = "trialing" if subscription and subscription.period_type == "trial" else "active"
    canceling = bool(subscription and subscription.unsubscribe_detected_at is not None)
    provider = None
    if subscription is not None and ends_at is not None:
        provider = _PROVIDER_BY_STORE.get(subscription.store)
    return status, ends_at, canceling, provider


async def sync_user(db: AsyncSession, user_id: int, *, import_stripe: bool = False) -> User | None:
    """Lock before fetching, then stage the snapshot in the caller's transaction."""
    user = await db.scalar(
        select(User)
        .where(User.id == user_id)
        .with_for_update()
        .execution_options(populate_existing=True)
    )
    if user is None:
        return None
    if import_stripe:
        if not user.stripe_subscription_id:
            raise RevenueCatError("User has no Stripe subscription to import")
        await _request(
            "POST",
            "/receipts",
            import_body={
                "app_user_id": str(user.id),
                "fetch_token": user.stripe_subscription_id,
            },
        )
    info = await get_customer_info(user.id)
    try:
        synced_at = datetime.fromtimestamp(info.request_date_ms / 1000, UTC).replace(tzinfo=None)
    except OverflowError, OSError, ValueError:
        raise RevenueCatError("RevenueCat returned an invalid snapshot timestamp") from None
    if user.revenuecat_synced_at is not None and synced_at < user.revenuecat_synced_at:
        logger.warning("revenuecat.snapshot_skipped", reason="older_than_last_sync")
        return user

    status, ends_at, canceling, provider = _access_state(info, user.id)
    apple_sandbox = _uses_apple_sandbox(user.id)
    if status != user.subscription_status or apple_sandbox:
        logger.info(
            "revenuecat.snapshot_evaluated",
            apple_sandbox=apple_sandbox,
            status=status,
            cancel_at_period_end=canceling,
        )
    was_active = user.subscription_status in ("active", "trialing")
    user.subscription_status = status
    user.subscription_provider = provider
    user.subscription_ends_at = ends_at
    user.cancel_at_period_end = canceling
    user.revenuecat_synced_at = synced_at
    if not was_active and status in ("active", "trialing"):
        await apply_subscription_quotas(user, db, commit=False)
    return user


async def get_management_url(user_id: int) -> str | None:
    url = (await get_customer_info(user_id)).subscriber.management_url
    if url is None:
        return None
    try:
        parsed = urlsplit(url)
        valid = parsed.scheme == "https" and parsed.hostname and not parsed.username
    except ValueError:
        valid = False
    if not valid:
        raise RevenueCatError("RevenueCat returned an invalid management URL")
    return url


async def has_uncanceled_subscription(user: User) -> bool:
    """Check renewable billing, independently of the Premium access snapshot."""
    if not settings.REVENUECAT_API_KEY:
        raise RevenueCatError("RevenueCat configuration is incomplete")
    info = await get_customer_info(user.id)
    try:
        snapshot_at = datetime.fromtimestamp(info.request_date_ms / 1000, UTC).replace(tzinfo=None)
    except OverflowError, OSError, ValueError:
        raise RevenueCatError("RevenueCat returned an invalid snapshot timestamp") from None
    if user.revenuecat_synced_at is not None and snapshot_at < user.revenuecat_synced_at:
        raise RevenueCatError("RevenueCat returned an obsolete billing snapshot")
    # Reuse entitlement/environment validation without changing access or quotas.
    _access_state(info, user.id)
    sandbox = settings.REVENUECAT_ENVIRONMENT == "SANDBOX"
    apple_sandbox = _uses_apple_sandbox(user.id)
    now = datetime.now(UTC)
    for product_id, subscription in info.subscriber.subscriptions.items():
        if subscription.unsubscribe_detected_at is not None:
            continue
        # A test account must still be protected against orphaning real charges.
        if subscription.is_sandbox != sandbox and not (
            apple_sandbox and _is_apple_sandbox_subscription(subscription)
        ):
            continue
        # Expired access does not end a store's payment recovery or future charges.
        if subscription.billing_issues_detected_at is not None:
            return True
        expiration = subscription.expires_date
        if expiration is None:
            entitlement = next(
                (
                    value
                    for value in info.subscriber.entitlements.values()
                    if value.product_identifier == product_id
                ),
                None,
            )
            if entitlement is not None:
                expiration = entitlement.expires_date
        if expiration is None or expiration > now:
            return True
    return False

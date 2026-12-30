"""Apply DB-stored LLM settings (admin-managed) to the live adapter.

Fork addition: lets an admin change provider/base_url/model/api_key from
/admin/llm without editing .env or rebuilding — useful when upstream
pricing changes force a model swap. Environment values remain the default
until an admin saves a row.
"""

from __future__ import annotations

import logging
from datetime import UTC, datetime, timedelta

import httpx
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.models.llm_setting import LLMSetting
from app.models.llm_usage import LLMUsage
from app.services.llm_adapter import llm_adapter

logger = logging.getLogger(__name__)


def apply_to_live(row: LLMSetting) -> None:
    provider = row.provider.strip().lower()
    # NOTE: LLMAdapter holds its own model_copy() of settings taken at import,
    # so mutations must be applied to BOTH objects or the adapter keeps
    # serving the stale env values (found via a 401 against api.openai.com).
    targets = [settings, llm_adapter._settings]
    for target in targets:
        target.LLM_PROVIDER = provider  # type: ignore[assignment]
        setattr(target, f"{provider.upper()}_MODEL", row.model.strip())
        if row.base_url.strip():
            if provider == "ollama":
                target.OLLAMA_BASE_URL = row.base_url.strip()
            elif provider == "openai":
                target.OPENAI_BASE_URL = row.base_url.strip()
        if row.api_key:
            if provider in ("ollama", "openai"):
                target.OPENAI_API_KEY = row.api_key
            elif provider == "anthropic":
                target.ANTHROPIC_API_KEY = row.api_key
            elif provider == "deepseek":
                target.DEEPSEEK_API_KEY = row.api_key
    llm_adapter.provider = provider
    llm_adapter.__dict__.pop("client", None)
    llm_adapter.__dict__.pop("model", None)


async def load_and_apply(db: AsyncSession) -> LLMSetting | None:
    row = await db.get(LLMSetting, 1)
    if row is not None:
        apply_to_live(row)
        logger.info("Applied DB LLM settings (provider=%s model=%s)", row.provider, row.model)
    return row


async def save_and_apply(
    db: AsyncSession, *, user_id: int | None, provider: str, base_url: str, model: str, api_key: str | None
) -> LLMSetting:
    row = await db.get(LLMSetting, 1)
    if row is None:
        row = LLMSetting(id=1, provider=provider, base_url=base_url, model=model, api_key=api_key or "")
        db.add(row)
    else:
        row.provider = provider
        row.base_url = base_url
        row.model = model
        if api_key:  # empty/None means "keep existing key"
            row.api_key = api_key
        row.updated_by = user_id
    await db.commit()
    await db.refresh(row)
    apply_to_live(row)
    return row


DEFAULT_BASE_URLS = {
    "openai": "https://api.openai.com/v1",
    "deepseek": "https://api.deepseek.com/v1",
    "anthropic": "https://api.anthropic.com/v1",
}


def _effective_key(provider: str, row: LLMSetting | None) -> str:
    if row is not None and row.api_key:
        return row.api_key
    return {
        "ollama": settings.OPENAI_API_KEY,
        "openai": settings.OPENAI_API_KEY,
        "anthropic": settings.ANTHROPIC_API_KEY,
        "deepseek": settings.DEEPSEEK_API_KEY,
    }.get(provider, "")


async def fetch_models(provider: str, base_url: str, row: LLMSetting | None) -> list[str]:
    """List models from the provider's OpenAI-compatible /models endpoint.

    Server-side only; the key never leaves the backend. Anthropic uses its
    native models API; ollama/openai/deepseek share the OpenAI shape.
    """
    base = (base_url or "").rstrip("/")
    if not base:
        if provider == "ollama":
            base = settings.OLLAMA_BASE_URL.rstrip("/")
        else:
            base = DEFAULT_BASE_URLS.get(provider, "")
    key = _effective_key(provider, row)
    headers: dict[str, str] = {}
    if provider == "anthropic":
        headers = {"x-api-key": key, "anthropic-version": "2023-06-01"}
    else:
        headers = {"Authorization": f"Bearer {key}"}
        # opencode-go zen routing header (same as chat path)
        headers["x-opencode-session"] = "freelingo-french-stack"
    if not base.endswith("/v1"):
        base = f"{base}/v1"
    url = f"{base}/models"
    async with httpx.AsyncClient(timeout=20) as client:
        resp = await client.get(url, headers=headers)
        resp.raise_for_status()
        data = resp.json()
    items = data.get("data") or data.get("models") or []
    ids = [str(m.get("id")) for m in items if isinstance(m, dict) and m.get("id")]
    return sorted(ids)


async def usage_summary(db: AsyncSession, days: int = 7) -> list[dict]:
    # llm_usage.created_at is TIMESTAMP WITHOUT TIME ZONE: use naive UTC
    since = datetime.now(UTC).replace(tzinfo=None) - timedelta(days=days)
    stmt = (
        select(
            LLMUsage.source,
            LLMUsage.model,
            func.count(LLMUsage.id),
            func.coalesce(func.sum(LLMUsage.total_tokens), 0),
        )
        .where(LLMUsage.created_at >= since)
        .group_by(LLMUsage.source, LLMUsage.model)
    )
    rows = (await db.execute(stmt)).all()
    return [
        {"source": s, "model": m or "unknown", "calls": int(c), "tokens": int(t)} for s, m, c, t in rows
    ]


def masked(row: LLMSetting | None) -> dict:
    if row is None:
        env_key = _effective_key(settings.LLM_PROVIDER, None)
        return {
            "provider": settings.LLM_PROVIDER,
            "base_url": getattr(settings, "OLLAMA_BASE_URL", "") if settings.LLM_PROVIDER == "ollama" else getattr(settings, "OPENAI_BASE_URL", ""),
            "model": getattr(settings, f"{settings.LLM_PROVIDER.upper()}_MODEL", ""),
            "api_key_set": bool(env_key),
            "api_key_last4": env_key[-4:] if len(env_key) >= 4 else "",
            "source": "env",
        }
    effective_key = row.api_key or _effective_key(row.provider, None)
    return {
        "provider": row.provider,
        "base_url": row.base_url,
        "model": row.model,
        "api_key_set": bool(effective_key),
        "api_key_last4": effective_key[-4:] if len(effective_key) >= 4 else "",
        "source": "db",
        "updated_at": row.updated_at.isoformat() if row.updated_at else None,
    }

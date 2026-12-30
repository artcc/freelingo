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

# Snapshot of the native env configuration at import time (before any DB row
# is applied). Blank DB fields fall back to these, and reset_to_env()
# restores them — otherwise a once-saved override could never be cleared.
_ENV_SNAPSHOT = {
    "provider": settings.LLM_PROVIDER,
    "OLLAMA_BASE_URL": settings.OLLAMA_BASE_URL,
    "OPENAI_BASE_URL": settings.OPENAI_BASE_URL,
    "OPENAI_API_KEY": settings.OPENAI_API_KEY,
    "ANTHROPIC_API_KEY": settings.ANTHROPIC_API_KEY,
    "DEEPSEEK_API_KEY": settings.DEEPSEEK_API_KEY,
}
_KEY_ATTR = {
    "ollama": "OPENAI_API_KEY",
    "openai": "OPENAI_API_KEY",
    "anthropic": "ANTHROPIC_API_KEY",
    "deepseek": "DEEPSEEK_API_KEY",
}


def _apply_values(provider: str, *, model: str, base_url: str | None, api_key: str | None) -> None:
    # NOTE: LLMAdapter holds its own model_copy() of settings taken at import,
    # so mutations must be applied to BOTH objects or the adapter keeps
    # serving the stale env values (found via a 401 against api.openai.com).
    # base_url/api_key of None or "" restore the env snapshot for that field.
    targets = [settings, llm_adapter._settings]
    for target in targets:
        target.LLM_PROVIDER = provider  # type: ignore[assignment]
        setattr(target, f"{provider.upper()}_MODEL", model)
        base_attr = {"ollama": "OLLAMA_BASE_URL", "openai": "OPENAI_BASE_URL"}.get(provider)
        if base_attr:
            setattr(target, base_attr, base_url.strip() if base_url and base_url.strip() else _ENV_SNAPSHOT[base_attr])
        key_attr = _KEY_ATTR.get(provider)
        if key_attr:
            setattr(target, key_attr, api_key if api_key else _ENV_SNAPSHOT[key_attr])
    llm_adapter.provider = provider
    llm_adapter.__dict__.pop("client", None)
    llm_adapter.__dict__.pop("model", None)


def apply_to_live(row: LLMSetting) -> None:
    _apply_values(
        row.provider.strip().lower(),
        model=row.model.strip(),
        base_url=row.base_url,
        api_key=row.api_key or None,
    )


def reset_to_env() -> None:
    provider = str(_ENV_SNAPSHOT["provider"]).lower()
    _apply_values(
        provider,
        model=getattr(settings, f"{provider.upper()}_MODEL", ""),
        base_url=None,
        api_key=None,
    )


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


async def test_chat(
    provider: str, base_url: str, model: str, api_key: str | None, row: LLMSetting | None
) -> tuple[str, str, str]:
    """Run a minimal chat against a *candidate* config (form values).

    Falls back to the stored row / env for fields the form left blank, so an
    admin can validate a new provider+key before saving. Uses a throwaway
    adapter instance; live config is untouched.
    """
    from app.services.llm_adapter import LLMAdapter

    effective_base = base_url or (row.base_url if row else "")
    effective_model = model or (row.model if row else getattr(settings, f"{provider.upper()}_MODEL", ""))
    effective_key = api_key or _effective_key(provider, row)

    adapter = LLMAdapter()
    adapter._settings.LLM_PROVIDER = provider  # type: ignore[assignment]
    setattr(adapter._settings, f"{provider.upper()}_MODEL", effective_model)
    if provider == "ollama" and effective_base:
        adapter._settings.OLLAMA_BASE_URL = effective_base
    if provider == "openai" and effective_base:
        adapter._settings.OPENAI_BASE_URL = effective_base
    key_attr = _KEY_ATTR.get(provider)
    if key_attr and effective_key:
        setattr(adapter._settings, key_attr, effective_key)
    adapter.provider = provider
    adapter.initialize()
    reply = await adapter.chat([{"role": "user", "content": "Reply with exactly: OK"}], stream=False)
    return provider, effective_model, str(reply)[:80]


async def fetch_models(
    provider: str, base_url: str, row: LLMSetting | None, api_key_override: str | None = None
) -> list[str]:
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
    key = api_key_override or _effective_key(provider, row)
    headers: dict[str, str] = {}
    if provider == "anthropic":
        headers = {"x-api-key": key, "anthropic-version": "2023-06-01"}
    else:
        headers = {"Authorization": f"Bearer {key}"}
        # opencode-go zen routing header (same as chat path), only when configured
        if settings.LLM_SESSION_HEADER:
            headers["x-opencode-session"] = settings.LLM_SESSION_HEADER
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

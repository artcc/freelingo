"""Apply DB-stored LLM settings (admin-managed) to the live adapter.

Fork addition: lets an admin change provider/base_url/model/api_key from
/admin/llm without editing .env or rebuilding — useful when upstream
pricing changes force a model swap. Environment values remain the default
until an admin saves a row.
"""

from __future__ import annotations

import logging

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.models.llm_setting import LLMSetting
from app.services.llm_adapter import llm_adapter

logger = logging.getLogger(__name__)


def apply_to_live(row: LLMSetting) -> None:
    provider = row.provider.strip().lower()
    settings.LLM_PROVIDER = provider  # type: ignore[assignment]
    setattr(settings, f"{provider.upper()}_MODEL", row.model.strip())
    if row.base_url.strip():
        if provider == "ollama":
            settings.OLLAMA_BASE_URL = row.base_url.strip()
        elif provider == "openai":
            settings.OPENAI_BASE_URL = row.base_url.strip()
    if row.api_key:
        if provider in ("ollama", "openai"):
            settings.OPENAI_API_KEY = row.api_key
        elif provider == "anthropic":
            settings.ANTHROPIC_API_KEY = row.api_key
        elif provider == "deepseek":
            settings.DEEPSEEK_API_KEY = row.api_key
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


def masked(row: LLMSetting | None) -> dict:
    if row is None:
        return {
            "provider": settings.LLM_PROVIDER,
            "base_url": getattr(settings, "OLLAMA_BASE_URL", "") if settings.LLM_PROVIDER == "ollama" else getattr(settings, "OPENAI_BASE_URL", ""),
            "model": getattr(settings, f"{settings.LLM_PROVIDER.upper()}_MODEL", ""),
            "api_key_set": False,
            "api_key_last4": "",
            "source": "env",
        }
    return {
        "provider": row.provider,
        "base_url": row.base_url,
        "model": row.model,
        "api_key_set": bool(row.api_key),
        "api_key_last4": row.api_key[-4:] if len(row.api_key) >= 4 else "",
        "source": "db",
        "updated_at": row.updated_at.isoformat() if row.updated_at else None,
    }

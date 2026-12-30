"""Admin LLM settings: provider/model/base_url/api_key, hot-applied.

Fork addition. The API key is write-only over the API: GET never returns it
(only set/last4), PUT with an empty/missing key keeps the stored one.
"""

from __future__ import annotations

from typing import Literal

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.deps import require_admin
from app.models.llm_setting import LLMSetting
from app.models.user import User
from app.services import llm_settings_service
from app.services.llm_adapter import LLMError, llm_adapter

router = APIRouter(prefix="/api/admin/llm-settings", tags=["admin-llm-settings"])

Provider = Literal["ollama", "openai", "anthropic", "deepseek"]


class LLMSettingsUpdate(BaseModel):
    provider: Provider
    base_url: str = Field(default="", max_length=500)
    model: str = Field(min_length=1, max_length=200)
    api_key: str | None = Field(default=None, max_length=512)


@router.get("")
async def get_llm_settings(
    db: AsyncSession = Depends(get_db),
    _admin: User = Depends(require_admin),
) -> dict:
    row = await llm_settings_service.load_and_apply(db)
    result = llm_settings_service.masked(row)
    result["usage_7d"] = await llm_settings_service.usage_summary(db)
    return result


@router.get("/models")
async def list_llm_models(
    provider: Provider = "ollama",
    base_url: str = "",
    db: AsyncSession = Depends(get_db),
    _admin: User = Depends(require_admin),
) -> dict:
    row = await db.get(LLMSetting, 1)
    try:
        models = await llm_settings_service.fetch_models(provider, base_url, row)
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Model list failed: {exc}") from exc
    return {"provider": provider, "models": models}


@router.put("")
async def update_llm_settings(
    payload: LLMSettingsUpdate,
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(require_admin),
) -> dict:
    row = await llm_settings_service.save_and_apply(
        db,
        user_id=admin.id,
        provider=payload.provider,
        base_url=payload.base_url,
        model=payload.model,
        api_key=payload.api_key,
    )
    return llm_settings_service.masked(row)


@router.post("/test")
async def test_llm_settings(
    db: AsyncSession = Depends(get_db),
    _admin: User = Depends(require_admin),
) -> dict:
    await llm_settings_service.load_and_apply(db)
    try:
        result = await llm_adapter.chat([{"role": "user", "content": "Reply with exactly: OK"}], stream=False)
    except (LLMError, ValueError) as exc:
        raise HTTPException(status_code=502, detail=f"LLM test failed: {exc}") from exc
    return {"ok": True, "model": llm_adapter.model, "provider": llm_adapter.provider, "reply": str(result)[:80]}

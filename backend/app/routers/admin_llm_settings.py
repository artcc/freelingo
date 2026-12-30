"""Admin LLM settings: provider/model/base_url/api_key, hot-applied.

Fork addition. The API key is write-only over the API: GET never returns it
(only set/last4), PUT with an empty/missing key keeps the stored one.
Test and model-list actions take the *form* values so an admin can validate
a candidate config before saving; GET is read-only.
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
from app.services.llm_adapter import LLMError

router = APIRouter(prefix="/api/admin/llm-settings", tags=["admin-llm-settings"])

Provider = Literal["ollama", "openai", "anthropic", "deepseek"]


class LLMSettingsUpdate(BaseModel):
    provider: Provider
    base_url: str = Field(default="", max_length=500)
    model: str = Field(min_length=1, max_length=200)
    api_key: str | None = Field(default=None, max_length=512)


class LLMSettingsProbe(BaseModel):
    """Candidate config from the form (unsaved values allowed)."""

    provider: Provider
    base_url: str = Field(default="", max_length=500)
    model: str = Field(default="", max_length=200)
    api_key: str | None = Field(default=None, max_length=512)


@router.get("")
async def get_llm_settings(
    db: AsyncSession = Depends(get_db),
    _admin: User = Depends(require_admin),
) -> dict:
    # Read-only: never mutate live config from a GET.
    row = await db.get(LLMSetting, 1)
    result = llm_settings_service.masked(row)
    result["usage_7d"] = await llm_settings_service.usage_summary(db)
    return result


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


@router.delete("")
async def reset_llm_settings(
    db: AsyncSession = Depends(get_db),
    _admin: User = Depends(require_admin),
) -> dict:
    row = await db.get(LLMSetting, 1)
    if row is not None:
        await db.delete(row)
        await db.commit()
    llm_settings_service.reset_to_env()
    return llm_settings_service.masked(None)


@router.post("/models")
async def list_llm_models(
    payload: LLMSettingsProbe,
    db: AsyncSession = Depends(get_db),
    _admin: User = Depends(require_admin),
) -> dict:
    row = await db.get(LLMSetting, 1)
    try:
        models = await llm_settings_service.fetch_models(
            payload.provider, payload.base_url, row, api_key_override=payload.api_key or None
        )
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Model list failed: {exc}") from exc
    return {"provider": payload.provider, "models": models}


@router.post("/test")
async def test_llm_settings(
    payload: LLMSettingsProbe,
    db: AsyncSession = Depends(get_db),
    _admin: User = Depends(require_admin),
) -> dict:
    row = await db.get(LLMSetting, 1)
    try:
        provider, model, reply = await llm_settings_service.test_chat(
            payload.provider, payload.base_url, payload.model, payload.api_key, row
        )
    except (LLMError, ValueError) as exc:
        raise HTTPException(status_code=502, detail=f"LLM test failed: {exc}") from exc
    return {"ok": True, "model": model, "provider": provider, "reply": reply}

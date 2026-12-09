import asyncio
from itertools import batched

from fastapi import APIRouter, Depends, HTTPException, Request, status

from app.core.deps import require_admin
from app.core.limiter import limiter
from app.schemas.auth import SUPPORTED_LANGUAGES
from app.schemas.marketing import (
    MarketingContent,
    MarketingPreviewRequest,
    MarketingPreviewResponse,
    MarketingTranslateRequest,
    MarketingTranslationBatch,
    MarketingTranslationResponse,
)
from app.services.llm_adapter import LLMError, LLMResponseError, llm_adapter
from app.services.marketing_email_service import marketing_links, render_marketing_email
from app.services.prompts.marketing import marketing_translation_messages

router = APIRouter(
    prefix="/api/admin/marketing", tags=["admin"], dependencies=[Depends(require_admin)]
)

_TRANSLATION_TIMEOUT_SECONDS = 240


@router.post("/translate", response_model=MarketingTranslationResponse)
@limiter.limit("3/minute")
async def translate_marketing(request: Request, data: MarketingTranslateRequest):
    source = MarketingContent(subject=data.subject, body=data.body)
    subject_links = marketing_links(source.subject)
    body_links = marketing_links(source.body)
    targets = sorted(SUPPORTED_LANGUAGES - {data.source_locale})
    # Keep expected output per call near one full-length message for long copy.
    batch_size = max(1, min(5, 5000 // (len(source.subject) + len(source.body))))
    concurrency = asyncio.Semaphore(3)
    deadline = asyncio.get_running_loop().time() + _TRANSLATION_TIMEOUT_SECONDS

    async def translate_batch(locales: tuple[str, ...]) -> dict[str, MarketingContent]:
        messages = marketing_translation_messages(
            data.source_locale, locales, data.subject, data.body
        )
        async with concurrency:
            batch = await llm_adapter.structured_output(
                messages, MarketingTranslationBatch, deadline=deadline
            )
        if batch.translations.keys() != set(locales):
            raise LLMResponseError("Unexpected translation locales")
        for content in batch.translations.values():
            if (
                marketing_links(content.subject) != subject_links
                or marketing_links(content.body) != body_links
            ):
                raise LLMResponseError("Translation changed a link")
        return batch.translations

    try:
        async with asyncio.timeout_at(deadline), asyncio.TaskGroup() as group:
            tasks = [
                group.create_task(translate_batch(locales))
                for locales in batched(targets, batch_size, strict=False)
            ]
    except* LLMError, TimeoutError:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY, detail="Could not translate marketing email"
        ) from None

    translations = {data.source_locale: source}
    for task in tasks:
        translations.update(task.result())
    return MarketingTranslationResponse(translations=translations)


@router.post("/preview", response_model=MarketingPreviewResponse)
@limiter.limit("60/minute")
async def preview_marketing(request: Request, data: MarketingPreviewRequest):
    return MarketingPreviewResponse(
        subject=data.subject, html=render_marketing_email(data.locale, data.subject, data.body)
    )

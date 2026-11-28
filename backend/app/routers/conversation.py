from __future__ import annotations

import asyncio
import struct
from uuid import UUID

from fastapi import APIRouter, Depends, Request, WebSocket, WebSocketDisconnect
from fastapi.responses import JSONResponse
from jwt.exceptions import PyJWTError
from pydantic import BaseModel
from redis.asyncio import Redis
from sqlalchemy import select

from app.core.app_logger import get_logger
from app.core.config import settings
from app.core.deps import (
    MAINTENANCE_KEY,
    get_current_user,
    get_redis,
    require_not_maintenance,
)
from app.core.limiter import limiter
from app.core.security import decode_access_token
from app.models.conversation import Conversation as ConversationModel
from app.models.study_plan import StudyPlan
from app.models.user import User
from app.models.user_language import UserLanguage
from app.schemas.auth import SUPPORTED_TARGET_LANGUAGES
from app.schemas.tts_stt import CLOUD_TTS_VOICES
from app.services.assessment_voice_trial import (
    AssessmentVoiceTrial,
    consume_assessment_voice_trial_token,
    validate_assessment_voice_trial_token,
)
from app.services.conversation_pipeline import ConversationPipeline
from app.services.freemium_service import (
    check_situations_quota,
    check_voice_quota,
    is_freemium_trial_active,
    record_situation_usage,
)
from app.services.grammar_voice_practice import load_grammar_voice_practice
from app.services.language_helpers import lesson_practice_title, voice_session_title
from app.services.lesson_voice_practice import load_lesson_voice_practice
from app.services.llm_adapter import llm_adapter
from app.services.memory_service import get_user_memories
from app.services.quota_service import check_all_quotas
from app.services.situations import load_situation_practice
from app.services.subscription_service import is_subscribed
from app.utils.db import db_session
from app.utils.redis import redis_client as _redis_client

logger = get_logger(__name__)

router = APIRouter(tags=["conversation"])
WARMUP_TIMEOUT_SECONDS = 60


# ── Shared voice access check ──────────────────────────────────────────────────


async def _check_voice_access(
    user: User,
    redis_client: Redis,
    voice_trial_token: str | None = None,
) -> tuple[bool, bool, AssessmentVoiceTrial | None, int, dict[str, str | int] | None]:
    """Check whether a user can access voice conversation.

    Returns (allowed, freemium_ok, voice_trial, freemium_remaining_seconds, failure).
    - allowed: overall access granted
    - freemium_ok: access via freemium voice quota (for usage recording)
    - voice_trial: access via one-time assessment demo (None if not used)
    - freemium_remaining_seconds: remaining seconds when access is via voice quota
    - failure: additive denial metadata, including quota seconds only when known

    Check order: subscribed → freemium trial → freemium voice quota → assessment trial.
    """
    if is_subscribed(user, settings.STRIPE_ENABLED):
        return True, False, None, 0, None

    if is_freemium_trial_active(user.freemium_trial_ends_at):
        return True, False, None, 0, None

    vq = None
    unavailable = False
    try:
        vq = await check_voice_quota(redis_client, user.id)
        if vq.allowed:
            return True, True, None, vq.remaining, None
    except Exception:
        unavailable = True
        logger.exception("[voice_access] Redis unavailable during freemium quota check")

    try:
        trial = await validate_assessment_voice_trial_token(
            redis_client,
            user=user,
            token=voice_trial_token,
            stripe_enabled=settings.STRIPE_ENABLED,
        )
        if trial:
            return True, False, trial, 0, None
    except Exception:
        unavailable = True
        logger.exception("[voice_access] Redis unavailable during assessment trial validation")

    failure: dict[str, str | int] = {
        "reason": "freemium_unavailable" if unavailable else "freemium_exhausted",
        "feature": "voice",
    }
    if vq is not None:
        failure.update(remaining=vq.remaining, limit=vq.limit)
    return False, False, None, 0, failure


class ConversationWarmupRequest(BaseModel):
    trial_token: str | None = None


def _make_silence_wav(duration_ms: int = 100, sample_rate: int = 16000) -> bytes:
    """Return a minimal valid PCM WAV with silence (for STT warmup)."""
    num_samples = sample_rate * duration_ms // 1000
    data = b"\x00" * (num_samples * 2)  # 16-bit mono
    byte_rate = sample_rate * 2
    header = struct.pack(
        "<4sI4s4sIHHIIHH4sI",
        b"RIFF",
        36 + len(data),
        b"WAVE",
        b"fmt ",
        16,
        1,
        1,
        sample_rate,
        byte_rate,
        2,
        16,
        b"data",
        len(data),
    )
    return header + data


@router.post("/api/conversation/warmup")
@limiter.limit("20/minute")
async def conversation_warmup(
    request: Request,
    data: ConversationWarmupRequest | None = None,
    _maintenance: None = Depends(require_not_maintenance),
    current_user: User = Depends(get_current_user),
    redis=Depends(get_redis),
) -> JSONResponse:
    """Pre-heat TTS and STT services before a conversation session starts.

    Awaits best-effort provider probes within a shared time budget before
    the frontend opens the WebSocket. This is not a strict health check.
    """
    allowed, _, _, _, failure = await _check_voice_access(
        current_user,
        redis,
        voice_trial_token=data.trial_token if data else None,
    )
    if not allowed:
        return JSONResponse({"detail": "subscription_required", **(failure or {})}, status_code=402)

    tts_service = getattr(request.app.state, "tts_service", None)
    stt_service = getattr(request.app.state, "stt_service", None)

    tasks = []
    if tts_service:
        tasks.append(_warmup_tts(tts_service))
    if stt_service:
        tasks.append(_warmup_stt(stt_service))
    if tasks:
        try:
            await asyncio.wait_for(asyncio.gather(*tasks), timeout=WARMUP_TIMEOUT_SECONDS)
        except TimeoutError:
            logger.warning(
                "[warmup] Provider preparation timed out after %s s", WARMUP_TIMEOUT_SECONDS
            )

    return JSONResponse({"status": "ready"})


async def _warmup_tts(tts_service: object) -> None:
    try:
        # OpenAI TTS warmup is just a lightweight model check; calling health
        # avoids a full synthesis request during session start.
        if hasattr(tts_service, "model"):
            await tts_service.health()  # type: ignore[union-attr]
        else:
            # Local Kokoro benefits from a real synthesis once to warm model
            # caches on first use.
            await tts_service.synthesize("ready")  # type: ignore[union-attr]
        logger.info("[warmup] TTS ready")
    except Exception as exc:
        logger.warning("[warmup] TTS warmup error: %s", exc)


async def _warmup_stt(stt_service: object) -> None:
    try:
        wav = _make_silence_wav()
        await stt_service.transcribe(  # type: ignore[union-attr]
            wav,
            "warmup.wav",
            "audio/wav",
            language="en",
        )
        logger.info("[warmup] STT ready")
    except Exception as exc:
        logger.warning("[warmup] STT warmup error: %s", exc)


@router.websocket("/ws/conversation")
async def conversation_ws(
    websocket: WebSocket,
) -> None:
    # --- Accept first, then authenticate via first JSON message ---
    await websocket.accept()

    initial_context_raw: list | None = None
    try:
        auth_msg = await asyncio.wait_for(websocket.receive_json(), timeout=10.0)
        token = auth_msg.get("token", "")
        initial_context_raw = auth_msg.get("context")  # optional chat history
        voice_pref: str = auth_msg.get("voice", "") or ""
        voice_trial_token: str | None = auth_msg.get("voice_trial_token")
        target_language_from_client: str | None = auth_msg.get("target_language")
        lesson_id_raw = auth_msg.get("lesson_id")
        has_lesson_practice = "lesson_id" in auth_msg
        grammar_practice_id_raw = auth_msg.get("grammar_practice_session_id")
        has_grammar_practice = "grammar_practice_session_id" in auth_msg
        has_situation_practice = "situation_id" in auth_msg or "situation_study_plan_id" in auth_msg
        client_conversation_id_raw = auth_msg.get(
            "conversation_id"
        )  # optional: reserved for future API use
        if settings.TTS_PROVIDER in {"openai", "gemini"}:
            if not isinstance(voice_pref, str) or voice_pref not in CLOUD_TTS_VOICES:
                voice_pref = ""
        else:
            voice_pref = ""  # local TTS ignores voice param
        payload = decode_access_token(token)
        user_id = int(payload["sub"])
    except WebSocketDisconnect:
        # The client may replace an unauthenticated socket after a slow handshake.
        return
    except TimeoutError, PyJWTError, KeyError, ValueError, Exception:  # noqa: BLE001
        logger.warning("[conversation] Auth failed — closing WS 1008")
        await websocket.send_json(
            {"type": "error", "code": "auth_failed", "message": "Authentication failed"}
        )
        await websocket.close(code=1008)
        return

    async with db_session() as db:
        user = await db.get(User, user_id)
        if not user or not user.is_active:
            logger.warning(
                "[conversation] User %s not found or inactive — closing WS 1008",
                user_id,
            )
            await websocket.close(code=1008)
            return

        # Check maintenance mode
        try:
            async with _redis_client() as redis_check:
                maintenance = await redis_check.get(MAINTENANCE_KEY)
            if maintenance == "1" and user.role != "admin":
                logger.info(
                    "[conversation] Maintenance mode active — closing WS for user %s",
                    user_id,
                )
                await websocket.send_json(
                    {
                        "type": "error",
                        "code": "maintenance_mode",
                        "message": "Service temporarily unavailable — maintenance mode is active.",
                    }
                )
                await websocket.close(code=1013)
                return
        except Exception:
            pass  # Redis failure → allow through

        # Situations are server-selected sources, validated before any quota or demo claim.
        situation_practice = None
        if has_situation_practice:
            if not (has_lesson_practice or has_grammar_practice or "voice_trial_token" in auth_msg):
                situation_practice = await load_situation_practice(
                    db,
                    user_id,
                    auth_msg.get("situation_id"),
                    auth_msg.get("situation_study_plan_id"),
                )
            if situation_practice is None:
                await websocket.send_json({"type": "error", "code": "situation_unavailable"})
                await websocket.close(code=1008)
                return

        freemium_situation = bool(
            situation_practice
            and not is_subscribed(user, settings.STRIPE_ENABLED)
            and not is_freemium_trial_active(user.freemium_trial_ends_at)
        )
        if freemium_situation:
            situation_failure: dict[str, str | int] | None = None
            try:
                async with _redis_client() as redis_situation:
                    quota = await check_situations_quota(redis_situation, user_id)
                if not quota.allowed:
                    situation_failure = {
                        "reason": "freemium_exhausted",
                        "remaining": quota.remaining,
                        "limit": quota.limit,
                    }
            except Exception:
                logger.exception("[conversation] Situation quota unavailable — blocking")
                situation_failure = {"reason": "freemium_unavailable"}
            if situation_failure is not None:
                await websocket.send_json(
                    {
                        "type": "error",
                        "code": "subscription_required",
                        "feature": "situations",
                        **situation_failure,
                    }
                )
                await websocket.close(code=1008)
                return

        # Check subscription, freemium trial, freemium voice quota, or assessment voice trial.
        allowed = False
        voice_trial = None
        freemium_ok = False
        freemium_remaining_seconds = 0
        access_failure: dict[str, str | int] | None = {
            "reason": "freemium_unavailable",
            "feature": "voice",
        }
        try:
            async with _redis_client() as redis_access:
                (
                    allowed,
                    freemium_ok,
                    voice_trial,
                    freemium_remaining_seconds,
                    access_failure,
                ) = await _check_voice_access(
                    user, redis_access, voice_trial_token=voice_trial_token
                )
        except Exception:
            logger.exception(
                "[conversation] Redis unavailable during voice access check — blocking"
            )
        if not allowed:
            logger.info(
                "[conversation] User %s has no active subscription — closing WS 1008",
                user_id,
            )
            await websocket.send_json(
                {
                    "type": "error",
                    "code": "subscription_required",
                    "message": "Voice conversation is not available on your current plan.",
                    **(access_failure or {}),
                }
            )
            await websocket.close(code=1008)
            return

        # --- Guard: TTS and STT must be enabled ---
        tts_service = getattr(websocket.app.state, "tts_service", None)
        stt_service = getattr(websocket.app.state, "stt_service", None)
        if tts_service is None or stt_service is None:
            logger.warning("[conversation] TTS or STT disabled — rejecting WS for user %s", user_id)
            await websocket.send_json(
                {
                    "type": "error",
                    "code": "services_disabled",
                    "message": "TTS and STT must be enabled for conversation mode.",
                }
            )
            await websocket.close(code=1011)
            return

        # --- CEFR level and target language from active StudyPlan ---
        from app.services.user_language_service import get_active_language

        lesson_practice = None
        grammar_practice = None
        if has_grammar_practice:
            grammar_practice_id = None
            if isinstance(grammar_practice_id_raw, str) and not has_lesson_practice:
                try:
                    grammar_practice_id = str(UUID(grammar_practice_id_raw))
                except ValueError:
                    pass
            if grammar_practice_id is not None:
                grammar_practice = await load_grammar_voice_practice(
                    db, user_id, grammar_practice_id
                )
            if grammar_practice is None:
                await websocket.send_json({"type": "error", "code": "grammar_practice_unavailable"})
                await websocket.close(code=1008)
                return
        if has_lesson_practice:
            if type(lesson_id_raw) is int and 1 <= lesson_id_raw <= 2_147_483_647:
                lesson_practice = await load_lesson_voice_practice(db, user_id, lesson_id_raw)
            if lesson_practice is None:
                await websocket.send_json({"type": "error", "code": "lesson_practice_unavailable"})
                await websocket.close(code=1008)
                return

        plan: StudyPlan | None = None
        if lesson_practice:
            plan = lesson_practice.plan
        elif grammar_practice:
            plan = grammar_practice.plan
        elif situation_practice:
            plan = situation_practice.plan
        else:
            if target_language_from_client is not None:
                target_language = target_language_from_client
            else:
                active_lang = await get_active_language(db, user_id)
                target_language = active_lang.target_language if active_lang else "en-GB"

            if (
                not isinstance(target_language, str)
                or target_language not in SUPPORTED_TARGET_LANGUAGES
            ):
                await websocket.send_json({"type": "error", "code": "invalid_target_language"})
                await websocket.close(code=1008)
                return

            # Resolve only this language; another active track must not supply its plan or level.
            plan_result = await db.execute(
                select(StudyPlan)
                .join(UserLanguage, StudyPlan.user_language_id == UserLanguage.id)
                .where(
                    UserLanguage.user_id == user_id,
                    UserLanguage.target_language == target_language,
                    StudyPlan.user_id == user_id,
                    StudyPlan.target_language == target_language,
                    StudyPlan.is_active.is_(True),
                )
                .order_by(StudyPlan.created_at.desc())
                .limit(1)
            )
            plan = plan_result.scalar_one_or_none()

        if "expected_plan_id" in auth_msg:
            expected_plan_id = auth_msg["expected_plan_id"]
            if type(expected_plan_id) is not int or plan is None or plan.id != expected_plan_id:
                await websocket.send_json({"type": "error", "code": "no_active_plan"})
                await websocket.close(code=1008)
                return

        if plan:
            target_language = plan.target_language
        cefr_level = plan.cefr_level if plan else "A2"
        if grammar_practice:
            cefr_level = grammar_practice.session.learner_level
        study_plan_id_for_conv = plan.id if plan else None

        # Read user settings before session closes to avoid DetachedInstanceError
        max_duration = (
            voice_trial.duration_seconds if voice_trial else user.conversation_max_duration
        )
        inactivity_timeout = user.conversation_inactivity_timeout
        native_language = user.native_language
        student_name = user.display_name
        user_bio = user.bio
        user_learning_goals = user.learning_goals
        weekly_sessions_limit = user.conversation_weekly_sessions
        daily_minutes_limit = user.conversation_daily_minutes
        weekly_minutes_limit = user.conversation_weekly_minutes
        monthly_tokens_limit = user.monthly_tokens_limit

    # Validate and sanitize optional chat context passed from the tutor chat
    valid_context: list[dict] | None = None
    if not (lesson_practice or grammar_practice or situation_practice) and isinstance(
        initial_context_raw, list
    ):
        sanitized = [
            {"role": m["role"], "content": m["content"]}
            for m in initial_context_raw[:20]
            if isinstance(m, dict)
            and m.get("role") in ("user", "assistant")
            and isinstance(m.get("content"), str)
            and m["content"].strip()
        ]
        if sanitized:
            valid_context = sanitized

    # --- Quota checks ---
    async with _redis_client() as redis:
        try:
            quota = await check_all_quotas(
                redis,
                user_id,
                monthly_tokens_limit,
                daily_minutes_limit,
                weekly_minutes_limit,
                weekly_sessions_limit,
                max_duration,
            )
            if quota.error_code is not None:
                logger.info(
                    "[conversation] Quota exceeded — user=%s code=%s msg=%s",
                    user_id,
                    quota.error_code,
                    quota.error_message,
                )
                await websocket.send_json(
                    {"type": "error", "code": quota.error_code, "message": quota.error_message}
                )
                await websocket.close(code=quota.close_code)  # type: ignore[arg-type]
                return
        except Exception as exc:
            logger.error("[conversation] Quota check failed: %s", exc)
            raise

        if voice_trial:
            try:
                async with db_session() as db_trial:
                    try:
                        await consume_assessment_voice_trial_token(
                            redis,
                            db=db_trial,
                            user_id=user_id,
                            token=voice_trial.token,
                        )
                        await db_trial.commit()
                    except Exception:
                        await db_trial.rollback()
                        raise
            except Exception as exc:
                logger.error("[conversation] Failed to consume voice trial: %s", exc)
                await websocket.send_json(
                    {
                        "type": "error",
                        "code": "internal_error",
                        "message": "Failed to initialise trial conversation.",
                    }
                )
                await websocket.close(code=1011)
                return

        # Create or reuse a Conversation record so the full transcript is persisted
        # to the same chat_history table used by text chats — this makes voice
        # sessions visible & reviewable in the tutor chat sidebar.
        # The frontend currently never sends conversation_id, so a new record is
        # always created. The reuse path is kept for future API flexibility.
        conversation_id: int | None = None
        try:
            async with db_session() as db_conv:
                # Reuse path: if a caller explicitly passes a valid conversation_id
                # that belongs to this user, append to that conversation.
                if (
                    not (lesson_practice or grammar_practice or situation_practice)
                    and isinstance(client_conversation_id_raw, (int, float))
                    and int(client_conversation_id_raw) > 0
                ):
                    existing = await db_conv.get(ConversationModel, int(client_conversation_id_raw))
                    if (
                        existing
                        and existing.user_id == user_id
                        and (
                            not existing.target_language
                            or existing.target_language == target_language
                        )
                    ):
                        conversation_id = existing.id
                if conversation_id is None:
                    conv = ConversationModel(
                        user_id=user_id,
                        title=(
                            lesson_practice_title(native_language, lesson_practice.lesson.title)
                            if lesson_practice
                            else (
                                lesson_practice_title(
                                    native_language, grammar_practice.session.title
                                )
                                if grammar_practice
                                else (
                                    lesson_practice_title(
                                        native_language, situation_practice.situation.title
                                    )
                                    if situation_practice
                                    else voice_session_title(native_language)
                                )
                            )
                        ),
                        source="voice",
                        study_plan_id=study_plan_id_for_conv,
                        target_language=target_language,
                    )
                    db_conv.add(conv)
                    await db_conv.commit()
                    await db_conv.refresh(conv)
                    conversation_id = conv.id
        except Exception as exc:
            logger.error("[conversation] Failed to create conversation record: %s", exc)
            await websocket.send_json(
                {
                    "type": "error",
                    "code": "internal_error",
                    "message": "Failed to initialise conversation session.",
                }
            )
            await websocket.close(code=1011)
            return

        # Fetch user memories filtered by study plan
        memories = []
        try:
            async with db_session() as db_mem:
                memories = await get_user_memories(db_mem, user_id)
        except Exception:
            pass

        max_duration = quota.max_duration
        duration_limit = quota.limit
        if freemium_ok and freemium_remaining_seconds <= max_duration:
            max_duration = freemium_remaining_seconds
            duration_limit = "freemium"
        logger.info(
            "[conversation] Session started — user=%s cefr=%s max_duration=%ss inactivity=%ss context_turns=%s",
            user_id,
            cefr_level,
            max_duration,
            inactivity_timeout,
            len(valid_context) if valid_context else 0,
        )
        pipeline = ConversationPipeline(
            llm=llm_adapter,
            tts=tts_service,
            stt=stt_service,
            cefr_level=cefr_level,
            native_language=native_language,
            target_language=target_language,
            student_name=student_name,
            max_duration=max_duration,
            duration_limit=duration_limit,
            inactivity_timeout=inactivity_timeout,
            initial_context=valid_context,
            user_id=user_id,
            conversation_id=conversation_id,
            bio=user_bio,
            learning_goals=user_learning_goals,
            memories=memories,
            voice=voice_pref,
            study_plan_id=study_plan_id_for_conv,
            lesson_practice_context=(
                lesson_practice.context
                if lesson_practice
                else (
                    grammar_practice.context
                    if grammar_practice
                    else situation_practice.context if situation_practice else ""
                )
            ),
            user_agent=websocket.headers.get("user-agent", ""),
        )
        pipeline._redis = redis
        pipeline._freemium_voice = freemium_ok

        try:
            if situation_practice:
                await websocket.send_json({"type": "situation_started"})
            if freemium_situation:
                # The source was admitted and its startup acknowledgement was sent successfully.
                # Like other Redis freemium counters, successful work is recorded best-effort.
                try:
                    await record_situation_usage(redis, user_id)
                except Exception:
                    logger.exception("[conversation] Failed to record situation usage")
            await pipeline.run(websocket)
        except WebSocketDisconnect:
            logger.info("[conversation] WebSocketDisconnect — user=%s", user_id)
        except asyncio.CancelledError:
            logger.info("[conversation] CancelledError — user=%s", user_id)
        finally:
            await pipeline.cleanup()
            logger.info("[conversation] Session ended — user=%s", user_id)

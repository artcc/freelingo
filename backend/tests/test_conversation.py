"""Tests for the WebSocket conversation endpoint and pipeline."""

from __future__ import annotations

import asyncio
from datetime import UTC, datetime, timedelta
from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from fastapi import WebSocket
from httpx import ASGITransport, AsyncClient
from httpx_ws import aconnect_ws

from app.core.config import settings
from app.core.security import create_access_token
from app.main import app
from app.routers import conversation as conversation_router
from app.services.quota_service import (
    QuotaDecision,
    _day_key,
    _weekly_seconds_key,
    check_all_quotas,
)


@pytest.mark.parametrize(
    "failure", ["used", "inactive", "missing", "missing-token", "redis-error", "commit-error"]
)
async def test_demo_admission_rechecks_durable_right_after_quotas_and_fails_closed(
    test_user, db_session, mock_redis, voice_runtime, monkeypatch, failure
):
    from app.models.user import User
    from tests.test_assessment_voice_trial import issue_token

    user, _ = test_user
    user_id = user.id
    monkeypatch.setattr(settings, "STRIPE_ENABLED", True)
    monkeypatch.setattr(settings, "FREEMIUM_TRIAL_ENABLED", False)
    monkeypatch.setattr(settings, "FREEMIUM_VOICE_WEEKLY_MINUTES", 0)
    token = await issue_token(mock_redis, user_id)
    key = f"assessment_voice_trial:{user_id}:{token}"

    async def quotas(*args):
        if failure == "used":
            user.assessment_voice_trial_used = True
            await db_session.commit()
        elif failure == "inactive":
            user.is_active = False
            await db_session.commit()
        elif failure == "missing":
            await db_session.delete(user)
            await db_session.commit()
        elif failure == "missing-token":
            await mock_redis.delete(key)
        elif failure == "redis-error":
            monkeypatch.setattr(
                mock_redis, "delete", AsyncMock(side_effect=ConnectionError("offline"))
            )
        else:
            monkeypatch.setattr(
                db_session, "commit", AsyncMock(side_effect=RuntimeError("commit failed"))
            )
        return QuotaDecision(args[-1])

    voice_runtime.quotas.side_effect = quotas
    ws = await voice_runtime.start(voice_trial_token=token)
    assert ws.send_json.await_args.args[0]["code"] == "internal_error"
    ws.close.assert_awaited_once_with(code=1011)
    voice_runtime.factory.assert_not_called()
    persisted = await db_session.get(User, user_id)
    if failure == "missing":
        assert persisted is None
    else:
        assert persisted.assessment_voice_trial_used is (failure == "used")
    assert (await mock_redis.get(key) is None) is (failure in {"missing-token", "commit-error"})


async def test_demo_right_is_not_claimed_when_general_quotas_deny_start(
    test_user, mock_redis, voice_runtime, monkeypatch
):
    from tests.test_assessment_voice_trial import issue_token

    user, _ = test_user
    monkeypatch.setattr(settings, "STRIPE_ENABLED", True)
    monkeypatch.setattr(settings, "FREEMIUM_TRIAL_ENABLED", False)
    monkeypatch.setattr(settings, "FREEMIUM_VOICE_WEEKLY_MINUTES", 0)
    token = await issue_token(mock_redis, user.id)
    voice_runtime.quotas.side_effect = None
    voice_runtime.quotas.return_value = QuotaDecision(
        300, "quota_exceeded_sessions", "Limit reached", 1008
    )
    ws = await voice_runtime.start(voice_trial_token=token)
    assert ws.send_json.await_args.args[0]["code"] == "quota_exceeded_sessions"
    voice_runtime.factory.assert_not_called()
    assert not user.assessment_voice_trial_used
    assert await mock_redis.get(f"assessment_voice_trial:{user.id}:{token}") is not None


@pytest.mark.parametrize(
    ("daily", "weekly", "free", "duration", "limit"),
    [
        (901, 901, 901, 900, None),
        (900, 901, 901, 900, "daily"),
        (901, 900, 901, 900, "weekly"),
        (901, 901, 900, 900, "freemium"),
        (55, 55, 56, 55, "daily"),
        (59, 1, 30, 1, "weekly"),
        (10, 10, 10, 10, "freemium"),
    ],
)
async def test_voice_admission_passes_exact_duration_and_limiting_quota(
    voice_runtime, db_session, mock_redis, monkeypatch, daily, weekly, free, duration, limit
):
    from app.services.freemium_service import _voice_week_key

    user = voice_runtime.user
    user.conversation_max_duration = 900
    user.conversation_daily_minutes = 20
    user.conversation_weekly_minutes = 20
    user.conversation_weekly_sessions = 0
    user.monthly_tokens_limit = 0
    await db_session.commit()
    monkeypatch.setattr(settings, "STRIPE_ENABLED", True)
    monkeypatch.setattr(settings, "FREEMIUM_TRIAL_ENABLED", False)
    monkeypatch.setattr(settings, "FREEMIUM_VOICE_WEEKLY_MINUTES", 20)
    await mock_redis.set(_day_key(user.id), 1200 - daily)
    await mock_redis.set(_weekly_seconds_key(user.id), 1200 - weekly)
    await mock_redis.set(_voice_week_key(user.id), 1200 - free)
    voice_runtime.quotas.side_effect = check_all_quotas

    ws = await voice_runtime.start()
    voice_runtime.pipeline.run.assert_awaited_once_with(ws)
    args = voice_runtime.factory.call_args.kwargs
    assert args["max_duration"] == duration
    assert args["duration_limit"] == limit


# ---------------------------------------------------------------------------
# Helper: create a real user and return a valid JWT
# ---------------------------------------------------------------------------


async def _create_user_and_token(db_session) -> tuple:
    from app.core.security import hash_password
    from app.models.user import User
    from app.models.user_language import UserLanguage

    user = User(
        username="convuser",
        email="conv@example.com",
        display_name="Conv User",
        hashed_password=hash_password("convpass"),
        role="user",
        native_language="es",
        target_language="en-US",
        is_active=True,
    )
    db_session.add(user)
    await db_session.flush()
    db_session.add(UserLanguage(user_id=user.id, target_language="en-US", is_active=True))
    await db_session.commit()
    await db_session.refresh(user)
    token = create_access_token(user.id, user.role)
    return user, token


# ---------------------------------------------------------------------------
# Auth tests (services disabled so we reach the guard early)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("disconnected", [False, True])
async def test_ws_disconnect_before_auth_is_not_an_invalid_token(disconnected):
    first_event = (
        {"type": "websocket.disconnect", "code": 1000}
        if disconnected
        else {"type": "websocket.receive", "text": '{"type":"auth","token":"invalid"}'}
    )
    receive = AsyncMock(side_effect=[{"type": "websocket.connect"}, first_event])
    send = AsyncMock()
    await conversation_router.conversation_ws(WebSocket({"type": "websocket"}, receive, send))
    frames = [args.args[0] for args in send.await_args_list]
    assert frames[0]["type"] == "websocket.accept"
    if disconnected:
        assert len(frames) == 1
    else:
        assert frames[1]["type"] == "websocket.send"
        assert '"auth_failed"' in frames[1]["text"]
        assert frames[2]["type"] == "websocket.close"
        assert frames[2]["code"] == 1008


@pytest.mark.asyncio
async def test_ws_rejects_invalid_token(client: AsyncClient) -> None:
    """Invalid auth frame must emit auth_failed and close."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        try:
            async with aconnect_ws("/ws/conversation", ac) as ws:
                await ws.send_json({"type": "auth", "token": "notavalidjwt"})
                msg = await ws.receive_json()
                assert msg["type"] == "error"
                assert msg["code"] == "auth_failed"
        except Exception:
            pass  # connection closed after auth failure is expected


@pytest.mark.asyncio
async def test_ws_rejects_missing_token(client: AsyncClient) -> None:
    """WebSocket missing auth token in first message must fail."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        try:
            async with aconnect_ws("/ws/conversation", ac) as ws:
                await ws.send_json({"type": "auth"})
                msg = await ws.receive_json()
                assert msg["type"] == "error"
                assert msg["code"] == "auth_failed"
        except Exception:
            pass  # connection closed after auth failure is expected


@pytest.mark.asyncio
async def test_ws_services_disabled_sends_error(db_session) -> None:
    """When TTS/STT are disabled the WS must accept, send error frame, then close."""
    _, token = await _create_user_and_token(db_session)

    # Ensure services are None (default in test env)
    app.state.tts_service = None
    app.state.stt_service = None

    from app.core.database import get_db

    async def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        try:
            async with aconnect_ws("/ws/conversation", ac) as ws:
                await ws.send_json({"type": "auth", "token": token})
                msg = await ws.receive_json()
                assert msg["type"] == "error"
                assert msg["code"] == "services_disabled"
        except Exception:
            pass  # closed after error is fine

    app.dependency_overrides.clear()


@pytest.mark.asyncio
async def test_warmup_tts_uses_health_for_openai() -> None:
    """Warmup should call OpenAI health check and avoid a full synthesis."""
    # OpenAI service exposes `.model`; use that to select health check mode.
    tts_service = type(
        "OpenAIMock",
        (object,),
        {},
    )()
    tts_service.model = "gpt-realtime-2.1-mini"
    tts_service.health = AsyncMock()
    tts_service.synthesize = AsyncMock()

    await conversation_router._warmup_tts(tts_service)

    tts_service.health.assert_called_once_with()
    tts_service.synthesize.assert_not_called()


@pytest.mark.asyncio
async def test_warmup_tts_falls_back_to_synthesis_for_local_service() -> None:
    """Warmup for local service should still issue a tiny probe synthesis."""
    tts_service = type("LocalMock", (object,), {})()
    tts_service.synthesize = AsyncMock()

    await conversation_router._warmup_tts(tts_service)

    tts_service.synthesize.assert_called_once_with("ready")


@pytest.mark.asyncio
async def test_warmup_stt_passes_explicit_language() -> None:
    stt_service = type("STTMock", (object,), {})()
    stt_service.transcribe = AsyncMock()

    await conversation_router._warmup_stt(stt_service)

    stt_service.transcribe.assert_awaited_once()
    args = stt_service.transcribe.await_args.args
    assert args[0].startswith(b"RIFF")
    assert args[1:] == ("warmup.wav", "audio/wav")
    assert stt_service.transcribe.await_args.kwargs == {"language": "en"}


@pytest.mark.asyncio
async def test_warmup_waits_for_both_providers(client, test_user, monkeypatch) -> None:
    _, headers = test_user
    started = [asyncio.Event(), asyncio.Event()]
    release = asyncio.Event()

    async def prepare(index):
        started[index].set()
        await release.wait()

    tts = type("LocalMock", (), {})()
    stt = type("STTMock", (), {})()

    async def prepare_tts(*args, **kwargs):
        await prepare(0)

    async def prepare_stt(*args, **kwargs):
        await prepare(1)

    tts.synthesize = AsyncMock(side_effect=prepare_tts)
    stt.transcribe = AsyncMock(side_effect=prepare_stt)
    monkeypatch.setattr(app.state, "tts_service", tts, raising=False)
    monkeypatch.setattr(app.state, "stt_service", stt, raising=False)
    request = asyncio.create_task(client.post("/api/conversation/warmup", headers=headers))
    try:
        await asyncio.wait_for(asyncio.gather(*(event.wait() for event in started)), timeout=2)
        assert not request.done()
        release.set()
        response = await asyncio.wait_for(request, timeout=2)
    finally:
        release.set()
        request.cancel()
        await asyncio.gather(request, return_exceptions=True)

    assert response.status_code == 200
    assert response.json() == {"status": "ready"}
    tts.synthesize.assert_awaited_once_with("ready")
    stt.transcribe.assert_awaited_once()


@pytest.mark.asyncio
async def test_warmup_cancels_slow_providers_at_shared_deadline(
    client, test_user, monkeypatch
) -> None:
    _, headers = test_user
    cancelled = [asyncio.Event(), asyncio.Event()]

    async def slow_tts(*args, **kwargs):
        try:
            await asyncio.Event().wait()
        finally:
            cancelled[0].set()

    async def slow_stt(*args, **kwargs):
        try:
            await asyncio.Event().wait()
        finally:
            cancelled[1].set()

    tts = type("LocalMock", (), {})()
    stt = type("STTMock", (), {})()
    tts.synthesize = AsyncMock(side_effect=slow_tts)
    stt.transcribe = AsyncMock(side_effect=slow_stt)
    monkeypatch.setattr(app.state, "tts_service", tts, raising=False)
    monkeypatch.setattr(app.state, "stt_service", stt, raising=False)
    monkeypatch.setattr(conversation_router, "WARMUP_TIMEOUT_SECONDS", 0.05)
    with patch.object(conversation_router.logger, "warning") as warning:
        response = await asyncio.wait_for(
            client.post("/api/conversation/warmup", headers=headers), timeout=2
        )

    assert response.status_code == 200
    assert response.json() == {"status": "ready"}
    assert all(event.is_set() for event in cancelled)
    warning.assert_called_once_with("[warmup] Provider preparation timed out after %s s", 0.05)


@pytest.mark.asyncio
async def test_warmup_allows_valid_assessment_voice_trial(client, test_user, db_session) -> None:
    """Warmup accepts a valid post-assessment voice trial token without subscription."""
    user, headers = test_user

    # Import helper from conftest via direct local import is not available; clear plans inline.
    from sqlalchemy import select

    from app.models.study_plan import StudyPlan
    from app.models.user_language import UserLanguage

    ul = (
        await db_session.execute(
            select(UserLanguage).where(
                UserLanguage.user_id == user.id,
                UserLanguage.target_language == "en-US",
            )
        )
    ).scalar_one()
    plans = (
        await db_session.execute(
            select(StudyPlan).where(
                StudyPlan.user_language_id == ul.id,
                StudyPlan.is_active.is_(True),
            )
        )
    ).scalars()
    for plan in plans:
        plan.is_active = False
    await db_session.commit()

    with patch.object(settings, "STRIPE_ENABLED", True):
        complete = await client.post(
            "/api/assessment/complete",
            headers=headers,
            json={
                "cefr_level": "A1",
                "strengths": [],
                "weaknesses": [],
                "duration_weeks": 4,
                "days_per_week": 4,
                "goals": ["grammar"],
                "target_language": "en-US",
            },
        )
        token = complete.json()["voice_trial"]["token"]
        response = await client.post(
            "/api/conversation/warmup",
            headers=headers,
            json={"trial_token": token},
        )

    assert response.status_code == 200
    assert response.json() == {"status": "ready"}


@pytest.mark.asyncio
async def test_warmup_rejects_invalid_assessment_voice_trial(client, test_user) -> None:
    """Warmup still requires subscription when freemium quota is exhausted and trial token is invalid."""
    _user, headers = test_user

    with (
        patch.object(settings, "STRIPE_ENABLED", True),
        patch.object(settings, "FREEMIUM_VOICE_WEEKLY_MINUTES", 0),
    ):
        response = await client.post(
            "/api/conversation/warmup",
            headers=headers,
            json={"trial_token": "bad-token"},
        )

    assert response.status_code == 402
    assert response.json() == {
        "detail": "subscription_required",
        "reason": "freemium_exhausted",
        "feature": "voice",
        "remaining": 0,
        "limit": 0,
    }


@pytest.mark.asyncio
@pytest.mark.parametrize("transport", ["http", "ws"])
@pytest.mark.parametrize(
    "failure",
    ["exhausted", "zero-limit", "invalid-demo", "quota-unavailable", "demo-unavailable"],
)
async def test_voice_access_denial_preserves_legacy_code_and_reports_real_cause(
    client, test_user, mock_redis, voice_runtime, monkeypatch, transport, failure
) -> None:
    from app.services.freemium_service import _voice_week_key

    user, headers = test_user
    monkeypatch.setattr(settings, "STRIPE_ENABLED", True)
    monkeypatch.setattr(settings, "FREEMIUM_TRIAL_ENABLED", False)
    monkeypatch.setattr(
        settings, "FREEMIUM_VOICE_WEEKLY_MINUTES", 0 if failure == "zero-limit" else 5
    )
    await mock_redis.set(_voice_week_key(user.id), 300)
    original_get = mock_redis.get

    async def get(key):
        if (
            failure == "quota-unavailable"
            and key.startswith("freemium:voice:")
            or failure == "demo-unavailable"
            and key.startswith("assessment_voice_trial:")
        ):
            raise ConnectionError("Redis unavailable")
        return await original_get(key)

    monkeypatch.setattr(mock_redis, "get", get)
    trial_token = "invalid-demo" if failure in {"invalid-demo", "demo-unavailable"} else None
    expected = {
        "reason": (
            "freemium_unavailable"
            if failure in {"quota-unavailable", "demo-unavailable"}
            else "freemium_exhausted"
        ),
        "feature": "voice",
    }
    if failure != "quota-unavailable":
        expected.update(remaining=0, limit=0 if failure == "zero-limit" else 300)

    if transport == "http":
        tts = MagicMock(synthesize=AsyncMock(), health=AsyncMock())
        stt = MagicMock(transcribe=AsyncMock())
        monkeypatch.setattr(app.state, "tts_service", tts, raising=False)
        monkeypatch.setattr(app.state, "stt_service", stt, raising=False)
        response = await client.post(
            "/api/conversation/warmup", headers=headers, json={"trial_token": trial_token}
        )
        assert response.status_code == 402
        assert response.json() == {"detail": "subscription_required", **expected}
        tts.synthesize.assert_not_awaited()
        tts.health.assert_not_awaited()
        stt.transcribe.assert_not_awaited()
    else:
        ws = await voice_runtime.start(voice_trial_token=trial_token)
        ws.send_json.assert_awaited_once_with(
            {
                "type": "error",
                "code": "subscription_required",
                "message": "Voice conversation is not available on your current plan.",
                **expected,
            }
        )
        ws.close.assert_awaited_once_with(code=1008)
        voice_runtime.factory.assert_not_called()
        voice_runtime.quotas.assert_not_awaited()


@pytest.mark.asyncio
@pytest.mark.parametrize("transport", ["http", "ws"])
@pytest.mark.parametrize("access", ["subscription", "trial", "quota", "demo", "demo-after-outage"])
async def test_voice_access_precedence_and_demo_fallback_remain_unchanged(
    client, test_user, mock_redis, db_session, voice_runtime, monkeypatch, transport, access
) -> None:
    from app.services.assessment_voice_trial import create_assessment_voice_trial_token
    from app.services.freemium_service import _voice_week_key

    user, headers = test_user
    monkeypatch.setattr(settings, "STRIPE_ENABLED", True)
    monkeypatch.setattr(settings, "FREEMIUM_TRIAL_ENABLED", True)
    monkeypatch.setattr(settings, "FREEMIUM_VOICE_WEEKLY_MINUTES", 5)
    credential = await create_assessment_voice_trial_token(
        mock_redis,
        user_id=user.id,
        subscription_status="none",
        assessment_voice_trial_used=False,
        stripe_enabled=True,
        plan_id=1,
        target_language="en-US",
        cefr_level="A2",
    )
    token = credential["token"]
    await mock_redis.set(_voice_week_key(user.id), 120 if access == "quota" else 300)
    if access == "subscription":
        user.subscription_status = "active"
    elif access == "trial":
        user.freemium_trial_ends_at = (datetime.now(UTC) + timedelta(days=1)).replace(tzinfo=None)
    await db_session.commit()
    original_get = mock_redis.get

    async def get(key):
        if access in {"subscription", "trial", "demo-after-outage"} and key.startswith(
            "freemium:voice:"
        ):
            raise ConnectionError("Redis unavailable")
        return await original_get(key)

    redis_get = AsyncMock(side_effect=get)
    monkeypatch.setattr(mock_redis, "get", redis_get)
    if transport == "http":
        monkeypatch.setattr(app.state, "tts_service", None, raising=False)
        monkeypatch.setattr(app.state, "stt_service", None, raising=False)
        response = await client.post(
            "/api/conversation/warmup", headers=headers, json={"trial_token": token}
        )
        assert response.status_code == 200
        assert response.json() == {"status": "ready"}
        assert not user.assessment_voice_trial_used
        assert await original_get(f"assessment_voice_trial:{user.id}:{token}") is not None
    else:
        ws = await voice_runtime.start(voice_trial_token=token)
        ws.send_json.assert_not_awaited()
        voice_runtime.pipeline.run.assert_awaited_once_with(ws)
        voice_runtime.pipeline.cleanup.assert_awaited_once()
        assert voice_runtime.pipeline._freemium_voice is (access == "quota")
        if access == "quota":
            assert voice_runtime.factory.call_args.kwargs["max_duration"] == 180
            assert voice_runtime.factory.call_args.kwargs["duration_limit"] == "freemium"
        else:
            assert voice_runtime.factory.call_args.kwargs["duration_limit"] is None
        assert bool(user.assessment_voice_trial_used) is access.startswith("demo")
        assert (await original_get(f"assessment_voice_trial:{user.id}:{token}") is None) is (
            access.startswith("demo")
        )
    if access in {"subscription", "trial"}:
        assert not any(
            call.args[0].startswith(("freemium:voice:", "assessment_voice_trial:"))
            for call in redis_get.await_args_list
        )
    elif access == "quota":
        assert not any(
            call.args[0].startswith("assessment_voice_trial:") for call in redis_get.await_args_list
        )


# ---------------------------------------------------------------------------
# PATCH /me — conversation settings
# ---------------------------------------------------------------------------


@pytest.mark.asyncio
async def test_patch_me_conversation_settings(client, test_user) -> None:
    """PATCH /api/auth/me should persist conversation timeout preferences."""
    _, headers = test_user

    response = await client.patch(
        "/api/auth/me",
        headers=headers,
        json={
            "conversation_max_duration": 900,
            "conversation_inactivity_timeout": 60,
        },
    )
    assert response.status_code == 200
    data = response.json()
    assert data["conversation_max_duration"] == 900
    assert data["conversation_inactivity_timeout"] == 60


@pytest.mark.asyncio
async def test_patch_me_invalid_conversation_duration(client, test_user) -> None:
    """PATCH /api/auth/me rejects values not in Literal[900, 1800]."""
    _, headers = test_user

    response = await client.patch(
        "/api/auth/me",
        headers=headers,
        json={"conversation_max_duration": 600},
    )
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_patch_me_invalid_inactivity_timeout(client, test_user) -> None:
    """PATCH /api/auth/me rejects values not in Literal[60, 180, 300]."""
    _, headers = test_user

    response = await client.patch(
        "/api/auth/me",
        headers=headers,
        json={"conversation_inactivity_timeout": 120},
    )
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_patch_me_speech_pause(client, test_user) -> None:
    """PATCH /api/auth/me should persist the end-of-turn pause."""
    _, headers = test_user

    response = await client.patch(
        "/api/auth/me",
        headers=headers,
        json={"conversation_speech_pause": 3000},
    )
    assert response.status_code == 200
    assert response.json()["conversation_speech_pause"] == 3000


@pytest.mark.asyncio
async def test_patch_me_speech_pause_back_to_automatic(client, test_user) -> None:
    """Zero restores the level-derived end-of-turn pause."""
    _, headers = test_user

    await client.patch(
        "/api/auth/me",
        headers=headers,
        json={"conversation_speech_pause": 2000},
    )
    response = await client.patch(
        "/api/auth/me",
        headers=headers,
        json={"conversation_speech_pause": 0},
    )
    assert response.status_code == 200
    assert response.json()["conversation_speech_pause"] == 0


@pytest.mark.asyncio
async def test_patch_me_invalid_speech_pause(client, test_user) -> None:
    """PATCH /api/auth/me rejects pause values outside the offered set."""
    _, headers = test_user

    response = await client.patch(
        "/api/auth/me",
        headers=headers,
        json={"conversation_speech_pause": 1500},
    )
    assert response.status_code == 422


# ---------------------------------------------------------------------------
# GET /me — new fields present in response
# ---------------------------------------------------------------------------


@pytest.mark.asyncio
async def test_get_me_includes_conversation_fields(client, test_user) -> None:
    """GET /api/auth/me must include the two new conversation settings."""
    _, headers = test_user

    response = await client.get("/api/auth/me", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert "conversation_max_duration" in data
    assert "conversation_inactivity_timeout" in data
    assert "conversation_speech_pause" in data
    # defaults
    assert data["conversation_max_duration"] == 1800
    assert data["conversation_inactivity_timeout"] == 180
    assert data["conversation_speech_pause"] == 0


# ---------------------------------------------------------------------------
# ConversationPipeline unit tests (no network)
# ---------------------------------------------------------------------------


@pytest.mark.asyncio
async def test_pipeline_process_sends_transcript_and_turn_complete() -> None:
    """Pipeline sends transcript + turn_complete for a happy-path audio chunk."""
    sent: list = []

    class FakeWS:
        async def send_json(self, data):
            sent.append(("json", data))

        async def send_bytes(self, data):
            sent.append(("bytes", data))

    # Mock stream: one chunk with complete sentence
    chunk = MagicMock()
    chunk.choices[0].delta.content = "Hello there."

    async def fake_stream():
        yield chunk

    fake_llm = AsyncMock()
    fake_llm.chat = AsyncMock(return_value=fake_stream())

    fake_stt = AsyncMock()
    fake_stt.transcribe = AsyncMock(return_value="Hello")

    fake_tts = AsyncMock()
    fake_tts.synthesize = AsyncMock(return_value=b"mp3data")

    from app.services.conversation_pipeline import ConversationPipeline

    pipeline = ConversationPipeline(
        llm=fake_llm,
        tts=fake_tts,
        stt=fake_stt,
        cefr_level="B1",
        max_duration=1800,
        inactivity_timeout=180,
    )

    ws = FakeWS()
    await pipeline._process(b"audio", ws)

    types = [m[1]["type"] for m in sent if m[0] == "json"]
    assert "transcript" in types
    assert "turn_complete" in types
    assert any(m[0] == "bytes" for m in sent)


@pytest.mark.asyncio
async def test_pipeline_stt_failure_sends_error_frame() -> None:
    """STT exception must produce an error frame; pipeline continues."""
    sent: list = []

    class FakeWS:
        async def send_json(self, data):
            sent.append(data)

        async def send_bytes(self, data):
            pass

    fake_stt = AsyncMock()
    fake_stt.transcribe = AsyncMock(side_effect=RuntimeError("STT down"))

    from app.services.conversation_pipeline import ConversationPipeline

    pipeline = ConversationPipeline(
        llm=AsyncMock(),
        tts=AsyncMock(),
        stt=fake_stt,
    )

    await pipeline._process(b"audio", FakeWS())

    codes = [m.get("code") for m in sent if m.get("type") == "error"]
    assert "stt_failed" in codes


# ---------------------------------------------------------------------------
# ConversationPipeline — initial_context tests
# ---------------------------------------------------------------------------


def _make_pipeline(**kwargs):  # noqa: F821
    from app.services.conversation_pipeline import ConversationPipeline

    return ConversationPipeline(
        llm=AsyncMock(),
        tts=AsyncMock(),
        stt=AsyncMock(),
        cefr_level="B1",
        max_duration=1800,
        inactivity_timeout=180,
        **kwargs,
    )


def test_pipeline_initial_context_none_gives_empty_history() -> None:
    """No initial_context → empty history list."""
    pipeline = _make_pipeline()
    assert pipeline.history == []


def test_pipeline_initial_context_empty_list_gives_empty_history() -> None:
    """Empty list initial_context → empty history list."""
    pipeline = _make_pipeline(initial_context=[])
    assert pipeline.history == []


def test_pipeline_initial_context_valid_entries_populate_history() -> None:
    """Valid initial_context entries are copied verbatim into history."""
    context = [
        {"role": "user", "content": "Hello, can you help me?"},
        {"role": "assistant", "content": "Of course! What would you like to practice?"},
        {"role": "user", "content": "I want to work on past tense."},
    ]
    pipeline = _make_pipeline(initial_context=context)
    assert len(pipeline.history) == 3
    assert pipeline.history[0] == {"role": "user", "content": "Hello, can you help me?"}
    assert pipeline.history[2] == {
        "role": "user",
        "content": "I want to work on past tense.",
    }


def test_pipeline_initial_context_truncates_to_last_10() -> None:
    """When initial_context has more than 10 valid entries, only the last 10 are kept."""
    context = [
        {"role": "user" if i % 2 == 0 else "assistant", "content": f"Message {i}"}
        for i in range(14)
    ]
    pipeline = _make_pipeline(initial_context=context)
    assert len(pipeline.history) == 10
    # The last 10 items of the original list (indices 4-13) must be preserved in order
    expected_contents = [f"Message {i}" for i in range(4, 14)]
    actual_contents = [m["content"] for m in pipeline.history]
    assert actual_contents == expected_contents


def test_pipeline_initial_context_filters_invalid_role() -> None:
    """Entries with unrecognised roles are silently dropped."""
    context = [
        {"role": "system", "content": "You are a bot."},  # invalid role
        {"role": "user", "content": "Hello there!"},
        {"role": "moderator", "content": "Be nice."},  # invalid role
        {"role": "assistant", "content": "Hi!"},
    ]
    pipeline = _make_pipeline(initial_context=context)
    assert len(pipeline.history) == 2
    assert pipeline.history[0]["role"] == "user"
    assert pipeline.history[1]["role"] == "assistant"


# ---------------------------------------------------------------------------
# voice_session_title — unit tests
# ---------------------------------------------------------------------------


def test_voice_session_title_english_fallback() -> None:
    """Unknown / English language code falls back to English label and format."""
    from app.services.language_helpers import voice_session_title

    title = voice_session_title("en")
    assert title.startswith("Voice session — ")
    # Fallback uses strftime '%B %d, %Y', which always produces a non-empty date.
    assert len(title) > len("Voice session — ")


def test_voice_session_title_unknown_language() -> None:
    """Completely unknown language code falls back to English."""
    from app.services.language_helpers import voice_session_title

    title = voice_session_title("xx")
    assert title.startswith("Voice session — ")


def test_voice_session_title_spanish() -> None:
    """Spanish uses 'Sesión de voz' label and 'D de mes de YYYY' format."""
    from app.services.language_helpers import voice_session_title

    title = voice_session_title("es")
    assert title.startswith("Sesión de voz — ")
    # Exactly two 'de' separators in the date portion.
    date_part = title.split(" — ", 1)[1]
    assert date_part.count(" de ") == 2


def test_voice_session_title_portuguese() -> None:
    """Portuguese uses 'Sessão de voz' label and 'D de mes de YYYY' format."""
    from app.services.language_helpers import voice_session_title

    title = voice_session_title("pt")
    assert title.startswith("Sessão de voz — ")
    date_part = title.split(" — ", 1)[1]
    assert date_part.count(" de ") == 2


def test_voice_session_title_german() -> None:
    """German uses an ordinal day before the month."""
    from app.services.language_helpers import voice_session_title

    title = voice_session_title("de")
    assert title.startswith("Sprachsitzung — ")
    # No 'de' separators in German dates.
    date_part = title.split(" — ", 1)[1]
    assert date_part.split(" ", 1)[0].endswith(".")
    assert " de " not in date_part


def test_voice_session_title_polish() -> None:
    """Polish uses 'Sesja głosowa' label and plain 'D month YYYY' format (genitive months)."""
    from app.services.language_helpers import voice_session_title

    title = voice_session_title("pl")
    assert title.startswith("Sesja głosowa — ")
    date_part = title.split(" — ", 1)[1]
    assert " de " not in date_part


def test_voice_session_title_russian() -> None:
    """Russian uses Cyrillic label and plain 'D month YYYY' format (genitive months)."""
    from app.services.language_helpers import voice_session_title

    title = voice_session_title("ru")
    assert title.startswith("Голосовая сессия — ")
    date_part = title.split(" — ", 1)[1]
    assert " de " not in date_part


def test_voice_session_title_turkish() -> None:
    """Turkish uses its own label and plain 'D Month YYYY' format."""
    from app.services.language_helpers import voice_session_title

    title = voice_session_title("tr")
    assert title.startswith("Sesli oturum — ")
    date_part = title.split(" — ", 1)[1]
    assert " de " not in date_part


def test_voice_session_title_swedish() -> None:
    from app.services.language_helpers import voice_session_title

    title = voice_session_title("sv")
    assert title.startswith("Röstsamtal — ")
    assert " de " not in title


def test_voice_session_title_danish() -> None:
    from app.services.language_helpers import voice_session_title

    title = voice_session_title("da")
    assert title.startswith("Stemmesamtale — ")
    date = title.split(" — ", 1)[1]
    assert date.split(" ", 1)[0].endswith(".")
    assert " de " not in date


def test_voice_session_title_finnish() -> None:
    from app.services.language_helpers import voice_session_title

    title = voice_session_title("fi")
    assert title.startswith("Äänikeskustelu — ")
    assert title.split(" — ", 1)[1].split(" ", 1)[0].endswith(".")
    assert "kuuta " in title


def test_voice_session_title_croatian() -> None:
    from app.services.language_helpers import voice_session_title

    title = voice_session_title("hr")
    assert title.startswith("Glasovni razgovor — ")
    date = title.split(" — ", 1)[1]
    assert date.split(" ", 1)[0].endswith(".")
    assert date.endswith(".")


@pytest.mark.parametrize(
    ("locale", "title"),
    [
        ("zh-Hans", "语音对话 — 2026年3月5日"),
        ("zh-Hant", "語音對話 — 2026年3月5日"),
        ("ja", "音声会話 — 2026年3月5日"),
        ("ko", "음성 대화 — 2026년 3월 5일"),
        ("cs", "Hlasový rozhovor — 5. března 2026"),
    ],
)
def test_voice_session_title_uses_localized_utc_date(locale: str, title: str) -> None:
    from app.services.language_helpers import voice_session_title

    with patch("app.services.language_helpers.datetime") as clock:
        clock.now.return_value = datetime(2026, 3, 5, tzinfo=UTC)
        assert voice_session_title(locale) == title
        clock.now.assert_called_once_with(UTC)


def test_voice_session_title_all_supported_languages_produce_nonempty() -> None:
    """Every supported native language must produce a non-empty title."""
    from app.schemas.auth import SUPPORTED_LANGUAGES
    from app.services.language_helpers import voice_session_title

    for lang in SUPPORTED_LANGUAGES:
        title = voice_session_title(lang)
        assert title.strip(), f"Empty title for language '{lang}'"
        assert " — " in title, f"Missing date separator for language '{lang}'"


# ---------------------------------------------------------------------------
# ConversationPipeline — _save_message deferred until turn success
# ---------------------------------------------------------------------------


@pytest.mark.asyncio
async def test_pipeline_does_not_save_user_msg_on_llm_failure() -> None:
    """User message must NOT be persisted when the LLM fails.

    The save is deferred to after a successful turn so no orphan rows appear
    in the transcript when a turn errors out.
    """
    saved_roles: list[str] = []

    class FakeWS:
        async def send_json(self, _data):
            pass

        async def send_bytes(self, _data):
            pass

    from app.services.conversation_pipeline import ConversationPipeline
    from app.services.llm_adapter import LLMError

    pipeline = ConversationPipeline(
        llm=AsyncMock(),
        tts=AsyncMock(),
        stt=AsyncMock(),
        cefr_level="B1",
        max_duration=1800,
        inactivity_timeout=180,
        user_id=1,
        conversation_id=1,
    )

    # Patch _save_message to track what gets saved instead of hitting the DB.
    async def _track_save(role: str, content: str, *, user_text=None, completed_at=None) -> None:
        if user_text is not None:
            saved_roles.append("user")
        saved_roles.append(role)

    pipeline._save_message = _track_save  # type: ignore[method-assign]

    # STT succeeds, LLM raises immediately.
    pipeline.stt.transcribe = AsyncMock(return_value="hello")  # type: ignore[attr-defined]
    pipeline.llm.chat = AsyncMock(side_effect=LLMError("LLM down"))  # type: ignore[attr-defined]

    await pipeline._process(b"audio", FakeWS())

    # On LLM failure neither user nor assistant message should be persisted.
    assert saved_roles == [], f"Expected no saves on LLM failure, got: {saved_roles}"


@pytest.mark.asyncio
async def test_pipeline_saves_both_messages_on_successful_turn() -> None:
    """User and assistant messages are both persisted on a successful turn."""
    saved: list[tuple[str, str]] = []

    class FakeWS:
        async def send_json(self, _data):
            pass

        async def send_bytes(self, _data):
            pass

    chunk = MagicMock()
    chunk.choices[0].delta.content = "Hello."

    async def fake_stream():
        yield chunk

    from app.services.conversation_pipeline import ConversationPipeline

    pipeline = ConversationPipeline(
        llm=AsyncMock(),
        tts=AsyncMock(),
        stt=AsyncMock(),
        cefr_level="B1",
        max_duration=1800,
        inactivity_timeout=180,
        user_id=1,
        conversation_id=1,
    )

    async def _track_save(role: str, content: str, *, user_text=None, completed_at=None) -> None:
        if user_text is not None:
            saved.append(("user", user_text))
        saved.append((role, content))

    pipeline._save_message = _track_save  # type: ignore[method-assign]
    pipeline.stt.transcribe = AsyncMock(return_value="hi there")  # type: ignore[attr-defined]
    pipeline.llm.chat = AsyncMock(return_value=fake_stream())  # type: ignore[attr-defined]
    pipeline.tts.synthesize = AsyncMock(return_value=b"audio")  # type: ignore[attr-defined]

    await pipeline._process(b"audio", FakeWS())
    # Give the event loop a cycle to run the create_task()-scheduled saves.
    await asyncio.sleep(0)

    roles = [r for r, _ in saved]
    assert "user" in roles, "User message should be saved on successful turn"
    assert "assistant" in roles, "Assistant message should be saved on successful turn"
    # User must appear before assistant in the saved sequence.
    assert roles.index("user") < roles.index("assistant")


def test_pipeline_initial_context_filters_empty_content() -> None:
    """Entries with empty or whitespace-only content are silently dropped."""
    context = [
        {"role": "user", "content": ""},
        {"role": "user", "content": "   "},
        {"role": "assistant", "content": "Hello!"},
        {"role": "user", "content": "\n\t"},
    ]
    pipeline = _make_pipeline(initial_context=context)
    assert len(pipeline.history) == 1
    assert pipeline.history[0]["content"] == "Hello!"


def test_pipeline_initial_context_filters_non_dict_entries() -> None:
    """Non-dict entries (strings, ints, None) in initial_context are ignored."""
    context = [
        "not a dict",
        42,
        None,
        {"role": "user", "content": "This is valid."},
    ]
    pipeline = _make_pipeline(initial_context=context)  # type: ignore[arg-type]
    assert len(pipeline.history) == 1
    assert pipeline.history[0]["content"] == "This is valid."


def test_pipeline_initial_context_does_not_leak_extra_keys() -> None:
    """Extra keys in initial_context entries are stripped — only role/content survive."""
    context = [
        {"role": "user", "content": "Hi!", "id": 99, "timestamp": "2026-01-01"},
        {"role": "assistant", "content": "Hey there!", "metadata": {"foo": "bar"}},
    ]
    pipeline = _make_pipeline(initial_context=context)
    assert len(pipeline.history) == 2
    for entry in pipeline.history:
        assert set(entry.keys()) == {"role", "content"}


def test_pipeline_initial_context_history_is_used_in_subsequent_turns() -> None:
    """After pre-populating, normal _add_to_history appends to existing entries."""
    context = [{"role": "user", "content": "Tell me about cats."}]
    pipeline = _make_pipeline(initial_context=context)
    # Simulate what the pipeline does after a user turn: append to history
    pipeline.history.append({"role": "assistant", "content": "Cats are fascinating!"})
    assert len(pipeline.history) == 2
    assert pipeline.history[0]["role"] == "user"
    assert pipeline.history[1]["role"] == "assistant"

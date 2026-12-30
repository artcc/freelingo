"""Tests for app/services/llm_settings_service.py (fork addition)."""

from __future__ import annotations

from datetime import UTC, datetime
from types import SimpleNamespace
from unittest.mock import AsyncMock, MagicMock, patch

import pytest


def _row(**kw):
    base = {
        "id": 1,
        "provider": "openai",
        "base_url": "https://example.test/v1",
        "model": "some-model",
        "api_key": "sk-secret-1234",
        "updated_at": datetime.now(UTC),
        "updated_by": 1,
    }
    base.update(kw)
    return SimpleNamespace(**base)


class TestMasked:
    def test_env_fallback_when_no_row(self, monkeypatch):
        from app.core.config import settings
        from app.services.llm_settings_service import masked

        monkeypatch.setattr(settings, "LLM_PROVIDER", "ollama")
        monkeypatch.setattr(settings, "OLLAMA_BASE_URL", "http://localhost:11434")
        monkeypatch.setattr(settings, "OLLAMA_MODEL", "env-model")
        monkeypatch.setattr(settings, "OPENAI_API_KEY", "env-key-abcd")
        out = masked(None)
        assert out["source"] == "env"
        assert out["model"] == "env-model"
        assert out["api_key_set"] is True
        assert out["api_key_last4"] == "abcd"
        assert "env-key" not in str(out)

    def test_db_row_masks_key(self):
        from app.services.llm_settings_service import masked

        out = masked(_row())
        assert out["source"] == "db"
        assert out["provider"] == "openai"
        assert out["api_key_set"] is True
        assert out["api_key_last4"] == "1234"
        assert "sk-secret" not in str(out)

    def test_db_row_empty_key_falls_back_to_env(self, monkeypatch):
        from app.core.config import settings
        from app.services.llm_settings_service import masked

        monkeypatch.setattr(settings, "OPENAI_API_KEY", "env-key-wxyz")
        out = masked(_row(api_key=""))
        assert out["api_key_set"] is True
        assert out["api_key_last4"] == "wxyz"


class TestApplyToLive:
    def test_updates_global_settings_and_adapter_copy(self, monkeypatch):
        from app.core.config import settings
        from app.services.llm_adapter import llm_adapter
        from app.services.llm_settings_service import apply_to_live

        orig = (settings.LLM_PROVIDER, llm_adapter.provider)
        llm_adapter.__dict__["client"] = object()
        llm_adapter.__dict__["model"] = "stale"
        try:
            apply_to_live(_row())
            assert settings.LLM_PROVIDER == "openai"
            assert llm_adapter.provider == "openai"
            # Adapter snapshot copy must be updated too (regression: it once
            # kept serving env values and called the wrong provider).
            assert llm_adapter._settings.LLM_PROVIDER == "openai"
            assert llm_adapter._settings.OPENAI_MODEL == "some-model"
            assert llm_adapter._settings.OPENAI_BASE_URL == "https://example.test/v1"
            assert llm_adapter._settings.OPENAI_API_KEY == "sk-secret-1234"
            assert "client" not in llm_adapter.__dict__
            assert "model" not in llm_adapter.__dict__
        finally:
            settings.LLM_PROVIDER, llm_adapter.provider = orig
            llm_adapter.__dict__.pop("client", None)
            llm_adapter.__dict__.pop("model", None)

    def test_empty_key_restores_env_snapshot(self, monkeypatch):
        from app.core.config import settings
        from app.services import llm_settings_service as svc
        from app.services.llm_adapter import llm_adapter

        monkeypatch.setattr(svc, "_ENV_SNAPSHOT", {**svc._ENV_SNAPSHOT, "OPENAI_API_KEY": "env-snapshot-key"})
        svc.apply_to_live(_row(api_key=""))
        assert settings.OPENAI_API_KEY == "env-snapshot-key"
        assert llm_adapter._settings.OPENAI_API_KEY == "env-snapshot-key"


class TestClearingAndReset:
    def test_blank_base_url_restores_env_snapshot(self, monkeypatch):
        from app.core.config import settings
        from app.services import llm_settings_service as svc
        from app.services.llm_adapter import llm_adapter

        monkeypatch.setattr(svc, "_ENV_SNAPSHOT", {**svc._ENV_SNAPSHOT, "OPENAI_BASE_URL": "https://env.test/v1"})
        svc.apply_to_live(_row(base_url=""))
        assert settings.OPENAI_BASE_URL == "https://env.test/v1"
        assert llm_adapter._settings.OPENAI_BASE_URL == "https://env.test/v1"

    def test_reset_to_env_restores_provider(self, monkeypatch):
        from app.core.config import settings
        from app.services import llm_settings_service as svc
        from app.services.llm_adapter import llm_adapter

        snap = dict(svc._ENV_SNAPSHOT)
        snap["provider"] = "ollama"
        monkeypatch.setattr(svc, "_ENV_SNAPSHOT", snap)
        monkeypatch.setattr(settings, "OLLAMA_MODEL", "env-model")
        svc.reset_to_env()
        assert settings.LLM_PROVIDER == "ollama"
        assert llm_adapter.provider == "ollama"
        assert settings.OLLAMA_MODEL == "env-model"


class TestTestChat:
    @pytest.mark.asyncio
    async def test_uses_candidate_key_not_stored(self, monkeypatch):
        from app.services import llm_settings_service as svc

        seen = {}

        class FakeAdapter:
            def __init__(self):
                self._settings = __import__("app.core.config", fromlist=["settings"]).settings.model_copy()
                self.provider = "openai"

            def initialize(self):
                seen["key"] = self._settings.OPENAI_API_KEY
                seen["base"] = self._settings.OPENAI_BASE_URL

            async def chat(self, messages, stream=False):
                return "OK"

        monkeypatch.setattr("app.services.llm_adapter.LLMAdapter", FakeAdapter)
        provider, model, reply = await svc.test_chat(
            "openai", "https://candidate.test/v1", "cand-model", "candidate-key", _row()
        )
        assert (provider, model, reply) == ("openai", "cand-model", "OK")
        assert seen["key"] == "candidate-key"
        assert seen["base"] == "https://candidate.test/v1"


class TestFetchModels:
    @pytest.mark.asyncio
    async def test_normalizes_base_url_and_parses_ids(self):
        from app.services import llm_settings_service as svc

        captured = {}

        class FakeResponse:
            def raise_for_status(self):
                pass

            def json(self):
                return {"data": [{"id": "b-model"}, {"id": "a-model"}, {"nope": 1}]}

        class FakeClient:
            def __init__(self, *a, **kw):
                pass

            async def __aenter__(self):
                return self

            async def __aexit__(self, *a):
                return False

            async def get(self, url, headers=None):
                captured["url"] = url
                captured["headers"] = headers or {}
                return FakeResponse()

        with patch.object(svc.httpx, "AsyncClient", FakeClient):
            models = await svc.fetch_models("openai", "https://example.test", _row())

        assert captured["url"] == "https://example.test/v1/models"
        assert captured["headers"]["Authorization"] == "Bearer sk-secret-1234"
        assert models == ["a-model", "b-model"]

    @pytest.mark.asyncio
    async def test_anthropic_uses_native_header(self):
        from app.services import llm_settings_service as svc

        captured = {}

        class FakeResponse:
            def raise_for_status(self):
                pass

            def json(self):
                return {"models": [{"id": "claude-x"}]}

        class FakeClient:
            def __init__(self, *a, **kw):
                pass

            async def __aenter__(self):
                return self

            async def __aexit__(self, *a):
                return False

            async def get(self, url, headers=None):
                captured["headers"] = headers or {}
                return FakeResponse()

        with patch.object(svc.httpx, "AsyncClient", FakeClient):
            models = await svc.fetch_models("anthropic", "https://api.anthropic.com/v1", _row(api_key="ant-key"))

        assert captured["headers"]["x-api-key"] == "ant-key"
        assert models == ["claude-x"]

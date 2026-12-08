from __future__ import annotations

from unittest.mock import AsyncMock

import pytest
from pydantic import ValidationError

from app.models.dashboard_banner import DashboardBanner
from app.schemas.auth import SUPPORTED_UI_LOCALES
from app.schemas.dashboard_banner import DashboardBannerTranslationResponse
from app.services.llm_adapter import LLMError

LOCALES = (
    "en",
    "es",
    "fr",
    "pt",
    "de",
    "it",
    "ru",
    "nl",
    "pl",
    "ro",
    "tr",
    "sv",
    "da",
    "fi",
    "hr",
    "zh-Hans",
    "zh-Hant",
    "ja",
    "ko",
    "cs",
)


def banner_translations(label: str = "Notice") -> dict[str, dict[str, str]]:
    return {
        locale: {
            "title": f"{label} {locale}",
            "subtitle": f"Subtitle {locale}",
            "description": f"Description {locale}",
        }
        for locale in LOCALES
    }


def banner_update(
    *,
    active: bool = True,
    source_locale: str = "en",
    translations: dict[str, dict[str, str]] | None = None,
) -> dict:
    return {
        "source_locale": source_locale,
        "is_active": active,
        "translations": translations or banner_translations(),
    }


@pytest.mark.asyncio
async def test_config_and_admin_banner_default_to_null(client, admin_user):
    _, admin_headers = admin_user

    config_response = await client.get("/api/config")
    admin_response = await client.get("/api/admin/dashboard-banner", headers=admin_headers)

    assert config_response.status_code == 200
    assert config_response.json()["dashboard_banner"] is None
    assert admin_response.status_code == 200
    assert admin_response.json() is None


@pytest.mark.asyncio
@pytest.mark.parametrize("legacy_count", range(10, len(LOCALES)))
async def test_legacy_banner_remains_readable_until_all_missing_translations_are_added(
    client, admin_user, db_session, legacy_count
):
    _, headers = admin_user
    translations = banner_translations()
    legacy_translations = {locale: translations[locale] for locale in LOCALES[:legacy_count]}
    db_session.add(
        DashboardBanner(
            id=1,
            source_locale="en",
            is_active=True,
            translations=legacy_translations,
            revision=4,
        )
    )
    await db_session.commit()

    admin_response = await client.get("/api/admin/dashboard-banner", headers=headers)
    public_response = await client.get("/api/config")

    assert admin_response.status_code == 200
    assert admin_response.json()["translations"] == legacy_translations
    assert admin_response.json()["revision"] == 4
    assert public_response.json()["dashboard_banner"] == {
        "revision": 4,
        "translations": legacy_translations,
    }

    incomplete = await client.put(
        "/api/admin/dashboard-banner",
        headers=headers,
        json=banner_update(translations=legacy_translations),
    )
    assert incomplete.status_code == 422

    completed = await client.put(
        "/api/admin/dashboard-banner",
        headers=headers,
        json=banner_update(translations=translations),
    )
    assert completed.status_code == 200
    assert completed.json()["revision"] == 5
    assert completed.json()["translations"] == translations


@pytest.mark.parametrize(
    "locale,invalid_key",
    [
        ("zh-Hans", "zh_hans"),
        ("zh-Hant", "zh_hant"),
        ("ja", "ja-JP"),
        ("ko", "ko-KR"),
        ("cs", "cs-CZ"),
    ],
)
def test_translation_result_uses_canonical_locale_for_schema_and_round_trip(locale, invalid_key):
    translations = banner_translations()
    payload = {"translations": translations}
    result = DashboardBannerTranslationResponse.model_validate(payload)
    assert result.model_dump() == payload
    assert (
        DashboardBannerTranslationResponse.model_validate_json(result.model_dump_json()) == result
    )
    schema = DashboardBannerTranslationResponse.model_json_schema()
    fields = schema["$defs"]["DashboardBannerTranslations"]
    assert set(fields["required"]) == set(fields["properties"]) == SUPPORTED_UI_LOCALES

    localized = translations.pop(locale)
    with pytest.raises(ValidationError):
        DashboardBannerTranslationResponse.model_validate(payload)
    translations[invalid_key] = localized
    with pytest.raises(ValidationError):
        DashboardBannerTranslationResponse.model_validate(payload)


@pytest.mark.asyncio
async def test_dashboard_banner_admin_endpoints_require_admin(client, test_user):
    _, user_headers = test_user
    payload = banner_update()
    source = {
        "source_locale": "en",
        "title": "Title",
        "subtitle": "Subtitle",
        "description": "Description",
    }

    for method, path, body in (
        ("get", "/api/admin/dashboard-banner", None),
        ("put", "/api/admin/dashboard-banner", payload),
        ("post", "/api/admin/dashboard-banner/translate", source),
    ):
        response = await client.request(method, path, headers=user_headers, json=body)
        assert response.status_code == 403

        response = await client.request(method, path, json=body)
        assert response.status_code == 401


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "locale,title,subtitle,description",
    [
        ("zh-Hans", "维护通知", "服务将短暂中断", "维护结束后即可继续使用。"),
        ("zh-Hant", "維護通知", "服務將短暫中斷", "維護結束後即可繼續使用。"),
        (
            "ja",
            "メンテナンスのお知らせ",
            "サービスを一時停止します",
            "終了後にまたご利用いただけます。",
        ),
        ("ko", "점검 안내", "서비스가 잠시 중단됩니다", "점검이 끝나면 다시 이용하실 수 있습니다."),
        ("cs", "Plánovaná údržba", "Krátká odstávka", "Po údržbě můžete pokračovat v učení."),
    ],
)
async def test_translate_banner_returns_all_locales_and_preserves_stripped_source(
    client, admin_user, monkeypatch, locale, title, subtitle, description
):
    _, headers = admin_user
    generated = banner_translations("Generated")
    generated[locale] = {
        "title": "Wrong source",
        "subtitle": "Wrong source",
        "description": "Wrong source",
    }

    async def fake_structured_output(messages, schema):
        assert "plain text only" in messages[0]["content"]
        assert f"Source locale: {locale}" in messages[0]["content"]
        assert "Simplified Chinese for zh-Hans" in messages[0]["content"]
        assert "Traditional Chinese as written in Taiwan for zh-Hant" in messages[0]["content"]
        assert "standard Japanese for ja" in messages[0]["content"]
        assert "standard Korean as written in South Korea for ko" in messages[0]["content"]
        assert "standard Czech as written in Czechia for cs" in messages[0]["content"]
        assert schema is DashboardBannerTranslationResponse
        return schema(translations=generated)

    monkeypatch.setattr(
        "app.routers.admin_dashboard_banner.llm_adapter.structured_output",
        fake_structured_output,
    )
    response = await client.post(
        "/api/admin/dashboard-banner/translate",
        headers=headers,
        json={
            "source_locale": locale,
            "title": f"  {title}  ",
            "subtitle": f"  {subtitle}  ",
            "description": f"  {description}  ",
        },
    )

    assert response.status_code == 200
    translations = response.json()["translations"]
    assert set(translations) == set(LOCALES)
    assert translations == {
        **generated,
        locale: {"title": title, "subtitle": subtitle, "description": description},
    }

    # Translation is a preview and must not create the singleton.
    banner_response = await client.get("/api/admin/dashboard-banner", headers=headers)
    assert banner_response.json() is None


@pytest.mark.asyncio
@pytest.mark.parametrize("source_locale", ["cs-CZ", "CS"])
async def test_banner_rejects_noncanonical_czech_source(
    client, admin_user, monkeypatch, source_locale
):
    _, headers = admin_user
    translate = AsyncMock()
    monkeypatch.setattr(
        "app.routers.admin_dashboard_banner.llm_adapter.structured_output", translate
    )
    translations = banner_translations()
    preview = await client.post(
        "/api/admin/dashboard-banner/translate",
        headers=headers,
        json={"source_locale": source_locale, **translations["cs"]},
    )
    saved = await client.put(
        "/api/admin/dashboard-banner",
        headers=headers,
        json=banner_update(source_locale=source_locale, translations=translations),
    )
    for response in (preview, saved):
        assert response.status_code == 422
        assert [error["loc"] for error in response.json()["detail"]] == [["body", "source_locale"]]
    translate.assert_not_awaited()


@pytest.mark.asyncio
async def test_translate_banner_accepts_turkish_source(client, admin_user, monkeypatch):
    _, headers = admin_user
    generated = banner_translations("Generated")

    async def fake_structured_output(messages, schema):
        assert "all twenty requested locales" in messages[0]["content"]
        assert "Source locale: tr" in messages[0]["content"]
        return schema(translations=generated)

    monkeypatch.setattr(
        "app.routers.admin_dashboard_banner.llm_adapter.structured_output",
        fake_structured_output,
    )
    response = await client.post(
        "/api/admin/dashboard-banner/translate",
        headers=headers,
        json={
            "source_locale": "tr",
            "title": "  Duyuru  ",
            "subtitle": "  Önemli  ",
            "description": "  Ayrıntılar  ",
        },
    )

    assert response.status_code == 200
    assert response.json()["translations"]["tr"] == {
        "title": "Duyuru",
        "subtitle": "Önemli",
        "description": "Ayrıntılar",
    }


@pytest.mark.asyncio
async def test_translate_banner_returns_safe_502_for_llm_failure(client, admin_user, monkeypatch):
    _, headers = admin_user

    async def fail_structured_output(messages, schema):
        raise LLMError("provider secret internals")

    monkeypatch.setattr(
        "app.routers.admin_dashboard_banner.llm_adapter.structured_output",
        fail_structured_output,
    )
    response = await client.post(
        "/api/admin/dashboard-banner/translate",
        headers=headers,
        json={
            "source_locale": "es",
            "title": "Aviso",
            "subtitle": "Interrupcion breve",
            "description": "Volveremos pronto",
        },
    )

    assert response.status_code == 502
    assert response.json() == {"detail": "Could not translate dashboard banner"}
    assert "secret" not in response.text


@pytest.mark.asyncio
async def test_banner_update_requires_exact_nonblank_translation_map(client, admin_user):
    _, headers = admin_user
    translations = banner_translations()
    translations.pop("ro")
    translations["en"]["title"] = "   "

    response = await client.put(
        "/api/admin/dashboard-banner",
        headers=headers,
        json=banner_update(translations=translations),
    )

    assert response.status_code == 422


@pytest.mark.asyncio
async def test_banner_revision_changes_only_for_content_and_public_config_hides_admin_fields(
    client, admin_user
):
    _, headers = admin_user
    translations = banner_translations()

    created = await client.put(
        "/api/admin/dashboard-banner",
        headers=headers,
        json=banner_update(active=False, translations=translations),
    )
    assert created.status_code == 200
    assert created.json()["revision"] == 1

    inactive_config = await client.get("/api/config")
    assert inactive_config.json()["dashboard_banner"] is None

    activated = await client.put(
        "/api/admin/dashboard-banner",
        headers=headers,
        json=banner_update(active=True, translations=translations),
    )
    assert activated.status_code == 200
    assert activated.json()["revision"] == 1

    public = (await client.get("/api/config")).json()["dashboard_banner"]
    assert public == {"revision": 1, "translations": translations}
    assert "source_locale" not in public
    assert "is_active" not in public
    assert "created_at" not in public

    changed_translations = banner_translations()
    changed_translations["fr"]["description"] = "Description modifiee"
    changed = await client.put(
        "/api/admin/dashboard-banner",
        headers=headers,
        json=banner_update(active=True, translations=changed_translations),
    )
    assert changed.status_code == 200
    assert changed.json()["revision"] == 2

    source_changed = await client.put(
        "/api/admin/dashboard-banner",
        headers=headers,
        json=banner_update(
            active=True,
            source_locale="zh-Hant",
            translations=changed_translations,
        ),
    )
    assert source_changed.status_code == 200
    assert source_changed.json()["revision"] == 3
    assert source_changed.json()["source_locale"] == "zh-Hant"


@pytest.mark.asyncio
async def test_dismiss_banner_current_stale_idempotent_and_user_field_exposure(
    client, admin_user, test_user, db_session
):
    _, admin_headers = admin_user
    user, user_headers = test_user
    await client.put(
        "/api/admin/dashboard-banner",
        headers=admin_headers,
        json=banner_update(active=True),
    )

    stale = await client.put(
        "/api/dashboard-banner/dismiss",
        headers=user_headers,
        json={"revision": 2},
    )
    assert stale.status_code == 409

    first = await client.put(
        "/api/dashboard-banner/dismiss",
        headers=user_headers,
        json={"revision": 1},
    )
    second = await client.put(
        "/api/dashboard-banner/dismiss",
        headers=user_headers,
        json={"revision": 1},
    )
    assert first.status_code == 204
    assert second.status_code == 204

    await db_session.refresh(user)
    assert user.dismissed_dashboard_banner_revision == 1
    me = await client.get("/api/auth/me", headers=user_headers)
    assert me.status_code == 200
    assert me.json()["dismissed_dashboard_banner_revision"] == 1

    await client.put(
        "/api/admin/dashboard-banner",
        headers=admin_headers,
        json=banner_update(active=False),
    )
    inactive = await client.put(
        "/api/dashboard-banner/dismiss",
        headers=user_headers,
        json={"revision": 1},
    )
    assert inactive.status_code == 409

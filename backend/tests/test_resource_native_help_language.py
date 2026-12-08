from unittest.mock import AsyncMock

import pytest

from app.routers import grammar, phrasebook, vocabulary


@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("router", "resource", "collection", "key", "fields"),
    [
        (
            grammar,
            "grammar",
            "topics",
            "slug",
            {"explanation": "用法", "key_points": [], "examples": []},
        ),
        (
            phrasebook,
            "phrasebook",
            "categories",
            "id",
            {"usage_tips": [], "register_notes": [], "phrase_notes": []},
        ),
        (
            vocabulary,
            "vocabulary",
            "sets",
            "id",
            {"study_tips": [], "word_notes": [], "practice_prompts": []},
        ),
    ],
)
async def test_native_help_language_after_external_profile_update(
    router, resource, collection, key, fields, client, test_user, mock_redis, monkeypatch
):
    _, headers = test_user
    catalog = await client.get(f"/api/{resource}?language=en-GB", headers=headers)
    resource_id = catalog.json()[collection][0][key]
    url = f"/api/{resource}/{resource_id}/native-help?language=en-GB"
    content = {"common_traps": [], "mini_glossary": [], **fields}

    async def generate(messages, schema):
        native_name = next(
            line
            for line in messages[0]["content"].splitlines()
            if line.startswith("Student native language:")
        ).lower()
        if "standard japanese" in native_name:
            return schema(summary="学習のポイント", **content)
        if "standard korean from south korea" in native_name:
            return schema(summary="학습 요점", **content)
        if "standard czech from czechia" in native_name:
            return schema(summary="Co si zapamatovat", **content)
        if "traditional" in native_name:
            return schema(summary="學習要點", **content)
        assert "simplified" in native_name
        return schema(summary="学习要点", **content)

    generator = AsyncMock(side_effect=generate)
    monkeypatch.setattr(router.llm_adapter, "structured_output", generator)
    for locale, summary in (
        ("zh-Hans", "学习要点"),
        ("zh-Hant", "學習要點"),
        ("ja", "学習のポイント"),
        ("ko", "학습 요점"),
        ("cs", "Co si zapamatovat"),
        ("zh-Hans", "学习要点"),
    ):
        updated = await client.patch(
            "/api/auth/me", headers=headers, json={"native_language": locale}
        )
        assert updated.status_code == 200
        expected = {"native_language": locale, "native_help": {**content, "summary": summary}}
        response = await client.post(url, headers=headers)
        assert response.status_code == 200
        assert response.json() == expected

    # A competing generator's row becomes visible on the waiter's second read.
    read_cache = router.get_cached_native_help
    reads = 0

    async def read_after_miss(*args, **kwargs):
        nonlocal reads
        reads += 1
        if reads == 1:
            return None
        return await read_cache(*args, **kwargs)

    monkeypatch.setattr(router, "get_cached_native_help", read_after_miss)
    monkeypatch.setattr(mock_redis, "set", AsyncMock(return_value=False))
    waited = await client.post(url, headers=headers)
    assert waited.status_code == 200
    assert waited.json() == expected
    assert reads == 2
    assert generator.await_count == 5

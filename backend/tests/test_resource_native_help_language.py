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
            {"explanation": "说明", "key_points": [], "examples": []},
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
    updated = await client.patch(
        "/api/auth/me", headers=headers, json={"native_language": "zh-Hans"}
    )
    assert updated.status_code == 200

    content = {"summary": "学习要点", "common_traps": [], "mini_glossary": [], **fields}

    async def generate(messages, schema):
        assert "Mandarin Chinese" in messages[0]["content"]
        return schema(**content)

    generator = AsyncMock(side_effect=generate)
    monkeypatch.setattr(router.llm_adapter, "structured_output", generator)
    expected = {"native_language": "zh-Hans", "native_help": content}
    for _ in range(2):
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
    generator.assert_awaited_once()

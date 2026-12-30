import asyncio
import base64
import json
import re
from datetime import datetime
from io import BytesIO
from unittest.mock import AsyncMock
from zipfile import ZipFile

import pytest
from limits.storage import MemoryStorage
from limits.strategies import FixedWindowRateLimiter
from sqlalchemy import text

from app.core.config import settings
from app.core.limiter import limiter
from app.main import app
from app.models.chat_history import ChatHistory
from app.models.conversation import Conversation
from app.models.feedback import FeedbackComment, FeedbackEntry, FeedbackReadState, FeedbackVote
from app.models.llm_usage import LLMUsage
from app.models.memory import Memory
from app.models.review import Review
from app.models.study_plan import StudyPlan
from app.models.user import User
from app.routers import auth
from app.services import data_export
from tests import test_progress_rewards_postgres as postgres_helpers
from tests.conftest import make_study_plan
from tests.test_avatar import FAKE_JPEG, FAKE_PNG

postgres_sessions = postgres_helpers.postgres_sessions
URL = "/api/auth/me/export"
BODY = {"current_password": "testpass"}


def unpack(response):
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/zip"
    assert response.headers["cache-control"] == "private, no-store"
    assert int(response.headers["content-length"]) == len(response.content)
    match = re.fullmatch(
        r'attachment; filename="(freelingo-export-\d{8}T\d{6}Z)\.zip"',
        response.headers["content-disposition"],
    )
    assert match
    root = match[1] + "/"
    with ZipFile(BytesIO(response.content)) as archive:
        assert archive.testzip() is None
        assert all(path.startswith(root) for path in archive.namelist())
        files = {path.removeprefix(root): archive.read(path) for path in archive.namelist()}
        assert len(files) == len(archive.namelist())
    manifest = json.loads(files.pop("manifest.json"))
    assert manifest["schema_version"] == 1
    assert (
        datetime.fromisoformat(manifest["exported_at"]).strftime("freelingo-export-%Y%m%dT%H%M%SZ/")
        == root
    )
    assert {item["path"] for item in manifest["files"]} == set(files)
    assert len(manifest["files"]) == len(files)
    for item in manifest["files"]:
        path = item["path"]
        if path.endswith(".json"):
            files[path] = json.loads(files[path])
        assert item["record_count"] == (len(files[path]) if isinstance(files[path], list) else 1)
    return manifest, files


async def test_export_requires_active_account_and_password(client, db_session, test_user):
    user, headers = test_user
    assert (await client.post(URL, json=BODY)).status_code == 401
    wrong = await client.post(URL, headers=headers, json={"current_password": "incorrect"})
    assert wrong.status_code == 403
    assert wrong.json() == {"detail": "invalid_current_password"}
    assert "set-cookie" not in wrong.headers
    for body in [
        {},
        {**BODY, "user_id": 2},
        {"current_password": "x" * 26},
        {"current_password": 3},
    ]:
        invalid = await client.post(URL, headers=headers, json=body)
        assert invalid.status_code == 422
        assert invalid.json() == {"detail": "invalid_export_request"}
    malformed = await client.post(
        URL,
        headers={**headers, "Content-Type": "application/json"},
        content=b'{"current_password":"secret"',
    )
    assert malformed.status_code == 422 and "secret" not in malformed.text
    oversized = await client.post(
        URL,
        headers={**headers, "Content-Type": "application/json"},
        content=b" " * 4096 + json.dumps(BODY).encode(),
    )
    assert oversized.status_code == 422
    assert (
        await client.post(URL + "?language=en-GB", headers=headers, json=BODY)
    ).status_code == 422
    user.is_active = False
    await db_session.commit()
    assert (await client.post(URL, headers=headers, json=BODY)).status_code == 401


async def test_export_rate_limit_counts_password_failures(client, test_user, monkeypatch):
    monkeypatch.setattr(limiter, "_limiter", FixedWindowRateLimiter(MemoryStorage()))
    monkeypatch.setattr(limiter, "enabled", True)
    monkeypatch.setattr(auth, "verify_password", lambda *_: False)
    for expected in [403] * 5 + [429]:
        response = await client.post(URL, headers=test_user[1], json=BODY)
        assert response.status_code == expected


async def test_export_is_private_across_plans_threads_and_accounts(
    client, db_session, test_user, admin_user, monkeypatch
):
    monkeypatch.setattr(settings, "STRIPE_ENABLED", True)
    user, headers = test_user
    other, admin_headers = admin_user
    user.learning_goals = '["writing"]'
    user.stripe_customer_id = "provider-secret"
    user.stripe_subscription_id = "provider-secret"
    historical = await make_study_plan(
        db_session, user_id=user.id, target_language="en-GB", cefr_level="A1", is_active=False
    )
    plan = await make_study_plan(db_session, user_id=user.id, cefr_level="A2")
    thread = FeedbackEntry(
        author_id=other.id, type="feature", title="foreign", description="foreign"
    )
    chat = Conversation(
        user_id=user.id, title="Café", study_plan_id=plan.id, target_language="en-US"
    )
    db_session.add_all([thread, chat])
    await db_session.flush()
    prompt = ChatHistory(
        user_id=user.id,
        conversation_id=chat.id,
        role="user",
        content="¡Hola!",
        study_plan_id=plan.id,
        modality="voice",
    )
    db_session.add(prompt)
    await db_session.flush()
    db_session.add_all(
        [
            ChatHistory(
                user_id=user.id,
                conversation_id=chat.id,
                role="assistant",
                content="Hi!",
                reply_to_id=prompt.id,
                study_plan_id=plan.id,
            ),
            ChatHistory(user_id=other.id, conversation_id=chat.id, role="user", content="foreign"),
            Memory(user_id=user.id, source="manual", content="東京"),
            Memory(user_id=other.id, source="voice", content="foreign"),
            LLMUsage(user_id=user.id, source="chat", total_tokens=5),
            FeedbackComment(author_id=user.id, entry_id=thread.id, body="My comment"),
            FeedbackComment(author_id=other.id, entry_id=thread.id, body="foreign"),
            FeedbackVote(user_id=user.id, entry_id=thread.id),
            FeedbackReadState(
                user_id=user.id, entry_id=thread.id, last_read_at=datetime(2026, 1, 1)
            ),
            Review(user_id=user.id, user_display_name="Me", target_language="en-US", rating=4),
        ]
    )
    db_session.add_all(
        ChatHistory(user_id=user.id, role="user", content=f"turn-{i}") for i in range(130)
    )
    await db_session.commit()
    manifest, files = unpack(await client.post(URL, headers=headers, json=BODY))
    assert manifest["warnings"] == []
    assert len(files) == 24
    for private in [
        user.hashed_password,
        other.email,
        "provider-secret",
        "foreign",
        "hashed_password",
    ]:
        assert private not in repr(files)
    profile = files["account/account.json"]
    assert profile["id"] == user.id and profile["learning_goals"] == ["writing"]
    assert profile["avatar"] is None and profile["last_login"] is None
    assert files["lingu/memories.json"][0]["content"] == "東京"
    assert files["account/usage.json"][0]["prompt_tokens"] is None
    assert {(p["id"], p["target_language"]) for p in files["study/study_plans.json"]} == {
        (historical.id, "en-GB"),
        (plan.id, "en-US"),
    }
    assert files["lingu/conversations.json"][0]["study_plan_id"] == plan.id
    messages = files["lingu/messages.json"]
    assert len(messages) == 132
    assert messages[1]["reply_to_id"] == prompt.id and messages[1]["study_plan_id"] == plan.id
    assert messages[-1]["study_plan_id"] is None and messages[-1]["conversation_id"] is None
    assert files["community/feedback_entries.json"] == []
    assert [c["body"] for c in files["community/feedback_comments.json"]] == ["My comment"]
    assert files["community/feedback_votes.json"][0]["entry_id"] == thread.id
    assert files["community/feedback_read_states.json"][0]["last_read_at"] == "2026-01-01T00:00:00Z"
    assert files["community/reviews.json"][0]["rating"] == 4
    _, admin = unpack(
        await client.post(URL, headers=admin_headers, json={"current_password": "adminpass"})
    )
    assert admin["study/study_plans.json"] == [] and admin["lingu/messages.json"] == []
    assert admin["account/account.json"]["id"] == other.id
    assert "My comment" not in repr(admin)


@pytest.mark.parametrize(
    ("media", "ext", "image"), [("image/png", "png", FAKE_PNG), ("image/jpeg", "jpg", FAKE_JPEG)]
)
async def test_export_avatar_and_legacy_image(
    client, test_user, db_session, monkeypatch, tmp_path, media, ext, image
):
    user, headers = test_user
    monkeypatch.setattr(auth, "_AVATARS_DIR", str(tmp_path))
    upload = await client.post(
        "/api/auth/me/avatar", headers=headers, files={"file": ("profile", image, media)}
    )
    assert upload.status_code == 200
    encoded = base64.b64encode(image).decode()
    path = f"account/avatar.{ext}"
    for reference in (user.avatar, f"data:{media};base64,{encoded}"):
        user.avatar = reference
        await db_session.commit()
        manifest, files = unpack(await client.post(URL, headers=headers, json=BODY))
        assert manifest["warnings"] == []
        assert files[path] == image
        assert files["account/account.json"]["avatar"] == {
            "path": path,
            "media_type": media,
            "data_base64": encoded,
        }
    user.avatar = "/api/avatars/" + "a" * 32 + ".jpg"
    await db_session.commit()
    manifest, files = unpack(await client.post(URL, headers=headers, json=BODY))
    assert manifest["warnings"] == ["avatar_unavailable"]
    assert files["account/account.json"]["avatar"] is None
    assert all(name.endswith(".json") for name in files)


async def test_export_conflict_failure_cleanup_and_retry(client, test_user, monkeypatch, caplog):
    _, headers = test_user
    with monkeypatch.context() as patch:
        patch.setattr(data_export, "start_snapshot", AsyncMock(side_effect=OSError()))
        response = await client.post(URL, headers=headers, json=BODY)
        assert response.status_code == 503 and response.json()["detail"] == "export_unavailable"
    with monkeypatch.context() as patch:
        patch.setattr(data_export, "try_export_lock", AsyncMock(return_value=False))
        response = await client.post(URL, headers=headers, json=BODY)
        assert response.status_code == 409 and response.json()["detail"] == "export_in_progress"
    with monkeypatch.context() as patch:
        failed = AsyncMock(side_effect=OSError("sensitive content"))
        patch.setattr(data_export, "build_export", failed)
        response = await client.post(URL, headers=headers, json=BODY)
        assert response.status_code == 503 and response.json() == {"detail": "export_unavailable"}
        assert failed.await_args.args[3].closed
        assert "sensitive content" not in caplog.text
    unpack(await client.post(URL, headers=headers, json=BODY))


async def test_export_stops_on_disconnect_and_allows_retry(client, test_user, monkeypatch):
    _, headers = test_user
    request = client.build_request("POST", URL, headers=headers, json=BODY)
    scope = {
        "type": "http",
        "method": "POST",
        "path": URL,
        "query_string": b"",
        "headers": [(key.lower(), value) for key, value in request.headers.raw],
    }
    started = asyncio.Event()
    body = {"type": "http.request", "body": request.content, "more_body": False}
    output = None
    write_study = data_export.write_study

    async def start_study(db, user_id, archive):
        nonlocal output
        output = archive.zip.fp
        started.set()
        await write_study(db, user_id, archive)

    async def receive():
        nonlocal body
        if body is not None:
            message, body = body, None
            return message
        await started.wait()
        return {"type": "http.disconnect"}

    with monkeypatch.context() as patch:
        patch.setattr(data_export, "write_study", start_study)
        practice = AsyncMock(wraps=data_export.write_practice)
        patch.setattr(data_export, "write_practice", practice)
        await app(scope, receive, AsyncMock())
        assert output is not None and output.closed
        practice.assert_not_awaited()
    unpack(await client.post(URL, headers=headers, json=BODY))


async def test_postgres_snapshot_and_per_account_lock(postgres_sessions):
    async with postgres_sessions() as first, postgres_sessions() as second:
        await data_export.start_snapshot(first)
        assert await first.scalar(text("SHOW transaction_read_only")) == "on"
        assert await first.scalar(text("SHOW transaction_isolation")) == "repeatable read"
        assert await data_export.try_export_lock(first, 1)
        assert not await data_export.try_export_lock(second, 1)
        assert await data_export.try_export_lock(second, 2)
        await first.rollback()
        assert await data_export.try_export_lock(second, 1)


async def test_postgres_conversation_continues_across_successive_plans(postgres_sessions):
    user, original = await postgres_helpers.seed(postgres_sessions)
    async with postgres_sessions() as db:
        old = await db.get(StudyPlan, original.id)
        old.is_active = False
        current = await make_study_plan(
            db, user_id=user.id, target_language="en-GB", cefr_level="A2"
        )
        chat = Conversation(user_id=user.id, study_plan_id=old.id, target_language="en-GB")
        db.add(chat)
        await db.flush()
        db.add(
            ChatHistory(
                user_id=user.id,
                conversation_id=chat.id,
                study_plan_id=current.id,
                target_language="en-GB",
                role="user",
                content="Hello again",
            )
        )
        await db.commit()
    async with postgres_sessions() as db:
        await data_export.start_snapshot(db)
        output = BytesIO()
        name = await data_export.build_export(
            db,
            await db.get(User, user.id),
            None,
            output,
            datetime(2026, 1, 1),
            lambda: False,
        )
    with ZipFile(output) as archive:
        root = name.removesuffix(".zip")
        plans = json.loads(archive.read(f"{root}/study/study_plans.json"))
        assert [p["id"] for p in plans] == [original.id, current.id]
        assert (
            json.loads(archive.read(f"{root}/lingu/conversations.json"))[0]["study_plan_id"]
            == original.id
        )
        assert (
            json.loads(archive.read(f"{root}/lingu/messages.json"))[0]["study_plan_id"]
            == current.id
        )

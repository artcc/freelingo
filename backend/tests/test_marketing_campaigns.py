import asyncio
from collections import Counter
from contextlib import asynccontextmanager
from time import monotonic
from unittest.mock import AsyncMock, call
from uuid import uuid4

import pytest
from redis.exceptions import WatchError

from app.core.config import settings
from app.core.deps import get_redis
from app.main import app
from app.models.user import User
from app.schemas.auth import SUPPORTED_LANGUAGES
from app.services import marketing_campaign_service as campaigns
from app.services.marketing_email_service import MarketingRecipientError, MarketingTransportError

BASE = "/api/admin/marketing"
CONTENT = {
    "source_locale": "es",
    "translations": {
        locale: {"subject": f"Subject {locale}", "body": f"Body {locale}"}
        for locale in SUPPORTED_LANGUAGES
    },
}


class MemoryRedis:
    """Redis command double shared by independent request/worker pipelines."""

    def __init__(self):
        self.values = {}
        self.expires = {}
        self.versions = Counter()
        self.claim_barrier = None

    def pipeline(self):
        return MemoryPipeline(self)

    def get(self, key):
        return self.values.get(key)

    def hget(self, key, field):
        return self.values.get(key, {}).get(field)

    def hmget(self, key, fields):
        return [self.hget(key, field) for field in fields]

    def hset(self, key, field=None, value=None, *, mapping=None):
        self.values.setdefault(key, {}).update(mapping if mapping is not None else {field: value})
        self.versions[key] += 1

    def hdel(self, key, *fields):
        for field in fields:
            self.values[key].pop(field, None)
        self.versions[key] += 1

    def set(self, key, value, *, ex):
        self.values[key] = value
        self.expire(key, ex)

    def expire(self, key, seconds):
        self.expires[key] = seconds
        self.versions[key] += 1

    def delete(self, key):
        self.values.pop(key, None)
        self.expires.pop(key, None)
        self.versions[key] += 1


class MemoryPipeline:
    def __init__(self, store):
        self.store = store
        self.watched = {}
        self.commands = []
        self.in_multi = False

    async def __aenter__(self):
        return self

    async def __aexit__(self, *_):
        pass

    async def watch(self, *keys):
        self.watched = {key: self.store.versions[key] for key in keys}

    def multi(self):
        self.in_multi = True

    def __getattr__(self, name):
        command = getattr(self.store, name)
        if self.watched and not self.in_multi:

            async def immediate(*args, **kwargs):
                return command(*args, **kwargs)

            return immediate

        def enqueue(*args, **kwargs):
            self.commands.append((name, args, kwargs))
            return self

        return enqueue

    async def execute(self):
        # Send and discard watch the campaign; worker checkpoints watch only the global lease.
        if self.store.claim_barrier and self.watched.keys() - {campaigns._ACTIVE}:
            await asyncio.wait_for(self.store.claim_barrier.wait(), timeout=3)
        if any(self.store.versions[key] != version for key, version in self.watched.items()):
            raise WatchError
        return [getattr(self.store, name)(*args, **kwargs) for name, args, kwargs in self.commands]


@pytest.fixture
def delivery(client, monkeypatch):
    store = MemoryRedis()
    app.dependency_overrides[get_redis] = lambda: store

    @asynccontextmanager
    async def worker_redis():
        yield store

    sender = AsyncMock()
    monkeypatch.setattr(campaigns, "redis_client", worker_redis)
    monkeypatch.setattr(campaigns, "send_marketing_email", sender)
    monkeypatch.setattr(settings, "EMAIL_ENABLED", True)
    return store, sender


def account(username, address, language, *, opted_in=True):
    return User(
        username=username,
        display_name=username,
        hashed_password="unused",
        email=address,
        native_language=language,
        ui_locale="fr",
        is_active=False,
        is_verified=False,
        marketing_email_opt_in=opted_in,
    )


async def prepare(client, headers):
    response = await client.post(f"{BASE}/campaigns", headers=headers, json=CONTENT)
    assert response.status_code == 200
    return response.json()


async def send(client, headers, campaign, *locales):
    return await client.post(
        f"{BASE}/campaigns/{campaign['id']}/send",
        headers=headers,
        json={"locales": list(locales)},
    )


async def finished(client, headers, campaign):
    await asyncio.gather(*campaigns._workers)
    response = await client.get(f"{BASE}/campaigns/{campaign['id']}", headers=headers)
    assert response.status_code == 200
    assert not response.json()["running"]
    return response.json()


@pytest.mark.parametrize(
    ("method", "path", "payload"),
    [
        ("GET", "/audience", None),
        ("POST", "/campaigns", CONTENT),
        ("GET", f"/campaigns/{uuid4()}", None),
        ("DELETE", f"/campaigns/{uuid4()}", None),
        ("POST", f"/campaigns/{uuid4()}/send", {"locales": ["en"]}),
    ],
)
async def test_admin_required(client, test_user, method, path, payload):
    _, headers = test_user
    anonymous = await client.request(method, BASE + path, json=payload)
    regular = await client.request(method, BASE + path, headers=headers, json=payload)
    assert anonymous.status_code == 401
    assert regular.status_code == 403


async def test_campaign_private_and_disabled(
    client, delivery, admin_user, test_user, db_session, monkeypatch
):
    _, headers = admin_user
    other, other_headers = test_user
    other.role = "admin"
    other.marketing_email_opt_in = True
    await db_session.commit()
    monkeypatch.setattr(settings, "EMAIL_ENABLED", False)
    assert (await client.get(f"{BASE}/audience", headers=headers)).json()["email_enabled"] is False
    campaign = await prepare(client, headers)
    path = f"{BASE}/campaigns/{campaign['id']}"
    assert (await client.get(path, headers=other_headers)).status_code == 404
    assert (await send(client, other_headers, campaign, "es")).status_code == 404
    assert (await send(client, headers, campaign, "es")).status_code == 503
    assert (await client.get(path, headers=headers)).json() == campaign
    delivery[1].assert_not_awaited()


async def test_discard_invalidates_other_tab_and_is_private(
    client, delivery, admin_user, test_user, db_session
):
    _, headers = admin_user
    other, other_headers = test_user
    other.role = "admin"
    other.marketing_email_opt_in = True
    await db_session.commit()
    campaign = await prepare(client, headers)
    other_campaign = await prepare(client, other_headers)
    path = f"{BASE}/campaigns/{campaign['id']}"
    assert (await client.delete(path, headers=other_headers)).status_code == 404
    response = await client.delete(path, headers=headers)
    assert response.status_code == 204
    assert response.content == b""
    assert (await client.get(path, headers=headers)).status_code == 404
    assert (await client.delete(path, headers=headers)).status_code == 404
    assert (await send(client, headers, campaign, "es")).status_code == 404
    assert await finished(client, other_headers, other_campaign) == other_campaign
    delivery[1].assert_not_awaited()


async def test_discard_and_send_cannot_both_win(client, delivery, admin_user, db_session):
    store, sender = delivery
    _, headers = admin_user
    db_session.add(account("recipient", "recipient@example.com", "en"))
    await db_session.commit()
    campaign = await prepare(client, headers)
    path = f"{BASE}/campaigns/{campaign['id']}"
    store.claim_barrier = asyncio.Barrier(2)
    try:
        discarded, sent = await asyncio.gather(
            client.delete(path, headers=headers), send(client, headers, campaign, "en")
        )
    finally:
        store.claim_barrier = None
        await asyncio.gather(*campaigns._workers)

    if discarded.status_code == 204:
        assert sent.status_code == 409
        assert (await client.get(path, headers=headers)).status_code == 404
        sender.assert_not_awaited()
    else:
        assert discarded.status_code == 409
        assert sent.status_code == 200
        assert (await finished(client, headers, campaign))["lots"]["en"]["status"] == "sent"
        sender.assert_awaited_once()


async def test_snapshot_and_pending_lots(client, delivery, admin_user, db_session):
    store, sender = delivery
    admin, headers = admin_user
    recipient = account("initial", "initial@example.com", "es")
    db_session.add_all(
        [
            recipient,
            account("invalid", "invalid-address", "es"),
            account("missing", None, "es"),
            account("unknown-language", "fallback@example.com", "unknown"),
            account("declined", "declined@example.com", "fr", opted_in=False),
        ]
    )
    await db_session.commit()
    assert (await client.get(f"{BASE}/audience", headers=headers)).json() == {
        "opted_in": 4,
        "total": 6,
        "email_enabled": True,
    }
    campaign = await prepare(client, headers)
    sender.assert_not_awaited()
    assert campaign["lots"] == {
        "es": {"total": 3, "accepted": 0, "failed": 2, "status": "pending"},
        "en": {"total": 1, "accepted": 0, "failed": 0, "status": "pending"},
    }
    assert "@" not in str(campaign)
    key = f"marketing:{admin.id}:{campaign['id']}"
    assert store.expires[key] > 0
    assert "invalid-address" not in str(store.values)
    recipient.email = "changed@example.com"
    recipient.marketing_email_opt_in = False
    recipient.native_language = "da"
    await db_session.commit()

    for selection in [(), ("fr",), ("es", "es")]:
        assert (await send(client, headers, campaign, *selection)).status_code == 422
    assert (await send(client, headers, campaign, "es")).json()["running"]
    status = await finished(client, headers, campaign)
    sender.assert_awaited_once_with("initial@example.com", "es", "Subject es", "Body es")
    assert status["lots"]["es"] == {"total": 3, "accepted": 1, "failed": 2, "status": "sent"}
    assert status["lots"]["en"]["status"] == "pending"
    assert "initial@example.com" not in str(store.values)
    assert (await send(client, headers, campaign, "es")).status_code == 409
    assert (await send(client, headers, campaign, "en")).status_code == 200
    status = await finished(client, headers, campaign)
    assert status["lots"]["en"]["accepted"] == 1
    sender.assert_awaited_with("fallback@example.com", "en", "Subject en", "Body en")
    assert "@" not in str(store.values)


async def test_competing_claims_and_global_pacing(client, delivery, admin_user, db_session):
    store, sender = delivery
    _, headers = admin_user
    db_session.add_all(
        [account("first", "first@example.com", "es"), account("second", "second@example.com", "en")]
    )
    await db_session.commit()
    campaign = await prepare(client, headers)
    other = await prepare(client, headers)
    calls = []
    release = asyncio.Event()

    async def record_send(*args):
        calls.append(monotonic())
        await release.wait()

    sender.side_effect = record_send
    store.claim_barrier = asyncio.Barrier(2)
    try:
        results = await asyncio.gather(
            send(client, headers, campaign, "en", "es"),
            send(client, headers, campaign, "en", "es"),
        )
        assert sorted(result.status_code for result in results) == [200, 409]
        store.claim_barrier = None
        assert (await send(client, headers, other, "en")).status_code == 409
        path = f"{BASE}/campaigns/{campaign['id']}"
        assert (await client.delete(path, headers=headers)).status_code == 409
    finally:
        release.set()
        await asyncio.gather(*campaigns._workers)

    assert (await client.delete(path, headers=headers)).status_code == 409
    assert (await send(client, headers, other, "en")).status_code == 200
    await finished(client, headers, other)
    assert len(calls) == 3
    # Includes the handover to another campaign as well as an internal change of locale.
    assert all(end - start >= 0.199 for start, end in zip(calls, calls[1:], strict=False))


@pytest.mark.parametrize("selection", [("es",), ("es", "en")])
async def test_transport_stops_without_replay(
    client, delivery, admin_user, db_session, caplog, selection
):
    store, sender = delivery
    _, headers = admin_user
    db_session.add_all([account(f"user{i}", f"user{i}@example.com", "es") for i in range(4)])
    waiting = account("waiting", "waiting@example.com", "en")
    db_session.add(waiting)
    await db_session.commit()
    campaign = await prepare(client, headers)
    waiting.email = "changed@example.com"
    waiting.native_language = "cs"
    waiting.marketing_email_opt_in = False
    await db_session.commit()
    sender.side_effect = [
        MarketingRecipientError("user0@example.com"),
        None,
        MarketingTransportError("user2@example.com: provider quota"),
    ]
    assert (await send(client, headers, campaign, *selection)).status_code == 200
    status = await finished(client, headers, campaign)
    assert status["stopped"]
    assert status["lots"] == {
        "es": {"total": 4, "accepted": 1, "failed": 2, "status": "stopped"},
        "en": {"total": 1, "accepted": 0, "failed": 0, "status": "pending"},
    }
    assert sender.await_count == 3
    discarded = await client.delete(f"{BASE}/campaigns/{campaign['id']}", headers=headers)
    assert discarded.status_code == 409
    assert (await send(client, headers, campaign, "es")).status_code == 409
    assert "@" not in str(status) + caplog.text
    assert "user2@example.com" not in str(store.values)
    sender.side_effect = None
    next_send = await send(client, headers, campaign, "en")
    assert next_send.status_code == 200
    assert not next_send.json()["stopped"]
    final = await finished(client, headers, campaign)
    sender.assert_awaited_with("waiting@example.com", "en", "Subject en", "Body en")
    assert final["lots"]["en"] == {"total": 1, "accepted": 1, "failed": 0, "status": "sent"}
    assert final["lots"]["es"] == status["lots"]["es"]
    assert "@" not in str(store.values)


async def test_lost_worker_cannot_resume_or_release_another_send(
    client, delivery, admin_user, db_session
):
    store, sender = delivery
    _, headers = admin_user
    czech = account("czech", "original@example.com", "cs")
    db_session.add_all(
        [
            account("first", "first@example.com", "en"),
            account("second", "second@example.com", "en"),
            czech,
            account("pending", "pending@example.com", "fi"),
        ]
    )
    await db_session.commit()
    campaign = await prepare(client, headers)
    czech.email = "changed@example.com"
    czech.native_language = "en"
    czech.marketing_email_opt_in = False
    await db_session.commit()

    async def lose_lease(*args):
        # Redis has expired this lease and granted it to another process during the SMTP call.
        store.set(campaigns._ACTIVE, "another-owner", ex=120)

    sender.side_effect = lose_lease
    assert (await send(client, headers, campaign, "en", "cs")).status_code == 200
    status = await finished(client, headers, campaign)
    assert status["stopped"]
    assert status["lots"]["en"] == {"total": 2, "accepted": 0, "failed": 1, "status": "stopped"}
    assert status["lots"]["cs"] == {"total": 1, "accepted": 0, "failed": 0, "status": "pending"}
    assert status["lots"]["fi"]["status"] == "pending"
    assert store.get(campaigns._ACTIVE) == "another-owner"
    assert (await send(client, headers, campaign, "cs")).status_code == 409
    store.delete(campaigns._ACTIVE)
    assert (await send(client, headers, campaign, "en")).status_code == 409
    assert sender.await_count == 1
    sender.side_effect = None
    assert (await send(client, headers, campaign, "cs", "fi")).status_code == 200
    status = await finished(client, headers, campaign)
    assert not status["stopped"]
    assert status["lots"]["fi"]["status"] == "sent"
    assert status["lots"]["en"] == {"total": 2, "accepted": 0, "failed": 1, "status": "stopped"}
    assert status["lots"]["cs"] == {"total": 1, "accepted": 1, "failed": 0, "status": "sent"}
    assert (await send(client, headers, campaign, "en")).status_code == 409
    assert sender.await_args_list == [
        call("first@example.com", "en", "Subject en", "Body en"),
        call("original@example.com", "cs", "Subject cs", "Body cs"),
        call("pending@example.com", "fi", "Subject fi", "Body fi"),
    ]
    assert "@" not in str(store.values)

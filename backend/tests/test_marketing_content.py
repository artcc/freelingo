import asyncio
import json
from email.utils import parsedate_to_datetime
from unittest.mock import AsyncMock

import pytest
from aiosmtplib.errors import (
    SMTPAuthenticationError,
    SMTPDataError,
    SMTPRecipientRefused,
    SMTPRecipientsRefused,
)
from pydantic import ValidationError

from app.routers import admin_marketing_content
from app.schemas.auth import SUPPORTED_LANGUAGES
from app.schemas.marketing import MarketingCampaignCreate
from app.services import marketing_email_service as mail
from app.services.llm_adapter import LLMUnavailableError

_PATH = "/api/admin/marketing"
_ADDRESS = "recipient@example.com"
_SOURCE = {"subject": "  News  ", "body": "See https://example.com/a?b=1&c=2.\n\nThank you."}


@pytest.mark.parametrize(
    "field,value",
    [
        ("subject", "a" * 161),
        ("subject", "news\r"),
        ("subject", "\nbcc"),
        ("subject", " " * 3),
        ("body", ""),
        ("body", "\n"),
        ("body", "a" * 5001),
    ],
)
def test_campaign_rejects_invalid_content_in_any_locale(field, value):
    translations = dict.fromkeys(SUPPORTED_LANGUAGES, _SOURCE)
    translations["fi"] = {**_SOURCE, field: value}
    with pytest.raises(ValidationError):
        MarketingCampaignCreate(source_locale="en", translations=translations)


def test_campaign_requires_exact_account_languages_and_accepts_limits():
    content = {"subject": "🐱" * 160, "body": "界" * 5000}
    translations = dict.fromkeys(SUPPORTED_LANGUAGES, content)
    valid = MarketingCampaignCreate(source_locale="zh-Hans", translations=translations)
    assert valid.translations["en"].model_dump() == content
    with pytest.raises(ValidationError):
        MarketingCampaignCreate(source_locale="en-GB", translations=translations)
    with pytest.raises(ValidationError):
        MarketingCampaignCreate(source_locale="en", translations={**translations, "xx": content})
    del translations["zh-Hans"]
    with pytest.raises(ValidationError):
        MarketingCampaignCreate(source_locale="en", translations=translations)


@pytest.mark.parametrize("endpoint", ["preview", "translate"])
async def test_content_endpoints_require_admin(client, test_user, endpoint, monkeypatch):
    _, headers = test_user
    generate = AsyncMock()
    monkeypatch.setattr(admin_marketing_content.llm_adapter, "structured_output", generate)
    locale_key = "locale" if endpoint == "preview" else "source_locale"
    payload = {locale_key: "en", **_SOURCE}
    assert (await client.post(f"{_PATH}/{endpoint}", json=payload)).status_code == 401
    denied = await client.post(f"{_PATH}/{endpoint}", headers=headers, json=payload)
    assert denied.status_code == 403
    generate.assert_not_awaited()


@pytest.mark.parametrize("body", [_SOURCE["body"], "界" * 5000])
async def test_translate_preserves_source_and_batches_without_recipient_context(
    client, admin_user, monkeypatch, body
):
    admin, headers = admin_user
    source = {"subject": _SOURCE["subject"], "body": body}
    seen = []
    deadlines = set()

    async def generate(messages, schema, *, deadline):
        assert [m["role"] for m in messages] == ["system", "user"]
        assert json.loads(messages[1]["content"]) == source
        assert admin.email not in messages[0]["content"] + messages[1]["content"]
        locales = messages[0]["content"].rsplit("keys are: ", 1)[1].removesuffix(".").split(", ")
        seen.extend(locales)
        deadlines.add(deadline)
        assert len(locales) <= (1 if len(body) == 5000 else 5)
        return schema(translations={k: {**source, "subject": f"News {k}"} for k in locales})

    monkeypatch.setattr(admin_marketing_content.llm_adapter, "structured_output", generate)
    started = asyncio.get_running_loop().time()
    response = await client.post(
        f"{_PATH}/translate", headers=headers, json={"source_locale": "es", **source}
    )
    assert response.status_code == 200
    translations = response.json()["translations"]
    assert set(translations) == SUPPORTED_LANGUAGES
    assert translations["es"] == source
    assert translations["de"]["subject"] == "News de"
    assert sorted(seen) == sorted(SUPPORTED_LANGUAGES - {"es"})
    assert len(deadlines) == 1
    assert started + 240 <= deadlines.pop() <= asyncio.get_running_loop().time() + 240


@pytest.mark.parametrize("failure", ["provider", "missing locale", "changed link"])
async def test_failed_translate_discards_partial_output_and_cancels_other_calls(
    client, admin_user, monkeypatch, failure
):
    _, headers = admin_user
    waiting = asyncio.Event()
    cancelled = asyncio.Event()
    calls = 0

    async def generate(messages, schema, *, deadline):
        nonlocal calls
        calls += 1
        if calls > 1:
            waiting.set()
            try:
                await asyncio.Future()
            finally:
                cancelled.set()
        await waiting.wait()
        if failure == "provider":
            raise LLMUnavailableError("provider unavailable")
        if failure == "missing locale":
            return schema(translations={})
        locales = messages[0]["content"].rsplit("keys are: ", 1)[1].removesuffix(".").split(", ")
        return schema(
            translations={k: {"subject": "News", "body": "Link removed"} for k in locales}
        )

    monkeypatch.setattr(admin_marketing_content.llm_adapter, "structured_output", generate)
    response = await client.post(
        f"{_PATH}/translate", headers=headers, json={"source_locale": "en", **_SOURCE}
    )
    assert response.status_code == 502
    assert "translations" not in response.json()
    assert cancelled.is_set()


async def test_preview_and_single_recipient_smtp_share_safe_localized_html(
    client, admin_user, monkeypatch
):
    _, headers = admin_user
    monkeypatch.setattr(mail.settings, "APP_BASE_URL", "https://app.example.com/")
    monkeypatch.setattr(mail.settings, "EMAIL_ENABLED", True)
    smtp = AsyncMock(return_value=({}, "accepted"))
    monkeypatch.setattr(mail.aiosmtplib, "send", smtp)
    subject = "<News & updates> {{body}}"
    body = (
        "<script>alert(1)</script>\r\nLine two\n\nVisit https://example.com/a(b)?x=1&y=2. "
        "http://example.com javascript:alert(1) https://user:pass@example.com {{footer}}"
    )
    payload = {"locale": "es", "subject": subject, "body": body}
    response = await client.post(f"{_PATH}/preview", headers=headers, json=payload)
    assert response.status_code == 200
    smtp.assert_not_awaited()
    html = response.json()["html"]
    assert response.json()["subject"] == subject
    assert '<html lang="es">' in html
    assert "<title>&lt;News &amp; updates&gt; {{body}}</title>" in html
    assert '<p class="text">&lt;script&gt;alert(1)&lt;/script&gt;<br />Line two<br /><br />' in html
    assert "{{footer}}</p>" in html
    assert 'href="https://example.com/a(b)?x=1&amp;y=2"' in html
    assert 'href="https://app.example.com/settings/account#privacy"' in html
    assert 'href="https://app.example.com/"' in html
    assert html.count("href=") == 3
    await mail.send_marketing_email(_ADDRESS, **payload)
    smtp.assert_awaited_once()
    message = smtp.await_args.args[0]
    assert smtp.await_args.kwargs["recipients"] == [_ADDRESS]
    assert str(message["To"]) == _ADDRESS
    assert message["Cc"] is message["Bcc"] is None
    assert message["Subject"] == subject
    assert parsedate_to_datetime(message["Date"]).utcoffset().total_seconds() == 0
    assert str(message["Message-ID"]).startswith("<")
    assert str(message["Message-ID"]).endswith(f"@{message['From'].addresses[0].domain}>")
    assert message.get_body(("html",)).get_content().rstrip("\n") == html.rstrip("\n")
    plain_text = message.get_body(("plain",)).get_content()
    assert "https://app.example.com/settings/account#privacy" in plain_text


@pytest.mark.parametrize("quotes", ["「」", "『』", "〈〉", "《》", "【】", "（）", "〔〕", "｢｣"])
def test_cjk_delimiters_preserve_translated_url_and_render_outside_link(quotes):
    opening, closing = quotes
    url = "https://example.com/news"
    translated = f"請參閱{opening}{url}{closing}。"
    assert mail.marketing_links(f"See {url}.") == mail.marketing_links(translated) == {url: 1}
    html = mail.render_marketing_email("zh-Hant", "最新消息", translated)
    assert f'請參閱{opening}<a href="{url}">{url}</a>{closing}。' in html


def test_each_account_language_has_an_opt_out_footer():
    assert mail._FOOTER.keys() == SUPPORTED_LANGUAGES
    for locale, footer in mail._FOOTER.items():
        html = mail.render_marketing_email(locale, "Subject", "Body")
        assert f'<html lang="{locale}">' in html
        assert f">{footer}</a>" in html


@pytest.mark.parametrize(
    "error,classification",
    [
        (
            SMTPRecipientsRefused([SMTPRecipientRefused(550, "5.1.1 user unknown", _ADDRESS)]),
            mail.MarketingRecipientError,
        ),
        (
            SMTPRecipientRefused(550, "5.4.5 Daily user sending quota exceeded", _ADDRESS),
            mail.MarketingTransportError,
        ),
        (
            SMTPRecipientRefused(550, "Monthly email limit exceeded", _ADDRESS),
            mail.MarketingTransportError,
        ),
        (SMTPDataError(554, "Insufficient credits"), mail.MarketingTransportError),
        (SMTPRecipientRefused(550, "5.7.1 sender blocked", _ADDRESS), mail.MarketingTransportError),
        (SMTPRecipientRefused(450, "Mailbox unavailable", _ADDRESS), mail.MarketingTransportError),
        (SMTPAuthenticationError(535, _ADDRESS), mail.MarketingTransportError),
        (TimeoutError(_ADDRESS), mail.MarketingTransportError),
    ],
)
async def test_smtp_errors_have_safe_classifications(monkeypatch, error, classification, caplog):
    monkeypatch.setattr(mail.settings, "EMAIL_ENABLED", True)
    smtp = AsyncMock(side_effect=error)
    monkeypatch.setattr(mail.aiosmtplib, "send", smtp)
    with pytest.raises(classification) as caught:
        await mail.send_marketing_email(_ADDRESS, "en", **_SOURCE)
    assert _ADDRESS not in str(caught.value)
    assert _ADDRESS not in caplog.text
    smtp.assert_awaited_once()


async def test_invalid_address_and_disabled_transport_do_not_attempt_smtp(monkeypatch):
    smtp = AsyncMock()
    monkeypatch.setattr(mail.aiosmtplib, "send", smtp)
    monkeypatch.setattr(mail.settings, "EMAIL_ENABLED", False)
    with pytest.raises(mail.MarketingTransportError):
        await mail.send_marketing_email(_ADDRESS, "en", **_SOURCE)
    monkeypatch.setattr(mail.settings, "EMAIL_ENABLED", True)
    with pytest.raises(mail.MarketingRecipientError):
        await mail.send_marketing_email(f"{_ADDRESS}, other@example.com", "en", **_SOURCE)
    smtp.assert_not_awaited()

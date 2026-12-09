"""Render and deliver one marketing message without exposing its recipient in errors."""

import re
from collections import Counter
from collections.abc import Iterator
from contextlib import closing
from email.message import EmailMessage
from email.utils import formatdate, make_msgid
from functools import cache
from html import escape
from pathlib import Path

import aiosmtplib
from aiosmtplib.errors import (
    SMTPDataError,
    SMTPNotSupported,
    SMTPRecipientRefused,
    SMTPRecipientsRefused,
)
from email_validator import EmailNotValidError, validate_email
from pydantic import HttpUrl, ValidationError

from app.core.config import settings
from app.schemas.marketing import MarketingPreviewRequest

_FOOTER = {
    "cs": "Odběr těchto e-mailů můžete zrušit v nastavení účtu.",
    "da": "Du kan afmelde disse e-mails i dine kontoindstillinger.",
    "de": "Du kannst diese E-Mails in deinen Kontoeinstellungen abbestellen.",
    "en": "You can unsubscribe from these emails in your account settings.",
    "es": "Puedes dejar de recibir estos correos en los ajustes de tu cuenta.",
    "fi": "Voit peruuttaa näiden sähköpostien tilauksen tilisi asetuksissa.",
    "fr": "Vous pouvez vous désabonner de ces e-mails dans les paramètres de votre compte.",
    "hr": "Primanje ovih e-poruka možeš isključiti u postavkama računa.",
    "it": "Puoi disattivare queste email nelle impostazioni del tuo account.",
    "ja": "これらのメールの配信はアカウント設定で停止できます。",
    "ko": "계정 설정에서 이 이메일의 수신을 해제할 수 있습니다.",
    "nl": "Je kunt je voor deze e-mails afmelden in je accountinstellingen.",
    "pl": "Możesz zrezygnować z tych wiadomości w ustawieniach konta.",
    "pt": "Pode deixar de receber estes e-mails nas definições da sua conta.",
    "ro": "Poți dezactiva aceste e-mailuri din setările contului.",
    "ru": "От этих писем можно отписаться в настройках аккаунта.",
    "sv": "Du kan avsluta prenumerationen på dessa mejl i dina kontoinställningar.",
    "tr": "Bu e-postaları hesap ayarlarından devre dışı bırakabilirsin.",
    "zh-Hans": "你可以在账号设置中取消订阅这些邮件。",
    "zh-Hant": "你可以在帳號設定中取消訂閱這些電子郵件。",
}

_URL = re.compile(
    r"""https?://[^\s<>"«»“”‘’。！？，、；：「」『』〈〉《》【】〔〕〖〗〘〙〚〛（）［］｛｝｢｣\x00-\x1f\x7f]+""",
    re.IGNORECASE,
)
_PLACEHOLDER = re.compile(r"\{\{(\w+)\}\}")


class MarketingRecipientError(Exception):
    """The individual address is permanently undeliverable."""


class MarketingTransportError(Exception):
    """Sending must stop: provider, quota, configuration, or ambiguous delivery."""


def _urls(text: str) -> Iterator[tuple[int, str]]:
    for match in _URL.finditer(text):
        url = match.group().rstrip(".,!?:;")
        # A straight apostrophe is valid in a URI. Strip the closing quote of a
        # quoted URL, but retain apostrophes within its path and query.
        quoted = match.start() > 0 and text[match.start() - 1] == "'"
        for opening, ending in (("(", ")"), ("[", "]"), ("{", "}")):
            while url.endswith(ending) and url.count(ending) > url.count(opening):
                url = url[:-1]
        if quoted:
            url = url.removesuffix("'").rstrip(".,!?:;")
        yield match.start(), url


def marketing_links(text: str) -> Counter[str]:
    return Counter(url for _, url in _urls(text))


def _is_https_link(url: str) -> bool:
    if "\\" in url:
        return False
    try:
        parsed = HttpUrl(url)
    except ValidationError:
        return False
    return parsed.scheme == "https" and parsed.username is None and parsed.password is None


def _render_body(text: str) -> str:
    parts = []
    start = 0
    for offset, url in _urls(text):
        if _is_https_link(url):
            parts.append(escape(text[start:offset]))
            safe_url = escape(url)
            parts.append(f'<a href="{safe_url}">{safe_url}</a>')
            start = offset + len(url)
    parts.append(escape(text[start:]))
    return "".join(parts).replace("\r\n", "\n").replace("\r", "\n").replace("\n", "<br />")


@cache
def _template() -> str:
    path = Path(__file__).parent.parent / "templates" / "email" / "account_message.html"
    return path.read_text(encoding="utf-8")


def _settings_url() -> str:
    return str(HttpUrl(settings.APP_BASE_URL.rstrip("/") + "/settings/account#privacy"))


def render_marketing_email(locale: str, subject: str, body: str) -> str:
    MarketingPreviewRequest(locale=locale, subject=subject, body=body)
    fields = {
        "locale": escape(locale),
        "email_title": escape(subject),
        "greeting": escape(subject),
        "body": _render_body(body),
        "footer": f'<a href="{escape(_settings_url())}">{escape(_FOOTER[locale])}</a>',
        "base_url": escape(str(HttpUrl(settings.APP_BASE_URL))),
    }
    return _PLACEHOLDER.sub(lambda match: fields[match[1]], _template())


def _permanent_recipient_failure(code: int, message: str, address: str) -> bool:
    if not 500 <= code < 600:
        return False
    # Providers echo the rejected address, which can itself contain words like "credit".
    diagnostic = message.casefold().replace(address.casefold(), "")
    if re.search(r"\b5\.4\.5\b", diagnostic):
        return False
    if re.search(
        r"^\s*5\.2\.2(?:\s|$)|\bmailbox (?:is )?(?:full|over quota)\b|"
        r"\bmailbox quota exceeded\b",
        diagnostic,
    ):
        # A permanent full mailbox affects this address, unless the diagnostic
        # also indicates a sender limit or policy block.
        return not re.search(
            r"\b(?:sender|sending|outbound|daily|monthly|rate|credits?|5\.7\.\d+)\b", diagnostic
        )
    if re.search(r"\b(?:quotas?|limit(?:s|ed)?|credits?)\b", diagnostic):
        return False
    return bool(
        re.search(
            r"^\s*5\.(?:1\.[1236]|2\.1)(?:\s|$)|"
            r"\b(?:user unknown|unknown (?:user|recipient)|no such (?:user|mailbox|recipient)|"
            r"(?:mailbox|recipient) (?:does not exist|not found)|invalid recipient address|"
            r"(?:contact|recipient) (?:is unsubscribed|has unsubscribed|is suppressed))\b",
            diagnostic,
        )
    )


async def send_marketing_email(to: str, locale: str, subject: str, body: str) -> None:
    if not settings.EMAIL_ENABLED:
        raise MarketingTransportError("Email delivery is disabled")
    try:
        validated = validate_email(to, check_deliverability=False)
    except EmailNotValidError:
        raise MarketingRecipientError("Invalid recipient address") from None

    address = validated.ascii_email or validated.normalized
    try:
        html = render_marketing_email(locale, subject, body)
        message = EmailMessage()
        message["From"] = settings.SMTP_FROM
        message["To"] = address
        message["Subject"] = subject
        message["Date"] = formatdate(usegmt=True)
        message["Message-ID"] = make_msgid(domain=message["From"].addresses[0].domain)
        message.set_content(f"{body}\n\n{_FOOTER[locale]}\n{_settings_url()}")
        message.add_alternative(html, subtype="html")
        smtp = aiosmtplib.SMTP(
            hostname=settings.SMTP_HOST,
            port=settings.SMTP_PORT,
            username=settings.SMTP_USER or None,
            password=settings.SMTP_PASSWORD if settings.SMTP_USER else None,
            use_tls=settings.SMTP_SSL,
            start_tls=settings.SMTP_TLS,
            validate_certs=True,
        )
        # send_message returns after DATA. Closing locally avoids waiting for QUIT
        # after acceptance and preserves the worker's single deadline on cancellation.
        with closing(smtp):
            await smtp.connect()
            refused, _ = await smtp.send_message(
                message, sender=settings.SMTP_FROM, recipients=[address]
            )
    except SMTPRecipientsRefused as exc:
        failures = exc.recipients
        individual = len(failures) == 1 and _permanent_recipient_failure(
            failures[0].code, failures[0].message, address
        )
    except (SMTPRecipientRefused, SMTPDataError) as exc:
        individual = _permanent_recipient_failure(exc.code, exc.message, address)
    except SMTPNotSupported as exc:
        individual = (
            validated.ascii_email is None
            and settings.SMTP_FROM.isascii()
            and "SMTPUTF8 is not supported" in exc.message
        )
    except Exception:
        raise MarketingTransportError("Marketing email delivery failed") from None
    else:
        if not refused:
            return
        reply = refused.get(address)
        individual = reply is not None and _permanent_recipient_failure(
            reply.code, reply.message, address
        )

    if individual:
        raise MarketingRecipientError("Recipient permanently rejected")
    raise MarketingTransportError("Marketing email delivery refused")

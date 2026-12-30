"""Helpers for BCP-47 target_language codes.

Used by service layer to translate the generic target_language field into
human-readable names, self-names, ISO 639-1 codes, and flag emojis.
"""

from __future__ import annotations

from datetime import UTC, datetime

_LANGUAGE_INFO: dict[str, dict[str, str]] = {
    "bg-BG": {
        "name": "Bulgarian (Bulgaria)",
        "self_name": "Български",
        "iso639": "bg",
        "flag": "🇧🇬",
    },
    "en-US": {
        "name": "English (US)",
        "self_name": "English (US)",
        "iso639": "en",
        "flag": "🇺🇸",
    },
    "en-GB": {
        "name": "English (UK)",
        "self_name": "English (UK)",
        "iso639": "en",
        "flag": "🇬🇧",
    },
    "cs-CZ": {"name": "Czech", "self_name": "Čeština", "iso639": "cs", "flag": "🇨🇿"},
    "da-DK": {"name": "Danish", "self_name": "Dansk", "iso639": "da", "flag": "🇩🇰"},
    "de-DE": {"name": "German", "self_name": "Deutsch", "iso639": "de", "flag": "🇩🇪"},
    "el-GR": {
        "name": "Modern Greek (Greece)",
        "self_name": "Ελληνικά",
        "iso639": "el",
        "flag": "🇬🇷",
    },
    "es-ES": {
        "name": "Spanish (Spain)",
        "self_name": "Español (España)",
        "iso639": "es",
        "flag": "🇪🇸",
    },
    "fr-FR": {"name": "French", "self_name": "Français", "iso639": "fr", "flag": "🇫🇷"},
    "et-EE": {
        "name": "Estonian (Estonia)",
        "self_name": "Eesti",
        "iso639": "et",
        "flag": "🇪🇪",
    },
    "fi-FI": {"name": "Finnish", "self_name": "Suomi", "iso639": "fi", "flag": "🇫🇮"},
    "hr-HR": {"name": "Croatian", "self_name": "Hrvatski", "iso639": "hr", "flag": "🇭🇷"},
    "it-IT": {"name": "Italian", "self_name": "Italiano", "iso639": "it", "flag": "🇮🇹"},
    "pl-PL": {"name": "Polish", "self_name": "Polski", "iso639": "pl", "flag": "🇵🇱"},
    "ro-RO": {
        "name": "Romanian (Romania)",
        "self_name": "Română",
        "iso639": "ro",
        "flag": "🇷🇴",
    },
    "ru-RU": {"name": "Russian", "self_name": "Русский", "iso639": "ru", "flag": "🇷🇺"},
    "sk-SK": {
        "name": "Slovak (Slovakia)",
        "self_name": "Slovenčina",
        "iso639": "sk",
        "flag": "🇸🇰",
    },
    "sl-SI": {
        "name": "Slovenian (Slovenia)",
        "self_name": "Slovenščina",
        "iso639": "sl",
        "flag": "🇸🇮",
    },
    "sv-SE": {"name": "Swedish", "self_name": "Svenska", "iso639": "sv", "flag": "🇸🇪"},
    "nl-NL": {
        "name": "Dutch (Netherlands)",
        "self_name": "Nederlands",
        "iso639": "nl",
        "flag": "🇳🇱",
    },
    "pt-BR": {
        "name": "Brazilian Portuguese",
        "self_name": "Português (Brasil)",
        "iso639": "pt",
        "flag": "🇧🇷",
    },
    "pt-PT": {
        "name": "European Portuguese",
        "self_name": "Português (Portugal)",
        "iso639": "pt",
        "flag": "🇵🇹",
    },
    "ja-JP": {"name": "Japanese", "self_name": "日本語", "iso639": "ja", "flag": "🇯🇵"},
    "ko-KR": {
        "name": "Korean (South Korea)",
        "self_name": "한국어",
        "iso639": "ko",
        "flag": "🇰🇷",
    },
    "zh-CN": {
        "name": "Chinese (Mainland China)",
        "self_name": "中文（中国）",
        "iso639": "zh",
        "flag": "🇨🇳",
    },
}

_LANGUAGE_CAPABILITIES: dict[str, dict[str, str | bool]] = {
    "bg-BG": {
        "script": "cyrillic",
        "romanization": "",
        "uses_word_spacing": True,
        "reading_length_unit": "words",
    },
    "et-EE": {
        "script": "latin",
        "romanization": "",
        "uses_word_spacing": True,
        "reading_length_unit": "words",
    },
    "sl-SI": {
        "script": "latin",
        "romanization": "",
        "uses_word_spacing": True,
        "reading_length_unit": "words",
    },
    "sk-SK": {
        "script": "latin",
        "romanization": "",
        "uses_word_spacing": True,
        "reading_length_unit": "words",
    },
    "el-GR": {
        "script": "greek",
        "romanization": "",
        "uses_word_spacing": True,
        "reading_length_unit": "words",
    },
    "ro-RO": {
        "script": "latin",
        "romanization": "",
        "uses_word_spacing": True,
        "reading_length_unit": "words",
    },
    "fi-FI": {
        "script": "latin",
        "romanization": "",
        "uses_word_spacing": True,
        "reading_length_unit": "words",
    },
    "hr-HR": {
        "script": "latin",
        "romanization": "",
        "uses_word_spacing": True,
        "reading_length_unit": "words",
    },
    "cs-CZ": {
        "script": "latin",
        "romanization": "",
        "uses_word_spacing": True,
        "reading_length_unit": "words",
    },
    "da-DK": {
        "script": "latin",
        "romanization": "",
        "uses_word_spacing": True,
        "reading_length_unit": "words",
    },
    "sv-SE": {
        "script": "latin",
        "romanization": "",
        "uses_word_spacing": True,
        "reading_length_unit": "words",
    },
    "ru-RU": {
        "script": "cyrillic",
        "romanization": "",
        "uses_word_spacing": True,
        "reading_length_unit": "words",
    },
    "nl-NL": {
        "script": "latin",
        "romanization": "",
        "uses_word_spacing": True,
        "reading_length_unit": "words",
    },
    "en-US": {
        "script": "latin",
        "romanization": "",
        "uses_word_spacing": True,
        "reading_length_unit": "words",
    },
    "en-GB": {
        "script": "latin",
        "romanization": "",
        "uses_word_spacing": True,
        "reading_length_unit": "words",
    },
    "de-DE": {
        "script": "latin",
        "romanization": "",
        "uses_word_spacing": True,
        "reading_length_unit": "words",
    },
    "es-ES": {
        "script": "latin",
        "romanization": "",
        "uses_word_spacing": True,
        "reading_length_unit": "words",
    },
    "fr-FR": {
        "script": "latin",
        "romanization": "",
        "uses_word_spacing": True,
        "reading_length_unit": "words",
    },
    "it-IT": {
        "script": "latin",
        "romanization": "",
        "uses_word_spacing": True,
        "reading_length_unit": "words",
    },
    "pl-PL": {
        "script": "latin",
        "romanization": "",
        "uses_word_spacing": True,
        "reading_length_unit": "words",
    },
    "pt-BR": {
        "script": "latin",
        "romanization": "",
        "uses_word_spacing": True,
        "reading_length_unit": "words",
    },
    "pt-PT": {
        "script": "latin",
        "romanization": "",
        "uses_word_spacing": True,
        "reading_length_unit": "words",
    },
    "ja-JP": {
        "script": "hiragana-katakana-kanji",
        "romanization": "romaji",
        "uses_word_spacing": False,
        "reading_length_unit": "characters",
    },
    "ko-KR": {
        "script": "hangul",
        "romanization": "revised-romanization",
        "uses_word_spacing": True,
        "reading_length_unit": "words",
    },
    "zh-CN": {
        "script": "simplified-hanzi",
        "romanization": "pinyin",
        "uses_word_spacing": False,
        "reading_length_unit": "characters",
    },
}

_LANGUAGE_CAPABILITY_ALIASES: dict[str, str] = {
    "bg": "bg-BG",
    "et": "et-EE",
    "sk": "sk-SK",
    "sl": "sl-SI",
    "el": "el-GR",
    "ro": "ro-RO",
    "fi": "fi-FI",
    "hr": "hr-HR",
    "cs": "cs-CZ",
    "da": "da-DK",
    "sv": "sv-SE",
    "ru": "ru-RU",
    "nl": "nl-NL",
    "de": "de-DE",
    "es": "es-ES",
    "fr": "fr-FR",
    "it": "it-IT",
    "pl": "pl-PL",
    "pt": "pt-PT",
    "ja": "ja-JP",
    "ko": "ko-KR",
    "zh": "zh-CN",
}

_VOICE_SESSION_TITLES: dict[str, str] = {
    "es": "Sesión de voz",
    "fr": "Session vocale",
    "pt": "Sessão de voz",
    "de": "Sprachsitzung",
    "it": "Sessione vocale",
    "pl": "Sesja głosowa",
    "nl": "Spraaksessie",
    "ro": "Sesiune vocală",
    "ru": "Голосовая сессия",
    "tr": "Sesli oturum",
    "sv": "Röstsamtal",
    "da": "Stemmesamtale",
    "fi": "Äänikeskustelu",
    "hr": "Glasovni razgovor",
    "zh-Hans": "语音对话",
    "zh-Hant": "語音對話",
    "ja": "音声会話",
    "ko": "음성 대화",
    "cs": "Hlasový rozhovor",
}

_NATIVE_LANGUAGE_NAMES: dict[str, str] = {
    "en": "English",
    "es": "Spanish",
    "fr": "French",
    "pt": "Portuguese",
    "de": "German",
    "it": "Italian",
    "pl": "Polish",
    "nl": "Dutch",
    "ro": "Romanian",
    "ru": "Russian",
    "tr": "Turkish",
    "sv": "Swedish",
    "da": "Danish",
    "fi": "Finnish",
    "hr": "Croatian",
    "zh-Hans": "Mandarin Chinese (Mainland China, simplified characters)",
    "zh-Hant": "Mandarin Chinese (Taiwan, traditional characters)",
    "ja": "Standard Japanese",
    "ko": "Standard Korean from South Korea",
    "cs": "Standard Czech from Czechia",
}

_LESSON_PRACTICE_TITLES: dict[str, str] = {
    "en": "Practice",
    "es": "Práctica",
    "fr": "Pratique",
    "pt": "Prática",
    "de": "Übung",
    "it": "Pratica",
    "pl": "Ćwiczenie",
    "nl": "Oefening",
    "ro": "Practică",
    "ru": "Практика",
    "tr": "Pratik",
    "sv": "Övning",
    "da": "Øvelse",
    "fi": "Harjoitus",
    "hr": "Vježba",
    "zh-Hans": "练习",
    "zh-Hant": "練習",
    "ja": "練習",
    "ko": "연습",
    "cs": "Procvičování",
}


def lesson_practice_title(native_language: str, lesson_title: str) -> str:
    label = _LESSON_PRACTICE_TITLES.get(native_language, "Practice")
    separator = "：" if native_language in {"zh-Hans", "zh-Hant", "ja"} else ": "
    return f"{label}{separator}{lesson_title}"[:200]


_MONTH_NAMES: dict[str, list[str]] = {
    "cs": [
        "ledna",
        "února",
        "března",
        "dubna",
        "května",
        "června",
        "července",
        "srpna",
        "září",
        "října",
        "listopadu",
        "prosince",
    ],
    "es": [
        "enero",
        "febrero",
        "marzo",
        "abril",
        "mayo",
        "junio",
        "julio",
        "agosto",
        "septiembre",
        "octubre",
        "noviembre",
        "diciembre",
    ],
    "fr": [
        "janvier",
        "février",
        "mars",
        "avril",
        "mai",
        "juin",
        "juillet",
        "août",
        "septembre",
        "octobre",
        "novembre",
        "décembre",
    ],
    "pt": [
        "janeiro",
        "fevereiro",
        "março",
        "abril",
        "maio",
        "junho",
        "julho",
        "agosto",
        "setembro",
        "outubro",
        "novembro",
        "dezembro",
    ],
    "de": [
        "Januar",
        "Februar",
        "März",
        "April",
        "Mai",
        "Juni",
        "Juli",
        "August",
        "September",
        "Oktober",
        "November",
        "Dezember",
    ],
    "it": [
        "gennaio",
        "febbraio",
        "marzo",
        "aprile",
        "maggio",
        "giugno",
        "luglio",
        "agosto",
        "settembre",
        "ottobre",
        "novembre",
        "dicembre",
    ],
    "pl": [
        "stycznia",
        "lutego",
        "marca",
        "kwietnia",
        "maja",
        "czerwca",
        "lipca",
        "sierpnia",
        "września",
        "października",
        "listopada",
        "grudnia",
    ],
    "nl": [
        "januari",
        "februari",
        "maart",
        "april",
        "mei",
        "juni",
        "juli",
        "augustus",
        "september",
        "oktober",
        "november",
        "december",
    ],
    "ro": [
        "ianuarie",
        "februarie",
        "martie",
        "aprilie",
        "mai",
        "iunie",
        "iulie",
        "august",
        "septembrie",
        "octombrie",
        "noiembrie",
        "decembrie",
    ],
    "ru": [
        "января",
        "февраля",
        "марта",
        "апреля",
        "мая",
        "июня",
        "июля",
        "августа",
        "сентября",
        "октября",
        "ноября",
        "декабря",
    ],
    "tr": [
        "Ocak",
        "Şubat",
        "Mart",
        "Nisan",
        "Mayıs",
        "Haziran",
        "Temmuz",
        "Ağustos",
        "Eylül",
        "Ekim",
        "Kasım",
        "Aralık",
    ],
    "sv": [
        "januari",
        "februari",
        "mars",
        "april",
        "maj",
        "juni",
        "juli",
        "augusti",
        "september",
        "oktober",
        "november",
        "december",
    ],
    "da": [
        "januar",
        "februar",
        "marts",
        "april",
        "maj",
        "juni",
        "juli",
        "august",
        "september",
        "oktober",
        "november",
        "december",
    ],
    "fi": [
        "tammikuuta",
        "helmikuuta",
        "maaliskuuta",
        "huhtikuuta",
        "toukokuuta",
        "kesäkuuta",
        "heinäkuuta",
        "elokuuta",
        "syyskuuta",
        "lokakuuta",
        "marraskuuta",
        "joulukuuta",
    ],
    "hr": [
        "siječnja",
        "veljače",
        "ožujka",
        "travnja",
        "svibnja",
        "lipnja",
        "srpnja",
        "kolovoza",
        "rujna",
        "listopada",
        "studenoga",
        "prosinca",
    ],
}


def get_language_name(target_language: str) -> str:
    """'it-IT' → 'Italian', 'en-US' → 'English (US)'"""
    info = _LANGUAGE_INFO.get(target_language)
    return info["name"] if info else target_language


def get_language_self_name(target_language: str) -> str:
    """'it-IT' → 'Italiano', 'es-ES' → 'Español'"""
    info = _LANGUAGE_INFO.get(target_language)
    return info["self_name"] if info else target_language


def get_iso639(target_language: str) -> str:
    """'en-US' → 'en', 'it-IT' → 'it'"""
    info = _LANGUAGE_INFO.get(target_language)
    return info["iso639"] if info else target_language.split("-")[0].lower()


def get_language_flag(target_language: str) -> str:
    """'es-ES' → '🇪🇸', 'it-IT' → '🇮🇹'"""
    info = _LANGUAGE_INFO.get(target_language)
    return info["flag"] if info else ""


def _get_language_capability(target_language: str) -> dict[str, str | bool]:
    canonical_language = _LANGUAGE_CAPABILITY_ALIASES.get(target_language, target_language)
    if canonical_language not in _LANGUAGE_CAPABILITIES:
        iso_language = target_language.split("-")[0].lower()
        canonical_language = _LANGUAGE_CAPABILITY_ALIASES.get(iso_language, canonical_language)
    return _LANGUAGE_CAPABILITIES.get(canonical_language, _LANGUAGE_CAPABILITIES["en-GB"])


def get_language_script(target_language: str) -> str:
    """Return the primary writing-system metadata for a target language."""
    return str(_get_language_capability(target_language)["script"])


def get_language_romanization(target_language: str) -> str:
    """Return the romanization system used as learner support, or an empty string."""
    return str(_get_language_capability(target_language)["romanization"])


def uses_word_spacing(target_language: str) -> bool:
    """Return whether ordinary text uses visible spaces between words."""
    return bool(_get_language_capability(target_language)["uses_word_spacing"])


def get_reading_length_unit(target_language: str) -> str:
    """Return the best length unit for generated reading/listening prompts."""
    return str(_get_language_capability(target_language)["reading_length_unit"])


def get_comprehension_length_guidance(target_language: str, base_word_count: int) -> str:
    """Return language-aware length guidance for generated comprehension content."""
    unit = get_reading_length_unit(target_language)
    if unit == "characters":
        return f"{base_word_count * 2}–{base_word_count * 3} characters"
    return f"{base_word_count} words"


def get_native_language_name(native_language: str) -> str:
    """Return a human-readable name for native language codes used by user profiles."""
    return _NATIVE_LANGUAGE_NAMES.get(native_language, native_language)


def voice_session_title(native_language: str) -> str:
    """Return a localized 'Voice session - date' title for a conversation.

    Falls back to English if the native language is not supported.
    """
    label = _VOICE_SESSION_TITLES.get(native_language, "Voice session")
    now = datetime.now(UTC).replace(tzinfo=None)
    if native_language in {"zh-Hans", "zh-Hant", "ja"}:
        return f"{label} — {now.year}年{now.month}月{now.day}日"
    if native_language == "ko":
        return f"{label} — {now.year}년 {now.month}월 {now.day}일"
    months = _MONTH_NAMES.get(native_language)
    if months:
        month_name = months[now.month - 1]
        if native_language in ("es", "pt"):
            return f"{label} — {now.day} de {month_name} de {now.year}"
        if native_language in ("de", "da", "fi", "cs"):
            return f"{label} — {now.day}. {month_name} {now.year}"
        if native_language == "hr":
            return f"{label} — {now.day}. {month_name} {now.year}."
        return f"{label} — {now.day} {month_name} {now.year}"
    return f"{label} — {now.strftime('%B %d, %Y')}"

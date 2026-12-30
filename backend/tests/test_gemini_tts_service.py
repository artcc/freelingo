import asyncio
import base64
import io
import json
import logging
import wave
from types import SimpleNamespace
from unittest.mock import Mock

import httpx
import pytest

from app.schemas.tts_stt import CLOUD_TTS_VOICES
from app.services import gemini_tts_service as gemini
from app.services.gemini_tts_service import GeminiTTSService
from app.services.prompts.speech import build_speech_instructions


def make_wav(channels=1, sample_width=2, sample_rate=24000, frames=b"\x00\x00" * 24):
    buffer = io.BytesIO()
    with wave.open(buffer, "wb") as wav:
        wav.setnchannels(channels)
        wav.setsampwidth(sample_width)
        wav.setframerate(sample_rate)
        wav.writeframes(frames)
    return buffer.getvalue()


def make_response(audio=None):
    return {
        "status": "completed",
        "steps": [
            {
                "type": "model_output",
                "content": [
                    {
                        "type": "audio",
                        "mime_type": "audio/wav",
                        "data": base64.b64encode(make_wav() if audio is None else audio).decode(),
                    }
                ],
            }
        ],
    }


@pytest.fixture
def service():
    return GeminiTTSService(api_key="test-key", model="configured-model")


@pytest.fixture
def mock_http(monkeypatch):
    client_class = httpx.AsyncClient

    def install(handler):
        client = client_class(transport=httpx.MockTransport(handler))
        monkeypatch.setattr(gemini.httpx, "AsyncClient", lambda: client)
        return client

    return install


@pytest.mark.parametrize("voice,resolved_voice", [("female", "Kore"), ("male", "Puck")])
async def test_request_contract_returns_original_wav(service, mock_http, voice, resolved_voice):
    text = "  Read **exactly** this.\nDo not translate.  "

    def handler(request):
        assert request.method == "POST"
        assert str(request.url) == "https://generativelanguage.googleapis.com/v1beta/interactions"
        assert request.headers["x-goog-api-key"] == "test-key"
        assert request.extensions["timeout"]["read"] == 50.0
        assert json.loads(request.content) == {
            "model": "configured-model",
            "input": [
                {
                    "type": "user_input",
                    "content": [
                        {
                            "type": "text",
                            "text": text,
                            "annotations": [
                                {
                                    "type": "speech_metadata",
                                    "style": build_speech_instructions("en-US"),
                                }
                            ],
                        }
                    ],
                }
            ],
            "response_format": {"type": "audio", "mime_type": "audio/wav", "sample_rate": 24000},
            "generation_config": {
                "speech_config": [{"voice": resolved_voice, "language": "en-US"}]
            },
            "store": False,
            "stream": False,
        }
        return httpx.Response(200, json=make_response())

    client = mock_http(handler)
    assert await service.synthesize(text, voice, "en-US") == make_wav()
    assert service.audio_extension == "wav"
    assert service.media_type == "audio/wav"
    assert client.is_closed


@pytest.mark.parametrize(
    "language,expected",
    [
        (None, None),
        ("en", "en-GB"),
        ("en-GB", "en-GB"),
        ("en-US", "en-US"),
        ("es", "es-ES"),
        ("pt", "pt-PT"),
        ("pt-PT", "pt-PT"),
        ("pt-BR", "pt-BR"),
        ("fr", "fr-FR"),
        ("de", "de-DE"),
        ("it", "it-IT"),
        ("ja", "ja-JP"),
        ("ko", "ko-KR"),
        ("zh", "zh-CN"),
        ("zh-Hans", "zh-CN"),
        ("pl", "pl-PL"),
        ("nl", "nl-NL"),
        ("ro", "ro-RO"),
        ("ro-RO", "ro-RO"),
        ("el", "el-GR"),
        ("el-GR", "el-GR"),
        ("sk", "sk-SK"),
        ("sk-SK", "sk-SK"),
        ("sl", "sl-SI"),
        ("sl-SI", "sl-SI"),
        ("bg", "bg-BG"),
        ("bg-BG", "bg-BG"),
        ("et", "et-EE"),
        ("et-EE", "et-EE"),
        ("ru", "ru-RU"),
        ("tr", "tr-TR"),
        ("sv", "sv-SE"),
        ("da", "da-DK"),
        ("da-DK", "da-DK"),
        ("cs", "cs-CZ"),
        ("cs-CZ", "cs-CZ"),
        ("fi", "fi-FI"),
        ("fi-FI", "fi-FI"),
        ("hr", "hr-HR"),
        ("hr-HR", "hr-HR"),
        ("fr-CA", "fr-CA"),
    ],
)
async def test_language_context_preserves_regions(service, mock_http, language, expected):
    def handler(request):
        config = json.loads(request.content)["generation_config"]["speech_config"][0]
        assert config == (
            {"voice": "Kore", "language": expected} if expected else {"voice": "Kore"}
        )
        return httpx.Response(200, json=make_response())

    mock_http(handler)
    await service.synthesize("Text", language=language)


@pytest.mark.parametrize(
    "locale,spoken_language,articulation",
    [
        ("cs-CZ", "Czech from Czechia", "Czech vowel length"),
        ("en-GB", "British English", "British vowel sounds"),
        ("en-US", "American English", "rhotic r"),
        ("es-ES", "Spanish from Spain", "distinguish s from z"),
        ("fr-FR", "French from France", "rounded and nasal vowels"),
        ("pt-PT", "European Portuguese from Portugal", "unstressed-vowel reduction"),
        ("pt-BR", "Brazilian Portuguese from Brazil", "consistent Brazilian accent"),
        ("de-DE", "Standard German from Germany", "final devoicing"),
        ("it-IT", "Standard Italian from Italy", "double-consonant length"),
        ("ja-JP", "Standard Japanese from Japan", "mora timing and pitch accent"),
        ("ko-KR", "Standard Korean from South Korea", "lax-tense-aspirated"),
        ("zh-CN", "Standard Mandarin Chinese from Mainland China", "contextual tone sandhi"),
        ("pl-PL", "Polish from Poland", "sibilant distinctions"),
        ("nl-NL", "Dutch from the Netherlands", "including ui and eu"),
        ("ro-RO", "Romanian from Romania", "ă, and â/î"),
        ("el-GR", "Standard Modern Greek from Greece", "tonos for lexical stress"),
        ("sk-SK", "Slovak from Slovakia", "rhythmic shortening"),
        ("sl-SI", "Slovenian from Slovenia", "mobile stress"),
        ("bg-BG", "Bulgarian from Bulgaria", "Bulgarian ъ"),
        ("et-EE", "Estonian from Estonia", "Estonian õ"),
        ("ru-RU", "Russian from Russia", "hard-soft consonant contrasts"),
        ("tr-TR", "Turkish from Turkey", "Turkish i and ı"),
        ("sv-SE", "Swedish from Sweden", "natural pitch accents"),
        ("da-DK", "Danish from Denmark", "stød"),
        ("fi-FI", "Finnish from Finland", "vowel and consonant length"),
        ("hr-HR", "Croatian from Croatia", "ijekavian pronunciation"),
    ],
)
@pytest.mark.parametrize("voice", ["female", "male"])
async def test_regional_pronunciation_is_style_not_spoken_text(
    service, mock_http, locale, spoken_language, articulation, voice
):
    text = (
        "Hola. Hello. Bonjour. Πού είναι το καΐκι; Kde je môj kľúč? Kje je moj ključ? "
        "Къде е ключът ми? Kus on mu võti?"
    )

    def handler(request):
        payload = json.loads(request.content)
        content = payload["input"][0]["content"]
        assert len(content) == 1
        assert content[0]["text"] == text
        style = content[0]["annotations"][0]["style"]
        assert f"The primary language is {spoken_language};" in style
        assert articulation in style
        assert "do not translate" in style
        assert "When the text switches languages, switch pronunciation naturally" in style
        assert "Keep the selected voice's vocal identity" in style
        assert payload["generation_config"]["speech_config"] == [
            {"voice": "Kore" if voice == "female" else "Puck", "language": locale}
        ]
        return httpx.Response(200, json=make_response())

    mock_http(handler)
    await service.synthesize(text, voice, locale)


@pytest.mark.parametrize("language", ["zh-Hant", "zh-TW"])
async def test_taiwan_mandarin_uses_auto_detection_and_regional_style(service, mock_http, language):
    text = "歡迎來到 FreeLingo！"

    def handler(request):
        payload = json.loads(request.content)
        assert payload["generation_config"]["speech_config"] == [{"voice": "Kore"}]
        content = payload["input"][0]["content"][0]
        assert content["text"] == text
        style = content["annotations"][0]["style"]
        assert "The primary language is Mandarin Chinese from Taiwan;" in style
        assert "Taiwan Mandarin readings of the traditional characters" in style
        assert "Mainland China" not in style
        return httpx.Response(200, json=make_response())

    mock_http(handler)
    await service.synthesize(text, language=language)


@pytest.mark.parametrize("language", [None, "fr-CA"])
async def test_unspecified_or_unknown_region_does_not_impose_another_accent(
    service, mock_http, language
):
    def handler(request):
        payload = json.loads(request.content)
        style = payload["input"][0]["content"][0]["annotations"][0]["style"]
        assert "The primary language is" not in style
        assert "do not impose a different regional accent" in style
        assert payload["generation_config"]["speech_config"] == [
            {"voice": "Kore", **({"language": language} if language else {})}
        ]
        return httpx.Response(200, json=make_response())

    mock_http(handler)
    await service.synthesize("Text", language=language)


@pytest.mark.parametrize("voice", ["nova", "Kore", "", "Female"])
async def test_invalid_voice_rejected_before_http(service, monkeypatch, voice):
    client = Mock()
    monkeypatch.setattr(gemini.httpx, "AsyncClient", client)
    with pytest.raises(ValueError, match="voice"):
        await service.synthesize("Text", voice)
    with pytest.raises(ValueError, match="voice"):
        service.get_cache_key("Text", voice)
    with pytest.raises(ValueError, match="voice"):
        GeminiTTSService("test-key", "configured-model", voice=voice)
    client.assert_not_called()


@pytest.mark.parametrize(
    "config",
    [
        {"api_key": " "},
        {"api_key": None},
        {"model": ""},
        {"female_voice": ""},
        {"male_voice": " "},
        {"voice": None},
        {"timeout": 0},
        {"timeout": -1},
        {"timeout": float("inf")},
        {"timeout": float("nan")},
        {"timeout": None},
        {"timeout": True},
    ],
)
def test_required_configuration_is_validated(config):
    with pytest.raises(ValueError):
        GeminiTTSService(**{"api_key": "test-key", "model": "configured-model", **config})


@pytest.mark.parametrize("voice,expected", [(None, "Charon"), ("female", "Aoede")])
async def test_configurable_default_and_provider_voice_ids(mock_http, voice, expected):
    service = GeminiTTSService(
        "test-key", "configured-model", voice="male", female_voice="Aoede", male_voice="Charon"
    )

    def handler(request):
        config = json.loads(request.content)["generation_config"]["speech_config"]
        assert config == [{"voice": expected}]
        return httpx.Response(200, json=make_response())

    mock_http(handler)
    await service.synthesize("Text", voice)
    assert CLOUD_TTS_VOICES == frozenset({"female", "male"})


def test_cache_tracks_effective_configuration_and_language(service, monkeypatch):
    key = service.get_cache_key("Text", language="en-GB")
    assert key == service.get_cache_key("Text", "female", "en")
    assert key != service.get_cache_key("Text", "male", "en-GB")
    assert key != service.get_cache_key("Text", language="en-US")
    assert key != service.get_cache_key("Text")
    assert key != service.get_cache_key("Other text", language="en-GB")
    mandarin = service.get_cache_key("你好", language="zh-Hans")
    assert mandarin == service.get_cache_key("你好", language="zh-CN")
    taiwan = service.get_cache_key("你好", language="zh-Hant")
    assert taiwan == service.get_cache_key("你好", language="zh-TW")
    assert taiwan != mandarin
    assert service.get_cache_key("Text", language="pt-PT") != service.get_cache_key(
        "Text", language="pt-BR"
    )
    for attribute, value in [
        ("model", "other-model"),
        ("female_voice", "Aoede"),
        ("audio_extension", "mp3"),
        ("media_type", "audio/mpeg"),
    ]:
        with monkeypatch.context() as context:
            context.setattr(service, attribute, value)
            assert key != service.get_cache_key("Text", language="en-GB")
    monkeypatch.setattr(gemini, "build_speech_instructions", lambda language: "Updated style")
    assert key != service.get_cache_key("Text", language="en-GB")


async def test_instruction_changes_update_request_and_cache_together(
    service, mock_http, monkeypatch
):
    key = service.get_cache_key("Hola.", language="es")
    updated_style = build_speech_instructions("es-ES") + " Revised delivery."
    monkeypatch.setattr(gemini, "build_speech_instructions", lambda language: updated_style)

    def handler(request):
        payload = json.loads(request.content)
        assert payload["input"][0]["content"][0]["annotations"][0]["style"] == updated_style
        return httpx.Response(200, json=make_response())

    mock_http(handler)
    await service.synthesize("Hola.", language="es")
    assert key != service.get_cache_key("Hola.", language="es")
    assert service.get_cache_key("Hola.", language="es") == service.get_cache_key(
        "Hola.", language="es-ES"
    )


def test_cache_uses_real_voice_not_display_label(service):
    service.male_voice = service.female_voice
    assert service.get_cache_key("Text", "female") == service.get_cache_key("Text", "male")


@pytest.mark.parametrize("text", ["", " \n\t "])
async def test_empty_text_skips_http(service, monkeypatch, text):
    client = Mock()
    monkeypatch.setattr(gemini.httpx, "AsyncClient", client)
    assert await service.synthesize(text) == b""
    client.assert_not_called()


async def test_explicit_empty_language_is_rejected(service):
    with pytest.raises(ValueError, match="language"):
        await service.synthesize("Text", language=" ")
    with pytest.raises(ValueError, match="language"):
        service.get_cache_key("Text", language=" ")


@pytest.mark.parametrize("status", [400, 401, 429, 500])
async def test_http_errors_are_not_retried_or_logged(service, mock_http, caplog, status):
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(status, json={"error": "sensitive-provider-body"})

    client = mock_http(handler)
    with caplog.at_level(logging.INFO):
        with pytest.raises(httpx.HTTPStatusError):
            await service.synthesize("sensitive-transcript")
    assert len(calls) == 1
    assert client.is_closed
    assert "sensitive-provider-body" not in caplog.text
    assert "sensitive-transcript" not in caplog.text
    assert "test-key" not in caplog.text


@pytest.mark.parametrize(
    "payload",
    [
        None,
        [],
        {},
        {"status": "completed"},
        {"status": "completed", "steps": []},
        {"status": "completed", "steps": [None]},
        {"status": "completed", "steps": [{"type": "model_output", "content": None}]},
        {"status": "completed", "steps": [{"type": "model_output", "content": [None]}]},
    ],
)
async def test_malformed_response_rejected(service, mock_http, payload):
    mock_http(lambda request: httpx.Response(200, content=json.dumps(payload)))
    with pytest.raises(RuntimeError):
        await service.synthesize("Text")


@pytest.mark.parametrize("status", ["in_progress", "failed", "cancelled", None])
async def test_incomplete_status_rejected_even_with_valid_audio(service, mock_http, status):
    payload = make_response()
    payload["status"] = status
    mock_http(lambda request: httpx.Response(200, json=payload))
    with pytest.raises(RuntimeError, match="did not complete"):
        await service.synthesize("Text")


@pytest.mark.parametrize(
    "part",
    [
        {"type": "audio", "mime_type": "audio/mp3", "data": "YWJj"},
        {"type": "audio", "mime_type": "audio/wav", "data": ""},
        {"type": "audio", "mime_type": "audio/wav", "data": 123},
        {"type": "audio", "mime_type": "audio/wav", "data": "%%%"},
        {"type": "audio", "mime_type": "audio/wav", "data": "YQ"},
        {"type": "audio", "mime_type": "audio/wav", "data": "é"},
        {"type": "audio", "mime_type": "audio/wav", "uri": "https://example.com/audio.wav"},
    ],
)
async def test_invalid_audio_parts_are_not_returned_or_fetched(service, mock_http, part):
    payload = make_response()
    payload["steps"][0]["content"] = [part]
    requests = []

    def handler(request):
        requests.append(request)
        return httpx.Response(200, json=payload)

    mock_http(handler)
    with pytest.raises(RuntimeError):
        await service.synthesize("Text")
    assert len(requests) == 1


@pytest.mark.parametrize(
    "audio",
    [
        b"",
        b"not a WAV",
        make_wav(frames=b""),
        make_wav(channels=2),
        make_wav(sample_width=1),
        make_wav(sample_width=3),
        make_wav(sample_rate=48000),
        make_wav()[:-1],
        make_wav(frames=b"\x00" * 47),
    ],
)
async def test_invalid_or_truncated_wav_rejected(service, mock_http, audio):
    mock_http(lambda request: httpx.Response(200, json=make_response(audio)))
    with pytest.raises(RuntimeError):
        await service.synthesize("Text")


def test_truncated_frames_rejected_even_with_corrected_riff_size():
    audio = bytearray(make_wav()[:-2])
    audio[4:8] = (len(audio) - 8).to_bytes(4, "little")
    with pytest.raises(RuntimeError, match="truncated"):
        GeminiTTSService._extract_wav(make_response(bytes(audio)))


def test_compressed_wav_is_rejected():
    audio = bytearray(make_wav())
    audio[20:22] = (7).to_bytes(2, "little")
    with pytest.raises(RuntimeError, match="PCM16"):
        GeminiTTSService._extract_wav(make_response(bytes(audio)))


@pytest.mark.parametrize(
    "offset,value,width",
    [(34, 15, 2), (32, 4, 2), (28, 96000, 4)],
)
def test_inconsistent_pcm_header_is_rejected(offset, value, width):
    audio = bytearray(make_wav())
    audio[offset : offset + width] = value.to_bytes(width, "little")
    with pytest.raises(RuntimeError, match="PCM16"):
        GeminiTTSService._extract_wav(make_response(bytes(audio)))


def test_truncated_trailing_chunk_is_rejected():
    audio = bytearray(make_wav() + b"JUNK" + (4).to_bytes(4, "little") + b"ab")
    audio[4:8] = (len(audio) - 8).to_bytes(4, "little")
    with pytest.raises(RuntimeError, match="truncated"):
        GeminiTTSService._extract_wav(make_response(bytes(audio)))


def test_complete_metadata_chunk_is_preserved():
    audio = bytearray(make_wav() + b"JUNK" + (4).to_bytes(4, "little") + b"abcd")
    audio[4:8] = (len(audio) - 8).to_bytes(4, "little")
    assert GeminiTTSService._extract_wav(make_response(bytes(audio))) == bytes(audio)


def test_multiple_audio_parts_are_not_silently_discarded():
    payload = make_response()
    payload["steps"].append(payload["steps"][0])
    with pytest.raises(RuntimeError, match="exactly one"):
        GeminiTTSService._extract_wav(payload)


def test_only_model_output_audio_is_used():
    payload = make_response()
    payload["steps"].insert(0, {"type": "user_input", "content": [{"type": "audio"}]})
    payload["steps"][1]["content"].insert(0, {"type": "text", "text": "Metadata"})
    assert GeminiTTSService._extract_wav(payload) == make_wav()


async def test_non_json_response_rejected(service, mock_http):
    mock_http(lambda request: httpx.Response(200, content=b"not JSON"))
    with pytest.raises(RuntimeError, match="JSON"):
        await service.synthesize("Text")


async def test_success_logs_only_metadata(service, mock_http, caplog):
    mock_http(lambda request: httpx.Response(200, json=make_response()))
    with caplog.at_level(logging.INFO):
        await service.synthesize("sensitive-transcript")
    assert "request_ok" in caplog.text
    assert "sensitive-transcript" not in caplog.text
    assert "test-key" not in caplog.text
    assert make_response()["steps"][0]["content"][0]["data"] not in caplog.text


async def test_health_only_lists_models(service, mock_http):
    def handler(request):
        assert request.method == "GET"
        assert str(request.url) == "https://generativelanguage.googleapis.com/v1beta/models"
        assert request.headers["x-goog-api-key"] == "test-key"
        assert request.extensions["timeout"]["read"] == 5.0
        return httpx.Response(200, json={"models": []})

    client = mock_http(handler)
    await service.health()
    assert client.is_closed


async def test_health_authentication_failure_propagates(service, mock_http):
    mock_http(lambda request: httpx.Response(401))
    with pytest.raises(httpx.HTTPStatusError):
        await service.health()


async def test_http_timeout_is_propagated_without_retry(service, mock_http):
    calls = []

    def handler(request):
        calls.append(request)
        raise httpx.ReadTimeout("timeout", request=request)

    client = mock_http(handler)
    with pytest.raises(httpx.ReadTimeout):
        await service.synthesize("Text")
    assert len(calls) == 1
    assert client.is_closed


@pytest.mark.parametrize("operation", ["synthesize", "health"])
async def test_total_deadline_cancels_http_and_closes_client(service, mock_http, operation):
    service.timeout = 0.01
    cancelled = asyncio.Event()

    async def handler(request):
        try:
            await asyncio.Event().wait()
        finally:
            cancelled.set()

    client = mock_http(handler)
    with pytest.raises(TimeoutError):
        if operation == "synthesize":
            await service.synthesize("Text")
        else:
            await service.health()
    assert cancelled.is_set()
    assert client.is_closed


async def test_total_deadline_includes_synchronous_validation(service, mock_http, monkeypatch):
    mock_http(lambda request: httpx.Response(200, json=make_response()))
    clock = Mock(side_effect=[0.0, service.timeout + 1.0])
    monkeypatch.setattr(gemini, "time", SimpleNamespace(perf_counter=clock))
    with pytest.raises(TimeoutError, match="deadline"):
        await service.synthesize("Text")


async def test_caller_cancellation_closes_http_client(service, mock_http):
    started = asyncio.Event()

    async def handler(request):
        started.set()
        await asyncio.Event().wait()

    client = mock_http(handler)
    task = asyncio.create_task(service.synthesize("Text"))
    await started.wait()
    task.cancel()
    with pytest.raises(asyncio.CancelledError):
        await task
    assert client.is_closed

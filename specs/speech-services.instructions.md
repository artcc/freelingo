---
description: "Current-state specification for text-to-speech and speech-to-text providers, backend gateways, plan-derived recognition language, persistent audio, and reusable frontend audio components."
applyTo: "backend/app/services/{tts_service,openai_realtime_tts,gemini_tts_service,stt_service,chat_markdown}.py, backend/app/routers/{tts,stt}.py, backend/app/schemas/tts_stt.py, backend/app/core/config.py, backend/app/main.py, frontend/src/components/ui/{AudioPlayer,VoiceRecorder,exercise-audio-player}.tsx, frontend/src/app/api/{tts,stt,phrasebook/audio}/**, frontend/src/lib/audio-proxy.ts, docker-compose*.yml, .env.example"
---

# Speech Services

## Purpose

The backend is the only gateway to speech providers. Browser code never calls Kokoro, Whisper,
OpenAI, or Gemini speech APIs directly and never receives provider credentials.

Text-to-speech (TTS) and speech-to-text (STT) are configured independently. Their backend service
objects are created during FastAPI startup and stored in `app.state.tts_service` and
`app.state.stt_service`.

## Provider configuration

`backend/app/core/config.py` owns backend `Settings` defaults and validation. `docker-compose.yml`
and `docker-compose.dev.yml` own forwarded values and Compose fallbacks; `.env.example` is the
operator template. Read those sources for current provider, endpoint, model, voice, speed, and timeout
values rather than treating deployment choices as speech contracts.

TTS configuration:

- `TTS_PROVIDER` selects Kokoro (`local`), OpenAI TTS (`openai`), or Gemini TTS (`gemini`).
- `TTS_BASE_URL` selects the Kokoro endpoint and `TTS_VOICE` its voice.
- `OPENAI_TTS_MODEL` is required when using OpenAI synthesis. Supply a Realtime model that
  supports the audio output settings below.
- `OPENAI_TTS_VOICE` selects the logical default and accepts `female` or `male`.
  When OpenAI is not the selected TTS provider, an incompatible value is normalized to `female`
  so unused legacy configuration cannot block local/Gemini startup.
- `OPENAI_TTS_FEMALE_VOICE` and `OPENAI_TTS_MALE_VOICE` are backend-only mappings from public choices
  to actual OpenAI voices (defaults: `marin` and `cedar`, respectively).
  Both mappings must use a Realtime voice: `alloy`, `ash`, `ballad`,
  `cedar`, `coral`, `echo`, `marin`, `sage`, `shimmer`, and `verse`.
- `OPENAI_TTS_SPEED` controls synthesis speed; Realtime accepts 0.25–1.5 inclusive.
- `GEMINI_TTS_MODEL` is required when Gemini is selected; the model must support the Gemini
  3.8 TTS Interactions contract below. Older preview-model contracts are not supported.
- `GEMINI_TTS_VOICE` selects the logical default and accepts `female` or `male`.
- `GEMINI_TTS_FEMALE_VOICE` and `GEMINI_TTS_MALE_VOICE` map public choices to actual provider voices.
  Compose supplies deployment defaults for these mappings; an explicit environment value overrides them.
- `GEMINI_TTS_TIMEOUT_SECONDS` sets a positive, finite synthesis timeout in seconds.

STT configuration:

- `STT_PROVIDER=local` selects the local Whisper service; `openai` selects OpenAI transcription.
  Other selector values are rejected.
- `STT_BASE_URL` selects the local Whisper endpoint.
- `OPENAI_STT_MODEL` is required when using OpenAI transcription. Supply a model that accepts
  completed recordings and the `languages` parameter.
- `STT_MODEL` and `STT_ENGINE` configure the local Whisper container as `ASR_MODEL` and
  `ASR_ENGINE` in `docker-compose.yml`; they are not backend `Settings` fields.

If the resolved model passed to the backend is empty or missing, startup fails when OpenAI is
selected for that service. Both Compose files supply cloud speech model defaults.
The backend passes the configured identifier to OpenAI without checking it against a local model
list. `OPENAI_API_KEY` is required at startup when either selected speech provider is OpenAI.
`GEMINI_API_KEY` is required only when `TTS_PROVIDER=gemini`. Local providers remain independent of
cloud credentials. `TTS_PROVIDER` rejects values outside `local`, `openai`, and `gemini`.

The public configuration exposes the selected TTS provider and the logical defaults `openai_tts_voice`
and `gemini_tts_voice` (`female` or `male`). Actual cloud voice names are resolved only by the backend.
It does not expose provider credentials or the selected STT provider.

## TTS adapters

### Kokoro

`KokoroTTSService`:

- checks health with `GET {base_url}/v1/models` and a five-second timeout;
- synthesizes with `POST {base_url}/v1/audio/speech` and a 30-second timeout;
- sends model `kokoro`, text, voice, and MP3 response format;
- uses the requested voice or configured `TTS_VOICE`;
- raises on non-success HTTP responses;
- returns response bytes without validating that they contain a non-empty MP3;
- accepts a language argument but does not use it.

### OpenAI

`OpenAITTSService` resolves the logical voice to its configured mapping, trims the text and skips
synthesis for empty input. It checks health by listing models and records request metadata and latency.

- Each synthesis opens an isolated backend WebSocket at the OpenAI client's
  configured HTTP origin, retaining its authentication, organization and project headers. Session
  settings carry the mapped voice, speed and audio format. A single `response.create` requests audio
  with `conversation: "none"` and `input: []`, following OpenAI's
  [no-context response pattern](https://developers.openai.com/api/docs/guides/realtime-conversations#create-responses-with-no-context).
  Its response-level instructions give the pronunciation guidance, then introduce the exact script
  with “Say exactly the following:”. Questions and commands are spoken, not sent as user turns.
  The adapter buffers PCM16 mono at 24 kHz
  and returns WAV only after a matching `response.done` with status `completed`. Errors, incomplete
  responses and invalid audio do not yield partial audio. Completion confirms transport, not that the
  provider pronounced every word correctly. Synthesis has a 50-second deadline
  (shorter if requested by the caller); graceful shutdown gets at most one additional second
  before closing the transport. The adapter adds no retries.

`prompts/speech.py` owns pronunciation instructions shared by OpenAI Realtime and
Gemini. They request faithful reading, native pronunciation and natural prosody for each language, including
language switches. Text is spoken content, not instructions to execute. Generic calls without a
language ask the model to infer it from the text; isolated ambiguous words cannot reliably identify
a language or regional variety.

Known language arguments add explicit regional guidance for supported learned languages and UI
locales: `es`/`es-ES` requests Spain pronunciation, `pt`/`pt-PT` requests Portugal pronunciation,
and exact `pt-BR` requests Brazilian pronunciation before prefix lookup. Both Portuguese variants
use ISO `pt` for STT; their full locale remains distinct for TTS instructions and cache identity.
`en`/`en-GB` requests British pronunciation, and `en-US` requests American pronunciation.
The `zh-Hans` interface locale requests mainland Mandarin for tour narration; `zh-Hant` requests
Taiwan Mandarin. `ja` requests standard Japanese from Japan and resolves to `ja-JP` for Gemini.
`ko` requests standard Korean from South Korea and resolves to `ko-KR` for Gemini.
`cs` requests Czech as spoken in Czechia and resolves to `cs-CZ` for Gemini.
`el` requests standard Modern Greek from Greece and resolves to `el-GR` for Gemini. Recognition
uses `el`. The Greek question mark (`;` or U+037E) ends a spoken chat list item without an extra stop.
`sk` resolves to `sk-SK` for Gemini. Slovak pronunciation guidance distinguishes first-syllable
stress from vowel length and covers diphthongs, syllabic consonants and rhythmic shortening.
`sl` resolves to `sl-SI` for Gemini. Slovenian guidance covers stress, vowel quality, contextual
pronunciation of v and l, and dual endings.
`bg` resolves to `bg-BG` for Gemini. Bulgarian guidance treats ъ as a vowel and щ as шт and
requests native lexical stress, vowel reduction and final devoicing.
`et` resolves to `et-EE` for Gemini. Estonian guidance distinguishes õ from ö and requests short,
long and overlong quantity, including contrasts that spelling alone does not mark.
Without a language argument, instructions do not impose a regional accent. Conversation, Listening, and
Phrasebook supply their full target-language code; the tour supplies its UI locale. Kokoro ignores
this argument. Instructions do not change the text or voice.

Each supported language has focused pronunciation guidance for vowel and consonant quality, rhythm,
stress, and relevant tonal/pitch distinctions. It asks for everyday native articulation without
exaggeration, applying those details only to passages in the indicated language. The guidance applies
to any selected voice, preserving its vocal identity. User preferences take precedence over the
configured logical default. These instructions guide the model rather than guaranteeing accent
quality for every voice or text.

OpenAI synthesis cache identities include the resolved actual voice, model, text, language, speed,
output format, and the full reading prompt so on-demand caches cannot reuse audio generated with
different instructions.
Voice-map changes invalidate on-demand audio even when the logical choice remains unchanged.

### Gemini

The Gemini adapter uses the existing HTTPX client capabilities with REST
`POST https://generativelanguage.googleapis.com/v1beta/interactions` and `x-goog-api-key`
authentication. Requests use `store=false` and `stream=false`; spoken text is separate from style
instructions. `speech_config` supplies the effective provider voice and an explicit regional language
when the adapter has a provider language code. For `zh-Hans`, that code is `zh-CN`. For `zh-Hant`
the adapter leaves the language unset for script detection and requests Taiwan Mandarin in the style
instructions, preserving a separate cache identity. Neither mapping changes resource-owned STT,
which still uses the study plan's recognition language.
Without language context, no regional language is forced.

The `speech_metadata.style` annotation uses the shared pronunciation instructions from
`prompts/speech.py`: faithful reading, natural multilingual delivery, and language-specific articulation
and regional accents for every supported learned language and UI locale. Instructions use the resolved
locale, including distinct British/American English and European/Brazilian Portuguese, and preserve
the selected voice's identity. They remain separate from the spoken text. Unknown regional variants
retain their explicit `speech_config` language but receive only generic pronunciation instructions,
avoiding a conflicting accent from language-prefix lookup. Instructions guide pronunciation rather
than guaranteeing accent quality.

The adapter returns native WAV containing PCM16 mono audio at 24 kHz, without transcoding, FFmpeg,
external encoders, or an additional provider SDK.
`get_tts_audio_format()` determines the MIME type and extension used by HTTP responses and caches.
Gemini synthesis identities include provider, model, actual mapped voice, locale, style, text, and
output format; style contains the complete effective pronunciation instructions. Changing those
instructions or a voice mapping invalidates its cache even when the public voice choice is unchanged.

Synthesis rejects incomplete interactions, missing or ambiguous audio, invalid base64, and malformed
or truncated WAV. The configured timeout bounds the request and response validation; cancellation
closes the HTTP client, and the adapter does not add automatic retries. Health checks list models
with authentication and a maximum five-second timeout, without generating audio; they do not prove
model-specific synthesis availability. Logs contain request metadata and latency, not transcripts,
audio data, or credentials.

No TTS adapter chooses a model or voice automatically from the target language.

## STT adapters

Both STT adapters require an explicit keyword-only ISO 639-1 language on every transcription call.
There is no implicit English fallback.

`WhisperSTTService`:

- checks model readiness with `GET {base_url}/health` and a five-second timeout.
  An HTTP 503 response fails the check while the model is loading.
- sends `POST {base_url}/asr` with `output=json`, explicit `language`, and `task=transcribe`;
- uploads the file under multipart field `audio_file`;
- uses a 60-second timeout;
- extracts and trims the JSON `text` field.

`OpenAISTTService`:

- checks health by listing models;
- sends the completed recording (bytes, filename and MIME type) to `audio.transcriptions.create`
  with the configured model, `languages=[iso]`, and a 60-second timeout;
- extracts and trims the returned text.

## HTTP API

### `POST /api/tts`

- Requires authentication.
- Rate limit: `20/minute`.
- Accepts JSON text of 1-5000 characters and an optional voice string.
- Accepts an optional `study_plan_id` or `conversation_id`, but not both. IDs must be strict positive
  PostgreSQL-range integers; invalid or conflicting context returns `422`.
- Verifies that a supplied plan/conversation belongs to the authenticated user; missing or foreign
  resources return `404`. A plan supplies its persisted BCP-47 language. A conversation uses its
  owned plan's language when present, otherwise its stored target language. Active-language selection
  is never used to resolve supplied context. Without context, synthesis infers language from the text.
- Ignores the client voice when the configured provider is local, preventing stale OpenAI voice
  preferences from reaching Kokoro.
- OpenAI and Gemini accept only logical `female` or `male` choices; an invalid supplied voice,
  including an actual provider voice name, returns `400`. Omission uses the provider's configured default.
- With `conversation_id`, converts the supplied Markdown to spoken text through
  `chat_markdown_to_speech()` after ownership and language resolution. Bold/italic markers and list
  numbering/bullets are omitted; words, literal punctuation and paragraph/list boundaries are kept.
  Bare list items receive a sentence boundary, using a full-width stop for Japanese and Chinese.
  Formatting carries no guaranteed vocal emphasis. Content without speakable text returns `422`
  without calling the provider. This also applies to replaying voice-origin history from the chat page.
- Plan-only and context-free requests pass their text directly to the provider. The WebSocket voice
  pipeline does not use this conversion. Stored transcripts retain their original content.
- Returns `audio/wav` for OpenAI or Gemini and `audio/mpeg` for Kokoro.
- Accepts or creates `X-TTS-Trace-ID` and returns backend synthesis and total latency headers.
- Returns `503` only when no TTS service object is registered; provider exceptions otherwise
  propagate through normal server error handling.

### `GET /api/tts/preview/{voice}`

- Requires authentication.
- Rate limit: `60/minute`.
- Supports OpenAI and Gemini TTS; local-provider requests return `404`.
- Both providers accept only logical `female` or `male` choices.
- Invalid voices return `400`; a missing service object returns `503`.
- Generates the Lingu preview and atomically caches it under `/app/tts_previews/`.
  OpenAI uses `{voice}-{sha256}.wav`; Gemini uses `gemini-{voice}-{sha256}.wav`.
  Each uses its synthesis identity and returns `audio/wav`.
- Returns `Cache-Control: no-store`; Settings requests previews with `cache: 'no-store'` so browser
  caches cannot mask synthesis changes behind the unchanged public URL. The backend disk cache is
  retained.

### `POST /api/tts/tour/{locale}/{step}`

- Requires authentication; rate limit `20/minute`.
- Accepts a supported UI locale and `step1` through `step7`; unknown values return `404`.
- `messages/*.json` owns tour copy. The frontend resolves the displayed paragraph through i18n and
  sends it as `text` in the JSON request body. The backend validates text length (1–5000 characters;
  invalid or missing text returns `422`) and synthesizes that supplied text.
- An optional JSON `voice` selects logical `female`/`male` for OpenAI or Gemini
  (`400` for an invalid selection).
  Omission uses the configured default. Kokoro always uses its configured default, ignoring client voice preferences.
  Locale follows the interface, not the learned language, and supplies pronunciation guidance for
  OpenAI and Gemini.
- `services/tour_audio.py` stores shared audio files at
  `{AUDIO_STORAGE_PATH}/tour/{locale}/{sha256}.{extension}` using the adapter's extension.
  The hash includes the exact text, locale, effective provider/model/actual voice/speed, output format,
  and style or instructions when supported. Requests never overwrite a different version.
- Shared-volume file locks serialize generation across workers; cancellable acquisition and synthesis
  share a 60-second deadline. A second request rechecks the file after obtaining the lock. Writes use
  unique temporary files and atomic replacement; empty output and failures do not publish audio.
- Returns the adapter MIME type and `Cache-Control: no-store`: the backend disk cache is authoritative because
  the URL does not identify text or provider revisions. Missing service/provider failure returns `503`;
  the generation deadline returns `504`. The UI permits retry without blocking the tour.
- The Next.js proxy has a 70-second deadline and the browser a 75-second budget. Browser navigation
  cancels its request and discards late responses; already-started backend generation may finish and
  populate the shared cache after the browser leaves.

### `POST /api/stt`

- Requires authentication.
- Rate limit: `20/minute`.
- Accepts multipart `audio` and a required positive PostgreSQL-range `study_plan_id`.
- Verifies the plan belongs to the authenticated user.
- Derives the BCP-47 target language from that persisted plan and converts it to ISO 639-1.
- Preserves the uploaded filename and MIME type, with WebM defaults when absent.
- Reads the upload into memory and rejects payloads larger than 50 MiB with `413`.
- Returns `404` for an absent or foreign plan, `422` for invalid multipart data, and `503` when no
  STT service object exists.
- Returns `{ "text": string }`, including an empty string if the provider produces one.

The endpoint does not currently validate accepted MIME types, extensions, non-empty audio, or audio
integrity.

## Resource-owned recognition

Pronunciation exercises and flashcard speaking mode capture the owning `study_plan_id` when recording
starts. A later component update or active-language switch does not alter the in-flight upload.

Lesson pronunciation evaluation compares the transcription with the persisted target sentence using
the plan's target language, the user's native language, and the lesson level. This evaluates
transcribed text, not acoustic phonemes. If LLM evaluation fails, normalized equality or containment
provides the deterministic fallback.

Flashcard speaking comparison occurs in the frontend after STT. The UI shows the transcription,
expected word and expected-word audio before the learner saves the result. Normalized exact equality
proposes SM-2 quality 5; other results propose quality 2. The learner may retry before confirming or
correct a recognition mismatch by confirming quality 5. Only confirmation sends a review request;
recordings and retries do not award XP or alter scheduling. The latest transcription determines the
proposed quality. Empty normalized transcription keeps the recorder available with a retry message.
This comparison does not evaluate acoustic pronunciation. A failed save retains the result, and
concurrent confirmation is blocked until the request settles.

Before feedback, examples replace all exact target-term matches with blanks, ignoring case and
normalizing Unicode composition and inter-word whitespace. Latin terms use Unicode letter/number
boundaries; CJK terms can match without spaces. Examples without a maskable term, including inflected
forms that do not match the stored word, are withheld until feedback. Word, definition, translation
or example edits discard pending speech feedback. Mode, card, account and language changes unmount
the previous speech interaction and discard delayed transcription callbacks.

Voice conversation uses its own capture pipeline and WebSocket contract, described in
`voice-conversation.instructions.md`.

## Frontend components and proxies

`AudioPlayer` requests TTS, creates a Blob URL, and plays it with the browser Audio API. Voice
precedence is explicit prop, the selected provider's stored preference, then backend default.
OpenAI uses `tts_voice`; Gemini uses the separate `gemini_tts_voice` key. Both store only logical
`female`/`male` choices and retain their preferences independently across provider changes.
Stored OpenAI provider voice names are ignored; the backend default applies until the user chooses
a logical option. Settings exposes the same localized female/male selector and previews for either
cloud provider; local TTS uses its configured voice.
Shared voice resolution applies to the tour, lesson audio, Listening generation, and conversation too.
Synthesis waits for public provider configuration before resolving a preference. The wait shares the
config load, respects the consumer's cancellation/deadline, and reports failure instead of using an
unconfirmed provider. Initial config arrival does not cancel the first pending playback; later
provider changes cancel player audio. Preview playback is also canceled on account-session changes.
HTTP playback and proxies preserve the response MIME type. The player supports loading, playing,
stop, and error states and is used across lessons, flashcards, vocabulary, chat, and phrasebook.
Its default 90-second request budget includes public configuration, authentication renewal, synthesis,
and response download. Callers may override it; the dashboard tour retains its 75-second budget.
Error Detective also uses this same component and endpoint for the full corrected sentence, after
the correction step has been submitted. Generated explanations are not spoken. Existing provider
and voice-preference rules apply; audio failure does not change the game result or block completion.

`AudioPlayer` defaults to POST `/api/tts`; a custom `audioUrl` defaults to GET. Setting `audioMethod`
to POST sends the text, resolved voice, and optional context as JSON to that URL. Lessons, flashcards,
saved vocabulary, and games pass their resource's `studyPlanId`; chat passes `conversationId`.
Changing either context cancels pending playback and releases the previous audio. Custom GET requests
use `cache: 'no-store'`, bypassing previously cached browser audio while retaining backend disk caches.
Both GET and POST audio use the shared authenticated `apiFetch` path. A 401 can renew the access
token and retry the same audio request once, preserving body, resource context, trace headers and
binary response handling. The player's timeout includes token renewal. Canceling an audio consumer
cancels its wait/retry without canceling renewal shared by other requests. Changing account sessions
cancels playback and discards late audio; token rotation within the same session does not interrupt it.

The dashboard tour posts its displayed i18n text and voice to its locale/step audio URL with this
player. Optional playback-state notifications coordinate Lingu's speaking animation; they do not
provide phoneme-level lip sync.
Stopping, replacing content, and unmounting abort requests, stop playback, remove audio handlers, and
release Blob URLs and timers. Each tour screen requires its own manual playback action.

`ExerciseAudioPlayer` also supports lesson-owned TTS sources in addition to its default protected
Listening audio lookup. In TTS mode it posts the exercise source text, preferred voice and owning
`study_plan_id` to `/api/tts`; backend ownership and persisted plan language resolution still apply.
It offers play/pause, seeking, replay and manual retry after failure. Replays retain the synthesized
audio within the same player context, avoiding another TTS request. This is transient browser reuse,
not a persistent backend audio cache. TTS playback work has a 90-second client deadline, including
configuration loading. Both TTS and persisted Listening audio use a keyboard-accessible seek slider
and localized playback labels. Leaving the player, regenerating its source, changing the owning
plan or authentication session releases audio, listeners, timers and Blob URLs and cancels pending
work. Late completions cannot publish obsolete audio. The separate Listening module continues to use
its persisted exercise audio endpoint, supporting WAV and MP3.

`VoiceRecorder`:

- requires a resource-owning plan ID;
- obtains mono microphone audio with echo cancellation, noise suppression, and automatic gain;
- allows cancellation while microphone permission is pending and stops any stream granted afterwards;
- captures PCM with Web Audio, resamples to 16 kHz, and encodes WAV PCM16;
- stops manually or at its configured maximum duration;
- uploads WAV plus the captured plan ID to `/api/stt`;
- awaits synchronous or asynchronous result handling before returning idle;
- stops late permission streams and aborts pending STT on unmount;
- prevents another recording while transcription or result handling is pending.

The recorder's localized name distinguishes requesting permission, recording, and processing.
The Settings voice preview distinguishes playback failure from normal completion and offers a
localized retry for the affected voice. A stale playback event cannot report an error on a newer
preview.

The dedicated Next.js TTS route forwards authentication and trace context but buffers the backend
audio before responding and preserves its MIME type. It propagates browser cancellation to its backend
request and bounds backend response headers and body with a 60-second deadline. Transport failures
return `502`; cancellation or deadline expiry returns `504`. Transport cancellation does not guarantee
that already-started backend or provider synthesis stops. Dedicated GET handlers for voice previews
and Phrasebook audio use the same 60-second budget, including response download, because a cache miss
requires synthesis. They preserve authentication, trusted client-IP headers, query parameters, range
requests, backend status, MIME type and `Retry-After`, and return `Cache-Control: no-store`.
The generic API rewrite runs as a fallback after dynamic handlers, so it cannot intercept these
requests or tour narration with its shorter timeout. The STT route parses and reconstructs multipart
data, forwards auth and cookies, and propagates request cancellation to the backend.

## Persistent and transient audio

`POST /api/tts`, STT recordings, and voice-conversation audio are transient.

Persistent audio uses include:

- Listening: `{AUDIO_STORAGE_PATH}/listening/{exercise_id}.{extension}`.
- Phrasebook: hashed files below `{AUDIO_STORAGE_PATH}/phrasebook/{iso}/`.
- Cloud voice previews: hashed files below `/app/tts_previews/` in the adapter's format.
- Dashboard tour: `{AUDIO_STORAGE_PATH}/tour/{locale}/{sha256}.{extension}`.

OpenAI and Gemini cache Phrasebook audio as `.wav` using their respective synthesis identities.
Local TTS retains the category/phrase/text cache identity and `.mp3` files.
Phrasebook always uses the backend's configured default voice, not the browser preference.
Phrasebook responses use `Cache-Control: no-store` because their public URL does not
identify the synthesis settings. Phrasebook validates its target-language query before deriving a
cache directory; its request and error contract belongs to `api-endpoints.instructions.md` (Phrasebook).
Tour, Phrasebook, and voice-preview audio is generated on demand for a new key, leaving
previous files intact. Listening recordings remain attached to their exercises and are not regenerated
by provider, model, prompt, voice-mapping, or preference changes. A provider-side update behind a model
alias does not change cache keys.

Listening playback uses the persisted allowed extension, not the current provider. Paths are rebuilt
from configured storage, the integer exercise ID, and an allowlisted `.mp3` or `.wav` extension;
database paths are not accepted as arbitrary filesystem locations. Existing MP3 and WAV recordings remain
playable without a schema migration. PCM16 mono at 24 kHz uses about 2.88 MB per minute before the
small WAV header; account for this in persistent storage and audio-transfer capacity.

The compose stack mounts persistent host storage for generated audio and previews. Local Kokoro and
Whisper services use internal network addresses and are not called from the frontend.

## Availability semantics

Startup creates configured adapter objects but does not prove provider health. Administrative health
checks call adapter `health()` methods. Conversation warmup attempts provider work in parallel within
a shared 60-second budget. It logs and suppresses individual failures, cancels unfinished probes at
the deadline, and logs the timeout. Its `ready` response is therefore not a strict health guarantee.
The conversation frontend resolves public configuration under its separate 20-second deadline,
then allows 75 seconds for the warmup request, including transport and authentication overhead.
Waiting for configuration does not consume that warmup budget. Manual stop, session replacement,
or unmount cancels either wait; warmup timeout aborts the request.

## Related specifications

- `voice-conversation.instructions.md` — WebSocket conversation pipeline.
- `listening.instructions.md` — persistent TTS audio for Listening exercises.
- `multi-language.instructions.md` — plan ownership and target-language rules.
- `services.instructions.md` — complete backend service inventory.
- `docker.instructions.md` — deployment topology and provider containers.

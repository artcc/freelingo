---
description: "Proposed self-service account export: password confirmation, private download, JSON archive format and data ownership."
applyTo: "backend/app/routers/auth.py, backend/app/services/data_export*.py, frontend/src/app/(app)/settings/account/**, frontend/src/components/settings/**"
---

# Account data export

**Status: proposed for [#481](https://github.com/ArtCC/freelingo/issues/481).** The endpoint and
settings action below are pending implementation.

An active account holder can download one ZIP containing their retained account and learning data
across all study languages. The files must be usable offline, including by someone writing a
converter for another tool. Version 1 covers export only. Import, automatic backups, restoration,
scheduled delivery and migration between installations are outside its scope.

## Account and privacy

On `/settings/account`, place **Export my data** in its own card after session controls and before
account deletion. Use a secondary action, visible even when deletion is unavailable to administrators.
Expose the same action in the restricted `/settings/account#privacy` view during pending onboarding
without unlocking other settings.

- Explain that the ZIP contains JSON files for all languages, including private messages and Lingu
  memories, plus the profile image when available. The ZIP is unencrypted. Advise the user to keep
  it private.
- Open a [form modal](modals.instructions.md) with a labelled current-password field
  (`autocomplete="current-password"`), Cancel and Download ZIP. The password authorizes this request
  only. Never persist it in client storage, application state shared across screens or telemetry.
- Show preparation in progress, prevent duplicate submissions and allow cancellation. Clear the
  password on submission or dismissal. Report errors in the dialog and allow a fresh attempt.
  Localize controls, warnings, pending states and errors in every interface language.
- Use `apiFetch` with the initiating user ID and session version captured locally. Abort on dismissal,
  unmount, logout or session replacement. Check both values again after reading the response body,
  immediately before starting the browser download. Discard stale results, including errors.
- Download only a complete successful ZIP response. Revoke the temporary object URL after use.
  A network interruption must offer retry, never save an error body as a ZIP or claim the file was
  saved. Changing the selected study language has no effect on the export.

## Request and delivery

`POST /api/auth/me/export` requires a bearer token and `get_current_user`. Accept only a JSON object
with `current_password` (string, same 1–25 character bounds as login). Reject extra fields. There is
no account, language, plan, date range or format selector. Compare the unmodified value with the
authenticated account's password using `verify_password` before collecting data. Do not apply new
password strength rules, issue tokens or update `last_login`.

All roles export only their own data. Hosted and self-hosted installations use the same rules.
No verified email, completed onboarding, study plan, paid access, remaining quota or billing check
is required. Export consumes no learning allowance, changes no progress or read markers and calls
no external provider.

Password confirmation protects against casual access to an unlocked session. The existing profile
update accepts a password change without the old password. Export confirmation alone therefore
cannot protect against full session compromise. Changes to profile authentication are separate.

- **200** — `Content-Type: application/zip`, `Content-Disposition: attachment; filename="freelingo-export-YYYYMMDDTHHMMSSZ.zip"`
  using the UTC snapshot time, and the final `Content-Length`. Send `Cache-Control: private, no-store`.
- **401** — missing or invalid session, missing account or inactive account. Follow the normal
  [session recovery rules](platform.instructions.md).
- **403** — `{"detail":"invalid_current_password"}`. Clear the input and invite another attempt
  without refreshing the session or logging out.
- **422** — `{"detail":"invalid_export_request"}` for malformed or invalid input. Never echo input
  values in validation errors. Keep passwords, request bodies and archive content out of logs.
- **429** — proposed explicit SlowAPI limit of `5/minute` per IP, including wrong passwords, subject
  to `RATE_LIMIT_ENABLED`. Follow [rate limiting](rate-limiting.instructions.md); honor `Retry-After`
  when present. Do not automatically retry.
- **409** — `{"detail":"export_in_progress"}` while another generation for this account is running.
  Permit one generation per account across workers. Release the guard on success, error or cancellation
  and ensure a crashed worker cannot block future attempts indefinitely.
- **503** — `{"detail":"export_unavailable"}` if a consistent export cannot be prepared. Discard
  incomplete output and allow manual retry. Never return partial collections as a successful export.

Read from one consistent, read-only database snapshot. Process large collections in batches without
UI pagination limits. Finalize the ZIP before sending response headers, using bounded memory and
private temporary storage as needed. Release the database snapshot before network delivery. Clean up
temporary resources on completion, failure and disconnect. Keep no downloadable server copy, public
URL, email attachment or export history.

## ZIP format, version 1

### Directory layout

Extract into one folder named after the ZIP without `.zip`. Group files by subject across all
languages. Keep the same paths for every account and interface locale. Only the UTC timestamp and
the optional image vary in the layout. Example with a PNG avatar:

```text
freelingo-export-20261230T143000Z/
├── manifest.json
├── account/
│   ├── account.json
│   ├── avatar.png
│   └── usage.json
├── study/
│   ├── languages.json
│   ├── study_plans.json
│   ├── lessons.json
│   ├── exercises.json
│   ├── progress.json
│   ├── competencies.json
│   └── rewards.json
├── flashcards/
│   ├── flashcards.json
│   └── flashcard_reviews.json
├── practice/
│   ├── reading_attempts.json
│   ├── listening_attempts.json
│   ├── grammar_topics.json
│   ├── grammar_sessions.json
│   └── game_sessions.json
├── lingu/
│   ├── conversations.json
│   ├── messages.json
│   └── memories.json
└── community/
    ├── feedback_entries.json
    ├── feedback_comments.json
    ├── feedback_votes.json
    ├── feedback_read_states.json
    └── reviews.json
```

### Manifest and encoding

`manifest.json` is the guide to the archive. It contains `schema_version` (integer `1`),
`exported_at` (snapshot time), `files` (one entry per other file with `path`, `description` and
`record_count`) and `warnings` (array of codes, empty on a complete export). Use paths relative to
the manifest with `/` separators, e.g. `study/progress.json`. Count the account object and the
optional image as one record each. Increment the version for incompatible changes. Consumers should
tolerate additional fields.

Use UTF-8 JSON with `snake_case` keys. Preserve text, exact language codes, JSON types and nulls.
Use UTC ISO 8601 timestamps ending in `Z` and `YYYY-MM-DD` for dates. Keep identifiers consistent
across files so consumers can join records offline. For example, `flashcards/flashcards.json` links
to `study/study_plans.json` by `study_plan_id`, then to `study/languages.json` by `user_language_id`.

`account/account.json` is one object. All JSON collections are arrays, present even when empty. Use stable
ordering, chronological where timestamps exist with a unique tie-breaker. Preserve the order of
answers and other ordered lists. The following inventory defines the allowed data; use explicit
field selection, including inside JSON columns. [Database models](database-models.instructions.md)
defines the stored values and relationships.

### Account-wide records

- `account.json` — account ID, username, display name, email and verification status, role, bio,
  creation and last login times, native language, UI locale, learning goals, card reverse preference,
  conversation settings and limits, token limit, marketing preference and last activation time,
  dismissed banner revision, and the stored subscription, cancellation and trial summary. An email
  preference activation timestamp alone does not establish consent.
- `memories.json` — each memory once, with content, source, creation time and nullable originating
  `study_plan_id`. A missing plan never removes a memory from the export.
- `usage.json` — retained personal LLM usage entries with source, token counts, time and nullable
  plan reference. Preserve unknown counts as `null`.
- `feedback_entries.json`, `feedback_comments.json`, `feedback_votes.json`, `feedback_read_states.json`
  and `reviews.json` — the user's own submissions, comments, votes, read markers and product review,
  including timestamps and publication status where applicable. Keep `entry_id` on activity in
  another author's thread without copying that thread, its author or other participants' activity.

### Profile image

Read the account's own avatar once from its stored file or legacy data URL. Validate the bytes
against the avatar upload rules. Never fetch a remote URL or expose the original storage path.

- For JPEG, write `account/avatar.jpg` (`image/jpeg`); for PNG, write `account/avatar.png`
  (`image/png`). List exactly that image in the manifest. Preserve the original bytes without
  resizing or transcoding.
- Set `avatar` in `account/account.json` to `{path, media_type, data_base64}`. `path` matches the
  manifest path, e.g. `account/avatar.png`. `data_base64` encodes the same bytes without a data URL
  prefix.
- With no avatar, set `avatar` to `null` and omit the image from the ZIP and manifest. If an avatar
  was referenced but is missing or invalid, do the same and add `avatar_unavailable` to `warnings`.

### Languages and learning

Include every owned language and retained plan, including inactive plans and languages no longer
offered for new study. Follow [language ownership](multi-language.instructions.md). Verify both
the record owner where present and the owning plan and language. Follow child relationships only
through verified parents. Never use the active selection or `users.target_language` to assign data.

- `languages.json` — `id`, `target_language`, `is_active` and `created_at`, even without a plan.
- `study_plans.json` — `id`, `user_language_id`, `target_language`, level, goals, schedule, curriculum,
  current unit, `progress_day`, active flag, creation time and retained completion test results.
- `lessons.json` and `exercises.json` — lesson identity, plan, slot, unit, level, title, type,
  learning material and completion state; exercise identity, `lesson_id`, type, prompt, options,
  submitted answer, answer time, score, feedback and language, corrections and revealed explanations.
- `progress.json`, `competencies.json` and `rewards.json` — full daily history by `study_plan_id`
  and date, XP, streaks, lesson and exercise counts, skill scores, unit competencies and mastery,
  and additional XP awards by kind and date. Awards already included in daily XP must not be added
  a second time.
- `flashcards.json` — `id`, `study_plan_id`, `word`, `definition`, `example_sentence`, `translation`,
  `source`, `is_suspended`, `ease_factor`, `interval` (days), `repetitions`, `next_review` and
  `created_at`. Include suspended cards and cards that are not due.
- `flashcard_reviews.json` — for each retained review of an owned card, `flashcard_id`, `quality`,
  resulting scheduling fields and XP. Receipts have no review timestamp. Do not infer a review date,
  promise chronological order or replace current card content with historical values.
- `reading_attempts.json` and `listening_attempts.json` — each submission and replay, including
  zero-XP attempts, with plan and exercise IDs, completion time, answers, score and XP. Include the
  attempted exercise's topic, level, passage or transcript, questions, options and revealed answers
  so that selections are understandable offline.
- `grammar_topics.json` — saved topics with `id`, `user_language_id`, slug and selection time.
  `grammar_sessions.json` and `game_sessions.json` — plan, topic or game type and mode, languages,
  levels, status, timestamps, learner-visible challenges, submissions, results and applicable XP.
  Respect the reveal rules in [Grammar Practice](grammar-practice.instructions.md) and
  [Games](games.instructions.md), including for unfinished sessions.

### Conversations

`conversations.json` and `messages.json` contain all owned conversations and retained text and
voice turns, including Lingu's replies. Include titles, conversation source, message role, content,
modality, timestamps and IDs. Preserve each record's own `target_language` and `study_plan_id`,
including nulls. Keep nullable `conversation_id` and `reply_to_id` on messages. A later turn can
belong to a different plan from the original conversation. Never infer links from message order,
attach planless history to the current plan or follow a reference to another user's data.

## Exclusions

Exclude password hashes, credentials, cookies, tokens, security and provider identifiers, checkout
and webhook records, quota reservations, idempotency metadata, internal prompts, private solutions,
raw generation payloads, logs, analytics, campaign recipient lists and Redis state. Exclude device-only
preferences, shared exercise banks, common caches, audio files and other users' records. Never
reconstruct deleted resources or generate missing content during export.

## Acceptance criteria

- A free account with no plan, an administrator and a subscriber with exhausted quotas can each
  download their own archive. Invalid credentials, invalid bodies and extra account selectors yield
  no ZIP and disclose no submitted values.
- With two accounts sharing exercises and feedback threads, inspect every file for foreign data,
  secrets and unrevealed answers. Verify manifest counts, valid JSON, Unicode round trips and links
  from cards and progress through historical plans to the exact regional language.
- Verify one root directory, the documented paths and a one-to-one match between the manifest's
  `files` and all files except the manifest itself. Never derive paths from account or study content.
- For JPEG and PNG, including legacy data URLs, verify that decoding `avatar.data_base64` yields
  exactly the bytes at `avatar.path` and that the MIME type matches. Distinguish an unset
  avatar from an unavailable image using the manifest warning.
- Cover more than 90 days of progress, a language without a plan, suspended cards, repeated attempts,
  pending practice, global memories and planless messages. A selected-language
  change must neither narrow the export nor duplicate global records.
- Exercise concurrent requests, rate limiting, generation failure, disconnect and retry. Verify
  cleanup and unchanged learning and billing state. Check a large account against proxy timeouts,
  temporary storage and browser memory before release.
- Verify cancellation and session replacement during both request and body decoding, accessible
  keyboard interaction, localized recovery and exactly one download on success.
- At launch, update `legal.terms.s7Body`, `legal.privacy.s7Body` and both effective dates in every
  `messages/{locale}.json`. Describe self-service export, retain the backup disclaimer and preserve
  the contact channel for other rights requests. Check both public pages and the
  [mobile legal documents](mobile.instructions.md#legal-documents).

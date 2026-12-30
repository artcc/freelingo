---
description: "Current SQLAlchemy persistence contracts, relationships, constraints, and ownership rules."
applyTo: "backend/app/models/**, backend/alembic/**"
---

# Database Models — FreeLingo

All models use SQLAlchemy 2.0 declarative style with `Mapped[T]` type annotations and async engine (`asyncpg` driver). PostgreSQL JSON columns store structured content for lessons, plans, exercises, and skill scores.

This document owns persisted fields, relationships, constraints, and compatibility requirements.
Domain specifications own workflows and presentation; API schemas define request validation beyond
database constraints. Alembic revisions define the deployed schema and its upgrade/downgrade behavior.

## Games (`game_sessions`, `game_admissions`, `game_requests`)

`GameSession` uses a UUID string primary key as creation idempotency key. Required user and plan
foreign keys cascade on deletion. It stores game type (`detective`, `sentence-order` or `vocabulary-pairs`), mode,
target/native languages, level, status, bounded
source-context JSON, private challenge JSON, answer JSON, creation/deadline timestamps, nullable
completion/error and awarded XP. User and plan columns are indexed. `uq_game_active_plan_type` is unique
on `(study_plan_id, game_type)` while status is `generating` or `ready`.

`GameAdmission` uses the same request UUID as its primary key, with user FK (account cascade), UTC
date, status (`reserved`, `consumed`, `released`) and deadline. Its `(user_id, date)` index supports
quota lookup. It intentionally has no plan/session FK: deleting learning data must not restore a
consumed global quota. Creation serializes on the user row.

`game_sessions.game_type` and `game_requests.game_type` are non-null `String(24)` columns with
ORM/server default `detective`. The active-session uniqueness constraint is scoped by plan and game type.
The `0055_sentence_order` downgrade requires an online check and refuses to remove the discriminator
while any non-Detective session or request exists, including completed sessions and request identities
whose result was deleted.
On PostgreSQL it acquires `ACCESS EXCLUSIVE` locks on both tables before checking data and retains
them until the migration transaction ends, preventing concurrent writes from evading the check.
Reward amounts remain in the existing plan-owned ledger.

Vocabulary Pairs uses the existing game-type string and JSON columns. Private challenges store
`term`, `meaning`, `sentence`, `translation`, `source_id` and `choice_index`. Each answer stores
optional `matched`/`assisted` flags and an `attempts` list of `{attempt, choice, correct}` records.
Attempt numbers are sequential across the session and unique under the existing plan/session locks;
only distinct term/meaning combinations are accepted, bounding the total to 25 records.

`GameRequest` persists every accepted creation UUID, including those returning an existing active
session. Its primary key is the request UUID; it stores the owning user FK (account cascade), the
submitted plan ID, mode and game type, and a nullable session FK (`ON DELETE SET NULL`). User and session are
indexed. The submitted plan ID has no FK so the identity survives learning-data deletion. Retries
check the stored request parameters, not the mode of a reused session. A null session prevents
reusing that UUID for a different result. These records do not consume admission quota.

## Grammar Practice (`grammar_practice_topics`, `grammar_practice_sessions`, `grammar_practice_requests`)

`GrammarPracticeTopic` has an integer primary key, indexed required `user_language_id` FK with
`ON DELETE CASCADE`, `grammar_slug` (`String(200)`), and creation timestamp. The unique
`(user_language_id, grammar_slug)` constraint preserves one selection across plans in that language.

`GrammarPracticeSession` has a UUID string primary key, equal to its creation request UUID. Required
topic, user, and study-plan FKs cascade on deletion and are indexed. It stores target/native language,
separate `topic_level` and `learner_level`, title, full `topic_snapshot` JSON, private `challenges` JSON,
and submitted `answers` JSON. Counters include `answered_count` and `correct_count`; timestamps include
`created_at`, generation `deadline`, nullable `last_answered_at`, and nullable `completed_at`. Status
is `generating`, `ready`, `completed`, `failed`, or `abandoned`, with nullable error code. The partial
unique `uq_grammar_practice_active` index permits only one generating/ready session per
`(study_plan_id, topic_id)`.

`GrammarPracticeRequest` combines durable request identity and optional free admission. It stores
the UUID primary key, user FK with account cascade, nullable indexed session FK with `ON DELETE
SET NULL`, submitted topic/plan IDs and target language, UTC admission date, deadline, and status
(`bypassed`, `reserved`, `consumed`, `released`). Topic and plan IDs deliberately have no FKs, so
learning-data deletion preserves the request identity and consumed allowance. A `(user_id, date)`
index supports global daily quota lookup. New admissions serialize on the user row.

Responses project private challenges rather than exposing model JSON directly. Answer/activity writes
share the original plan's transaction. Lifecycle, scoring, and deletion implications are defined in
`grammar-practice.instructions.md`; conversations do not add a grammar-session foreign key.

## User (`users`)

Registration, authentication, and user preferences.

**Columns:**

- `id` — integer primary key.
- `username` — unique public account identifier; login uses email and password.
- `email` — unique string; nullable at DB level for legacy rows, but required by public registration and admin user creation.
- `marketing_email_opt_in` — account-wide email preference, non-null and `false` by default for new accounts. Changing the email address does not change it.
- `marketing_email_enabled_at` — nullable UTC timestamp of the last activation. Disabling the preference or saving the same value preserves the timestamp; enabling it again replaces it. For accounts already present at migration `0066`, the initial preference is `true` and the initial timestamp records the migration, **not an explicit act of consent**. The timestamp alone does not establish how the preference was enabled.
- `display_name` — string shown in the UI.
- `hashed_password` — bcrypt hash.
- `role` — string: `"admin"` or `"user"`.
- `native_language` — string such as `"es"` or `"fr"`; used for flashcard translations and tutor feedback.
- `target_language` — BCP-47 compatibility mirror, default `en-GB`; active context comes from `UserLanguage` and resource context from `StudyPlan`.
- `ui_locale` — nullable UI locale code.
- `flashcard_back_content` — varchar(20), non-null, default `definition` (ORM and database). Account-wide standard flashcard reverse-side preference: `definition` or `translation`, validated by the preferences API.
- `is_active` — boolean; `false` means the account is disabled by an admin.
- `is_verified` — boolean email-verification flag; ORM default `false`.
- `conversation_max_duration` — integer max voice session duration in seconds. Default comes from `DEFAULT_CONVERSATION_MAX_DURATION`.
- `conversation_inactivity_timeout` — integer seconds of silence before disconnect. Default comes from `DEFAULT_CONVERSATION_INACTIVITY_TIMEOUT`.
- `conversation_speech_pause` — integer milliseconds of silence that end a spoken turn in voice conversation. Allowed values are `0`, `1000`, `2000`, and `3000`; `0` (the default) means the window is derived from the learner's CEFR level.
- `conversation_weekly_sessions` — integer weekly session limit. Default comes from `DEFAULT_CONVERSATION_WEEKLY_SESSIONS`; `0` means unlimited.
- `conversation_daily_minutes` — integer daily voice limit in minutes. Default comes from `DEFAULT_CONVERSATION_DAILY_MINUTES`; `0` means unlimited.
- `conversation_weekly_minutes` — integer weekly voice limit in minutes. The application takes its default from `DEFAULT_CONVERSATION_WEEKLY_MINUTES` (60); inserts that omit the column also default to 60 in the database. `0` means unlimited.
- `monthly_tokens_limit` — integer max LLM tokens per billing period. Default comes from `DEFAULT_MONTHLY_TOKENS_LIMIT`; `0` means unlimited.
- `stripe_customer_id` — nullable string Stripe customer ID, set when a subscription is created.
- `stripe_subscription_id` — nullable string current Stripe subscription ID. Used to ignore stale webhook events from older subscriptions for the same customer.
- `subscription_status` — string shared subscription snapshot: `none` by default, plus Stripe-compatible states `trialing`, `active`, `past_due`, `canceled`, `incomplete`, `incomplete_expired`, `unpaid`, and `paused`. RevenueCat synchronization uses this same field rather than a per-store subscription model.
- `subscription_provider` — nullable string (`apple`, `android`, or `stripe`) for display. No default or backfill; existing accounts can have a confirmed subscription with no provider recorded.
- `subscription_ends_at` — nullable datetime for the current subscription period end or RevenueCat entitlement expiry, including its grace period. Verified lifetime entitlements have no expiry.
- `cancel_at_period_end` — boolean subscription cancellation marker; default `false`.
- `revenuecat_synced_at` — nullable naive-UTC datetime derived from RevenueCat's `request_date_ms`; null until first synchronization. Older provider snapshots cannot replace newer ones. Stripe-only state updates clear this marker.
- `trial_used` — boolean; `true` once the user has started or completed a trial, preventing repeated free trials. Default: `false`.
- `assessment_voice_trial_used` — boolean; `true` once the one-time post-assessment voice conversation demo has been consumed. Default: `false`.
- `freemium_trial_ends_at` — nullable datetime; when the freemium trial expires. Grant conditions and configurable duration are defined in `subscriptions-freemium.instructions.md`.
- `freemium_trial_used` — boolean; `true` once the user has ever used a freemium trial, preventing repeated trials. Default: `false`.
- `avatar` — nullable text cache-busted internal avatar reference, for example `/api/avatars/{uuid}.{ext}?v={ms}`. Files are stored under `/app/avatars` and retrieved through authenticated profile endpoints with private no-store responses, not public static serving. Legacy base64 data URLs may still exist until replaced.
- `bio` — nullable text profile bio.
- `learning_goals` — nullable text JSON-encoded array of learning goal strings.
- `dismissed_dashboard_banner_revision` — nullable integer storing the last global dashboard-banner revision dismissed by this account. A new content revision differs from this marker and becomes visible again.
- `created_at` — datetime set automatically on creation.
- `last_login` — nullable datetime updated on each successful login.

The `DEFAULT_*` values above come from backend `Settings` in `backend/app/core/config.py`, with
environment overrides, and initialize ORM fields in `backend/app/models/user.py`. Persisted user
values can differ through profile/admin updates and subscription activation rules.

Registration, session, billing, and Redis quota behavior is defined in `platform.instructions.md` and
`subscriptions-freemium.instructions.md`; this document defines only their persisted fields.

## RevenueCatWebhookReceipt (`revenuecat_webhook_receipts`)

- `event_id` — varchar(255) primary key, supplied by RevenueCat and reused for retries.
- `processed_at` — required naive-UTC processing timestamp.

The receipt commits atomically with all account snapshots affected by the event. A rollback leaves
the event retryable; a committed ID prevents duplicate processing. Receipts contain no customer IDs,
foreign keys, or raw webhook payloads, and remain valid after account deletion.

## StripeWebhookReceipt (`stripe_webhook_receipts`)

- `event_id` — varchar(255) primary key, supplied by Stripe and reused for retries.
- `processed_at` — required naive-UTC processing timestamp.

The receipt commits atomically with account updates and activation quotas. Failed processing rolls
back the receipt, keeping delivery retryable. Receipts contain no raw payloads or account foreign keys.

## BillingCheckout (`billing_checkouts`)

- `user_id` — primary key and foreign key to `users.id` with `ON DELETE CASCADE`; one current reservation
  per account, independent of study languages.
- `idempotency_key` — required varchar(36), a server-generated UUID for the Stripe session request.
- `parameters` — required JSON containing the frozen Checkout request, including Customer, Price,
  trial parameters, return URLs, identity metadata, reservation metadata, and fixed `expires_at`.
- `customer_parameters` — nullable JSON containing frozen email, name, and identity metadata while
  creating a Customer. In this preliminary reservation, `parameters` has no Customer ID and cannot
  be sent to Checkout. The preliminary row is deleted atomically with persistence of the Customer ID;
  subsequent session reservations have null `customer_parameters`.
- `session_id` — nullable varchar(255), filled when the Stripe session ID is known.

Reservations commit before session creation and survive uncertain provider outcomes. Creation and
replacement serialize on the owning user row. No session URL, payment credentials, or raw provider
response is persisted. Billing schema compatibility requires preserving existing account state and
session reservations; `customer_parameters` is nullable for reservations without Customer request data.
Workflow rules live in `subscriptions-freemium.instructions.md`.

## DashboardBanner (`dashboard_banners`)

Singleton global announcement managed by administrators and displayed on authenticated dashboards.

- `id` — integer primary key constrained to `1` by `ck_dashboard_banners_singleton`.
- `translations` — required PostgreSQL JSONB object keyed by canonical UI locale, each with `title`, `subtitle`, and `description`. New saves require all twenty keys, including `ja`, `ko`, `cs`, and the exact JSON aliases `zh-Hans` and `zh-Hant`. Historical maps may omit `tr`, `sv`, `da`, `fi`, `hr`, `ja`, `ko`, `cs`, or either Chinese script and remain readable without a backfill.
- `source_locale` — required `String(10)` containing the canonical UI locale used to create the translation set.
- `is_active` — required boolean controlling public visibility; default `false` at the ORM level.
- `revision` — required integer server revision, initially `1`. It increments when the source locale or translated content changes, but not for an active-state-only change.
- `created_at` — datetime set on singleton creation.
- `updated_at` — datetime set on creation and updated on modification.

Dismissal is valid only for the currently active revision.
Adding a missing locale to a stored banner changes its content and increments the revision on save.
Before reverting to an application version that rejects a translation key, restore a banner
compatible with that reader. Under a table lock, the `0064` downgrade to the two-character source
column refuses to proceed if the source or any translation key is outside the earlier reader's
15 supported locales. This guard also applies to `ja`, `ko`, and `cs`, even though they fit in the column.

## UserLanguage (`user_languages`)

Relates users to the languages they are learning. One row per user per language.

- id — Type: integer; Notes: Primary key, autoincrement
- user_id — Type: integer; Notes: FK → users (CASCADE), NOT NULL
- target_language — Type: string(10); Notes: BCP-47 tag, NOT NULL
- is_active — Type: boolean; Notes: `true` = current active language. Only one `true` per user. Default `true`.
- created_at — Type: datetime; Notes: Auto-set

**Constraints:**

- `UNIQUE(user_id, target_language)` — a user cannot have the same language duplicated.
- Composite index `ix_user_language_user_active` on `(user_id, is_active)` for fast active language lookups.

## StudyPlan (`study_plans`)

One active plan per user per language, generated after CEFR assessment.

- **id** — Type: integer. Notes: Primary key
- **user_id** — Type: integer. Notes: FK → users
- **user_language_id** — Type: integer. Notes: FK → user_languages (CASCADE).
- **cefr_level** — Type: string. Notes: A1, A2, B1, B2, C1, C2
- **goals** — Type: JSON. Notes: List of goal strings (grammar, vocabulary, reading, writing, conversation)
- **duration_weeks** — Type: integer. Notes: UI presets are 4, 8, 12, or 16; the schema does not enforce this set.
- **days_per_week** — Type: integer. Notes: UI-derived values are 5, 5, 4, or 3; the schema does not enforce this set.
- **current_unit** — Type: string. Notes: Initialized to the first curriculum unit; current production flows do not advance this field.
- **progress_day** — Type: integer. Notes: Number of completed or passed plan days, including skipped days; also the zero-based current day index. Default 0. It is not a count of completed lessons. See `study-plan.instructions.md` for advancement and exhaustion rules.
- **generated_plan** — Type: JSON. Notes: Full week-by-week plan (WeekPlan → DayPlan → Unit assignments)
- **is_active** — Type: boolean. Notes: True for the current plan
- **completion_test_taken** — Type: boolean. Notes: Whether end-of-level test was completed
- **completion_test_score** — Type: float (nullable). Notes: 0.0 – 1.0
- **completion_test_recommendation** — Type: string (nullable). Notes: `"advance"`, `"extend"`, or `"repeat"`
- **target_language** — Type: string. Notes: BCP-47 tag at plan creation (e.g. `"en-US"`). Denormalised from `user_languages`.
- **created_at** — Type: datetime. Notes: Auto-set

**Constraints:**

- Partial unique index `uq_active_plan_per_lang` on `(user_language_id)` WHERE `is_active = true` — enforces one active plan per user per language.

Duration presets, curriculum capacity, and the reserved completion-test slot are application rules
defined in `study-plan.instructions.md`, not additional database constraints.

## Lesson (`lessons`)

One generated lesson per plan slot.

**Columns:**

- `id` — integer primary key.
- `study_plan_id` — integer FK to `study_plans`.
- `title` — lesson title.
- `lesson_type` — string: `grammar`, `vocabulary`, `reading`, `writing`, `listening`, `speaking`, or `review`.
- `cefr_level` — CEFR level string.
- `week_number` — integer week in the plan.
- `day_number` — integer day in the week.
- `unit_id` — nullable string curriculum unit this lesson belongs to.
- `content` — JSON structured lesson content generated by the LLM. Includes target-language `explanation`, optional native-language `native_explanation` with `text`, `key_points`, `examples`, `common_traps`, and `mini_glossary`, plus exercises, vocabulary, grammar refs, and unit metadata.
- `is_completed` — boolean completion flag.
- `completed_at` — datetime set when the lesson is completed.

**Constraint:** `UNIQUE(study_plan_id, week_number, day_number, title)`.

## Exercise (`exercises`)

Exercises belong to a lesson (1 lesson → many exercises).

- id — Type: integer; Notes: Primary key
- lesson_id — Type: integer; Notes: FK → lessons
- exercise_type — Type: string; Notes: `multiple_choice`, `fill_blank`, `free_write`, `pronunciation`, `listening`. Generation restricts these values; the database column remains a string.
- question — Type: text; Notes: Exercise prompt
- options — Type: JSON (nullable); Notes: Array of options for multiple-choice exercises
- correct_answer — Type: text; Notes: Expected answer
- user_answer — Type: text (nullable); Notes: User's submitted answer
- score — Type: float (nullable); Notes: 0.0 – 1.0
- `feedback` — nullable text; generated or deterministic evaluation of the submitted answer.
- `feedback_language` — nullable language code recorded with the evaluation. Existing feedback without language provenance keeps `NULL`.
- explanation — Type: text (nullable); Notes: Target-language exercise explanation
- corrections — Type: JSON (nullable); Notes: Free-write correction objects (`original`, `corrected`, `explanation`)
- answered_at — Type: datetime (nullable); Notes: Set after answering

Exercise rows do not have a dedicated native-language explanation column. New lesson-generation output may include per-exercise `native_explanation` values inside `lessons.content.exercises[*]`; `GET /api/lessons/{id}` merges that optional JSON text into each exercise response by exercise order. The on-demand endpoint `POST /api/lessons/exercises/{id}/native-explanation` writes missing exercise-level native explanations back into the same JSON array.

Listening source text also lives in `lessons.content.exercises[*].listening_text`, not a new column or
the separate `listening_exercises` table. `listening_ready` is derived for responses and is not stored.
Its validation, legacy recovery, and evaluation contract belongs to `study-plan.instructions.md`
(Listening exercises inside lessons).

## Flashcard (`flashcards`)

SM-2 spaced repetition cards, per user per language.

- id — Type: integer; Notes: Primary key
- user_id — Type: integer; Notes: FK → users
- study_plan_id — Type: integer; Notes: FK → study_plans (CASCADE), NOT NULL, indexed
- word — Type: string; Notes: Target language word/phrase
- definition — Type: text; Notes: Simple definition in the user's native language
- example_sentence — Type: text; Notes: Usage example
- translation — Type: text; Notes: Translation to user's native language
- source — Type: varchar(20); Notes: Origin of the card: `NULL` (generated), `"from_text"` (saved from reading exercise)
- is_suspended — Type: boolean; Notes: Non-null, ORM and database default `false`. Excludes the card from scheduled reviews without modifying its scheduling fields or vocabulary progress.
- ease_factor — Type: float; Notes: SM-2 ease factor (default 2.5)
- interval — Type: integer; Notes: Days until next review (default 0)
- repetitions — Type: integer; Notes: Consecutive correct reviews (default 0)
- next_review — Type: date; Notes: Date of next review (default today)
- created_at — Type: datetime; Notes: —

Content edits preserve ownership, source and scheduling fields. Suspension retains `next_review`, so
reactivation immediately restores overdue cards to the review queue. The account's reverse-side
preference is independent of card ownership and study language. Schema defaults initialize existing
cards as unsuspended and existing accounts with the `definition` preference when adding these fields.

## FlashcardReviewReceipt (`flashcard_review_receipts`)

Durable idempotency results for accepted flashcard review attempts.

- `flashcard_id` — integer FK to `flashcards.id`, `ON DELETE CASCADE`.
- `review_id` — varchar(36), canonical UUID supplied by the client. Together with `flashcard_id`, forms the composite primary key.
- `quality` — non-null integer containing the accepted rating.
- `response` — non-null JSON snapshot of the original `FlashcardReviewResponse`, including scheduling and awarded XP.

The owning card controls authorization and plan/user cascade deletion. Receipts commit atomically
with scheduling and progress, are immutable after acceptance, and remain available after later
reviews or edits. They support response recovery rather than a session-history interface.

## Progress (`progress`)

Daily progress record, one row per user per day per plan.

- id — Type: integer; Notes: Primary key
- user_id — Type: integer; Notes: FK → users
- study_plan_id — Type: integer; Notes: FK → study_plans (CASCADE), NOT NULL, indexed
- date — Type: date; Notes: —
- xp_earned — Type: integer; Notes: XP gained that day
- lessons_completed — Type: integer; Notes: —
- exercises_correct — Type: integer; Notes: —
- exercises_total — Type: integer; Notes: —
- streak_day — Type: integer; Notes: Consecutive day count
- skills — Type: JSON; Notes: Skill scores: `{"grammar": 0.6, "vocabulary": 0.4, ...}`
- skill_updates — Type: nullable JSON; Notes: Ordered scores per skill for that day, for example
  `{"grammar": [1.0, 0.5]}`. Progress service initializes new rows to `{}`; legacy rows remain null.

**Constraint:** `UNIQUE(user_id, study_plan_id, date)` — one progress row per user per plan per day.
The `(date, user_id)` index supports bounded activity counts across plans.

Late activity reconciles subsequent streaks and replays their recorded skill updates against the
corrected preceding snapshot, with rounding after each EMA step. Null histories are opaque skill
checkpoints and are preserved, not inferred from their aggregates or replaced with empty objects.
The column is internal persistence metadata and is not exposed in progress response schemas.

## ProgressReward (`progress_rewards`)

Durable additional XP awards. The source key records provenance without cascading deletion from
conversations or exercises; deleting those resources does not reopen reward eligibility.

- `id`: integer primary key.
- `user_id`: indexed, required FK to users, CASCADE.
- `study_plan_id`: indexed, required FK to study_plans, CASCADE.
- `kind`: required string(30); current writers use `voice`, `chat`, `reading_replay`, `listening_replay`, `unit`, `level`, and `games`.
- `source_key`: required string(160), service-generated resource/date/block or milestone key.
- `date`: indexed UTC award date.
- `xp`: required integer credit.
- Unique `(study_plan_id, kind, source_key)` (`uq_progress_reward_source`).

Award rules live in `learning-resources.instructions.md`. The table is registered in model metadata
and managed through the versioned Alembic schema.

## Conversation (`conversations`)

Grouping of chat messages (text and voice) into named conversations.

- id — Type: integer; Notes: Primary key
- user_id — Type: integer; Notes: FK → users (CASCADE)
- study_plan_id — Type: integer (nullable); Notes: FK → study_plans (SET NULL), indexed
- target_language — Type: string (nullable); Notes: Indexed conversation-language snapshot
- title — Type: string; Notes: Auto-generated or user-set
- source — Type: string; Notes: Creation origin, `'chat'` or `'voice'` (default `'chat'`); not the modality of subsequent turns
- created_at — Type: datetime; Notes: —
- updated_at — Type: datetime; Notes: —

## ChatHistory (`chat_history`)

Individual messages within text chat and voice conversations.

- id — Type: integer; Notes: Primary key
- user_id — Type: integer; Notes: FK → users
- conversation_id — Type: integer (nullable); Notes: FK → conversations (CASCADE)
- study_plan_id — Type: integer (nullable); Notes: FK → study_plans (SET NULL), indexed
- target_language — Type: string (nullable); Notes: Indexed message-language snapshot
- role — Type: string; Notes: `"user"` or `"assistant"`
- content — Type: text; Notes: Message body
- created_at — Type: datetime; Notes: —
- modality — Type: nullable string(10); Notes: Actual message modality, `chat` or `voice`; null for legacy rows
- reply_to_id — Type: nullable integer; Notes: Unique FK → chat_history (SET NULL), assistant's learner-message association

The assistant completion timestamp fixes the UTC day of a completed turn. A prompt can have an
earlier date; pairing is by ID, not position or date. Both sides of successful voice turns and their
progress commit atomically. Greetings and historical messages remain unpaired and do not count as
completed reward turns. The backend validates matching conversation, user, roles, and modality before
crediting a pair. Deleting the learner message clears its association without deleting ledger credit.

Null modality and reply associations remain unset. Do not infer modality from conversation origin
or pair messages by adjacency.

## UserCompetency (`user_competencies`)

Per-unit competency tracking within a study plan.

- id — Type: integer; Notes: Primary key
- user_id — Type: integer; Notes: FK → users (CASCADE)
- study_plan_id — Type: integer; Notes: FK → study_plans (CASCADE), NOT NULL, indexed
- unit_id — Type: string; Notes: Curriculum unit ID (indexed)
- competency_text — Type: text; Notes: Name of the competency
- score — Type: float; Notes: 0.0 – 1.0, exponential moving average
- mastered — Type: boolean; Notes: True when score >= 0.80
- updated_at — Type: datetime; Notes: —

**Constraint:** `UNIQUE(user_id, study_plan_id, unit_id, competency_text)`.

## ListeningExercise (`listening_exercises`)

AI-generated listening comprehension exercises shared across users at the same CEFR level and target language.

- id — Type: integer; Notes: Primary key
- level — Type: string; Notes: CEFR level: A1–C2
- target_language — Type: string; Notes: BCP-47 tag, e.g. `"en-US"`
- exercise_type — Type: string; Notes: E.g. `"story"`, `"dialogue"`, `"news_report"` — varies by level
- topic — Type: string; Notes: Short topic description
- text — Type: text; Notes: Full transcript (never returned to client before submission)
- audio_path — Type: string; Notes: Absolute path to MP3 or WAV on disk, e.g. `/data/audio/listening/42.mp3` or `/data/audio/listening/42.wav`
- duration_seconds — Type: integer; Notes: Persisted duration field; current generation normally leaves its default `0`
- questions — Type: JSON; Notes: List of `{index, question, options: {A,B,C,D}, correct}` objects
- play_count — Type: integer; Notes: Incremented on submitted attempts, including replays (server default 0); not a count of audio playback or exercise delivery
- created_at — Type: datetime; Notes: Auto-set on creation

Composite index: `ix_listening_exercises_level_lang` on `(level, target_language)`.

## ListeningAttempt (`listening_attempts`)

Records user submissions for a listening exercise.

- id — Type: integer; Notes: Primary key
- user_id — Type: integer; Notes: FK → users (CASCADE DELETE)
- exercise_id — Type: integer; Notes: FK → listening_exercises (CASCADE DELETE)
- study_plan_id — Type: integer; Notes: FK → study_plans (CASCADE), NOT NULL, indexed
- answers — Type: JSON; Notes: Object keyed by question index, for example `{ "0": "B" }`
- score — Type: integer; Notes: 0–5 (number of correct answers)
- xp_earned — Type: integer; Notes: 0–50 (10 per correct answer)
- completed_at — Type: datetime; Notes: Auto-set on creation

Initial duplicate submissions are rejected by the service. A replay creates an additional row and
awards 5 XP once per plan/exercise/UTC day if a prior-day attempt exists in that plan, otherwise zero.
There is no database uniqueness constraint on user and exercise.

## ReadingExercise (`reading_exercises`)

AI-generated reading comprehension exercises shared across users at the same CEFR level and target language. Unlike listening, no audio is produced and text is returned with the exercise.

- id — Type: integer; Notes: Primary key
- level — Type: string; Notes: CEFR level: A1–C2
- target_language — Type: string; Notes: BCP-47 tag, e.g. `"en-US"`
- exercise_type — Type: string; Notes: `notice`, `email`, `article`, `news`, `blog_post`, `review`, `essay`
- topic — Type: string; Notes: Short topic description
- text — Type: text; Notes: Full passage text — **included in exercise response** (unlike listening)
- questions — Type: JSON; Notes: Generated question objects with `index`, `question`, `options`, and `correct`; five A-D questions are a prompt requirement, not a database constraint
- view_count — Type: integer; Notes: Incremented on submitted attempts, including replays (server default 0); not a count of passage views or exercise delivery
- created_at — Type: datetime; Notes: Auto-set on creation

Composite index: `ix_reading_exercises_level_lang` on `(level, target_language)`.

## ReadingAttempt (`reading_attempts`)

Records user submissions for a reading exercise.

- id — Type: integer; Notes: Primary key
- user_id — Type: integer; Notes: FK → users (CASCADE DELETE)
- exercise_id — Type: integer; Notes: FK → reading_exercises (CASCADE DELETE)
- study_plan_id — Type: integer; Notes: FK → study_plans (CASCADE), NOT NULL, indexed
- answers — Type: JSON; Notes: `{ "0": "B", "1": "A", ... }` — the user's selected option per question
- score — Type: integer; Notes: 0–5 (number of correct answers)
- xp_earned — Type: integer; Notes: 0–50 (10 per correct answer)
- completed_at — Type: datetime; Notes: Auto-set on creation

Initial duplicate submissions are rejected by the service. A replay creates an additional row and
awards 5 XP once per plan/exercise/UTC day if a prior-day attempt exists in that plan, otherwise zero.
There is no database uniqueness constraint on user and exercise.

## FeedbackEntry (`feedback_entries`)

A feature request or bug report submitted by a user.

- id — Type: integer; Notes: Primary key
- type — Type: string(10); Notes: `"feature"` or `"bug"`
- title — Type: string(200); Notes: Short title
- description — Type: text; Notes: Full description (max 5000 chars via schema)
- status — Type: string(20); Notes: `pending` (default), `planned`, `in_progress`, `done`, or `declined`
- author_id — Type: integer; Notes: FK → users (CASCADE DELETE)
- vote_count — Type: integer; Notes: Denormalised sum of votes (default 0)
- created_at — Type: datetime; Notes: Auto-set on creation

Indexes: `type`, `status`, `author_id`, `created_at`.

## FeedbackVote (`feedback_votes`)

One vote per user per feature request. Bugs are not voteable.

- id — Type: integer; Notes: Primary key
- entry_id — Type: integer; Notes: FK → feedback_entries (CASCADE DELETE)
- user_id — Type: integer; Notes: FK → users (CASCADE DELETE)
- created_at — Type: datetime; Notes: Auto-set on creation

Unique constraint: `UNIQUE(entry_id, user_id)` — enforced at DB level (`uq_feedback_vote`).

## FeedbackComment (`feedback_comments`)

A flat comment on a feedback entry. No nesting.

- id — Type: integer; Notes: Primary key
- entry_id — Type: integer; Notes: FK → feedback_entries (CASCADE DELETE)
- author_id — Type: integer; Notes: FK → users (CASCADE DELETE)
- body — Type: text; Notes: Comment body (max 2000 chars via schema)
- created_at — Type: datetime; Notes: Auto-set on creation

## FeedbackReadState (`feedback_read_states`)

Per-user read marker for feedback thread activity. Used by the sidebar unread counter.

- id — Type: integer; Notes: Primary key
- entry_id — Type: integer; Notes: FK → feedback_entries (CASCADE DELETE), indexed
- user_id — Type: integer; Notes: FK → users (CASCADE DELETE), indexed
- last_read_at — Type: datetime; Notes: Last time this user opened or created activity in this thread

Unique constraint: `UNIQUE(entry_id, user_id)` — enforced at DB level (`uq_feedback_read_state`). Read state is private to each user and is never exposed for other users.

## Review (`reviews`)

One moderated product review per user.

- id — Type: integer; Notes: Primary key
- user_id — Type: integer; Notes: FK -> users (CASCADE DELETE), unique, indexed
- user_display_name — Type: string(150); Notes: Snapshot of the user's visible name, refreshed on creation and user edits
- target_language — Type: string(10); Notes: Learning-language snapshot, refreshed on creation and user edits from the active language or the user's compatibility field when no language is active; indexed
- rating — Type: integer; Notes: Required 1-5 star rating
- comment — Type: text; Notes: Optional review comment
- is_approved — Type: boolean; Notes: Admin moderation flag, default `false`, indexed
- created_at — Type: datetime; Notes: Auto-set on creation, indexed
- updated_at — Type: datetime; Notes: Auto-set on creation; updated when ORM updates the row

**Constraints and indexes:**

- `uq_reviews_user_id` - permits at most one review per user.
- `ck_reviews_rating_range` - enforces `rating >= 1 AND rating <= 5`.
- Indexes: `user_id`, `target_language`, `is_approved`, `created_at`.

**Business rules:**

- New reviews start as unapproved and must be approved by an admin before public display.
- Public visibility requires approval. The carousel additionally requires `rating >= 4` and a
  nonempty comment; the public aggregate includes all approved ratings, with or without comments.
  `reviews.instructions.md` owns publication and moderation behavior.
- Rating-only reviews are valid; `comment` may be null.
- Deleting a user cascades and deletes their review.

## ResourceNativeHelp (`resource_native_helps`)

Global cache for native-language study help and post-attempt comprehension explanations.

- id — Type: integer; Notes: Primary key
- resource_type — Type: string; Notes: `"grammar"`, `"phrasebook"`, `"vocabulary"`, `"reading_explanation"`, or `"listening_explanation"`
- resource_key — Type: string; Notes: Stable resource identifier, e.g. grammar topic slug
- target_language — Type: string; Notes: BCP-47 learning language for the source content
- native_language — Type: string; Notes: User native-language code used for the generated help
- source_hash — Type: string; Notes: SHA-256 hash of the source content used to generate `content`
- content — Type: JSONB; Notes: Generated native-language help JSON
- created_at — Type: datetime; Notes: Auto-set on creation
- updated_at — Type: datetime; Notes: Updated whenever stale cached help is regenerated

**Constraints and indexes:**

- `uq_resource_native_helps_resource_lang` enforces one cache row per `(resource_type, resource_key, target_language, native_language)`.
- Indexes: `resource_type`, `resource_key`, `target_language`, `native_language`, and composite `ix_resource_native_helps_lookup` on `(resource_type, target_language)`.

**Business rules:**

- Cache entries are shared by all users with the same native language and learning target language.
- If the static source content changes, the computed `source_hash` changes and the next request regenerates the cached help.
- Grammar native help keeps target-language example sentences unchanged while translating explanations, notes, traps, and glossary support into the user's native language.
- Phrasebook native help keeps target-language phrases unchanged while generating native-language usage tips, register notes, phrase notes, traps, and glossary support.
- Vocabulary native help keeps target-language words and example phrases unchanged while generating native-language study tips, word notes, traps, glossary support, and practice prompts.
- Comprehension explanations use `resource_key="{exercise_id}:{question_index}"`; content stores an
  explanation and literal evidence quote, never a learner's answer. The source hash covers passage,
  question, level and prompt-contract version. Access and lifecycle belong to `services.instructions.md`
  (Comprehension review help).

## Memory (`memories`)

Global user-specific context persisted by Lingu or manually by the user. Memories are shared across learning languages. `study_plan_id` is nullable creation provenance only and never scopes retrieval; deleting its study plan preserves the row through `SET NULL`.

- id — Type: integer; Notes: Primary key
- user_id — Type: integer; Notes: FK → users (CASCADE DELETE)
- study_plan_id — Type: integer (nullable); Notes: FK → study_plans (SET NULL), indexed provenance only
- content — Type: text; Notes: Memory text, max 200 chars enforced at service layer
- source — Type: varchar(10); Notes: `"chat"`, `"voice"`, or `"manual"`
- created_at — Type: datetime; Notes: Auto-set on creation
- Unique constraint: `uq_memories_user_content` on `(user_id, content)` for exact per-user deduplication

## LLMUsage (`llm_usage`)

Token-usage audit trail for persisted metered LLM calls.

- id — Type: integer; Notes: Primary key
- user_id — Type: integer; Notes: FK → users (CASCADE DELETE), indexed
- study_plan_id — Type: integer (nullable); Notes: FK → study_plans (SET NULL), indexed
- source — Type: varchar(20); Notes: Current writers use `"chat"` and `"conversation"`
- prompt_tokens — Type: integer (nullable); Notes: Input token count
- completion_tokens — Type: integer (nullable); Notes: Output token count
- total_tokens — Type: integer (nullable); Notes: Total tokens (may differ from prompt + completion for some providers)
- created_at — Type: datetime; Notes: Auto-set on creation

## LLM settings (`llm_settings`, migration 0068)

Singleton row (`id=1`): `provider`, `base_url`, `model`, `api_key`, `updated_at`, `updated_by`. Overrides env LLM config at startup (after migrations) and on admin save; deleting the row restores env. The API key is server-side only and is never returned by the API (masked as set/last4).

`llm_usage.model` (migration 0069, nullable) records the serving model for chat/conversation usage rows; pre-existing rows are null and reported as `unknown`. Lesson/exercise generation does not currently write usage rows.

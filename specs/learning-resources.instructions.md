---
description: "Language-independent contracts and authoring rules for learning resources, curriculum, progress and competencies, placement banks, and level-completion tests."
applyTo: "backend/app/data/**, backend/app/models/{resource_native_help,progress,competency}.py, backend/app/routers/{grammar,vocabulary,phrasebook,progress,assessment,curriculum}.py, backend/app/services/{resource_native_help,progress_service,assessment}.py, frontend/src/app/(app)/{grammar,vocabulary,phrasebook,progress,assessment,plan}/**, frontend/src/data/curriculum.ts"
---

# Learning Resources

## Purpose and source of truth

Grammar, Vocabulary, Phrasebook, curriculum, and assessment-bank content is defined in backend Python
dataclasses grouped by target language and CEFR level. The frontend retrieves these resources through
authenticated APIs; it does not contain the canonical datasets.

These contracts apply to every supported target language and any language added in the future.
Each language must provide A1-C2 curriculum, grammar, vocabulary, phrasebook, and placement-bank data.
The supported-code catalog and regional dispatch rules belong to `target-language.instructions.md`;
package registration and completeness requirements belong to `add-target-language.instructions.md`.
Unknown dispatcher input currently falls back to `en-GB` rather than returning an error; that fallback
must not substitute for a supported language's own resources.

Static resource APIs accept an explicit language query and do not require it to match the user's
active language or owned plans. Frontend resource pages normally send the active language, with
`en-GB` fallback.

This specification owns resource data and authoring, shared native help, progress/reward calculations,
and assessment content/evaluation boundaries. `study-plan.instructions.md` owns scheduling and plan
eligibility; `platform.instructions.md` owns the placement interaction; `multi-language.instructions.md`
owns client language recovery. Authoring rules describe content-review requirements, not guarantees
that runtime validation establishes linguistic quality.

### Content authoring rules

Reference explanations, vocabulary definitions and examples, phrase contexts, and placement questions
use the target language. Native-language explanations belong to the shared help system below.
Definitions explain meaning rather than repeat the headword. Content progresses from everyday
communication to extended discourse, register control, and specialist usage across A1-C2.

- Distinguish grammatical errors from valid contextual, regional, and register alternatives.
- Preserve participants, meaning, scope, and degree of certainty in reformulations.
- Give placement questions enough context for one accepted answer. Advanced items assess
  interpretation and inference as well as recognition of forms.
- Keep identifiers stable and resolve grammar, vocabulary, and unit references within the target
  language. Append phrases when extending existing categories because audio requests use indices.
- Use actual newlines in rendered explanations and keep pronunciation aids aligned with saved text.
- Structural tests check references and data shape; they do not establish linguistic accuracy or
  empirical CEFR calibration.

### Per-level coverage bounds

Every target-language package must meet these minimums independently at each CEFR level. The upper
values are editorial review thresholds: exceeding one requires reviewing scope and progression, not
automatically deleting useful content. These are internal product coverage criteria, not CEFR word
lists or evidence of pedagogical equivalence between languages. They use the observed per-level
minimums and maximums of the twelve established packages other than Dutch, including each regional
package separately; adding a language does not automatically recalculate or lower the bounds.

Count distinct curriculum units, distinct grammar topics assigned to the level, vocabulary entries
across its sets, phrase entries across its categories, and placement questions assigned to the level.
Vocabulary counts include multiword expressions; they are not counts of unique lemmas across A1-C2.
Repeated curriculum references do not count as additional topics or vocabulary entries. Categories,
sets, examples, translations, generated lessons and level-completion questions do not add to these
five counts. Do not duplicate entries merely to meet a minimum.

Ranges below follow the order **units / grammar topics / vocabulary entries / phrases / placement
questions**:

- A1: **8–8 / 14–30 / 190–383 / 47–88 / 20–35**.
- A2: **8–8 / 19–27 / 180–222 / 39–85 / 20–30**.
- B1: **8–8 / 19–31 / 102–239 / 36–77 / 20–30**.
- B2: **8–8 / 20–28 / 95–190 / 30–76 / 16–30**.
- C1: **8–8 / 21–26 / 75–203 / 30–68 / 14–30**.
- C2: **8–8 / 16–25 / 75–216 / 30–67 / 14–30**.

Audit all five counts per level when adding or materially expanding a package. Integrity tests enforce
the minimums; upper-threshold review remains editorial. Totals across levels cannot compensate for a
deficit at one level. Quantity supplements the authoring, progression and assessment requirements
below; it does not replace them or prescribe an identical syllabus for every language.

### Curriculum structure and progression

Each curriculum unit declares a stable ID, CEFR level, unit number, title, grammar and vocabulary
references, lesson types, competency checklist, default duration, and optional prerequisite unit.
The language package is the source of truth for topic placement, unit order, and resource counts.
Languages share the data contract and quality requirements, not an identical grammatical syllabus.

- Introduce prerequisites before requiring them in explanations, examples, or assessed production.
  Fundamental skills must appear in the guided curriculum, not only in the reference catalog.
- A final consolidation unit revisits grammar already introduced in earlier units; it must not be
  the first guided occurrence of a topic required by its review activities.
- Align a topic's reference level, first guided use, and placement questions. Later units can revisit
  earlier material for consolidation and broader contrasts.
- Describe competencies as observable learner abilities. Connect grammar and vocabulary to practical
  comprehension and production, with review of previously introduced material.
- Progress from everyday communication to independent interaction and then precise, extended discourse.
  Advanced content must develop interpretation, register, and control of meaning rather than merely
  introduce rare forms or longer terminology.
- Distinguish recognition from required production, particularly for literary, historical, or narrowly
  formal constructions. CEFR labels do not imply equivalence with a language-specific certification.
- Balance advanced textual analysis with practical interaction and production: negotiate conditions,
  repair misunderstandings, respond to humour, narrate experiences, mediate conflicting wishes, and
  adapt register to the interlocutor. Carry those tasks through competencies, reference examples and
  phrase contexts; naming a linguistic device is not a substitute for using or understanding it.

Units declare their lesson types and order in data. Actual allocation follows plan capacity and
rotation rules; a declaration does not guarantee a complete cycle in every unit. Persisted schedules
are retained. See `study-plan.instructions.md` for scheduling and lazy-generation rules.

### Regional varieties and writing systems

Resource lookup and references must preserve the selected target-language variety. A shared language
prefix does not make regional packages interchangeable, and editing one package must not mutate
another package's runtime content. Topic placement may differ between varieties.

- Use spelling, vocabulary, grammar, examples, and cultural contexts appropriate to the selected
  variety. Explain regional alternatives and register boundaries where they affect use.
- Treat script, spacing, fonts, and pronunciation aids as language capabilities supplied by metadata,
  not assumptions derived from one language. Learned-language frontend text uses `TargetLanguageText`.
- IPA and romanization are optional resource fields. When supplied, they must match the saved text and
  target variety, preserve relevant sound contrasts, and follow a consistent transcription convention.
  Do not copy another variety's pronunciation or use romanization as a replacement for target script.

See `target-language.instructions.md` for metadata and rendering conventions and
`add-target-language.instructions.md` for package integration requirements.

### Assessment content quality

Placement questions must have four distinct options and exactly one accepted option matching the
stored answer. Any grammar reference must resolve within the same target language. Questions should
cover the curriculum's levels and assessed skills, with enough context to disambiguate meaning and
register. Valid regional or conversational alternatives must not become distractors presented as
universally incorrect.

- Avoid giving away the answer through an explicit interpretation in the prompt or a near-verbatim
  match with one option. Supply the situation needed to infer the intended meaning instead.
- Use plausible distractors of comparable register and detail. Advanced alternatives should differ
  in a relevant condition, participant, implication, commitment, or degree of certainty, rather than
  rely predominantly on absurd claims or easily dismissed absolutes. Review answer-length clues too.
- Include contextual choices of replies, idioms and reformulations alongside textual interpretation.
  State the communicative goal clearly when several replies would otherwise be acceptable. Multiple
  choice measures recognition of an appropriate response, not demonstrated spontaneous production.

When authoring a bank, distribute correct-answer positions across each level/skill group to avoid
predictable keys. The frontend displays the saved option order. Content review must assess linguistic
accuracy and progression separately from structural integrity checks.

## Shared native-language help

Grammar, Vocabulary, and Phrasebook can generate additional help in the authenticated user's native
language. The client chooses target resource/language but cannot override native language.
Each native-help response includes the cache row's `native_language` alongside `native_help`, whether
the help was generated or reused. The client compares that code with the profile language captured
when requesting the help. A mismatch hides the content and offers an explicitly labelled page
reload to update the help language. After a generation failure, Retry repeats only the help request.
Results from an obsolete resource or language request are discarded.

Labels use the interface locale's `languages` catalog. Native explanations and notes use the
confirmed `native_language` as their `lang`, with automatic text direction. Examples, vocabulary
terms, and phrases in the study language keep their own target-language markup.

Generated help is cached globally in `resource_native_helps` by resource type/key, target language,
native language, and source-content hash. Changing hashed source data invalidates the cache.

Redis uses a 90-second generation lock. A request that finds another generator waits through short
database checks and returns cached content if it appears; otherwise it returns `503` asking the caller
to retry. LLM failures also return `503`.

The lock-acquisition path does not treat every false-like Redis result identically, so strict
single-generation behavior is not guaranteed under all Redis return/failure conditions.

## Grammar reference

Each `GrammarTopic` contains slug, title, CEFR level, free-form category, summary, explanation,
optional structure, rules, examples, common mistakes, and related slugs. Examples use target `text`
with optional translation and note.

Categories are language-specific strings, not a universal 14-value backend enum. Slugs and related
references are checked by data-integrity tests. Lesson grammar references are restricted to slugs
declared by the selected language curriculum, not one fixed global list.

- `GET /api/grammar`: authenticated, `60/minute`; returns all complete topics for the language.
- `GET /api/grammar/{slug}`: authenticated, `60/minute`; returns one topic or `404`.
- `POST /api/grammar/{slug}/native-help`: authenticated, `10/minute`; returns cached/generated help,
  `404` for unknown slug, or `503` when unavailable.

The index groups by CEFR level and searches title, summary, and category. Categories are derived from
returned data. Detail currently loads the full collection and locates the slug locally rather than
calling the single-topic endpoint.

Grammar and Phrasebook catalogue clients reject unsuccessful HTTP responses rather than returning
empty collections. Their pages and the Vocabulary index distinguish pending, failed, and successful
empty reads, and offer retry after failure. Catalogue loads resolve the current language context and
discard obsolete responses and completion callbacks on context changes or unmount. Read-only
catalogue requests use a bounded client wait independently of native-help generation.

Detail renders explanation, structure, rules, examples, mistakes, and related links. Example
translations returned by the API are not displayed. A1/A2 native help opens and generates on load;
B1-C2 generates when opened. Grammar pages do not provide TTS, flashcard creation, or automatic
current-slug chat context. Lesson `grammar_refs` provide the implemented cross-link.

The detail's Practice action adds the topic to the language-owned Grammar Practice library, requiring
the captured language and active plan. Generated five-question sessions, historical statistics,
independent admission quota, and completed-session voice continuation are owned by
`grammar-practice.instructions.md`; reference browsing and native help remain separate.

Native help automatically starts at most once per open resource context until it succeeds or fails.
Failure leaves a manual retry action instead of starting another automatic request. Help belongs to
its topic, target/native languages, and authentication session; replacing that context cancels and
invalidates pending help, including late errors and loading completion. A rejected provisional
language switch preserves the existing help or manual retry state when its context is unchanged.

## Vocabulary hub

A `VocabularySet` contains ID, CEFR level, topic, curriculum `unit_ref`, and entries. Each entry
contains target-language word, part of speech, target-language definition and example, plus optional
IPA and frequency rank. Set IDs need only be unique within one target language; size varies by
language.

- `GET /api/vocabulary`: authenticated, `60/minute`; returns complete sets and entries.
- `GET /api/vocabulary/level/{level}`: authenticated, `60/minute`; level is case-insensitive and an
  invalid level returns `400`.
- `GET /api/vocabulary/{set_id}`: authenticated, `60/minute`; returns one set or `404`.
- `POST /api/vocabulary/{set_id}/native-help`: authenticated, `10/minute`; uses the shared cache and
  returns `404`/`503` under the shared rules.

The index groups and filters by level and searches set topic or ID; it does not search inside words
or show deck coverage. Detail shows word, part of speech, IPA, frequency, definition, and example.

The available deck action adds the entire set through flashcard bulk creation. There is no per-entry
add control. The detail page captures its explicitly requested content language together with the
current plan ID; the set's requested language must match the persisted `target_language` returned by
`GET /api/study-plan/current`. Bulk creation requires both
captured values and rejects a mismatch with the server's active plan before insertion. A conflict
refreshes the language context and set for inspection; it never automatically resubmits the import.
Late set responses and add results are discarded after context changes. Browsing without a plan is
allowed, but adding requires one. Bulk creation deduplicates normalized words within the resolved
plan. The page sends an empty translation; the bulk endpoint translates only new cards that lack one,
using each word's definition/example and the profile's native language. Existing cards are never
backfilled or overwritten, including when they are untranslated. Supplied nonblank translations are
preserved. The complete translation batch must validate before any insertion; failure returns a
recoverable 503 without a partial import. After generation, user-then-language-then-plan locks protect
a fresh native-language and study-context check plus bulk insertion; cards created meanwhile are skipped
without changes. Lock contention returns recoverable 503 instead of waiting. Request and provider-size
limits, timeout and error codes are specified in `api-endpoints.instructions.md` (Flashcards).

Vocabulary native help begins collapsed and is generated on request. Progress treats an item as
covered only when its plan-owned flashcard has `repetitions > 0`.
The detail view binds help requests to the loaded set, target/native languages, authentication
session and view version. Context changes clear help and cancel its pending request. Late successes,
errors and completion callbacks are ignored, so an old request cannot replace the new help, expose
an obsolete error or clear the new request's loading state. Current-context failures allow retry.

## Phrasebook

Each category contains ID, CEFR level, situation, icon, and phrases. Phrases contain target-language
text, context, register (`formal`, `neutral`, or `informal`), optional unit reference, and optional
romanization. The current page does not display romanization when supplied.

- `GET /api/phrasebook`: authenticated, `60/minute`; returns all categories.
- `GET /api/phrasebook/level/{level}`: authenticated, `60/minute`; invalid level returns `400`.
- `GET /api/phrasebook/{category_id}`: authenticated, `60/minute`; unknown category returns `404`.
- `POST /api/phrasebook/{category_id}/native-help`: authenticated, `10/minute`; uses shared cache.
- `GET /api/phrasebook/audio/{category_id}/{phrase_index}`: authenticated, `30/minute`; returns
  cached audio with the adapter's MIME type (`audio/wav` or `audio/mpeg`), `404` for invalid
  category/index, or `503` without TTS. The `language` parameter defaults to `en-GB` and must be
  an exact supported target-language code; invalid values return `400` before catalog lookup,
  filesystem access, or synthesis.

Phrase audio is stored below `{AUDIO_STORAGE_PATH}/phrasebook/{iso}/`. OpenAI Realtime and Gemini
cache `.wav` using the synthesis identities defined in `speech-services.instructions.md`, including
the resolved voice and pronunciation instructions. Local TTS uses `.mp3` with a hash of language,
category, index, and text.
The endpoint uses the backend's configured default voice, not the browser preference.
Generation writes a temporary file and replaces atomically.
Responses use `Cache-Control: no-store`, and browser playback
bypasses its HTTP cache while retaining the backend disk cache. The endpoint passes the full target
language to TTS for pronunciation guidance with OpenAI or Gemini.

The page filters A1-C2, register, and target text. It searches phrase text but not context. Categories
display phrases directly rather than through expansion controls. Each phrase has explicit audio and
copy buttons; clicking text itself does not copy.

A1/A2 help panels begin open but generation still requires button action. B1-C2 begins closed. Help
belongs to its category, target/native languages, and authentication session. Context replacement
cancels pending help and discards its state even when category IDs are reused. A provisional language
switch that fails without changing context preserves existing help and errors. Phrasebook does not
create flashcards.

## Progress and competencies

Progress has daily rows per user, plan, and date with XP, lessons, exercises, streak, and skill JSON.
`UserCompetency` stores one row per user, plan, unit, and competency text.

The Progress screen shows current-plan XP, today's XP, the current streak, seven-day activity,
lesson count and lesson-exercise accuracy through the shared dashboard overview. Accuracy remains
unset before any lesson exercises. Daily history supplies a rolling 28-day XP chart and activity
calendar, including zero-XP practice and inactive gaps, using UTC dates. A reward guide explains
the existing sources, thresholds and daily limits with links to practice. It is guidance rather
than a per-source XP breakdown or a record of earned milestones. Competencies, vocabulary coverage
and recent skill performance remain separate from participation rewards.

### Activity and rewards

Activity days use UTC. Submitted Reading/Listening attempts count even with zero correct answers
or zero replay XP; conversations count after a distinct learner contribution receives a persisted
nonempty tutor response. Greetings, unanswered contributions, and planless conversations do not count.
Each first Grammar Practice answer also records activity in its saved plan, transactionally with
the answer, without XP, lesson/exercise counters, skills, or competencies. Abandonment preserves
that activity; identical retries do not add it.
The current streak is the latest stored streak only if its date is today or yesterday; otherwise it is
zero. New daily rows carry forward the previous row's skill snapshot before applying scored updates.
Daily rows also retain ordered scores per skill in `skill_updates`. Under the same plan lock and
transaction, a late write reconciles every later row's streak from consecutive activity dates and
replays each later day's own scores against its corrected predecessor, rounding each EMA update to
three decimals. Gaps reset streaks but do not discard skills; XP and daily counters stay on their
original dates. Same-day scores retain their persistence order. Legacy rows with null `skill_updates`
remain opaque skill checkpoints: their original score sequences are not inferred or backfilled.
Reconciliation preserves those checkpoints and uses them as the baseline for following tracked days.

Conversation activity uses the persisted assistant response's UTC completion date. Each eligible
response has a unique `reply_to_id` pointing to its learner message; both messages carry the actual
turn `modality` (`chat` or `voice`). Conversation origin is only descriptive. Counting follows these
associations rather than message order, including replies completed after a prompt's UTC day ends.
Unpaired legacy messages are not reconstructed or classified for rewards. Text continuation of voice
history counts only toward chat thresholds/caps and does not consume the voice reward.

Comprehension captures `completed_at` once on entry to submission. Its date is used for replay
eligibility, source key, ledger, and daily progress. Conversation rewards likewise pass the persisted
response date through all daily checks and writes. Database waits never recalculate the activity day.
Voice captures the response completion timestamp in the successful processing path before scheduling
the background transcript task, so task scheduling delays cannot move activity to another UTC day.

Base rewards are 20 XP for lesson completion, 5/1 for correct/incorrect lesson exercises, 2 per
flashcard review, and 10 per correct first-attempt Reading/Listening answer. Additional rewards:

- Voice: 20 XP after three distinct answered learner contributions in a conversation on a UTC day,
  once per conversation/day, at most 60 XP per plan/day. Lesson practice shares this reward.
- Text chat: 10 XP per block of five distinct answered contributions in a conversation/day, at most
  30 XP per plan/day across conversations. Whitespace and case differences do not make a new contribution.
- Reading/Listening replay: 5 XP per exercise/plan/UTC day when an attempt for that exercise in that
  plan exists on an earlier UTC day. Other replays give zero XP. All submitted attempts count as activity.
- Unit: 30 XP once per plan/unit, after all its persisted schedule slots have completed lesson rows.
  Future scheduled lessons must also be complete, not just already generated lessons.
- Level: 100 XP once per plan, after all scheduled teaching lessons and the level test are complete,
  independently of the test score. Current/legacy completion-test slots are excluded.
- Games: 5 XP for completion plus 2 per fully correct challenge: both steps in Error Detective,
  an accepted arrangement in Sentence Order, or a Vocabulary Pair with neither item involved in an
  incorrect attempt. The three games share a limit of 45 game XP per plan/UTC day. Remaining daily
  allowance can partially credit completion. Accepted answers count as activity even when there is
  no XP. Games do not update lesson/exercise completion counters, skills or competencies. Completion
  and rewards are transactional and retry-safe.

`progress_rewards.py` records additional awards in `progress_rewards`. A unique plan/kind/source key
and a PostgreSQL `FOR NO KEY UPDATE` plan-row lock protect repeat requests and daily limits without
conflicting with FK `KEY SHARE` locks held by concurrent inserts. Award and daily credit share
the caller's transaction. Comprehension attempt persistence shares that transaction. Existing totals
are preserved; no historical reward backfill is performed. A qualifying milestone submitted again
may receive its first award if its ledger key does not yet exist. Lesson completion checks both unit
and level milestones, including when the level test was recorded before the last teaching lesson.
Resubmitting an already-completed lesson checks the same milestones without repeating base lesson XP,
completion counters, competencies, or quota consumption, and preserves its original `completed_at`.
Any newly granted milestone uses the resubmission's UTC activity day; an already-awarded milestone
does not create new activity. All eligible milestone awards share the completion transaction and its
single captured activity date. Rewards describe participation and
completion, not linguistic mastery. Ownership comes from the persisted conversation/lesson/plan or
the validated comprehension attempt context, never from mutable client selection.

Exercise skill uses lesson type as its key. Updates apply `0.7 * previous + 0.3 * latest`; a new skill
starts at the latest score. Lesson completion applies the lesson's mean answered-exercise score, or
0.5 when none is available, to every competency in the unit. Mastery is `score >= 0.80`.

Mastery is distinct from finishing scheduled lessons. My Plan unit cards show the fraction of scheduled
lessons completed and use plan position and lesson completion for navigation, independently of mastery.
The current-unit, completion, and access rules are owned by `study-plan.instructions.md`.

- `GET /api/progress/summary`: authenticated, `60/minute`; summarizes the active plan, returns zeros
  without one, and exposes skill JSON from the latest daily row. Includes `today_xp` and seven
  chronological `activity_week` entries (`date`, `active`, `xp`), ending on the current UTC day.
- `GET /api/progress/history`: authenticated, `60/minute`; returns up to 90 recent daily rows.
- `GET /api/progress/competencies`: authenticated, `60/minute`; returns unit ID, average score,
  mastered count, and total count, or an empty list without a plan.

The Progress page combines summary, daily history, unit aggregates, plan, curriculum, vocabulary,
and flashcards. It waits for local language switching to finish and reconciles missing or invalidated
language context before loading these resources. Failed reconciliation and curriculum HTTP errors
show a retry action; an unsuccessful curriculum request is not treated as an empty collection.
These frontend guards do not make active-plan endpoints atomic across concurrent changes in other
tabs; their responses do not expose a shared context identity for verification.
Because the API does not return individual competency status, the page
presents the first `mastered_count` curriculum competencies as mastered and cannot identify the
actual mastered items. Unit bars use mastered count rather than average score.

Vocabulary coverage is calculated from reviewed plan-owned cards. Skill display uses the latest
daily skill JSON and may contain any lesson-type key, not only four fixed skills.

## Placement assessment bank

The placement bank contains target-language questions across A1-C2 and grammar, vocabulary, and
reading. Questions include ID, skill, difficulty, prompt, options, correct option, and optional
grammar slug.

- `GET /api/assessment/bank`: authenticated, `60/minute`; returns the bank including correct answers.
- `POST /api/assessment/evaluate`: authenticated, `60/minute`; evaluates submitted answer records.
- `POST /api/assessment/complete`: authenticated, `10/minute`; creates the selected-language plan.

After successful completion, the frontend invalidates and refreshes the shared language/plan summary.
A failed refresh does not undo plan creation or justify repeating its POST. Recovery and voice-offer
presentation follow `multi-language.instructions.md` and `platform.instructions.md`.

The client calculates each `correct` boolean. Evaluation trusts submitted question metadata and does
not retrieve the bank to verify selected options. The deterministic algorithm is described in
`platform.instructions.md`.

Legacy `/assessment/start`, `/submit`, and `/free-write` LLM endpoints remain available but are not
used by the current assessment page.

## Level-completion test

The level test unlocks when the learner reaches the plan's final position
(`progress_day >= duration_weeks × days_per_week − 1`) and no lesson from a passed day is still pending.
Skipped lessons keep the assessment locked until completed and remain reachable through
`/pending-lessons`. Unit competency is informational and does not gate the assessment; the test's own
recommendation handles reinforcement. A persisted result keeps the flow eligible so existing
submissions are never refused. Eligibility is enforced by the backend, not only by a frontend button.

- `GET /api/assessment/level-test/questions/{plan_id}`: authenticated, `5/minute`; gathers grammar
  and vocabulary identifiers from the plan language/level curriculum and asks the LLM for a test.
  The response identifies the plan's target language for displaying the questions, options and
  correct answers. Controls and feedback labels use the interface locale.
  Returns 403 before the final position or while a passed-day lesson is pending, unless a result is
  already persisted.
- `POST /api/assessment/level-test/submit`: authenticated, `10/minute`; evaluates submitted answer
  records and persists score/recommendation on the plan. Applies the same eligibility rule and returns
  403 before the final position or while a passed-day lesson is pending, unless a result is already
  persisted.
- `GET /api/assessment/level-test/result/{plan_id}`: authenticated, `60/minute`; returns a recorded
  result. It requires a persisted result and is not affected by eligibility.

The prompt requests 20 questions based on the studied grammar and vocabulary, with no required
distribution across skills. Generated JSON is not validated by a Pydantic question schema and correct
options are returned to the browser. Submit does not bind answers to a stored session, verify them
against generated questions, require exactly 20 answers, or prevent resubmission. After the eligibility
checks, an empty submission returns 422 without recording a result or awarding completion XP.

The score is the number of answers marked `correct` without `dont_know` divided by the total number
of submitted answers. Each question carries equal weight. The adaptive placement skill profile is
independent of this calculation. Recommendation thresholds are `advance` at 0.75 or above, `extend`
from 0.55 to below 0.75, and `repeat` below 0.55. For `extend`, the client names only tested skills
with less than 60% correct and gives a general recommendation if none fall below that threshold.

Recommendations are persisted, but current frontend actions only navigate to Assessment or Plan.
They do not automatically create a next-level plan, extend duration, focus weak units, or archive and
repeat a plan.

## Navigation

Grammar, Vocabulary, and Phrasebook appear in the Resources group on desktop and mobile. Progress
and Assessment remain learning pages. Middleware checks refresh-cookie presence and every resource
endpoint independently requires backend authentication.
Grammar Practice appears in the Practice group and is also reachable from grammar reference detail.

## Related specifications

- `platform.instructions.md` — onboarding and placement journey.
- `study-plan.instructions.md` — curriculum distribution and lesson lifecycle.
- `grammar-practice.instructions.md` — personal grammar library, saved practice, and voice continuation.
- `target-language.instructions.md` and `add-target-language.instructions.md` — language data rules.
- `speech-services.instructions.md` — phrase audio.
- `database-models.instructions.md` and `api-endpoints.instructions.md` — complete contracts.

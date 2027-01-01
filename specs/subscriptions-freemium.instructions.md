---
description: "Current-state specification for Stripe billing, optional RevenueCat entitlement synchronization, freemium access, paywalls, maintenance, and subscription administration."
applyTo: "backend/app/core/{config,deps}.py, backend/app/models/{user,billing_webhook,billing_checkout}.py, backend/app/services/{subscription_service,revenuecat_service,stripe_checkout_service,freemium_service,assessment_voice_trial,account_deletion_service}.py, backend/app/routers/{billing,revenuecat,freemium,config,admin,auth,conversation}.py, backend/app/schemas/revenuecat.py, frontend/src/store/{config,freemium,auth}.ts, frontend/src/components/billing/**, frontend/src/components/MaintenanceGate.tsx, frontend/src/app/(auth)/billing/**, frontend/src/app/(app)/{chat,conversation,listening,reading,lesson,settings,dashboard}/**, frontend/src/app/page.tsx, docker-compose*.yml, .env.example"
---

# Subscriptions and Freemium

## Purpose and runtime toggle

FreeLingo optionally combines Stripe subscriptions with limited freemium access. `STRIPE_ENABLED`
is the principal runtime switch, configured through backend `Settings` and the deployment environment.

`REVENUECAT_ENABLED` is configured through the same source and only applies when Stripe is enabled. When enabled,
RevenueCat is the authority for the shared Premium entitlement; Stripe still handles web Checkout,
Customer identities, and its Customer Portal. No store-specific subscription model is required for
access authorization. Both providers use the same global FreeLingo account identity.

With Stripe disabled:

- `is_subscribed()` grants full feature access regardless of stored status;
- the billing router is not registered;
- freemium checks and usage recording are bypassed;
- pricing, billing, subscription status, and subscription filters are hidden in the frontend;
- quota administration remains available.

With Stripe enabled, only `active` and `trialing` statuses provide unlimited subscription access.
Other statuses can still use an active freemium trial or available feature quota.

## Persisted subscription state

Subscription fields are global user settings:

- `stripe_customer_id` and `stripe_subscription_id`;
- `subscription_status`;
- `subscription_provider` (`apple`, `android`, `stripe`, or null), for display only;
- `subscription_ends_at`;
- `cancel_at_period_end`;
- `revenuecat_synced_at`, nullable until the first verified RevenueCat synchronization;
- `trial_used` for the Stripe card trial;
- `freemium_trial_ends_at` and `freemium_trial_used`;
- `assessment_voice_trial_used`.

Recognized Stripe states are `none`, `trialing`, `active`, `past_due`, `canceled`, `incomplete`,
`incomplete_expired`, `unpaid`, and `paused`. Database constraints do not enforce this set.

`subscription_ends_at` and `cancel_at_period_end` are presentation and lifecycle data; access remains
active while the persisted status is `active` or `trialing`. In Stripe-only mode, revocation depends on
synchronized Stripe status. In RevenueCat mode, the last confirmed snapshot remains authoritative
until a successful reconciliation changes it. A cached period end passing does not revoke access:
Stripe renewal notifications can arrive after RevenueCat has extended the entitlement. Provider
failures neither revoke confirmed Premium nor grant it to an unsubscribed account. Access checks,
public profiles, and admin reporting use the same persisted status. A null expiration in a verified
RevenueCat entitlement represents lifetime access.
Administrators do not bypass subscription policy, although they do bypass maintenance mode.

The provider describes the recurring subscription associated with the last confirmed Premium
snapshot. A valid reconciliation updates it even when the status stays `active`. It can be null
for an existing subscriber until the next successful reconciliation. Provider information never
affects access, quotas, purchase eligibility, account deletion, or the choice of management portal.
Stripe identifiers can outlive a subscription and do not establish its provider.

## Configuration

Backend `Settings` in `backend/app/core/config.py` defines these variables; environment overrides
select deployment values. `.env.example` and `docker-compose*.yml` document their deployment wiring.
Stripe configuration includes:

- `STRIPE_SECRET_KEY` and `STRIPE_WEBHOOK_SECRET`;
- `STRIPE_PRICE_MONTHLY` and `STRIPE_PRICE_YEARLY` for provider Price IDs;
- `STRIPE_TRIAL_DAYS` for card-trial duration in days;
- `STRIPE_BASE_URL` for checkout and portal returns;
- `PRICE_MONTHLY` and `PRICE_YEARLY` for current display prices, and
  `TOTAL_PRICE_MONTHLY` and `TOTAL_PRICE_YEARLY` for original display prices.

The public config endpoint exposes presentation-safe toggles, trial length, display prices, TTS
metadata, and maintenance state. It never exposes Stripe secrets or Price IDs.

The application does not perform a complete startup validation of Stripe configuration. Checkout
returns `503` when the selected Price ID is absent.

RevenueCat configuration, required only when both billing flags are enabled:

- `REVENUECAT_API_KEY`: backend-only secret key for API v1 customer reads;
- `REVENUECAT_WEBHOOK_AUTHORIZATION`: exact, high-entropy Authorization header configured at RevenueCat;
- `REVENUECAT_ENTITLEMENT_ID`: configured entitlement identifier;
- `REVENUECAT_ENVIRONMENT`: selected provider environment, `PRODUCTION` or `SANDBOX`;
- `REVENUECAT_SANDBOX_USER_IDS`: optional JSON array of positive integer FreeLingo account IDs
  for [App Review and TestFlight](#apple-sandbox-accounts-in-production), default `[]`;
- `REVENUECAT_STRIPE_PUBLIC_API_KEY`: optional RevenueCat Stripe-app public key for explicit receipt imports.

Startup rejects missing required RevenueCat values. Keys and webhook credentials are never returned
by public configuration. Production and sandbox deployments use separate RevenueCat projects to keep
API v1's aggregated customer entitlements isolated.

## Access policies

The consuming-feature dependency follows:

1. Stripe disabled: allow.
2. Status `active` or `trialing`: allow.
3. Active no-card freemium trial: allow.
4. Remaining feature quota: allow.
5. Otherwise: HTTP `402`.

The read-only variant follows the same first three steps but allows an exhausted quota when that
feature's configured limit is greater than zero. A zero limit means Premium-only and blocks read-only
access too.

Redis failure while checking freemium access fails closed with HTTP `402` and
`reason=freemium_unavailable`. A normal exhausted quota returns `reason=freemium_exhausted`, feature,
remaining, and limit. Unavailability is not evidence of exhaustion or a Premium-only feature:
clients show a localized retryable error rather than an upgrade offer based on that response.
The HTTP/WebSocket error envelopes, including voice's compatibility fields, are defined in
`api-endpoints.instructions.md`.

Currently gated operations are:

- sending a chat message;
- completing a lesson;
- generating and submitting Listening attempts;
- generating and submitting Reading attempts;
- creating new Error Detective, Sentence Order, or Vocabulary Pairs games (durable reservation policy below);
- generating new Grammar Practice sessions (independent durable reservation policy below);
- starting a Situations role-play (weekly feature allowance plus ordinary voice access);
- voice-conversation warmup and WebSocket connection.

Read-only policy protects chat history, Listening next/audio/history, and Reading next/history.

Profile, Settings, assessment, plan generation, lesson viewing and answers, flashcards, progress,
grammar, vocabulary, phrasebook, direct TTS/STT, and manual memory management are not subscription
gated. Memory management is also not blocked by maintenance mode.
Grammar Practice library reads/additions and saved-session reads/answers are also ungated; only new
session generation consumes its allowance.

## Stripe Checkout

`POST /api/billing/checkout`:

- requires authentication and accepts `monthly` or `yearly`;
- reconciles the account with RevenueCat first when enabled; provider failure returns `503`;
- rejects an already-subscribed account with `409 subscription_already_active`;
- rate limit: `60/minute`;
- selects the configured server-side Price ID;
- creates and persists a Stripe Customer when absent, using a durable customer-creation request and key;
- creates a subscription Checkout Session with promotion codes enabled and a one-hour expiry;
- records `user_id` in session and subscription metadata;
- includes a Stripe trial only when configured days are positive and `trial_used` is false;
- returns checkout success and cancellation to `STRIPE_BASE_URL`;
- returns the Stripe-hosted URL; an existing recoverable Stripe subscription returns a Customer Portal
  URL instead of opening another purchase.

`stripe_checkout_service.py` serializes creation on the user row and persists one `billing_checkouts`
reservation per user before contacting Checkout. The reservation freezes the complete session request
and its UUID idempotency key. Workers reacquire the user lock and reload the reservation after a commit.
When the account has no Stripe Customer, a preliminary reservation freezes the Customer's email, name,
and identity metadata before the first provider call. Retries reuse those original parameters even if
the profile changes. The Customer key is namespaced separately from session keys. The Customer ID and
deletion of that preliminary reservation commit together before subsequent provider operations; the
normal session reservation is then prepared using the persisted Customer. Existing session reservations
remain compatible without Customer request data.
The same price reuses the open session; changing prices expires it before creating a replacement.
Completed sessions are checked against their current Stripe Subscription, including before webhooks
arrive. Sessions opened before reservations existed are expired before a new reservation is created.
If payment races expiration, the request fails without issuing another session.

When a session ID is unknown, recovery first paginates the customer's sessions and matches the
reservation metadata. It does not filter by a locally inferred creation time because provider clocks
can differ. A recovered session is retrieved for its current state. If no match exists and the
reservation remains unexpired, creation retries the persisted key and parameters, then retrieves
current state rather than trusting a replayed creation response. Stripe requires at least 30 minutes
until expiry for a newly created session: its definitive `expires_at` validation rejection permits
renewing a reservation with no discovered result. Other validation errors, in-flight requests, timeouts,
and server errors do not authorize replacement. Once the reservation deadline passes, the old key is
never resubmitted because Stripe may have pruned it. Provider errors return `503` and preserve the
committed reservation; failed discovery also fails closed.

Before returning an open Checkout or reserving a new one, the service checks the customer's Stripe
subscriptions with pagination. `active`/`trialing` subscriptions block another purchase with `409`.
An open session can resume its own `incomplete` subscription's initial payment; any other incomplete
subscription, or a completed session with a still-incomplete payment, returns
`409 subscription_payment_pending`. `past_due`, `unpaid`, and `paused` route to
Customer Portal. Terminal `canceled`/`incomplete_expired` subscriptions permit a new purchase. These
checks decide billing navigation, not Premium access: in RevenueCat mode only RevenueCat updates
the entitlement snapshot. Verified historical Stripe trial usage suppresses a second card trial.

`POST /api/billing/portal` requires authentication and has a `60/minute` limit. In RevenueCat mode it
first reads the customer's HTTPS `management_url`, allowing the existing web button to manage the
subscription where it was purchased. Without a provider management URL, it requires a stored Stripe
Customer ID and returns a Stripe Customer Portal URL with Settings as the return target. It does not
require a currently active subscription. If RevenueCat fails or returns invalid data or an unsafe URL,
the endpoint falls back to the authenticated user's stored Stripe Customer ID; without one it returns
`503`. A successful RevenueCat read with no management URL and no Stripe Customer ID returns `400`.
Stripe portal creation uses the asynchronous SDK; Stripe failures return a sanitized `503` without
changing the stored billing identity or access snapshot.

## Stripe webhook

`POST /api/billing/webhook` is public at the network layer, limited to `200/minute`, and verifies the
Stripe signature over the raw body before processing. Invalid payload or signature returns `400`.
Processing failure rolls back and returns `500` so Stripe can retry. Unsupported events return 200.

Handled events:

The state mutations below apply in Stripe-only mode. With RevenueCat enabled, Stripe notifications
only retain billing identifiers and the verified Stripe trial-used flag; they never overwrite shared
subscription status, provider, expiration, cancellation state, or activation quotas. In Stripe-only
mode a verified `active` or `trialing` Subscription sets `stripe`; other recognized states clear
the provider. A missing or unrecognized Stripe status preserves it. Both synchronization paths
lock the user row before modifying billing data.

- `checkout.session.completed`: finds the user by Customer or metadata and retrieves the current
  Stripe Subscription before applying identifiers/status/period/scheduled cancellation. Late sessions
  cannot rebind an account from a different persisted Customer or replace a current non-terminal
  subscription. Verified current or historical trial usage marks the card trial as used.
- `customer.subscription.updated`: binds a missing current subscription ID, ignores a different
  known subscription as stale, and retrieves the current Subscription rather than applying the event
  snapshot. Unknown provider statuses preserve the prior status.
- `customer.subscription.deleted`: ignores stale subscriptions and reconciles the current Subscription;
  a confirmed canceled status clears scheduled cancellation.
- `invoice.payment_failed`: accepts both historical and current Stripe invoice subscription shapes,
  ignores stale subscription IDs and one-off invoices, and reconciles the current Subscription. An old
  invoice failure cannot overwrite a subsequent payment recovery.

Stripe event IDs are persisted in `stripe_webhook_receipts` and commit atomically with account changes.
Duplicates do not repeat provider reads or reset quotas; failed processing rolls back the receipt so
delivery remains retryable. Provider reads happen under the user lock, avoiding stale event snapshots
and concurrent overwrites. Default activation quotas apply only on a non-Premium to Premium transition,
including a subscription update received before Checkout completion.

## RevenueCat synchronization

The canonical App User ID is `str(users.id)`. Stripe Checkout Session and Subscription metadata both
contain it as `user_id`; RevenueCat's Stripe integration reads that metadata field. Clients must use
the same authenticated account identity, not an email address or Stripe Customer ID. Anonymous aliases
are only useful when RevenueCat associates them with a known canonical ID.

### Customer profile attributes

When both billing flags are enabled, the backend publishes profile attributes using
`POST /v1/subscribers/{app_user_id}/attributes` and the backend-only `REVENUECAT_API_KEY`:

- `$displayName`: the persisted FreeLingo display name;
- `$email`: the persisted email, or an empty string to clear a previously stored email;
- `native_language`: the persisted native-language code;
- `country_estimate`: an ISO country code inferred by a fixed language-to-country convention;
- `country_estimate_source`: `native_language` when a mapping exists, otherwise empty.

The country estimate is reporting metadata, not verified residence, billing country, or RevenueCat's
built-in Country field. The convention is `en → GB`, `es → ES`, `fr → FR`, `pt → PT`, `de → DE`,
`it → IT`, `ru → RU`, `nl → NL`, `pl → PL`, `ro → RO`, `tr → TR`, `sv → SE`, `da → DK`, `fi → FI`,
and `hr → HR`. Unknown languages clear the estimate and its source instead of inventing a fallback.
RevenueCat's built-in Country is determined separately from transaction data or last-seen IP country.

Attributes are sent during Checkout's RevenueCat reconciliation, explicit self/admin synchronization,
and after successfully saving name, email, or native language through the profile endpoint. An admin
display-name update also sends the target user's current attributes. Existing users can be populated
through explicit synchronization. Profile reads, ordinary learning requests, and webhooks do not send
attributes. The helper reloads the persisted profile under the user-row lock and sends `updated_at_ms`
with each value so older provider writes cannot overwrite newer timestamped attributes.

Attribute requests have a three-second total deadline. Provider/configuration failures emit a sanitized
warning and do not roll back a saved profile, block Checkout, or change subscription access. A later
eligible action retries the current values; there is no background attribute retry job. Attribute
response bodies are not used as entitlement snapshots. These metadata fields never authorize access.

### Apple Sandbox accounts in production

With `REVENUECAT_ENVIRONMENT=PRODUCTION`, accounts listed in `REVENUECAT_SANDBOX_USER_IDS` use
Apple Sandbox exclusively for Premium reconciliation. All other accounts retain production rules.
The list has no effect in a `SANDBOX` deployment.

For a listed account, a present Premium entitlement must reference a subscription with
`is_sandbox: true` and `store: "app_store"` in the RevenueCat V1 customer response. Production
purchases, Test Store, other stores, missing store information, and non-subscription purchases
cannot satisfy this check. The same rule applies to webhooks, self-service and admin sync, and
the reconciliation that precedes web Checkout.

Use dedicated accounts without real subscriptions. Listing an ID leaves Stripe Checkout available.
Before removing an ID, verify that Sandbox Premium has been cleared. Removing the ID alone leaves
the persisted access state unchanged and subsequent Sandbox expiration events are ignored.

### Entitlement reconciliation

`POST /api/billing/revenuecat/webhook` verifies the configured Authorization header using a constant-time
comparison before parsing API v1 events. Dashboard `TEST` events and unknown or deleted accounts
are acknowledged without changing access. Additional fields and new event types are accepted.

The handler resolves canonical IDs from the current ID, original ID, aliases, both sides of transfers,
and redemption identities. It filters each ID independently. An explicit event environment must
match the account's environment. For Apple Sandbox accounts in production, an explicit `store` must
also be `APP_STORE`. Events such as transfers can omit these fields. If no IDs qualify, the handler
acknowledges the event without a provider read.

The handler locks qualifying accounts in ascending ID order and retrieves
`GET /v1/subscribers/{app_user_id}` for each existing account. Only the verified customer response
determines access. All selected accounts reconcile atomically, including on transfers.

The configured entitlement determines the shared snapshot:

- absent entitlement: `none`;
- unexpired entitlement: `active`, or `trialing` for a trial period;
- expired entitlement: `canceled`, including expirations with a historical billing issue;
- cancellation detection sets `cancel_at_period_end` without revoking unexpired access;
- grace-period expiry extends the access deadline; a billing issue alone does not revoke access;
- a matched purchase must satisfy the account's environment and store rules; mismatched or malformed
  snapshots fail without overwriting local access;
- a snapshot older than `revenuecat_synced_at` cannot overwrite a newer one.

For a current, time-limited entitlement, the provider comes from
`subscriber.subscriptions[entitlement.product_identifier].store` in the verified
[RevenueCat v1 customer response](https://www.revenuecat.com/docs/api-v1/customer-info-model):
`app_store` maps to `apple`, `play_store` to `android`, and `stripe` to `stripe`.
Trials, grace periods and scheduled
cancellation retain the provider while the subscription remains current. Absent or expired
entitlements, lifetime access, non-subscription purchases and missing or unknown stores yield null.
Failed or rejected snapshots preserve the previous provider, including Apple Sandbox store mismatches.

An expired entitlement with `billing_issues_detected_at` does not establish that the store subscription
is recoverable. The UI offers subscription plans for the canceled state; Checkout verifies live Stripe
billing state and routes recoverable subscriptions to the portal instead of creating duplicate charges.

The event receipt, account snapshot, and activation quotas commit in one database transaction.
Duplicate event IDs are acknowledged without repeating provider reads or resetting quotas. Failed
requests roll back the receipt and account changes and return `503`, permitting delivery retries.
Quota defaults are applied only when the persisted state transitions from non-Premium to Premium.
Requests to RevenueCat have a ten-second overall deadline; webhook reconciliation has a 45-second
processing deadline. Raw provider payloads and credentials are not logged or persisted.

`POST /api/billing/sync` reconciles only the authenticated account, deriving its ID from the session.
`POST /api/billing/revenuecat/sync/{user_id}` is administrator-only and accepts `{import_stripe: false}`
for reconciliation or `{import_stripe: true}` to first submit the user's persisted Stripe Subscription
ID to RevenueCat's receipt-import API. It cannot import a caller-supplied subscription ID. An import
requires the RevenueCat Stripe-app public key. Provider-side imports cannot be undone by a local
database rollback; retrying the same receipt is safe. Both endpoints return the persisted status,
provider, expiration, and scheduled-cancellation flag and are limited to `10/minute`.

These endpoints recover missed notifications and support explicit post-purchase reconciliation. There
is no periodic reconciliation job or RevenueCat SDK in the web frontend. Ordinary protected requests
use local state and do not depend on a live RevenueCat read. Revocation requires a successful webhook
reconciliation or explicit sync confirming an absent or expired entitlement, including any grace
period. If notifications are lost, the last confirmed state remains in effect until reconciliation;
operators must recover failed deliveries or use the sync endpoints. Existing Stripe state is preserved
until the first successful synchronization, so enabling the flag is not a substitute for importing and
reconciling existing subscribers.

### Purchase eligibility

After committing RevenueCat reconciliation, `POST /api/billing/sync` checks whether the authenticated
account can start a new purchase. Confirmed Premium (`active` or `trialing`) blocks purchase with
`subscription_already_active` and skips Stripe. Otherwise, the backend pages through the linked Stripe
Customer's subscriptions across all statuses. If only a Stripe Subscription ID is stored, it retrieves
that subscription directly.

The check shares Checkout's subscription rules and returns the first blocking reason:

- `canceled` and `incomplete_expired` are skipped.
- `incomplete` blocks a new purchase with `subscription_payment_pending`.
- `past_due`, `unpaid`, and `paused` block with `subscription_payment_recovery`.
- All other Stripe subscription states, including `active` and `trialing`, block with
  `subscription_already_active`.

If Premium is inactive and no Stripe subscription blocks the purchase, `purchase_allowed` is true.
This includes accounts without a linked Stripe identity. The check
creates no Checkout or portal session and leaves trial eligibility and Premium access unchanged.
The result reflects subscription state at the time of the check. It does not reserve a purchase or
check for open Checkout sessions without a subscription. Clients must recheck before charging and
retry failed verification before starting a purchase.
The [billing endpoints](api-endpoints.instructions.md) define the response and failure codes.

## RevenueCat configuration and operation

1. Keep `REVENUECAT_ENABLED=false` while configuring the provider project. Connect the existing Stripe
   account to RevenueCat and attach the monthly/yearly Stripe products to the configured entitlement.
2. Add Stripe's RevenueCat webhook destination alongside FreeLingo's existing Stripe webhook. Enable
   tracking new purchases from server-to-server notifications and select the metadata detection method
   with field key `user_id`. Select only RevenueCat's documented Stripe events: `customer.subscription.created`,
   `customer.subscription.updated`, `customer.subscription.deleted`, `checkout.session.completed`,
   `charge.refunded`, and `invoice.updated`.
3. Import existing Stripe subscriptions using RevenueCat's receipt-import API with the same App User ID
   and each persisted `stripe_subscription_id`. Verify product-to-entitlement mappings and account IDs
   before switching access authority. Connecting Stripe alone does not backfill every subscription.
4. Configure the backend values from `.env.example`. Set up a RevenueCat webhook for all relevant apps
   in the project at `https://<public-host>/api/billing/revenuecat/webhook`, using the exact configured
   Authorization header and the deployment environment. When using Apple Sandbox accounts in
   production, enable both `PRODUCTION` and `SANDBOX` deliveries on the production webhook and keep
   `REVENUECAT_ENVIRONMENT=PRODUCTION`. Coordinate delivery with enabling the backend flag; the route
   exists only when both billing flags are enabled.
5. Enable `REVENUECAT_ENABLED` and reconcile existing users through the administrator sync endpoint.
   The optional `import_stripe` mode supports explicit import repairs after activation. Check delivery
   results in RevenueCat and retry failed events or use reconciliation when its delivery retries are
   exhausted. Live purchase, renewal, cancellation, refund, and expiration checks belong to the deployment.

Disabling RevenueCat stops its synchronization and restores Stripe-only event handling. It does not
reconstruct Stripe access from a potentially cross-platform snapshot: reconcile existing accounts with
Stripe before relying on that rollback. `STRIPE_ENABLED=false` retains its independent bypass behavior.

Provider references:

- [Stripe renewal webhooks and backend access](https://www.revenuecat.com/docs/web/integrations/stripe#renewal-webhooks-and-access-on-your-backend).
- [External Stripe purchases](https://www.revenuecat.com/docs/web/integrations/stripe/track-external-purchases).
- [Stripe server notifications and metadata identity](https://www.revenuecat.com/docs/platform-resources/server-notifications/stripe-server-notifications).
- [Webhooks and customer reconciliation](https://www.revenuecat.com/docs/integrations/webhooks).

## Stripe card trial

Checkout includes `STRIPE_TRIAL_DAYS` only when the configured value is positive and `trial_used` is
false. Abandoning checkout does not consume the right. Verified Stripe snapshots with `trialing` status
or a non-null `trial_start` mark the trial as used, including when notification arrives after conversion
to a paid subscription. Administrative access overrides do not mark it.

Landing pricing, dashboard, paywall, shared plan buttons, and onboarding advertise a Stripe trial only
with a positive integer duration and known eligibility. An authenticated profile lookup failure or missing
`trial_used` leaves eligibility unknown, not unused: these surfaces require `trial_used === false`.
Store-based eligibility also waits for loaded configuration. Missing configured days default to zero.
The dashboard and Settings show detailed terms alongside the plan choices. An eligible card trial
starts on subscription, independently of any remaining no-card trial days. The terms state its
duration, the card requirement, and when charging starts. When the account is known to be
ineligible, the terms explain immediate payment and renewal. Unknown eligibility uses neutral
payment and cancellation copy, including on the anonymous landing when closed registration
requires logging in with an existing account.

“Two months free” is shown only when finite positive configured prices represent whole cents and
the yearly amount is exactly ten monthly amounts. Other annual prices retain their plan CTA without
that savings claim. Across the landing, Settings, onboarding and paywalls, “best value” requires an
annual price strictly below twelve monthly payments. These comparisons use the installation's
configured display prices and do not change Stripe pricing or trial eligibility.

The Stripe card trial and the freemium no-card trial are independent. A Stripe `trialing` status has
subscription precedence and does not consume freemium counters.

## Freemium trial

When Stripe and `FREEMIUM_TRIAL_ENABLED` are active, eligible registration creates a no-card trial
ending after `FREEMIUM_TRIAL_DAYS` and marks it granted. Eligible older or admin-created users can
receive it best-effort when their profile is first loaded.
Changing the configured duration affects new grants, not already-persisted trial expirations.
If that optional write fails, the profile endpoint rolls back the transaction and reloads the
persisted user before responding. A later profile read can retry the ungranted trial. Database
failures that also prevent reloading the user still fail the request.

Trial activity depends on the runtime toggle and a future UTC expiration. `freemium_trial_used`
prevents regranting but is not the active-state check. Disabling the toggle suspends an existing
trial; re-enabling it restores access only if its stored expiry remains in the future.
The database stores this expiration as naive UTC. Profile responses (`freemium_trial_ends_at`) and
freemium status (`trial_ends_at`) serialize it with an explicit UTC offset so browsers evaluate the
same instant regardless of their local time zone. An absent expiration remains `null`.

Freemium trial access bypasses feature counters but not global token or voice conversation limits.

## Freemium quotas

Backend `Settings`, both Compose files, and `.env.example` share the configured defaults; their values
belong to those configuration files. Explicit environment overrides take precedence.
Each variable controls the following unit and period:

- Chat: successful messages per UTC day, configured by `FREEMIUM_CHAT_DAILY_MESSAGES`.
- Lessons: successful completions per UTC day, configured by `FREEMIUM_LESSONS_DAILY`.
- Listening: successful attempts per ISO week, configured by `FREEMIUM_LISTENING_WEEKLY`.
- Reading: successful attempts per ISO week, configured by `FREEMIUM_READING_WEEKLY`.
- Voice: elapsed conversation minutes per ISO week, stored as seconds, configured by `FREEMIUM_VOICE_WEEKLY_MINUTES`.
- Games: new games per UTC day, configured by `FREEMIUM_GAMES_DAILY`.
- Grammar Practice: new sessions per UTC day, configured by `FREEMIUM_GRAMMAR_PRACTICE_DAILY`.
- Situations: successful role-play starts per ISO week, configured by `FREEMIUM_SITUATIONS_WEEKLY`.

Freemium counters are global per user, not per learning language. Zero means blocked for that feature.
Daily keys expire at the next UTC midnight; weekly keys expire at the next Monday UTC.

Usage is recorded after successful work:

- Chat after completed response and persistence.
- Lessons after atomic completion/progress/competency commit.
- Listening and Reading after persisted attempts, including replay.
- Voice from elapsed session seconds during cleanup when freemium quota was the effective access path.
- Situations once per normal successful session admission; loading the catalog does not count.

Already-completed lesson retries return before quota checking or consumption. Generating or loading a
Listening/Reading exercise does not consume quota.

Counter increment plus TTL assignment is atomic through Lua. Availability checking and later usage
recording are separate operations, so concurrent requests can be admitted from the same remaining
balance. Usage recording is best-effort and does not roll back completed product work when Redis
fails.

Games uses a separate durable PostgreSQL admission contract: under a user-row lock, generation
reserves availability and successful validated content consumes it in the same transaction. Failure
releases the slot; expired reservations do not count. The creation UTC day owns consumption. Consumed
admissions survive plan deletion. Subscription/trial/Stripe-disabled bypass rules remain the same.
Session reads, answers and abandonment require ownership but no additional quota, so admitted games
remain playable after exhaustion or subscription expiry. Games creation is maintenance-gated;
saved games remain accessible. `GET /api/freemium/status` includes `games_remaining` and `games_limit`.

Grammar Practice uses its own PostgreSQL request/admission records and daily allowance, independent
of Games. A user-row lock protects reservation; only publication of five validated, semantically
reviewed challenges consumes it, while failure releases it. Unexpired reservations count against
availability. The admission UTC day owns consumption, and records survive plan/language deletion.
Premium, active trial, and Stripe-disabled deployments bypass this free allowance. Maintenance
blocks new generation; saved reads, resumption, answers, and abandonment remain quota-free.
`GET /api/freemium/status` includes `grammar_practice_remaining` and `grammar_practice_limit`.
Voice continuation from a completed session still requires normal voice access and voice quota.
See `grammar-practice.instructions.md`.

Situations uses an independent global weekly Redis counter. Premium, active no-card trials, and
Stripe-disabled deployments bypass this feature allowance; zero blocks new free starts. The counter
resets on Monday at 00:00 UTC under the shared weekly-key policy. The backend validates the canonical
scenario and owned active plan before consuming quota. Its allowance does not replace voice access,
freemium voice seconds, or general session/minute/token limits, and cannot use the post-assessment demo.
Admission means the conversation has been persisted, the pipeline constructed, and the server's
`situation_started` send completed successfully. Usage is then recorded before `pipeline.run`.
Catalog reads and voice warmup do not consume starts. Failures before admission, including a failed
startup send, do not record a Situations start; subsequent greeting, LLM, or speech-provider failures
still count. A successful server send guarantees neither client receipt nor first audio.
Recording follows the existing separate
check/increment and best-effort Redis policy, without cross-retry deduplication or strict concurrent
admission guarantees; recording failure does not cancel the admitted session. The Redis key is
`freemium:situations:{user_id}:{ISO-year}-W{ISO-week}`, with usage assigned at recording time.
General voice session accounting retains its earlier authorization boundary and can therefore
consume a general session before conversation persistence.
`GET /api/freemium/status` includes `situations_remaining` and `situations_limit`, measured in starts.
Catalog and context behavior belong to `situations.instructions.md`.

`GET /api/freemium/status` requires authentication, is limited to `60/minute`, and returns trial
state plus remaining and configured limits for all eight features. The route exists when Stripe is
disabled, although the policy is inactive and the frontend normally does not request it.

## General quotas and subscription activation

General conversation and LLM quotas apply independently of freemium. The effective limits are
persisted on each user; defaults come from backend `Settings` and environment overrides:

- `conversation_weekly_sessions`: weekly sessions, initialized from `DEFAULT_CONVERSATION_WEEKLY_SESSIONS`;
- `conversation_daily_minutes` and `conversation_weekly_minutes`: daily and weekly minutes,
  initialized from `DEFAULT_CONVERSATION_DAILY_MINUTES` and `DEFAULT_CONVERSATION_WEEKLY_MINUTES`
  (defaults: 30 minutes per UTC day and 60 per ISO week, starting Monday at 00:00 UTC).
  Admission uses remaining seconds from recorded usage, even when less than a minute remains;
- `monthly_tokens_limit`: monthly tokens, initialized from `DEFAULT_MONTHLY_TOKENS_LIMIT`;
- `conversation_max_duration`: maximum conversation seconds, initialized from `DEFAULT_CONVERSATION_MAX_DURATION`;
- `conversation_inactivity_timeout`: inactivity seconds, initialized from `DEFAULT_CONVERSATION_INACTIVITY_TIMEOUT`.

Zero means unlimited for weekly sessions, daily/weekly minutes, and monthly tokens. Maximum duration
and inactivity are bounded settings instead: configuration and profile updates accept 900 or 1800
seconds for maximum duration, and 60, 180, or 300 seconds for inactivity. Zero is not an unlimited
option for these settings. Verified checkout activation resets quotas and timeouts from configured
defaults. Administrators may override them regardless of Stripe state.

## Post-assessment voice demo

The one-time voice demo is available only with Stripe enabled to an unsubscribed user whose durable
demo right is unused. Its Redis credential lasts 24 hours and can be regenerated while unused.
Session duration in seconds comes from `ASSESSMENT_VOICE_TRIAL_DURATION_SECONDS` in backend
`Settings` and the deployment environment.

Voice access gives precedence to subscription, freemium trial, and remaining freemium voice balance
before considering the demo. The offer identifies the allowance available for the next session
without promising the demo duration when ordinary access takes precedence. A supplied demo token
is not consumed while an earlier
access path succeeds. When selected, the WebSocket atomically claims the active account's unused
durable right with a conditional database update, then requires deletion of exactly one Redis
credential before committing. Concurrent connections cannot both claim the right, whether they
present the same token or different valid tokens for that account.

A failed claim, missing credential, Redis failure, or commit failure stops startup before conversation
creation and rolls back the database claim. A credential already deleted from Redis is not restored
after rollback; the learner can request a fresh token while the durable right remains unused. The
wire-level denial is defined in `api-endpoints.instructions.md`.

The demo does not grant access to chat, Listening, or Reading and remains subject to the user's
general token, session, and minute limits. Its stored plan/language metadata does not currently force
the WebSocket session context.

## Maintenance mode

Maintenance is a Redis runtime flag managed from Admin > System and exposed through public config.
It blocks chat, voice conversation, Listening, Reading, and game creation for non-admin users with
HTTP `503` or WebSocket close 1013. Administrators bypass maintenance. Saved game sessions and other
learning areas remain available.

Redis failure while checking maintenance is fail-open. Maintenance is checked when requests or
WebSocket sessions start; changing the flag does not terminate existing sessions. Frontend gates
replace the affected pages, but open clients do not receive push updates when the flag changes.

## Administration

Administrative APIs expose subscription fields and accept subscription filtering and recognized
status overrides. Moving a user from non-premium to `active` or `trialing` applies default quotas;
explicit conversation/token quotas in the same update are applied after those defaults, including
zero-valued overrides. The update reloads and locks the user row and commits status, defaults, and
explicit overrides together. Setting `none` clears the end date. A manual change to the status
or end date clears the provider until the next verified reconciliation. Overrides update local
access only and do not modify Stripe.
In RevenueCat mode they do not modify RevenueCat either and can be replaced by the next reconciliation;
durable provider-managed grants must be configured in RevenueCat. Quota overrides are retained across
ordinary renewals and duplicate notifications.

With Stripe disabled, frontend administration:

- hides active/trialing metrics and past-due alerts;
- hides and ignores subscription filters and values in the user list;
- hides subscription details and override controls;
- preserves quota controls.

Backend admin responses and update capabilities still include Stripe fields regardless of the
frontend toggle. The UI's monthly/yearly override maps locally to active access plus an approximate
30/365-day date; the actual billing interval is not persisted on the user.

## Frontend behavior

The config store loads public runtime flags. The freemium store caches status for 60 seconds within
the current authentication session and UTC day, unless an active trial's expiration has passed.
Concurrent non-forced reads share the pending request; forced reads supersede older reads and
invalidate the cache timestamp. A synchronous auth subscription clears the snapshot, loaded flag,
and cache timestamp on logout or session replacement, before another account can reuse them. Token
rotation and language switches preserve the cache because quotas are global per user. Until the new
session loads its own status, including after a failed GET, the snapshot stays null: quota banners
show no balance and quota-based paywalls do not infer exhaustion. Backend access checks remain
authoritative, and a later fetch can retry.

For unsubscribed users with billing enabled, the authenticated shell refreshes quota on entry, UTC
midnight (including the weekly Monday reset), trial expiration, and trial-toggle changes.
Focus/visibility recovery requests stale status; hidden
tabs defer boundary refreshes until visible. Trial countdowns react to their next displayed-day
boundary and expiry, focus, visibility, and runtime toggles. Reaching a subscription trial's displayed
end does not revoke a persisted `trialing` entitlement. Shared hook ownership and denial recovery live
in `architecture-frontend.instructions.md`.

The store provides optimistic decrement for chat, Listening, and Reading. A delayed chat completion
can decrement only its originating authentication session. Lessons refresh authoritative status after
completion; voice refreshes after session end. Quota GETs reject superseded requests and old-session
responses, including delayed body decoding; reads overlapping confirmed consumption reconcile again.

`FreemiumQuotaBanner` shows active-trial time, remaining/limit values, Premium-only state for zero
limits, and low-balance emphasis. Trial and Premium-only labels link to `/settings/plan`.
By default the upgrade action appears with at most one remaining use or at most 25% of the balance.
Surfaces with contextual invitations use informational counters for positive balances, including
the grammar library. Low-balance copy identifies daily or Monday weekly replenishment at 00:00 UTC.
Zero-limit features never promise replenishment. `PaywallBanner` renders inline upgrade or payment
recovery actions.
There is no `PaywallGate`; each feature page adapts only the consuming controls while preserving
readable history where backend policy permits.

Paywall and Settings plan actions share `lib/billing.ts`. On `409 subscription_already_active`, they
reload `/api/auth/me` and update the authenticated profile; only a refreshed `active` or `trialing`
status resolves the conflict successfully. Other conflicts, failed reads, or a non-Premium profile
retain the checkout error and permit retry. Unmounted or replaced-session requests cannot publish
profiles or redirect the browser. This recovery reads the locally persisted profile rather than
starting another provider synchronization.

`past_due`, `unpaid`, and `paused` use Customer Portal recovery. `none`, `incomplete`,
`incomplete_expired`, and `canceled` offer monthly/yearly checkout.

Landing pricing exists only when Stripe is enabled and the visitor is not known to be subscribed.
Its heading is deployment-neutral and its context identifies prices as belonging to the current
installation. Self-hosting does not require an official FreeLingo Cloud subscription; the operator
configures access and limits. Stripe being enabled must not label an arbitrary installation as Cloud.
The anonymous free-signup notes describe initial no-card Premium access when the public
`freemium_trial_enabled` flag is true, followed by limited free access unless the learner subscribes.
With the flag off, they describe limited free access directly. No fixed signup-trial duration is
promised because public config does not expose `FREEMIUM_TRIAL_DAYS`. The public landing shows
Free, Monthly and Annual cards, followed by a feature comparison table and an annual signup or
checkout action. The first two comparison rows show web and mobile app access and cross-device
sync as included in all three plans. The table is the same on every deployment. The
[Apps section](public-site.instructions.md#apps) explains that the mobile app requires FreeLingo Cloud.
Paid cards show the configured price per period and a crossed-out reference price
only when it exceeds the positive current price and both are finite.
The landing rechecks the account on each visit and shares an in-flight lookup with its navigation.
The pricing link and offer both reflect profile updates, including a subscription confirmed by
Checkout. If the lookup fails, they use the
last status verified on the landing or a newer authenticated profile in the same session. This
fallback never promises a trial or skips the lookup on a later visit. Accounts with a recoverable
payment status can open billing management from the landing, dashboard or Settings.
The landing action does not require completed onboarding. If billing management confirms that no
subscription was found, the learner can
select a plan explicitly. A temporary portal failure only offers a retry.
The card-based subscription trial uses the configured duration
and eligibility above. Public FAQ
copy distinguishes initial no-card Premium access from the optional additional subscription trial.
It explains that
subscribing starts the paid subscription unless additional trial days are explicitly offered, and
does not present self-hosting as free infrastructure or necessarily local processing.
Anonymous monthly/yearly selection is preserved through registration, legal-page returns, login, and
onboarding. Selection retains purchase intent, not authorization to create Checkout automatically:
onboarding presents explicit plan buttons even during the no-card trial when a plan was selected.
Login routes an onboarded learner with a selected plan to Settings' plan section; shared buttons
prioritize that plan. Dashboard purchase/payment-recovery actions remain available during the
no-card trial. Navigation details belong to `platform.instructions.md`.

### Upgrade invitations

With loaded billing configuration and a known unsubscribed account, desktop navigation and the closed
mobile header expose a permanent Premium link to `/settings/plan`. Navigation trial countdowns also
link there. Plan and subscription is visible only when Stripe is enabled. Otherwise `/settings/plan`
redirects to `/settings/studies#usage`, where account-wide usage is available regardless of billing
configuration. Before its quick actions, the signed-in dashboard
renders the same subscription card as Settings when Stripe is enabled and the account is not
subscribed. Active and trialing subscribers can manage billing in Settings.

Settings shows a localized provider label alongside the subscription status only for `active`
or `trialing` accounts with a confirmed Apple, Google Play, or Stripe subscription. A no-card trial alone never
shows it. An explicit null or unknown provider clears the label; a partial profile that omits
the field can preserve it only for the same account.

Plan and subscription explains Premium's voice, chat, comprehension, lesson, game, and multi-language
benefits. An active no-card trial shows its localized expiration date and
explains the absence of automatic charging. Settings prioritizes monthly billing when no valid plan
was selected; explicit monthly/yearly purchase intent takes precedence. Other shared button consumers
retain their existing default order. Detailed plan terms distinguish monthly and annual commitment,
immediate paid subscription from an eligible card trial, and the independence of that trial from any
remaining no-card days.

A known expired no-card trial can show a dismissible notice on dashboard entry. It explains that
progress is preserved and free access remains limited, and offers plans or continued free use.
It is suppressed for subscribers, payment-recovery states, disabled trial/billing configuration,
unknown expiration, and visits reserved for the onboarding tour or unseen release news. Such visits
defer the notice until a later dashboard entry. Visit priority is captured before billing configuration
or page loading finishes; dismissing tour/news while configuration is pending does not release that
visit for another notice. Deferral is local to the current account/session visit, survives token
rotation and profile refresh, and writes no acknowledgment or cooldown. It never mounts inside an
exercise or conversation.
Showing the notice records the account's trial expiration in browser-local preferences, so revisiting
or logging in again in that browser does not repeat it. This preference is not synchronized between
devices; clearing browser storage can permit another notice. Unavailable storage suppresses the notice.

Newly completed activities can show an inline, contextual Premium invitation without replacing their
result, corrections, or transcript. Saved history and read-only reviews are not new completion
opportunities. Subscribers, payment-recovery states, unknown accounts, and pending/disabled billing
configuration suppress soft invitations. Exhausted access for a payment-recovery state uses the
existing portal paywall instead of new purchase actions. Review dialogs defer their presentation.

Soft result invitations share a three-day frequency limit per account in the browser, recorded when
their position becomes visible, and can be dismissed. The trial-expiration notice also starts this
cooldown. Browser storage failures retain a page-session fallback. A confirmed exhausted feature
balance can still show a continuation offer regardless of this soft-invitation cooldown; active
no-card trials and unknown balances never imply exhaustion. Positive limits explain replenishment,
while zero-limit features do not. Flashcard invitations promote additional Lingu practice without
presenting flashcards as a paid feature. No invitation adds analytics events or changes access quotas.

#### Contextual invitations for the last free use

The web client requires loaded, enabled billing, a known `none`, `canceled`, or `incomplete_expired`
subscription, no active no-card trial, and a verified quota snapshot with `trial_active: false`.
An absent subscription status is unknown. A partial profile can retain a previous status only for
the same account. Pending payments, payment recovery, either trial and Premium suppress these
invitations. Failed quota reads can leave informational counters visible but cannot justify an offer.

With exactly one remaining use and a positive limit, a secondary Premium link replaces the counter
where the activity is available. The link leaves the learning action primary and does not use the
soft result invitation cooldown.

- Chat shows the last daily message above the composer while idle.
- Listening and Reading each use their own weekly balance and keep exercise preparation available.
- Error Detective, Sentence Order and Vocabulary Pairs use the shared daily Games balance. The
  current language and plan catalog must agree on one remaining game and offer an available mode.
- Situations requires one weekly situation and positive free voice time. Only then does the catalog
  check `/api/auth/quota`. Token, daily time, weekly time and session restrictions take precedence,
  in that order. An inconclusive voice check suppresses the invitation.
- Grammar practice shows the last daily practice beside Generate only if the topic permits
  generation, confirms one remaining practice and has no active session. The library stays informational.

Lessons instead show a continuation card after successful completion with a confirmed zero balance
and a positive daily limit. The result captures exhaustion even when a review prompt defers display.
A later zero balance cannot introduce the card, and replenishment removes it. Results, navigation,
and the daily reset explanation remain available. Existing exhaustion and payment recovery controls
still apply to subsequent attempts.

These links open `/settings/plan` in a new tab by explicit user action. Visiting plans does not
start Checkout or consume an allowance. Return and confirmation handling are described in
`architecture-frontend.instructions.md`.

#### Billing confirmation

Billing success restores authentication if needed and polls the persisted profile up to five times,
1.5 seconds apart. Only `active` or `trialing` confirms Premium and starts the five-second dashboard
redirect. Pending/error states do not confirm a purchase or payment; changing authentication session
invalidates confirmation and its redirect. Cancellation offers dashboard and `/settings/plan`
navigation without asserting either that payment occurred or that no charge occurred.

The frontend is advisory: stale config or freemium state may temporarily present an action the
backend rejects. Backend dependencies remain authoritative.

## Account deletion and billing

Self-service and administrative account deletion share `account_deletion_service.py`. Deletion never
cancels subscriptions, schedules cancellation, or expires Checkout sessions at a provider. The account
owner must first cancel renewal through subscription management. A provider-confirmed scheduled
cancellation permits deletion without waiting for the paid access period to finish.

The service reloads and holds the user-row lock used by Checkout through the deletion transaction.
It checks persisted Checkout reservations and live Stripe sessions/subscriptions, including purchases
not yet attached to the profile, and checks RevenueCat when enabled or when `revenuecat_synced_at`
records a previous synchronization. Historical RevenueCat billing remains subject to verification
after either billing flag is disabled; missing provider credentials fail closed. A persisted Stripe Customer
or Subscription ID still requires live Stripe verification when billing is disabled; disabling feature
gates does not prove billing has ended. These Stripe SDK reads explicitly supply the configured
`STRIPE_SECRET_KEY` rather than depending on billing-router initialization.

RevenueCat verification reads the customer snapshot through `has_uncanceled_subscription` without
synchronizing access or applying activation quotas. It rejects snapshots older than
`revenuecat_synced_at` and validates the entitlement against the account's environment and store rules.
After validation, billing checks for Apple Sandbox accounts in production cover both Apple Sandbox
and production subscriptions so real renewals still block deletion. Billing checks inspect
subscriptions independently of Premium entitlement status: expired access with an outstanding billing
issue and no detected cancellation still blocks deletion. Without a billing issue, an uncanceled
subscription with unknown or future expiration also blocks it. Expiration comes from the subscription
or its matching entitlement when needed.

Lifetime non-subscription purchases and local Premium grants without provider billing identities
do not require cancellation merely because they grant access. Any separate renewable subscription
must still satisfy the billing checks.

An open Checkout blocks deletion. A reservation with an unknown Session ID blocks until its stored
`expires_at`; after that deadline, the service still checks live open Sessions and all subscriptions
for the persisted Customer before permitting deletion. A known Session must be complete with a
subscription or confirmed expired. Provider verification failures and obsolete RevenueCat snapshots
fail closed. The HTTP error codes are defined in `api-endpoints.instructions.md` (Account deletion errors).

Billing denials occur before refresh-token invalidation, cookie removal, avatar cleanup, or account
deletion. Settings and Admin retain their confirmation dialog with a localized recoverable error;
they do not log out the learner, remove a listed account, or navigate as if deletion succeeded.
Recovery from a confirmed cancellation-required response must offer subscription management
independently of whether the cached profile already reflects that subscription.

## Related specifications

- `voice-conversation.instructions.md` — voice access and demo consumption.
- `situations.instructions.md` — role-play catalog and voice source context.
- `listening.instructions.md` — Listening quota-consumption behavior.
- `reading.instructions.md` — Reading quota-consumption behavior.
- `api-endpoints.instructions.md` — endpoint request and response details.
- `database-models.instructions.md` — user subscription fields.
- `docker.instructions.md` — environment propagation.

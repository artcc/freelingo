---
description: "Admin campaign authoring, translation, native-language batch selection, and individual SMTP delivery."
applyTo: "backend/app/routers/admin_marketing*.py, backend/app/services/marketing*.py, backend/app/schemas/marketing.py, frontend/src/app/(app)/admin/marketing/**, frontend/src/app/(app)/settings/account/**, frontend/src/components/settings/MarketingEmailSection.tsx"
---

# Admin marketing

## Content

Admin → Marketing accepts a subject and plain-text body in an explicitly selected source
language. The subject is one line, up to 160 characters; the body allows 5,000 characters,
including line breaks. The twenty campaign languages are account languages, independent of study plans.
Translation preserves the validated source and prepares the other nineteen versions for review.
Changing the original invalidates its translations. All twenty versions must be present before
preparing a campaign. The preview renders the selected language with the same HTML template as
the individual email. Editorial text is escaped; only HTTPS links are made clickable. The localized
footer links directly to the email preference in Account and privacy (`/settings/account#privacy`).
Signing in from this link preserves the destination. The initial setting for pre-existing accounts
and the meaning of its activation date are defined in [Database models](database-models.instructions.md#user-users).
Previewing or translating never sends mail.

## Audience and selection

The audience counter shows accounts with `users.marketing_email_opt_in = true` over all registered
accounts. Preparing the send dialog freezes the content, recipient addresses, and native languages.
The boolean is the sole audience filter. Neither account verification nor the origin or date of
the preference limits membership. An unknown native-language value uses English. No subscription,
study plan, or active study language is required.

Opening the dialog does not start delivery. Each nonempty native-language batch displays its
recipient count. The admin confirms one, several, or all pending languages; unselected languages
wait for a separate confirmation. The same snapshot applies to later batches of that campaign,
including after a user changes their email, native language, or preference. Changes made through
Account and privacy affect future campaigns. Missing or invalid addresses still count towards audience
and batch totals, but do not generate SMTP messages.

Closing the dialog keeps the snapshot. Before starting any delivery, the admin may explicitly discard
the selection and return to the draft: this invalidates the campaign ID in every tab but preserves the
editor's current text and translations. The next preparation takes a new snapshot. Once delivery
starts, the content is frozen for every batch.

If the temporary preparation expires while the editor is still open, the admin may return to the
draft and prepare a fresh audience without losing the reviewed translations.

## Delivery

Only the backend sends mail. Each SMTP message has one recipient, without CC or BCC. The
dialog reports aggregate progress by language and does not receive recipient addresses. One
selection runs per installation at a time, at up to five messages per second across all languages.
Every environment uses this same pace; separate installations do not share their SMTP allowance.
The same batch cannot be started twice. Completed batches remain disabled.

Acceptance is recorded when the SMTP server accepts `DATA`; it does not confirm inbox delivery.
An invalid address or a permanent recipient-specific rejection (including a full mailbox) affects
only that recipient. Sender quota, transport failures and ambiguous replies stop the send without
automatically replaying messages.
The admin can subsequently confirm batches that have not started. Campaign state is
temporary: Redis expires the snapshot and status after one hour without a delivery update.
There is no scheduler or automatic recovery of in-flight sends after a restart.

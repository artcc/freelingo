---
description: "Public landing and static project site: content structure, deployment distinctions, navigation, localization, and accessible presentation."
applyTo: "frontend/src/app/page.tsx, frontend/src/components/{LanguageBubbles.tsx,ui/landing-devices.tsx,ui/landing-faq.tsx,ui/landing-nav.tsx,billing/**}, docs/**, messages/*.json"
---

# Public Site

## Scope and ownership

This specification owns the public landing's content and navigation and the separate static project
overview. `seo.instructions.md` owns metadata, canonical URLs, indexing, and structured data;
`platform.instructions.md` owns registration and session restoration;
`subscriptions-freemium.instructions.md` owns pricing, trials, checkout, and access policy.
Shared visual, avatar, and media components belong to `architecture-frontend.instructions.md`.

## Section navigation

On both sites, desktop and mobile navigation underline the current section link in the accent
colour and expose `aria-current="location"`. Follow the viewport on initial load, scrolling and
resizing, including direct anchor visits. Leave links unmarked in the hero and sections without
a navigation link. At the end of the page, mark the final section even if it cannot reach the top.
Opening the mobile menu overlays the page without moving the content.

## Landing structure

`frontend/src/app/page.tsx` is server-rendered. Its hero introduces the study plan, practice and voice
conversation with Lingu. The `#features` anchor leads to an ordered three-step learning journey:
level assessment and a structured A1–C2 curriculum, comprehension/vocabulary practice and the three
available games, then speaking with Lingu. The steps connect horizontally on desktop and vertically
on mobile without additional animation or client-side state. Game names reuse the `games`
translation namespace.

The static written English correction example accompanies an explanation of voice practice started
from a completed lesson, whose content and answered exercises can inform Lingu's conversation. It
uses `TargetLanguageText` with `en-GB`, localized labels, and no simulated controls or API requests.
Spaced repetition, XP and streaks are supplementary copy rather than a separate feature grid.

The hero uses two columns from the large-screen breakpoint: copy and entry actions on the left,
and one animated Lingu in `LanguageBubbles` on the right. Smaller viewports stack the copy and actions
before Lingu. Six fixed greeting bubbles accompany the avatar: British English, Japanese, German,
Italian, Spanish, and French. The Japanese bubble is offset farther right to leave room for Lingu.
Avatar sizing, readiness, and reduced-motion behavior belong to `architecture-frontend.instructions.md`.

A separate section below the hero columns lists every `SUPPORTED_TARGET_LANGUAGES` entry in
centered, wrapping rows. Each non-interactive label shows a decorative flag and its localized
`targetLanguages` name, including regional distinctions. Ordering uses `Intl.Collator` with the
active interface locale and translated names. The heading reuses `onboarding.subtitle`.
This list renders on the server independently of avatar readiness.

## Apps

The desktop navigation and mobile menu link to `#apps`, between the learning journey and reviews.
The section introduces Lingu on phones and tablets and describes progress synchronization
through FreeLingo Cloud. A note below the description explains that the app currently
does not support self-hosted installations. The section remains visible regardless of session,
registration, billing or review availability.

The download link points to `https://apps.apple.com/us/app/id6848109210`. Serve the unmodified
black [App Store badge](https://developer.apple.com/app-store/marketing/guidelines/) from
`frontend/public/app-store/{locale}.svg` in each interface language. Keep its proportions and
clear space below the compatibility note. The App Store is the only download link.

Both sites place a disabled Android™ / Google Play button beside the App Store badge, wrapping
below it on narrow screens. `aria-describedby` points to the visible coming-soon caption beneath
the button (`landing.apps.comingSoon` on the landing). Do not link to Google Play or suggest
pre-registration while Android is unavailable. Display Google's official flat Android robot
(`android-head_flat.svg`) to the left of the label. Serve it locally from `frontend/public/` and
`docs/assets/`, with empty alt text. Both footers include Apple and Google trademark credits and
the [required Android robot attribution](https://developer.android.com/distribute/marketing-tools/brand-guidelines#android_robot)
with a link to the Creative Commons Attribution 3.0 license.

The manual carousel sits to the right of the copy on wide screens and below the badge on narrow
screens. It cycles through eight iPhone screenshots, initially showing voice conversation between
Home and chat. Only the current screenshot and its two neighbours are mounted. Their light and dark
variants in `frontend/public/iphone/` follow the active FreeLingo theme.

Arrow buttons, left and right arrow keys within the carousel, and horizontal swipes move one screen
at a time and wrap at either end. Keep vertical scrolling and pinch zoom available. Position dots
identify the active screen visually; a live status announces its localized name and position.
The carousel never advances automatically and respects reduced motion.

## Cloud and self-hosting

A short hero line links to `#modalities`, whose two cards precede pricing:

- FreeLingo Cloud describes managed hosting, updates and AI/voice within plan limits. Its link goes
  explicitly to `https://freelingo.app/login`, independently of the current instance's registration
  or session state.
- Self-hosting identifies AGPL-3.0 software, operator-owned maintenance, and infrastructure/provider
  costs. Its installation link goes to the repository's `#quick-start`.

The comparison distinguishes the current installation's main action from the official Cloud link and
states that accounts and progress are installation-specific. Stripe availability is not evidence that
an installation is the official Cloud service. The cards render without reveal gating.

## Entry actions and configuration

Hero and end-of-journey CTAs share the same destination: `/dashboard` when a refresh cookie is present,
`/register` for anonymous visitors when registration is open, otherwise `/login`. Cookie presence
selects navigation; it does not establish a valid authenticated session.

The landing revalidates `/api/config` hourly and passes `allowRegistration` to pricing. Registration
form gating, invitation preservation through legal pages, and backend validation are defined in
`platform.instructions.md`.

Anonymous signup copy invites visitors to start learning free. With Stripe enabled, both signup CTAs
clarify that registration needs no card. The public `freemium_trial_enabled` flag determines whether
copy describes initial Premium access followed by limited free access or limited free access directly.
It does not promise a fixed signup-trial duration: public config omits `FREEMIUM_TRIAL_DAYS`.
That period is independent of the optional Stripe subscription trial; a missing Stripe trial duration
defaults to zero on the landing. Trial eligibility and checkout behavior remain defined by the billing
specification. Reviews use the publication contract in `reviews.instructions.md`.

For visitors with a session, the subscription check uses a reserved loading region inside pricing.
The rest of the landing remains available to pointer and keyboard navigation. Subscription results
from an obsolete session or an unmounted pricing section cannot update its presentation. The check
continues to use the session-restoration and billing contracts owned by the platform and subscription
specifications.

A failed subscription lookup or a missing trial-eligibility field does not advertise a subscription
trial to a visitor with a session. Pricing keeps ordinary plan selection available while eligibility
is unknown. Billing copy and price-comparison rules belong to `subscriptions-freemium.instructions.md`.

## FAQ, localization, and accessibility

`LandingFAQ` uses `landing.faq`, separately from the authenticated `faq` catalog. Its six questions
cover deployment modes, free signup versus the card-based Premium trial, self-hosting requirements,
storage and external processing, study languages, and the learning journey. Answers remain in the
rendered HTML, with inactive panels hidden; buttons expose `aria-expanded`, `aria-controls`, and
labelled answer regions. Measurement behavior belongs to `umami.instructions.md`.
The study-language answer interpolates the shared localized language list defined in
`architecture-frontend.instructions.md`, rather than maintaining a separate list in each translation.

Landing copy uses `next-intl` in all interface catalogs. The learning-journey and deployment-comparison
content renders without reveal gating; CTA transitions respect reduced motion and retain visible
keyboard focus. Metadata must remain consistent with the visible content under the SEO contract.
The contact modal reports failed submissions with the localized `contact.errorGeneric` message,
never raw server error details.

## Static project overview

`docs/index.html` is a separate English project site, not another application route. It presents a
general overview, feature cards, native app, deployment comparison, and open-source/licensing section. It shares
the landing's Cloud/self-hosted terminology, learning journey, and operational distinctions without
duplicating dynamic prices or trial durations. Its CTAs lead to FreeLingo Cloud, the App Store and
the repository installation guide.

The navigation links to `#apps` between Features and the deployment comparison. This section introduces
Lingu by FreeLingo for iPhone and iPad, explains Cloud sync and the self-hosting limitation, and links
to the [same App Store listing](#apps) using `assets/app_store_en.svg`. The footer repeats the
download link and includes Apple and Google trademark credits.

The decorative iPhone screenshots show voice conversation in front of Home and chat. They sit beside
the copy on wide screens and below the badge on narrow screens. Load them lazily from
`assets/iphone/{light,dark}/` according to the system colour scheme.

Its hero follows the landing's two-column desktop layout and stacked mobile order, with the same
six fixed greetings. Lingu uses the static `assets/logo.png` image, without animation or readiness
gating. A separate wrapping list includes all supported study languages and regional variants,
ordered alphabetically by their English names from `messages/en.json`; keep this static list aligned
with the application catalog.

Its CSS preserves the solid blue-tinted theme, compact hero spacing, visible keyboard focus, and
reduced-motion support. Its canonical URL is defined in `seo.instructions.md`.

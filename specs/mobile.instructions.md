---
description: "FreeLingo web integration with native apps: Smart App Banner, localized legal documents, Apple Associated Domains and Android Digital Asset Links."
applyTo: "frontend/src/app/app/legal/**, frontend/src/app/.well-known/**, frontend/src/lib/seo.ts, frontend/src/middleware.ts, frontend/src/i18n/catalog.ts, messages/*.json, backend/app/services/email_service.py"
---

# Mobile app integration

This specification owns the web behavior specific to native clients. The apps own their
navigation and presentation. `platform.instructions.md` owns authentication and account rules.

## Smart App Banner

The iOS app supports FreeLingo Cloud only. During Apple review, `getSmartAppBannerMetadata()`
returns empty metadata on every host. Once the app is available, restore the `APPLE_REVIEW`
blocks in `frontend/src/lib/seo.ts` and `frontend/tests/seo.test.ts` alongside the
[download links](public-site.instructions.md#apps).

When enabled, the server includes the [Smart App Banner](https://developer.apple.com/documentation/webkit/promoting-apps-with-smart-app-banners)
on the [eligible pages](seo.instructions.md#metadata-and-canonical-urls)
only when the request `Host` matches `freelingo.app` or `freelingo.app:443` case-insensitively.
The reverse proxy must preserve the public host. A missing or different host disables the banner;
`X-Forwarded-Host` cannot enable it.

The banner uses App Store ID `6848109210` and the fixed `app-argument` `https://freelingo.app/dashboard`.
Never forward the current URL, query parameters or session data. Safari controls presentation and
dismissal. The [landing's App Store badge](public-site.instructions.md#apps) remains independent.

## Legal documents

The frontend serves two public HTML documents per interface language:

- `/app/legal/{locale}/terms` — terms of service.
- `/app/legal/{locale}/privacy` — privacy policy.

For example, `https://freelingo.app/app/legal/es/privacy` always serves the Spanish privacy
policy. The app chooses its **interface language**, independently of the learner's native
or study language, and uses English when its interface language is unavailable. Use the
exact identifiers in `SUPPORTED_LOCALES` (`frontend/src/lib/locales.ts`), including `zh-Hans`
and `zh-Hant`. Unknown locales and documents return 404.

`frontend/src/app/app/legal/[locale]/[document]/route.ts` generates both documents for every
supported locale at build time. `frontend/src/app/app/legal/document.ts` is the shared HTML
template. The URL determines the language; middleware skips browser language negotiation
and does not set a locale cookie. The documents require no session, run no scripts, and
include no website navigation, tracking, cookie banner or registration controls. The app
provides dismissal. Reading a document never changes legal acceptance.

The only source of legal copy is `legal.terms` and `legal.privacy` in `messages/{locale}.json`.
Keep titles, update dates, sections, lists, marketing disclosures and contact text identical
to the website. Do not copy translations into app bundles or maintain a second set of catalogs.
Text changes reach installed apps when the frontend is rebuilt and deployed. For structural
changes, update both renderers and check `frontend/tests/app/mobile-legal.test.tsx`, which
compares app documents with the public pages in every supported language.

The app documents are `noindex, nofollow` and stay out of the sitemap. `/terms` and `/privacy`
remain the public web pages with their own navigation. Legal URLs are ordinary HTTPS links,
not Universal Links.

## Apple Associated Domains

Each FreeLingo host serves `/.well-known/apple-app-site-association` directly over HTTPS.
The static Route Handler at `frontend/src/app/.well-known/apple-app-site-association/route.ts`
returns HTTP 200 and `application/json`, without authentication, locale cookies or redirects.
The file has no `.json` extension. Serve it on the origin of the email links, not on the
separate project site.

Both hosts use the same application identifier, `Q4X55987WE.com.artcc.freelingo-ios`
(Apple team ID and bundle ID), in `applinks.details[].appIDs` for Universal Links and
`webcredentials.apps` for Password AutoFill. The Associated Domains entries are:

- Release: `applinks:freelingo.app` and `webcredentials:freelingo.app`.
- Debug: `applinks:freelingo.homelab.arturocarreterocalvo.com?mode=developer` and
  `webcredentials:freelingo.homelab.arturocarreterocalvo.com?mode=developer`.

Universal Links cover four email destinations relative to `APP_BASE_URL`:

- `/dashboard` is the welcome email’s link to the learner’s home.
- `/reset-password?token=…` requires a nonempty password reset token (`?*`).
- `/settings/account#privacy` opens marketing preferences. Match the `privacy` fragment
  specifically. Following this link does not change consent.
- `/verify-email?token=…` requires a nonempty email verification token (`?*`).

Set `APP_BASE_URL` to the matching HTTPS origin without a trailing slash. `?mode=developer`
belongs only in the Debug entries, never in the association URL, email links or
`APP_BASE_URL`.

For password reset and verification, the app checks the build host, HTTPS scheme, exact
path and a single UUID token. The backend decides validity and expiry. The corresponding web page
remains the fallback when the app is absent or the operating system opens the browser.
Do not log tokens or include real email links in fixtures.

`GET /api/auth/verify-email?token=…` requires no session. It verifies the account identified
by the token, consumes the token on success and does not sign the user in or switch accounts.
An expired or previously consumed token returns HTTP 400. To request a new link, the signed-in
user calls `POST /api/auth/resend-verification` for their own account. This is not a Universal
Link. If the account is already verified, the backend returns success without sending email.

The private homelab requires LAN or VPN access. Debug uses Apple's developer mode to fetch
the association directly instead of through the public CDN. On a physical device, enable
Developer Mode and Associated Domains Development and install a development-signed build
from Xcode. A successful JSON response alone does not establish that iOS opens the app.

## Android Digital Asset Links

The Route Handler at `frontend/src/app/.well-known/assetlinks.json/route.ts` serves
`/.well-known/assetlinks.json` directly over HTTPS with HTTP 200, `application/json` and
`Cache-Control: no-store`. It requires no session and skips locale cookies and redirects.
The reverse proxy must preserve the public `Host`. `X-Forwarded-Host` cannot enable an association.

Only `freelingo.homelab.arturocarreterocalvo.com` (case-insensitive, optional `:443`) authorizes
the debug signing certificate for `com.artcc.freelingo.android`. The `android_app` statement
grants `delegate_permission/common.handle_all_urls` for App Links and
`delegate_permission/common.get_login_creds` for shared credentials. The Android manifest
and app restrict navigation to the [four email destinations](#apple-associated-domains)
and validate the host, scheme, tokens and privacy fragment.

`freelingo.app` and all other hosts return an empty statement list (`[]`). Production requires
the SHA-256 fingerprint of the Google Play app signing certificate. Never authorize a debug
certificate or an upload key alone on the production domain.

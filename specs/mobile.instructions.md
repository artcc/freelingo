---
description: "FreeLingo web integration with native apps: localized legal documents and Apple Associated Domains."
applyTo: "frontend/src/app/app/legal/**, frontend/src/app/.well-known/apple-app-site-association/**, frontend/src/middleware.ts, frontend/src/i18n/catalog.ts, messages/*.json, backend/app/services/email_service.py"
---

# Mobile app integration

This specification owns the web behavior specific to native clients. The apps own their
navigation and presentation. `platform.instructions.md` owns authentication and account rules.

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

- Application identifier: `Q4X55987WE.com.artcc.freelingo-ios` (Apple team ID and bundle ID).
- Release entitlement: `applinks:freelingo.app`.
- Debug entitlement: `applinks:freelingo.homelab.arturocarreterocalvo.com?mode=developer`.

The association matches only `/reset-password` with a nonempty `token` query parameter.
The backend builds the link as `{APP_BASE_URL}/reset-password?token=…`. Set `APP_BASE_URL`
to the matching HTTPS origin without a trailing slash. `?mode=developer` belongs only in
the Debug entitlement, never in the association URL, email links or `APP_BASE_URL`.

The app checks the build host, scheme, path and a single UUID token before allowing a
password change. The backend decides validity and expiry. The web reset page remains the
fallback when the app is absent or the operating system opens the browser. Do not log
tokens or include real reset links in fixtures.

The private homelab requires LAN or VPN access. Debug uses Apple's developer mode to fetch
the association directly instead of through the public CDN. On a physical device, enable
Developer Mode and Associated Domains Development and install a development-signed build
from Xcode. A successful JSON response alone does not establish that iOS opens the app.

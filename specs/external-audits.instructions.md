---
description: "On-demand external checks for FreeLingo's public website, DNS and email configuration."
---

# External audits

When the maintainer requests an external audit, offer one check at a time in the order below.
Share the tool link and exact target, then review the report the maintainer provides before
moving on. For a targeted recheck, use only the relevant tool.

Some reports are public. Use only public targets and never submit credentials, private URLs
or user data. Ask for explicit approval before starting a scan yourself.

## Checks

1. [Mozilla HTTP Observatory](https://developer.mozilla.org/en-US/observatory) — `freelingo.app`:
   review HTTP security headers, especially CSP and HSTS.
2. [Qualys SSL Labs](https://www.ssllabs.com/ssltest/) — `freelingo.app`: check certificate
   trust and TLS configuration across the reported IPv4 and IPv6 addresses.
3. [Hardenize](https://www.hardenize.com/report/freelingo.app) — compare certificates and
   redirects for `freelingo.app` and `www.freelingo.app`. Review DNS and email authentication.
4. [PageSpeed Insights](https://pagespeed.web.dev/) — `https://freelingo.app/`: review mobile
   and desktop performance, accessibility and best practices. Interpret field and lab data
   using the [Core Web Vitals guidance](seo.instructions.md#google-search-console).
5. [Internet.nl](https://internet.nl/) — use the website test for `freelingo.app` to check
   IPv6 connectivity, DNSSEC and web security standards.

## Review

Check the report date and hostname before comparing results. Explain conflicting grades and
flag anything that needs verification. A scanner warning alone does not establish a vulnerability.
Finish with a short list of findings prioritised by user impact, identifying which actions
belong to the application, infrastructure or provider and how to verify each fix.

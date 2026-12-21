# GSC Email Triage — 2026-12-21 (morning run)

Run: 2026-12-21 ~09:35 UTC. Prior triage: 2026-12-16 (morning).

## Emails seen (both sent 2026-12-20 ~21:52 UTC)
| Email | Classification |
|---|---|
| "New reasons prevent pages from being indexed" — Page with redirect, Excluded by noindex, Blocked by robots.txt, Not found (404), Alternate page with proper canonical tag | Four of five = EXPECTED CHURN (exclusions by design). **Not found (404) = real candidate, but the email lists no URLs.** |
| "Page indexing issues successfully fixed" ×2 — Duplicate without user-selected canonical (285 pages), Discovered – currently not indexed (954 pages) | GOOD NEWS — validations passed. |
| ops@nakshiq.com GSC alerts (last 2d) | none |

## Evidence
Live curl checks could NOT be run: this session's network policy rejects www.nakshiq.com (proxy 403). No URL evidence collected. The 404 email carries no URL list, so nothing could be checked offline either.

## Fixes shipped
None. No code changes, no deploy.

## What Ashish should do
- Open GSC → Indexing → Pages → "Not found (404)" and look at the example URLs. If any are real content pages (destination, month, /vs/, festival), forward them so they can be checked. Festival/cost 404s are known data-gap/slug-collision cases.
- Do NOT validate: Page with redirect, noindex, Blocked by robots.txt (if /api/og), Alternate page with canonical.
- Nothing to click for the two "fixed" confirmations.

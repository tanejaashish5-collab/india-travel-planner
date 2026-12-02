# GSC Email Triage — 2026-12-02

Run date: 2026-12-02 ~09:33 UTC (morning run)  
Prior triage: `gsc-email-triage-2026-11-30.md` (robots.txt + noindex header fix for `Indexed, though blocked by robots.txt`)

---

## Emails seen

| # | From | Subject | Received |
|---|---|---|---|
| 1 | ops@nakshiq.com | "[NakshIQ ops] GSC alerts — 1 high-severity finding(s)" | 2026-12-02 03:30 UTC |

`from:sc-noreply@google.com newer_than:2d` → 0 results (no GSC failure/success emails from Google directly).

---

## Classification

### Email #1 — NakshIQ ops watchdog: 3 findings (NO CODE ACTION)

The ops watchdog email contains 3 findings. None require a code change.

#### [HIGH] indexed_pages_drop

- **Detail:** Indexed pages dropped -21.2% — trailing 5-read average 13,018 vs prior 5-read average 16,520. Current indexed: 12,100.
- **Classification: EXPECTED / NO ACTION**
- The drop is primarily the planned 2026-11-05 /hi noindex consolidation (ESTIMATED ~3,000 pages removed from sitemap: 25,072 → 16,493). CLAUDE.md explicitly documents: "Expected fallout, not a regression: indexed count down about 3,000 (ESTIMATED), `indexed_pages_drop` firing… It is a regression only if English or kept /hi families fall."
- The email body itself states: "The agreed check is clicks, watched by hi-noindex-check (result 2026-12-16)."
- Protocol is already in place. `scripts/hi-noindex-check.mjs` emails him under 450 clicks for 2 full weeks; final verdict 2026-12-16. No intervention warranted before that date.

#### [MEDIUM] cohort_clicks_drop — 'vs/pair' (−92.9%)

- **Detail:** Cohort 'vs/pair' fell 92.9% in top-10 click share (113 → 8 over last 7 vs prior 7 audits).
- **Classification: CONTEXTUAL / NO ACTION**
- Email body: "Contextual only — top-10 tables rotate seasonally, so this is NOT by itself a regression."
- No new /vs pair 404s reported. Cross-check against total clicks and M2 indexed-pages trend before treating as a regression.

#### [MEDIUM] cohort_clicks_drop — 'destination/month' (−89.4%)

- **Detail:** Cohort 'destination/month' fell 89.4% in top-10 click share (66 → 7 over last 7 vs prior 7 audits).
- **Classification: CONTEXTUAL / NO ACTION**
- Same rationale as vs/pair — seasonal top-10 rotation. Not a regression signal in isolation.

---

## Evidence

No live curl checks needed — no 404/5xx/redirect errors to verify. All findings are watchdog / contextual alerts with existing protocols.

---

## Code changes

None. No files modified. No commit to push.

---

## What the founder should do

1. **indexed_pages_drop** — No action now. Trust `scripts/hi-noindex-check.mjs`. Final verdict comes 2026-12-16; if clicks stay above 450/week for 2 consecutive weeks the protocol concludes healthy. Only intervene if that check emails you a warning before then.
2. **cohort_clicks_drop (vs/pair + destination/month)** — No action. These are seasonal top-10 rotations per the watchdog's own note. Monitor total click trend in GSC → Performance; act only if absolute clicks (not share) decline over 4+ weeks.
3. **Previous open item:** "Indexed, though blocked by robots.txt" (fixed 2026-11-30, commit `da4ac26`) — if not done yet, go to GSC → Indexing → Pages → "Indexed, though blocked by robots.txt" → Start new validation. This can take days to weeks to clear.
4. **Do NOT validate** noindex / page-with-redirect / canonical / duplicate / blocked-by-robots.txt (intentional exclusions — always fail).

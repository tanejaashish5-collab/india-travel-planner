# GSC Email Triage — 2026-12-16 (morning run)

Run date: 2026-12-16 ~09:34 UTC (morning run)  
Prior triage: `gsc-email-triage-2026-12-15-evening.md` (2026-12-15 ~21:31 UTC, 0 emails, no action)

---

## Emails seen

| Search | Result |
|---|---|
| `from:sc-noreply@google.com newer_than:2d` | 0 results |
| `from:ops@nakshiq.com subject:GSC newer_than:2d` | 1 result — "[NakshIQ ops] GSC alerts — 1 high-severity finding(s)" (2026-12-16T03:30:32Z) |

---

## Classification

### Email: [NakshIQ ops] GSC alerts — 1 high-severity finding(s) — ops@nakshiq.com (2026-12-16 03:30 UTC)

Latest audit: 2026-12-14. Indexed pages: 12,200.

| Severity | Rule | Classification | Rationale |
|---|---|---|---|
| HIGH | `indexed_pages_drop` | EXPECTED CHURN — no action | -20.4% drop (12,198 vs prior 15,320). CLAUDE.md explicitly anticipates this: "Expected fallout, not a regression: indexed count down about 3,000 (ESTIMATED), `indexed_pages_drop` firing" following the 2026-11-05 /hi noindex change. The email itself notes the agreed check is clicks via hi-noindex-check — **result due today, 2026-12-16**. |
| MEDIUM | `cohort_clicks_drop` (vs/pair) | EXPECTED CHURN — no action | The ops alert itself flags this as "Contextual only — top-10 tables rotate seasonally, NOT by itself a regression." |
| MEDIUM | `cohort_clicks_drop` (destination/month) | EXPECTED CHURN — no action | Same as above — seasonal rotation, not a regression. |

**All 3 findings are expected or contextual. No real candidates requiring investigation or fixes.**

---

## Code changes

None.

---

## GSC UI actions

- **Do NOT validate** any exclusion categories (noindex / page-with-redirect / canonical / duplicate / blocked-by-robots.txt) — intentional by design, always fail.
- **Outstanding from prior runs (unchanged):** "Indexed, though blocked by robots.txt" (fixed 2026-11-30, commit `da4ac26`) — if not done yet: GSC → Indexing → Pages → "Indexed, though blocked by robots.txt" → Start new validation.

---

## ⚠️ Action item for today (2026-12-16)

**Check the hi-noindex-check email.** Per CLAUDE.md: `scripts/hi-noindex-check.mjs` emails Ashish "under 450 clicks for 2 full weeks, final result 2026-12-16". This is the agreed mechanism for evaluating whether the 2026-11-05 /hi noindex change succeeded. If ≥ 450 clicks/2 weeks → working; if < 450 → re-evaluate which /hi families to restore.

# GSC Email Triage — 2026-12-08

Run date: 2026-12-08 ~09:32 UTC (morning run)  
Prior triage: `gsc-email-triage-2026-12-06.md` (no emails — no action)

---

## Emails seen

| Search | Result |
|---|---|
| `from:sc-noreply@google.com newer_than:2d` | 1 result |
| `from:ops@nakshiq.com subject:GSC newer_than:2d` | 0 results |

### Email 1 — Monthly performance summary (2026-12-07 22:20 UTC)

**Subject:** "Your November Search performance for nakshiq.com"  
**From:** sc-noreply@google.com  
**Classification:** CONGRATS / MILESTONE — no action required

---

## November Search Performance Summary

| Metric | Value |
|---|---|
| Clicks (web) | 2,910 |
| Impressions (web) | 617,000 |
| Pages with first impressions | 167 (estimated) |

### Top growing pages (vs. October)

| Page | +Clicks |
|---|---|
| /en/treks/girnar-trek | +36 |
| /en/festivals/laksha-deepotsava | +27 |
| /hi/cost/jaisalmer | +27 |

### Top performing pages

| Page | Clicks |
|---|---|
| /en/treks/girnar-trek | 84 |
| /hi/cost/jaisalmer | 80 |
| /hi/cost/gandikota | 71 |

### Top growing queries (vs. October)

| Query | +Clicks |
|---|---|
| gandikota photos | +8 |
| jog falls in november | +5 |
| kalpa trip budget | +5 |

### Top performing queries

| Query | Clicks |
|---|---|
| girnar 10,000 steps in km | 11 |
| girnar 10,000 steps | 11 |
| gandikota photos | 8 |

### Devices (by clicks)

| Device | Clicks |
|---|---|
| Mobile | 2,240 |
| Desktop | 642 |
| Tablet | 26 |

### Top countries (by clicks)

| Country | Clicks |
|---|---|
| India | 2,600 |
| United States | 68 |
| United Kingdom | 53 |

---

## Code changes

None. Performance report — no failures, no actionable errors.

---

## What the founder should do

No new GSC validation actions required.

**Outstanding open items from prior triage (unchanged):**
1. **"Indexed, though blocked by robots.txt"** (fixed 2026-11-30, commit `da4ac26`) — if not done yet, go to GSC → Indexing → Pages → "Indexed, though blocked by robots.txt" → Start new validation.
2. **indexed_pages_drop / /hi noindex** — check results after the final verdict date 2026-12-16.
3. **Do NOT validate** noindex / page-with-redirect / canonical / duplicate / blocked-by-robots.txt (intentional exclusions — always fail).

---

## Notes

girnar-trek is the standout page (84 clicks, +36 MoM growth). Cost pages (/hi/cost/*) are the dominant traffic family. Mobile is 77% of clicks. 617K impressions with 2.91K clicks = 0.47% CTR — room to improve titles/descriptions for high-impression, low-click pages.

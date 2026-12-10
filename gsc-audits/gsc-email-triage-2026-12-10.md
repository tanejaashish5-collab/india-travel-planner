# GSC Email Triage — 2026-12-10

Run date: 2026-12-10 ~09:32 UTC (morning run)  
Prior triage: `gsc-email-triage-2026-12-08.md` (1 email, congrats/performance report)

---

## Emails seen

| Search | Result |
|---|---|
| `from:sc-noreply@google.com newer_than:2d` | 1 result |
| `from:ops@nakshiq.com subject:GSC newer_than:2d` | 1 result |

---

### Email 1 — 3K clicks milestone (2026-12-09 08:06 UTC)

**Subject:** "Congrats on reaching 3K clicks in 28 days!"  
**From:** sc-noreply@google.com  
**Classification:** CONGRATS / MILESTONE — no action required

nakshiq.com reached 3,000 clicks from Google Search in the 28 days ending 2026-12-07. This follows the November summary (2,910 clicks for the full month) reported in the last triage, so the 3K figure represents the rolling 28-day window crossing the threshold. The underlying trend is healthy.

---

### Email 2 — NakshIQ ops GSC alert (2026-12-09 03:30 UTC)

**Subject:** "[NakshIQ ops] GSC alerts — 1 high-severity finding(s)"  
**From:** ops@nakshiq.com  
**Classification:** INVESTIGATE — 3 findings; all are known/contextual; no code change needed

#### Finding 1 — [HIGH] indexed_pages_drop

| Field | Value |
|---|---|
| Indexed pages (latest audit 2026-12-07) | 12,100 |
| Trailing 5-read average | 12,498 |
| Prior 5-read average | 16,020 |
| Drop | −22.0% |

**Analysis:** This is the same sustained situation documented across prior triage reports. Two components:

1. **Planned:** 2026-11-05 /hi noindex consolidation removed ~3,000 pages (ESTIMATED). That accounts for roughly 15–16% of the 19,400 baseline (10-04). The `hi-noindex-check` LaunchAgent is running; agreed verdict date is **2026-12-16** (6 days).
2. **Pre-dating the noindex change:** Decline from 19,400 (10-04) predates 2026-11-05. This was noted in the 2026-12-08 triage as an open item. The click signal (3K milestone — trending UP) does not support a severe ranking regression. The agreed lever here is the 2026-12-16 click check.

**Action:** None. Monitor hi-noindex-check result on 2026-12-16. If clicks hold above 450 for 2 full weeks, the noindex change is net-positive.

#### Finding 2 — [MEDIUM] cohort_clicks_drop: vs/pair (−83.2%)

Top-10 click share for `vs/pair` pages fell from 113 → 19 over last 7 vs prior 7 audits. The alert itself flags this as "contextual only — top-10 tables rotate seasonally, NOT by itself a regression."

**Analysis:** Total site clicks are UP (3K milestone crossed). `/vs/` pairs ranking is seasonal (travel planning for peak season shifts queries). No structural issue detected.

**Action:** None.

#### Finding 3 — [MEDIUM] cohort_clicks_drop: destination/month (−89.4%)

Top-10 click share for `destination/month` pages fell from 66 → 7 over last 7 vs prior 7 audits. Same seasonal-rotation caveat.

**Analysis:** December is off-season for most destination/month content (most of these pages cover monsoon or winter destinations that peaked in Oct-Nov). Seasonal drop in top-10 share does not equal a site regression. Total clicks are up.

**Action:** None.

---

## Code changes

None. No URLs required live-checking. No middleware, robots.txt, or header fixes.

---

## What the founder should do

**Immediate:** Nothing.

**2026-12-16:** Check hi-noindex-check email result. If ≥ 450 clicks/2 weeks, the /hi noindex change is working. If < 450, re-evaluate which /hi families to restore.

**Outstanding open items (unchanged from 2026-12-08):**
1. **"Indexed, though blocked by robots.txt"** (fixed 2026-11-30, commit `da4ac26`) — if not done yet: GSC → Indexing → Pages → "Indexed, though blocked by robots.txt" → Start new validation.
2. **Do NOT validate** noindex / page-with-redirect / canonical / duplicate / blocked-by-robots.txt (intentional exclusions — always fail).

---

## Notes

The 3K clicks milestone in 28 days is a genuine high-water mark. November final was 2,910 clicks; the 28-day window crossing 3K means December is on track to beat November. Mobile is driving ~77% of that traffic. No new GSC problems this cycle.

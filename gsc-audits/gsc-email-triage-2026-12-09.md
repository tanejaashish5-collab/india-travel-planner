# GSC Email Triage — 2026-12-09

Run date: 2026-12-09 ~09:32 UTC (morning run)  
Prior triage: `gsc-email-triage-2026-12-08.md` (Nov performance report — no action)

---

## Emails seen

| Search | Result |
|---|---|
| `from:sc-noreply@google.com newer_than:2d` | 2 results (1 already covered in 2026-12-08) |
| `from:ops@nakshiq.com subject:GSC newer_than:2d` | 1 result |

**New emails (not in prior triage):**

---

### Email 1 — Congrats: 3K clicks in 28 days (2026-12-09 08:06 UTC)

**Subject:** "Congrats on reaching 3K clicks in 28 days!"  
**From:** sc-noreply@google.com  
**Classification:** CONGRATS / MILESTONE — no action required

nakshiq.com reached 3,000 clicks from Google Search in the 28 days ending Dec 7, 2026. This is a milestone above the 2,910 clicks in November's monthly report.

---

### Email 2 — NakshIQ ops GSC alerts (2026-12-09 03:30 UTC)

**Subject:** "[NakshIQ ops] GSC alerts — 1 high-severity finding(s)"  
**From:** ops@nakshiq.com  
**Latest audit date:** 2026-12-07 · Indexed pages: 12,100

**Findings:**

| Severity | Rule | Detail |
|---|---|---|
| HIGH | indexed_pages_drop | -22.0% drop (trailing 5-read avg 12,498 vs prior 5-read avg 16,020) |
| MEDIUM | cohort_clicks_drop | vs/pair cohort: 83.2% drop in top-10 click share (113→19) |
| MEDIUM | cohort_clicks_drop | destination/month cohort: 89.4% drop in top-10 click share (66→7) |

**Classification: EXPECTED / KNOWN PATTERN — no code fix needed**

**indexed_pages_drop:** The drop is partly accounted for by the deliberate /hi noindex consolidation on 2026-11-05 (~3,000 pages removed, estimated). The alert email itself states "The agreed check is clicks, watched by hi-noindex-check (result 2026-12-16)." Per CLAUDE.md: "It is a regression only if English or kept /hi families fall." The hi-noindex-check LaunchAgent watches clicks and will email Ashish under 450 clicks for 2 full weeks, with final verdict on 2026-12-16. The underlying page count (12,100) was 12,498 avg before — consistent with the noindex removal accounting for most of this. No code action before 2026-12-16.

**cohort_clicks_drop (vs/pair, destination/month):** The alert email explicitly notes "top-10 tables rotate seasonally, so this is NOT by itself a regression." November clicks total was 2,910 (per prior triage) and the milestone email confirms 3,000 clicks in 28 days — total clicks are healthy, so top-10 rotation is seasonal churn, not a signal.

---

## Code changes

None. All findings are expected patterns or deliberate behavior. No URLs required live-checking.

---

## What the founder should do

**No new GSC UI actions required today.**

Watch for:
1. **2026-12-16**: Final verdict from `hi-noindex-check` on the indexed_pages_drop / /hi noindex. If clicks have held above 450 for 2 full weeks, the consolidation was safe. If under, investigate which /hi families to restore.

**Outstanding open items from prior triages (unchanged):**
1. **"Indexed, though blocked by robots.txt"** (fixed 2026-11-30, commit `da4ac26`) — if not done yet, go to GSC → Indexing → Pages → "Indexed, though blocked by robots.txt" → Start new validation.
2. **Do NOT validate** noindex / page-with-redirect / canonical / duplicate / blocked-by-robots.txt (intentional exclusions — always fail).

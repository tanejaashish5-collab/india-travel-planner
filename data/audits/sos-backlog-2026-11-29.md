# SOS backlog run: 3 numbers sourced

**Date:** 2026-11-29
**Trigger:** scheduled sos-backlog run
**Outcome:** 3 numbers sourced across 5 rows. No number_changed rows. 7 candidates dropped
(confirmed not matchable from this environment or via known dead ends).

---

## Backlog at start

| status | count |
|---|---|
| needs_source | 149 |
| source_unreachable | 15 |
| number_changed | 0 |

---

## Source_unreachable triage

15 rows, all with existing `source_map` entries. Tested each URL from AU:

| URL | Status | Action |
|---|---|---|
| westkameng.nic.in/helpline/ | 200 — numbers still present | Already in source_map with correct URL — script skips; Monday cron clears |
| mon.nic.in/helpline/ | 200 — number still present | Same — already recorded |
| chamoli.gov.in/disaster-management/ | 200 — numbers still present | Same — already recorded |
| westtripura.gov.in/helpline/ | 000 (geo-blocked from AU) | Still unreachable |
| champhai.nic.in/helpline/ | 000 | Still unreachable |
| charaideo.assam.gov.in | 000 | Still unreachable |
| dimahasao.assam.gov.in | 000 | Still unreachable |
| jorhat.assam.gov.in | 000 | Still unreachable |
| majuli.assam.gov.in | 000 | Still unreachable |
| forest.assam.gov.in | 000 | Still unreachable |
| goatourism.gov.in/contact-us/ | 403 | Still unreachable |
| forest.rajasthan.gov.in | 000 (timeout) | Still unreachable |

The three accessible rows (westkameng, mon, chamoli) have their numbers confirmed on live pages
and already carry correct `source_map` entries. `sos-source-map-insert.mjs` skips rows where
`existing.url === c.url` — Monday's cron will re-fetch these and stamp `auto_verify_status =
confirmed` automatically. No manual write needed.

---

## Needs_source discovery and confirmation

Extracted 267 distinct numbers from `auto_verify_note` across 149 needs_source rows. Selected
the top 10 highest-leverage numbers (each shared by multiple destinations) and split into
3 Sonnet discovery agents. Agents returned 10 candidate `{number, url}` pairs. Each was
independently re-fetched and run through Python replicas of `extractPageTokens` +
`numberMatchesPage` from `apps/web/src/lib/sos-verify.ts` before the insert script ran.

### Confirmed (3)

| Number | Field | Source URL | Quote |
|---|---|---|---|
| 04865231587 | mountain_rescue | https://idukki.nic.in/en/emergencycontacts/ | "Wildlife Warden, Eravikulam, Munnar 04865 231587" |
| 04362230121 | rescue_contact | https://thanjavur.nic.in/helpline/ | "Collectorate Board 04362-230121, 230122 Police Control Room" |
| 04175232260 | rescue_contact | https://tiruvannamalai.nic.in/helpline/ | "Collectorate Board : 04175- 232260" |

`sos-source-map-insert.mjs` re-fetched all three URLs independently and confirmed the digits
appear on the live pages. 3 numbers written, 5 rows updated (5 number-row pairs —
`04865231587` appears in `munnar` + at least one other destination row).

### Dropped (7)

| Number | Tried | Reason dropped |
|---|---|---|
| 01374222126 | uttarkashi.nic.in/disaster-management/ | Page has the number as "01374-222722/ 222126" — the "/" separator is not in `extractPageTokens`'s join set `[\s\-().]`, so groups don't join. Standalone "222126" is 6 digits but no phone label precedes it → not extracted as a token. No alternate official URL found. |
| 02781077 | bhavnagar.nic.in/helpline/ | Stored number is 8 digits; page prints "+91 278 1077" → joined token is "2781077" (7 digits). `numberMatchesPage` rule: `if (digits.length < 10) return false` after the exact check — no tail matching for 8-digit numbers. Cannot match. |
| 04365253000 | nagapattinam.nic.in/helpline/ | Page shows "04365 – 253000" with Unicode en-dash `–`; the dash is not in the join set → groups not joined → no 11-digit token formed. |
| bhavnagar.nic.in/disaster-management/ | — | JS-rendered page; no phone content in raw HTML. Agent claim discarded. |
| 03803222253 | — | Known dead end (District Hospital Roing) — excluded from run per standing instruction. |
| 04545240581 | — | Known dead end (Govt Hospital Palani) — excluded. |
| 04172232538 | — | Known dead end (Govt HQ Hospital Walajah) — excluded. |

---

## Tokeniser notes (for future runs)

Three numbers failed due to token extraction edge cases, not dead numbers:

1. **Slash separator** (`01374-222722/ 222126`): a number split across a slash won't join. If a
   future run finds an alternate page for this number that uses a hyphen or space separator, it
   will confirm cleanly.
2. **8-digit stored + 7-digit page token** (`02781077`): district pages often print the full
   STD+local number, but bhavnagar.nic.in prints "+91 278 1077" which normalises to 7 digits.
   `numberMatchesPage` has no path for numbers < 10 digits outside exact match — by design,
   to prevent false positives on short codes.
3. **En-dash separator** (`04365 – 253000`): Unicode `–` (U+2013) is not in the join regex.
   A variant page printing "04365-253000" (ASCII hyphen) would match.

---

## Nothing to escalate

No stored emergency number was found wrong on a live page. The 12 geo-blocked
source_unreachable URLs remain unreachable from Australia; this is not evidence the numbers
changed. No `number_changed` rows at any point in this run.

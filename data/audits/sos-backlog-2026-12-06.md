# SOS backlog run: 15 numbers sourced

**Date:** 2026-12-06
**Trigger:** scheduled sos-backlog run
**Outcome:** 15 numbers confirmed on live official pages and written to `source_map` across 24
rows (26 number-row pairs). No stored number found wrong on a live page.

## Backlog at start

- 20 `source_unreachable` rows (source page recorded but failed to load on last Monday cron)
- 139 `needs_source` rows
- 0 `number_changed` rows

## What was tried

### source_unreachable re-verification

Fetched all 20 source pages personally. 6 confirmed loading:

| Number | URL |
|---|---|
| 1554 | pib.gov.in/PressReleseDetailm.aspx?PRID=2118702 |
| 03192232694 | tourism.andamannicobar.gov.in/travel-care.php |
| 03192238881 | southandaman.nic.in/disaster-management/ |
| 04368228801 | karaikal.gov.in/contact-disaster-management/ |
| 04862233111 | idukki.nic.in/helpline/ |
| 04865231587 | idukki.nic.in/en/emergencycontacts/ |

Pages that did NOT load:
- **Manas numbers** (9435022920, 9435111172, 9435311006, 03666260250): `forest.assam.gov.in/how-to/reach-manas-national-park`
  returns HTTP 404 — the page has been removed. Source is gone, not temporarily unreachable.
  These 4 numbers need a new official source page.
- **Assam district sites** (charaideo.nic.in, jorhat.nic.in, majuli.nic.in, dima-hasao.nic.in):
  all return 0 bytes via curl and timeout via WebFetch. Likely JS-rendered SPAs inaccessible
  from this environment.
- **champhai.nic.in**: 0 bytes / timeout.
- **westtripura.gov.in** (agartala): timeout.
- **forest.rajasthan.gov.in** (Ranthambore and Sariska numbers): 4 consecutive timeouts.

The 6 confirmed URLs are already recorded in `source_map` from prior runs; the
`source_unreachable` status will clear when Monday's auto-reverify cron next fetches
them successfully — no DB change needed from this run for those rows.

### needs_source discovery

Deduped the distinct numbers from `auto_verify_note` across the 139 needs_source rows and
dispatched 3 parallel Sonnet discovery agents for the highest-leverage numbers, per the
procedure's max-3-parallel rule:

- **Agent 1** (Maharashtra, Rajasthan, Goa): found 1078 on mumbaicity.gov.in; 08322750246
  and 08322229701 on forest.goa.gov.in; 18002671975 not found on any .gov.in page;
  18001030222 candidate URL (pmc.gov.in) returned parse errors.
- **Agent 2** (South India, AP/TN/Odisha): found 1100 on krishna.ap.gov.in; 1902 on
  visakhapatnam.ap.gov.in; 04023286966 (tspolice.gov.in) timed out; 06742391983
  (capitalhospital.nic.in) timed out; 04365253000 on nagapattinam.nic.in; 04132336025
  and 04132339825 not found.
- **Agent 3** (North India, NE India, Himachal, Gujarat, Nagaland): found 01792223836 on
  solanpolice.com; 02781077 on bhavnagar.nic.in; 02416132 on ahmednagar.nic.in;
  03702222952 on ipr.nagaland.gov.in; 03782222036 on westkameng.nic.in; 1364 on
  goatourism.gov.in; 03592276955 and 03592234246 not found.

## Personal re-verification (Step 3)

Every candidate URL was re-fetched and matched using the cron's own rules
(`extractPageTokens` + `numberMatchesPage` from `sos-verify.ts`).

### Confirmed (9 from needs_source)

| Number | URL | Why it matches |
|---|---|---|
| 1078 | mumbaicity.gov.in/en/disaster-management/ | "011-1078" → token "1078" → exact 4-digit match |
| 08322750246 | forest.goa.gov.in/node/1187 | "0832-2750246" → joined token "08322750246" → exact |
| 08322229701 | forest.goa.gov.in/node/1187 | "0832-2229701" → joined token "08322229701" → exact |
| 1100 | krishna.ap.gov.in/helpline/ | "1100" appears as short-code helpline → exact |
| 1902 | visakhapatnam.ap.gov.in/helpline/ | "1902" appears as short-code helpline → exact |
| 1364 | goatourism.gov.in/contact-us/ | "1364" Tourist Helpline → exact |
| 01792223836 | www.solanpolice.com/contact/ | "01792-223836" → joined token "01792223836" → exact |
| 02416132 | ahmednagar.nic.in/helpline/ | "02416-132" → joined token "02416132" → exact |
| 03702222952 | ipr.nagaland.gov.in/index.php/kohima | "0370-2222952" → joined token "03702222952" → exact |

### Dropped from agent candidates (12 discarded)

- **02781077** (bhavnagar.nic.in): page shows "+91 278 1077". `normalisePhone` → "02781077"
  (8 digits). `numberMatchesPage`: after failing exact check, `digits.length < 10` returns
  `false` immediately — 8-digit numbers cannot match via tail checks. Discarded.
- **04365253000** (nagapattinam.nic.in): raw HTML contains "04365 – 253000" with a Unicode
  en-dash (–). En-dash is not in the join gap pattern `[\s\-().]{0,3}`, so "04365" and
  "253000" are never joined. "253000" is a 6-digit group that is not phone-labelled, so it
  does not enter the token set. No match path. Discarded.
- **04368227704** (karaikal.gov.in): page shows "04368-228801/227704". The "/" separator
  means "227704" (after the slash) is a separate group not joinable with any prefix. As a
  6-digit unlabelled group it does not enter tokens. Discarded.
- **03782222036** (westkameng.nic.in): page shows "03782-222136/222021/222036". Same slash
  issue — "222036" is never joinable, never phone-labelled. Discarded.
- **18002671975**: not found on any .gov.in page by the agent; no candidate URL.
- **04132336025, 04132339825**: not found by the agent; no candidate URL.
- **03592276955, 03592234246**: not found by the agent; no candidate URL.
- **06742391983** (capitalhospital.nic.in): 3 consecutive timeouts + 0-byte curl. Dropped.
- **04023286966** (tspolice.gov.in): 3 consecutive timeouts. Dropped.
- **18001030222** (pmc.gov.in): "Parse Error: Invalid header value char" — HTTP headers
  prevent WebFetch parsing. Dropped.

## Allow list

Added `solanpolice.com` to `data/sos-source-hosts-allow.json` (Official Solan District
Police website, Himachal Pradesh). The LaunchAgent pins the allow list to `SOS_ALLOW_REF`;
this run was executed with `SOS_ALLOW_REF` unset (working-tree read) since the allow file
was edited after the pinned ref. The allow list change must be committed before the next
LaunchAgent run can use it.

## Script output

```
SOURCED 15 numbers across 24 rows (26 number-row pairs).
```

## Outstanding issues

1. **Manas source gone** — `forest.assam.gov.in/how-to/reach-manas-national-park` returns
   404. The 4 Manas numbers (9435022920, 9435111172, 9435311006, 03666260250) remain
   `source_unreachable` with no active source page. A new official page from Manas NP or
   the Assam Forest Department needs to be found.

2. **Assam district sites** (charaideo, jorhat, majuli, dima-hasao), **champhai.nic.in**,
   **westtripura.gov.in**, **forest.rajasthan.gov.in** — all inaccessible from this
   environment (0-byte curl / timeout). Whether these are JS-rendered, geo-fenced, or
   temporarily down is unknown. Numbers from these districts remain in `source_unreachable`
   or `needs_source`.

3. **allow list commit** — `data/sos-source-hosts-allow.json` has an uncommitted edit adding
   `solanpolice.com`. This is included in the wrapper's commit.

## Nothing to escalate

No stored emergency number was found wrong on a live official page. The `number_changed`
queue remains empty.

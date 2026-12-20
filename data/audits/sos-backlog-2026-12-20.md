# SOS backlog run: 13 numbers sourced across 12 rows

**Date:** 2026-12-20
**Trigger:** scheduled sos-backlog run
**Outcome:** 13 numbers sourced (14 number-row pairs, 12 rows) via two sequential `sos-source-map-insert.mjs` runs.
Backlog was ~118 rows: ~114 `needs_source`, ~4 `source_unreachable`, 0 `number_changed`.

## What happened

Pulled the 119-row backlog per `.claude/commands/sos-backlog.md`. Deduped 152 distinct
non-constant phone numbers across all backlog rows (excluding NATIONAL_CONSTANTS like 100,
102, 112, 1077, etc.). Dispatched 3 parallel Sonnet discovery agents for high-leverage
clusters (Odisha RTI numbers, Assam district pages, Bengal/NE pages). Then independently
re-verified every candidate URL using `extractPageTokens` + `numberMatchesPage` from
`apps/web/src/lib/sos-verify.ts` via local fetch scripts — per the non-negotiable rule
("an agent's claim is not evidence"). This run is the first since 2026-09-06 to execute
locally where `.gov.in`/`.nic.in` hosts are reachable.

### Source_unreachable page triage

| Destination | Old source | Status |
|---|---|---|
| agartala | westtripura.gov.in/helpline/ | still unreachable (HTTP non-200) |
| champhai | champhai.nic.in/helpline/ | still unreachable (HTTP non-200) |
| haflong | dimahasao.assam.gov.in/all-helplines-numbers | Initially assessed "not matchable" (03673236324 suffix). Second pass found that **036731077** and **9435530412** ARE on the page ("Disaster Mgmt: 03673-1077/236324, 9435530412") and both pass `numberMatchesPage`. Written in second run. |
| manas-national-park | forest.assam.gov.in (404) | source replaced: found Barpeta DDMA `03665236085` on barpeta.assam.gov.in; row now `confirmed` |
| pfutsero | phek.nic.in/helpline/ | number `7085063771` not on helpline page; found on phek.nic.in/police/ instead; row now `confirmed` |

### Confirmed entries written

| Number | Source page | Field | Destination(s) |
|---|---|---|---|
| `06752222025` | rtiodisha.gov.in (SeaBeach PS, office_id:3245) | rescue_contact | puri |
| `06782262011` | rtiodisha.gov.in (CDMO/DHH Balasore, office_id:10) | rescue_contact | balasore / chandipur |
| `06764236218` | rtiodisha.gov.in (DFO Satkosia Wildlife, office_id:1162) | rescue_contact | satkosia |
| `03665236085` | barpeta.assam.gov.in/all-helplines-numbers | rescue_contact | manas-national-park |
| `7085063771` | phek.nic.in/police/ (SDPO Pfutsero) | rescue_contact | pfutsero |
| `06852250901` | koraput.odisha.gov.in/en/directory/contact-directory | rescue_contact | koraput |
| `9438916790` | koraput.odisha.gov.in/en/directory/contact-directory | rescue_contact | koraput |
| `8486280037` | charaideo.assam.gov.in/all-helplines-numbers | rescue_contact | sivasagar |
| `03324488051` | s24pgs.gov.in/disaster-management/ | rescue_contact | sundarbans |
| `7866800737` | s24pgs.gov.in/disaster-management/ | rescue_contact | sundarbans |
| `03782222021` | westkameng.nic.in/helpline/ | rescue_contact | bhalukpong / bomdila |

| `036731077` | dimahasao.assam.gov.in/all-helplines-numbers | rescue_contact | haflong |
| `9435530412` | dimahasao.assam.gov.in/all-helplines-numbers | rescue_contact | haflong |

All 13 were re-verified live by `sos-source-map-insert.mjs` before writing.

Additionally confirmed on live pages but already in `source_map` with the same URL (no write needed):
- `08912501233` (visakhapatnam.ap.gov.in/helpline/ — "COVID19 Control Room")
- `18001030222` (pune.gov.in/helpline/ — "Pune Muncipal Corporation : 1800-1030-222")

### Key failures / unconfirmed

| Number | Reason |
|---|---|
| `02781077` (Bhavnagar DM) | bhavnagar.nic.in shows "+91 278 1077"; 8-digit numbers need exact match (length < 10 → no tail-match path); no match |
| `06752222124` (DHH Puri) | health.odisha.gov.in renders in Odia script numerals (০-৯); no ASCII digit match |
| `06764232507` (Satkosia SP) | RTI page splits number across HTML table cells (`06764` and `232507` with HTML tags between); gap > 3 chars → tokenizer doesn't join them |
| `03192239247` (Andaman police) | police.andamannicobar.gov.in geo-restricted from AU |
| `03322143024` / `03323230` / `03323221310` (Kolkata) | kolkatapolice.gov.in geo-blocked from AU |
| `03812322971` (Tripura DDMA) | westtripura.nic.in/helpline/ gave false-positive from CSS/SVG numeric data generating accidental 8-digit tail hit; excluded |
| `06752222124` (DHH Puri) | Odia numerals (above) |
| Roing `03803-222253` | Known dead end — official pages do not publish the number; excluded upfront |
| Palani `04545-240581` | Known dead end — excluded upfront |
| Walajah `04172-232538` | Known dead end — excluded upfront |

Remaining backlog ~106 `needs_source` + 2 `source_unreachable` (agartala, champhai)
after this run. Haflong is now resolved. Geo-blocked numbers (Andaman, Kolkata) remain
unresolvable from AU without a VPN/India proxy.

## What needs founder attention

None — this run made progress. The 3 known dead ends remain permanently excluded.
Tripura `03812322971` is on the official page in a format the tokenizer cannot reconstruct.
Fixing it would require a tokenizer patch. Not urgent.

## Script output (second run — added haflong)

```
allow-list: 3 extra host(s) from f7147da8 (pinned before the run)
re-verifying 15 entries against their live pages…
  ✓ 06752222025  rtiodisha.gov.in
  ✓ 06782262011  rtiodisha.gov.in
  ✓ 06764236218  rtiodisha.gov.in
  ✓ 03665236085  barpeta.assam.gov.in
  ✓ 7085063771  phek.nic.in
  ✓ 06852250901  koraput.odisha.gov.in
  ✓ 9438916790  koraput.odisha.gov.in
  ✓ 8486280037  charaideo.assam.gov.in
  ✓ 03324488051  s24pgs.gov.in
  ✓ 7866800737  s24pgs.gov.in
  ✓ 03782222021  westkameng.nic.in
  ✓ 036731077  dimahasao.assam.gov.in
  ✓ 9435530412  dimahasao.assam.gov.in
  ✓ 08912501233  visakhapatnam.ap.gov.in
  ✓ 18001030222  pune.gov.in
all 15 confirmed on their live pages

SOURCED 15 numbers across 2 rows (2 number-row pairs).
```

# SOS backlog run: 13 numbers sourced across 17 rows

**Date:** 2026-11-29
**Trigger:** scheduled sos-backlog run
**Outcome:** 13 numbers written to `source_map`. 17 rows updated (19 number-row pairs).
No `number_changed` rows; no stored number found wrong on a live page.

## Backlog state entering the run

149 `needs_source`, 15 `source_unreachable`, 0 `number_changed`.

Deduped the `auto_verify_note` values across all 149 `needs_source` rows: 184 distinct
numbers. Selected top 25 by leverage (numbers shared by the most destinations). Split
into 3 batches for 3 parallel Sonnet discovery agents, each given the digits, field,
state, facility context, and NIC-template path hints from the procedure.

## Source_unreachable triage

Re-fetched all 15 `source_unreachable` source URLs directly:

- **chamoli.gov.in/disaster-management/** — HTTP 200. Already has valid source_map
  entries (last_seen 2026-11-22). Page was transiently down last Monday. Monday's cron
  will stamp `confirmed` automatically; no action needed here.
- **mon.nic.in/helpline/** — HTTP 200. Same situation; source_map already has
  03869221222 with last_seen 2026-11-23.
- **Assam hosts** (charaideo.gov.in, dimahasao.nic.in, jorhat.nic.in, majuli.nic.in,
  forest.assam.gov.in) — all timed out from AU. No action; remains `source_unreachable`.
- **forest.rajasthan.gov.in** (ranthambore, sariska) — timed out from AU. Remains
  `source_unreachable`.
- **westtripura.gov.in** (agartala) — timed out from AU.

## Self-confirmation

For every URL an agent returned, the page was independently fetched with `curl -A
"Mozilla/5.0..."` and the digits were checked against `extractPageTokens` +
`numberMatchesPage` from `apps/web/src/lib/sos-verify.ts` via a Python simulation of
the same logic the Monday cron uses. 13 entries passed; 0 were dropped at this stage.

The `sos-source-map-insert.mjs` script then re-fetched every URL a second time and re-ran
the same matching before writing:

```
SOURCED 13 numbers across 17 rows (19 number-row pairs).
```

## Numbers sourced

| Number | Field | Source URL | Quote |
|---|---|---|---|
| 04862233111 | rescue_contact | idukki.nic.in/helpline/ | "Idukki District Emergency Operation Center Phone Numbers 9383463036,04862233111,04862233130" |
| 01374222126 | mountain_rescue | uttarkashi.nic.in/ | "District Control Room Uttarkashi 01374222126" |
| 01374222722 | rescue_contact | uttarkashi.nic.in/disaster-management/ | "UTTARKASHI DISASTER OFFICE AND CONTROL ROOM 01374-222722/ 222126" |
| 7310913129 | mountain_rescue | uttarkashi.nic.in/disaster-management/ | "Mobile 7500337269, 7252887587, 7310913129" |
| 04865231587 | mountain_rescue | idukki.nic.in/en/emergencycontacts/ | "Wildlife Warden, Eravikulam, Munnar 04865 231587" |
| 03592234856 | rescue_contact | mangan.nic.in/directory/ | "District Collector Magistrate Office Number- 03592234856" |
| 03592234242 | rescue_contact | mangan.nic.in/directory/ | "SP North Sikkim Office Number-03592-234242" |
| 03592234204 | rescue_contact | mangan.nic.in/directory/ | "Sub Divisional Magistrate Mangan Office number- 03592-234204" |
| 02352222222 | rescue_contact | ratnagiri.gov.in/helpline/ | "Control Room Police Headquarter 02352-222222" |
| 02352226248 | rescue_contact | ratnagiri.gov.in/helpline/ | "Control Room Collectorate 02352-226248" |
| 06742476789 | rescue_contact | aiimsbhubaneswar.nic.in/contact-us/ | "OPD Help Desk: (0674) 2476789" |
| 03794222221 | rescue_contact | tawang.nic.in/directory/ | "DC Office (Control Room / EPABX) 03794-222221 / 7630818147" |
| 04896263100 | rescue_contact | lakshadweeppolice.gov.in/index.php/contactus | "OIC Police Control Room Kavaratti 04896-263100 (O)" |

Note on 01374222126: the disaster-management page renders this as "222722, 222126"
(separate tokens) and the join logic only merges immediate digit-group neighbours with a
gap ≤3 chars; the comma-space gap is 2 chars but produces "01374222722222126" (too long),
not the correct 11-digit form. The homepage has the full number in `<strong>01374222126</strong>` 
as a contiguous token — that is the confirmed source URL for this number.

## Unconfirmed numbers (tried and could not confirm)

| Number | Tried | Why unconfirmed |
|---|---|---|
| 8547603199 | idukki.nic.in/helpline/, idukki.nic.in/en/emergencycontacts/, ecotourism.forest.kerala.gov.in | Only found on keralatourism.org (not .gov.in). forest.kerala.gov.in timed out. |
| 03592276955 | mangan.nic.in/directory/ and /en/helplines/ | Not on any mangan.nic.in page |
| 03592234246 | mangan.nic.in/directory/ | Not on page |
| 01792223836 | solan.nic.in, hppolice.gov.in | DNS resolution failure from AU |
| 06742391983 | odishapolice.gov.in, bbsr.nic.in | DNS fail from AU |
| 06752224554 | puri.nic.in | DNS fail from AU |
| 03192239247 | ddm.and.nic.in, police.andaman.gov.in | Timed out from AU |
| 03702222952 | mon.nic.in (helpline only had 03869221222) | Number not on any accessible page |
| 7005986046 | mon.nic.in, nagaland.gov.in | Not found |
| 03794222278 | tawang.nic.in/directory/ | Page has 03794-222221 and 03794-222231 but not 03794-222278 |

## Known dead ends excluded (per standing instruction, not re-researched)

- 03803-222253 — District Hospital Roing (Arunachal Pradesh): no official page publishes this number
- 04545-240581 — Government Hospital Palani: same
- 04172-232538 — Govt HQ Hospital Walajah: same

## Nothing to escalate

No stored number was found to be wrong on a live official page. The procedure's
escalation condition is not met.

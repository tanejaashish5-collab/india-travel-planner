# Freshness review 2026-12-30

Batch: 13 destinations — all carried `notice_text` entries expiring 2027-01-02 (3 days).
Validation: `would stamp 12 · corrections=0 · queued=0 · dropped=0 · unreviewed=1`

---

## Results table

| id | verdict | key sources | what was checked |
|---|---|---|---|
| yamunotri | confirmed — notice renewed | etvbharat.com (Nov 11 2026, NEWS_HOSTS) · sacredyatra.com | Temple still closed for winter, idol at Kharsali winter seat. Reopens ~May 9 2027 (Akshaya Tritiya). No early reopening news found. Same notice text renewed. |
| tamenglong | confirmed — notice renewed | eastmojo.com (Sep 21 2026, NEWS_HOSTS) · theshillongtimes.com (Dec 29 2026) | Manipur conflict ongoing Dec 2026. Tamenglong peace committee first meeting only 23 Nov 2026. Adjacent Kamjong district had 7 Naga civilians killed Dec 29. Same notice text renewed. |
| tiruparankundram | confirmed — notice renewed | aninews.in (Dec 10 2026, NEWS_HOSTS) · urgent.news (Dec 2 2026) | SC administration confirmed in place, 400+ CRPF deployed as of late Dec. Dress code enforced. Same notice text renewed. |
| dzongu | confirmed — notice renewed | sentinelassam.com (NEWS_HOSTS) · northeastlivetv.com (Dec 2026) | Sikkim online permit system (Notification 127/Home/2026) confirmed going live 1 Jan 2027. Operator training workshops Dec 17–18 2026. Same notice text renewed. |
| mollem | confirmed — notice NOT renewed | goa.gov.in (official) · curlytales.com | Dudhsagar Falls open and operating in peak season (Oct–May). No closure or booking rule changes found. No authoritative NEWS_HOSTS source found for renewal. Notice expires Jan 2 — falls-open state is normal for January and no emergency exists. |
| kedarnath | confirmed — notice renewed | newsonair.gov.in (Nov 11 2026, .gov.in) · odishaconnect.com | Temple confirmed closed from 11 Nov 2026, doli at Omkareshwar Temple Ukhimath. 2027 opening date announced on Mahashivratri (6 Mar 2027), expected ~May 2027. Same notice text renewed. |
| jaisalmer | confirmed — notice renewed | freepressjournal.in (Oct 2026, NEWS_HOSTS) · journeyfork.com | Forest Department night-entry ban on Sam + Kanoi dunes within DNP confirmed still in force through Dec 2026 and New Year peak season. No reversal order found. Same notice text renewed. |
| ooty | confirmed — notice updated | coimbatore.nic.in (Dec 3, .nic.in official) · theprint.in (mid-Dec, NEWS_HOSTS) | NH181 restriction updated: post-Dec 16 both directions permitted for light vehicles (downhill with 6am–8pm window, per indianopinion.org non-authoritative). "One-way" language removed; replaced with "restrictions" to accurately describe the evolving situation. Full restoration ongoing. Notice text updated. |
| loktak-lake | confirmed — notice renewed | gov.uk (official .gov) · eastmojo.com (Dec 4 2026, NEWS_HOSTS) | UK FCDO advisory for Manipur unchanged at "advise against all but essential travel", last updated 7 Oct 2026. No lift found in Dec 2026. Same notice text renewed. |
| ukhrul | confirmed — notice renewed | eastmojo.com (Dec 10 2026, NEWS_HOSTS) · deccanherald.com (Dec 19 2026, NEWS_HOSTS) | NH-202 ambush bodies handed to families Dec 10; perpetrators still at large. Dec 7 gunfire already in notice. Dec 19 Deccan Herald confirms ongoing Manipur violence. Same notice text renewed. |
| ambaji | SKIPPED — no authoritative source | gujaratsamachar.com (not NEWS_HOSTS) · hindutone.com (not NEWS_HOSTS) | Ropeway suspension from Jan 1 2027 confirmed by multiple Gujarat sources (Gujarat Samachar, Sandesh, Chitralekha, Hindutone) but none qualify as NEWS_HOSTS/OFFICIAL_HOSTS. No national outlets (NDTV, ANI, Hindustan Times) covered the story. devasthan.gujarat.gov.in does not exist; banaskantha.nic.in has no announcement. Validator dropped entry. Notice expires Jan 2 — ropeway closes Jan 1. |
| valley-of-flowers | confirmed — notice renewed | freepressjournal.in (Oct 31 2026, NEWS_HOSTS) · hikiepsyche.com | Park closed Oct 31 2026, record 35,261 visitors. Reopens June 1 2027. Hemkund Sahib also closed. Same notice text renewed. |
| shimla | confirmed — notice renewed | tribuneindia.com (Dec 2026, NEWS_HOSTS) · thechenabtimes.com (Dec 4 2026) | Tribune India confirms 10 trains suspended until Jan 20 2027. Bridge No. 57 restoration ongoing. No early resumption reported. Same notice text renewed. |

---

## Corrections

### ooty — notice_text updated
- **current:** "NH181 (Mettupalayam–Ooty ghat road) partially reopened on 3 December 2026 for light vehicles after a landslide closure. Traffic is one-way during specified time slots."
- **proposed:** "NH181 (Mettupalayam–Ooty ghat road) under restoration after a December 2026 landslide; light vehicles permitted with restrictions, heavy vehicles banned. Full restoration ongoing."
- **sources:**
  - https://coimbatore.nic.in/traffic-permitted-with-restrictions-on-mettupalayam-barliyar-coonoor-road-from-3-december-district-collector-announces/ — District Collector official notice: LMVs permitted, goods vehicles/lorries banned
  - https://theprint.in/india/udhayanidhi-slams-tvk-govt-over-delay-in-restoring-mettupalayam-coonoor-ghat-road/3130603/ — Full restoration pending mid-Dec 2026
- **rationale:** Post-Dec 16, downhill direction (Coonoor→Mettupalayam) also opened for light vehicles 6am–8pm per indianopinion.org (non-authoritative secondary). "One-way" is no longer accurate; "restrictions" covers both the pre- and post-Dec 16 state correctly.

---

## Skipped IDs with reason

| id | reason |
|---|---|
| ambaji | No NEWS_HOSTS or OFFICIAL_HOSTS source found for Gabbar Hill ropeway suspension. gujaratsamachar.com and hindutone.com (not on NEWS_HOSTS) are the only outlets that covered the Jan 1 2027 closure. devasthan.gujarat.gov.in does not resolve; banaskantha.nic.in has no announcement. National outlets (NDTV, ANI, Hindustan Times, News18) did not cover this story. Notice expires Jan 2 — one day after the ropeway closes. Manual follow-up recommended: a NEWS_HOSTS source for this closure should be found and the notice renewed manually, or the notice period extended if the system allows. |

## Wrapper outcome

```
stamped 12: yamunotri, tamenglong, tiruparankundram, dzongu, mollem, kedarnath, jaisalmer, ooty, loktak-lake, ukhrul, valley-of-flowers, shimla
RESULT stamped=12 valid=12 corrections=0 queued=0 queueable=0 escalated=0 dropped=0 unreviewed=1
```

# Freshness review 2026-12-16

Batch: 5 destinations. All 5 had expiring or recently-expired notices (or were last reviewed >6 months ago), so all warranted active corrections. Validation: queueable=5 escalated=0 dropped=0.

## Destination table

| id | verdict | sources (host) | what was checked |
|----|---------|----------------|-----------------|
| moreh | needs_correction | thewire.in (Oct 11, 2026) · gov.uk/foreign-travel-advice/india (reviewed Oct 7, confirmed Dec 15) | Access: Manipur violence ongoing — 9 killed Oct 9–10 (thewire.in); FCDO advisory unchanged, still advises against all but essential travel including Imphal. ILP requirement unchanged. Imphal airport operating (resumed Silchar route Nov 24). Border trade at Moreh still closed. Notice expired Dec 15; renewed with minor wording improvement ("UK FCDO" + "including Imphal"). Closest NEWS_HOSTS article is Oct 11 (outside 3-week window); FCDO confirmed current Dec 15. |
| kohima | needs_correction | ipr.nagaland.gov.in (Hornbill Festival Dec 2026 · official) · hubnetwork.in (PAP waiver source) | Hornbill Festival 2026 ran Dec 1–10 at Kisama. PAP waiver for foreign tourists was for Nov 26–Dec 15 only; ended Dec 15 — notice removed. Dimapur airport operating; railhead unchanged; no road issues found. Also: eilp.nagaland.gov.in does not resolve (domain not found); official portal confirmed as ilp.nagaland.gov.in — permit_required URL corrected. |
| chopta | needs_correction | etvbharat.com (Nov 6, 2026) · freepressjournal.in (Nov 6, 2026) | Tungnath Temple confirmed closed for winter from Nov 6, 2026 (etvbharat.com + freepressjournal.in, both Nov 6). Deity at Makkumath until spring 2027. No 2027 reopening date yet announced. Notice expired Dec 15; renewed (same text). Chopta road open as of early Dec per travel sources; no other access issues. No permit or transport changes. Source dates are Nov 6 (40 days old); closure is a confirmed annual fact ongoing until Apr/May 2027. |
| auli | needs_correction | northernhimalayas.com (last modified Dec 15, 2026) · etvbharat.com (Jan 2026) | Joshimath–Auli gondola ropeway still out of service as of Dec 15, 2026 (northernhimalayas.com). DPR ~Rs 480 crore submitted but not approved; no construction started. Joshimath town experiencing slow subsidence (etvbharat.com Apr 2026). Auli accessible by road. GMVN 800m chairlift is a separate shorter lift and unrelated to the gondola. Notice expires Dec 19; renewed (same text) to prevent auto-removal. |
| mon | needs_correction | ipr.nagaland.gov.in (Hornbill Festival Mon Edition Dec 8–10 · official) · morungexpress.com (Aug 2026) | Mon town accessible Dec 8–10 (state govt hosted Hornbill Festival there). Monsoon road damage to sub-divisional roads (Tobu, Wakching, Phomching) reported Jul–Aug 2026 — full restoration of remote village roads not confirmed, no current active advisory. No security incidents found in Oct–Dec 2026. Dimapur airport and railhead (300km) unchanged. Correcting permit_required: "Apply at Dimapur/Kohima" is outdated; online portal ilp.nagaland.gov.in is now the primary method (all categories available). |

## Corrections proposed

### moreh — notice_text renewed
**Current:** "Manipur has seen ongoing ethnic violence since May 2023, with curfews and restrictions continuing in parts of the state. The UK government advises against all but essential travel to Manipur."
**Proposed:** "Manipur has seen ongoing ethnic violence since May 2023, with curfews and restrictions continuing in parts of the state. The UK FCDO advises against all but essential travel to Manipur, including Imphal."
**Source:** https://thewire.in/security/nine-killed-in-fresh-violence-in-manipur-over-a-dozen-houses-set-ablaze — "at least nine people were killed during a 24-hour outbreak of violence spanning October 9–10 across three districts" of Manipur. Published 11 October 2026. FCDO (gov.uk) reviewed 7 Oct 2026 continues to advise against all but essential travel including Imphal.
**Note:** Nearest dated NEWS_HOSTS article is Oct 11, 2026 (outside 3-week window). FCDO advisory confirmed current Dec 15. The situation is a continuously ongoing travel advisory, not a time-limited closure.

---

### kohima — notice_text removed (PAP waiver expired)
**Current:** "Foreign tourists do not need a Protected Area Permit for Nagaland from 26 November to 15 December 2026, around the Hornbill Festival. The relaxation does not apply to nationals of Afghanistan, China and Pakistan. The Inner Line Permit is still required."
**Proposed:** null
**Source:** https://ipr.nagaland.gov.in/niis-news/2nd-international-hornbill-festival-mon-edition-2026-to-be-held-from-december-810 — official Nagaland govt publication confirms Hornbill Festival concluded December 10, 2026. The PAP waiver was for Nov 26–Dec 15 (stated in notice text); that period ended December 15, 2026; standard PAP requirement is reinstated.

---

### kohima — permit_required URL corrected (eilp → ilp)
**Current:** "Inner Line Permit (ILP) required for all Indian citizens. Apply online at eilp.nagaland.gov.in — free, issued within 24 hours. Foreigners need Restricted Area Permit (RAP) from MHA."
**Proposed:** "Inner Line Permit (ILP) required for all Indian citizens. Apply online at ilp.nagaland.gov.in — free, issued within 24 hours. Foreigners need Restricted Area Permit (RAP) from MHA."
**Source:** https://ilp.nagaland.gov.in — official Government of Nagaland ILP portal, fully operational; states "All Categories of ILP are available online now." eilp.nagaland.gov.in does not resolve (domain not found).

---

### chopta — notice_text renewed (same text, source updated to etvbharat.com)
**Current:** "Tungnath Temple (3,680 m) closed for winter from 6 November 2026; the deity idol has moved to Makkumath."
**Proposed:** same
**Source:** https://www.etvbharat.com/en/state/tungnath-winter-closure-and-makkumath-doli-journey-rudraprayag-enn26110604613 — "Tungnath Dham closed for winter on November 6 after welcoming 1,97,424 devotees this season." Published 6 November 2026.

---

### auli — notice_text renewed (same text)
**Current:** "The Joshimath–Auli gondola ropeway has been out of service since January 2023 following land subsidence near Joshimath. Auli is accessible by road via Joshimath (approx. 14km). No reopening date confirmed; reconstruction at planning stage."
**Proposed:** same
**Source:** https://www.etvbharat.com/en/state/save-auli-movement-launched-in-uttarakhand-to-restore-glory-of-the-hill-station-enn26011602480 — January 2026 coverage confirms ropeway still out of service following Jan 2023 closure due to Joshimath land subsidence; northernhimalayas.com (last modified 15 Dec 2026) also confirms no reopening date announced.

---

### mon — permit_required updated (online portal)
**Current:** "Inner Line Permit (ILP) required for all Indian citizens. Apply at Dimapur/Kohima."
**Proposed:** "Inner Line Permit (ILP) required for all Indian citizens. Apply online at ilp.nagaland.gov.in; offices also at Dimapur and Kohima."
**Source:** https://ilp.nagaland.gov.in — official Government of Nagaland ILP portal; states "All Categories of ILP are available online now." Online portal is now the primary application method.

---

## Skipped destinations
None. All 5 batch destinations were researched and included.

## Wrapper outcome

```
queued moreh: notice_text "Manipur has seen ongoing ethnic violence since May 2023, with curfews and restrictions continuing in parts of the state. The UK government advises against all but essential travel to Manipur." → "Manipur has seen ongoing ethnic violence since May 2023, with curfews and restrictions continuing in parts of the state. The UK FCDO advises against all but essential travel to Manipur, including Imphal."; notice_source_url "https://www.gov.uk/foreign-travel-advice/india" → "https://thewire.in/security/nine-killed-in-fresh-violence-in-manipur-over-a-dozen-houses-set-ablaze"
queued kohima: notice_text "Foreign tourists do not need a Protected Area Permit for Nagaland from 26 November to 15 December 2026, around the Hornbill Festival. The relaxation does not apply to nationals of Afghanistan, China and Pakistan. The Inner Line Permit is still required." → null; permit_required "Inner Line Permit (ILP) required for all Indian citizens. Apply online at eilp.nagaland.gov.in — free, issued within 24 hours. Foreigners need Restricted Area Permit (RAP) from MHA." → "Inner Line Permit (ILP) required for all Indian citizens. Apply online at ilp.nagaland.gov.in — free, issued within 24 hours. Foreigners need Restricted Area Permit (RAP) from MHA."
queued chopta: notice_text "Tungnath Temple (3,680 m) closed for winter from 6 November 2026; the deity idol has moved to Makkumath." → "Tungnath Temple (3,680 m) closed for winter from 6 November 2026; the deity idol has moved to Makkumath."; notice_source_url "https://www.freepressjournal.in/lifestyle/worlds-highest-shiva-temple-tungnath-closes-for-winter-heres-where-devotees-can-seek-darshan" → "https://www.etvbharat.com/en/state/tungnath-winter-closure-and-makkumath-doli-journey-rudraprayag-enn26110604613"
queued auli: notice_text "The Joshimath–Auli gondola ropeway has been out of service since January 2023 following land subsidence near Joshimath. Auli is accessible by road via Joshimath (approx. 14km). No reopening date confirmed; reconstruction at planning stage." → "The Joshimath–Auli gondola ropeway has been out of service since January 2023 following land subsidence near Joshimath. Auli is accessible by road via Joshimath (approx. 14km). No reopening date confirmed; reconstruction at planning stage."; notice_source_url "https://www.etvbharat.com/en/state/save-auli-movement-launched-in-uttarakhand-to-restore-glory-of-the-hill-station-enn26011602480" → "https://www.etvbharat.com/en/state/save-auli-movement-launched-in-uttarakhand-to-restore-glory-of-the-hill-station-enn26011602480"
queued mon: permit_required "Inner Line Permit (ILP) required for all Indian citizens. Apply at Dimapur/Kohima." → "Inner Line Permit (ILP) required for all Indian citizens. Apply online at ilp.nagaland.gov.in; offices also at Dimapur and Kohima."
stamped 0: 
RESULT stamped=0 valid=0 corrections=5 queued=5 queueable=5 escalated=0 dropped=0 unreviewed=0
```

## Open items settled

```
RESULT confirmed=0 needs_correction=4 unresolved=0
for email mangan: nearest_airport (nearest_airport: source esikkimtourism.in is not official or named news)
for email nathu-la: nearest_airport (nearest_airport: source caronrentals.com is not official or named news)
queue     yumthang-valley: nearest_airport
for email roopkund: nearest_airport (nearest_airport: source discover-uttarakhand.com is not official or named news)
RESULT stamped=0 queued=1 founder_only=3 left=0 written
```

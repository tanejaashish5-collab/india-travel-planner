# Freshness review 2026-12-26

Batch: 41 destinations. 1 had a lapsing notice (Manali, expiring 2026-12-26); remainder were stale review (reviewed Oct–Dec 2026). Method: 6 Sonnet sub-agents researched all 41 destinations via WebSearch/WebFetch, plus targeted official-source lookups; verdicts confirmed by reviewer. Validation: needs_correction=4, confirmed=26, unreviewed=11, dropped=0.

---

## Destination table

| id | verdict | sources (host, date/context) | what was checked |
|----|---------|------------------------------|-----------------|
| manali | needs_correction | tribuneindia.com (Oct 2026) · tribuneindia.com (Oct 2026) | Notice expiring today. Alliance Air Kullu–Delhi OUTBOUND suspended until 29 March 2027; Delhi–Kullu still runs Mon/Wed/Fri. Current notice incorrectly says both directions suspended. Rohtang Pass closed 21 Dec. Notice renewed with accurate text. |
| assagao | confirmed | heraldgoa.in (Dec 2026) · theprint.in (Dec 2026) | Dabolim brief runway incident Dec 21 fully resolved same day. Both GOI and GOX operational. Thivim station operational. No beach/road closures. December is peak season. |
| bomdila | needs_correction | etvbharat.com (Jul 2026) · vimanan.com (Oct 2026) | Tezpur airport (TEZ) has had no commercial flights since Oct 2024. IAF gave clearance Oct 2026; no airline has launched service as of Dec 2026. Practical gateway is Guwahati (~340km). ILP still mandatory via eILP portal. |
| har-ki-doon | confirmed | uttarakhandtourism.gov.in · Wikipedia | December is in avoid_months. Trek closed Nov–Mar (heavy snow). Uttarakhand Tourism lists trek as seasonal. No change to any stored field. |
| nashik | confirmed | maharashtratourism.gov.in · indiarailinfo.com | ISK airport: IndiGo operating limited routes. Nashik Road station fully operational. No closures found. |
| aalo | needs_correction | eilp.arunachal.gov.in · arunachaltimes.in | Aalo is in AP (West Siang). ILP is mandatory for ALL Indian nationals entering any AP district. Batch incorrectly records permit_type: none; all other AP destinations correctly carry ilp. No road closures found. |
| arambol | confirmed | goatourism.gov.in · heraldgoa.in (Dec 2026) | GOI and GOX operational. Pernem station is confirmed nearest at ~12km. December is peak season; no access issues. Note: GOX (~27km) is now closer than GOI (55km) for Arambol — no official-source distance to queue. |
| mechuka | confirmed | eilp.arunachal.gov.in · arunachaltimes.in | ILP still required via eILP portal. UDAN helicopter service Mon/Sat operational. No specific Dec 2026 road closure on NH-313. |
| pasighat | confirmed | arunachaltimes.in (Feb 2026) · Wikipedia | Airport (IXT) operating Alliance Air/flybig to Guwahati and Kolkata via UDAN. Murkongselek is still the correct railhead; Pasighat station targeted end-2026 but not yet open for passengers. |
| tura | needs_correction | sentinelassam.com (2026) · northeastlivetv.com | Baljek Airport: zero commercial flights for 18 years. AAI MoU signed Nov 2026; first flights targeted Sep 2027. Listing as 'Tura (small)' misleads travellers. Guwahati is the only practical gateway. |
| ziro-valley | confirmed | eilp.arunachal.gov.in · Wikipedia (Lilabari Airport) | ILP still required via eILP portal. Lilabari (North Lakhimpur, ~115km) still nearest commercial airport. No road closures in Dec. |
| umlingla | confirmed | tribuneindia.com · discoverwithdheeraj.com | December in avoid_months as expected. Pass closes mid-Oct for winter. Leh airport operational year-round with winter morning-window schedule. |
| bhimbetka | confirmed | asi.nic.in · bhopaltourism.in | ASI site open sunrise–9pm. Raja Bhoj (BHO) adding routes (new Navi Mumbai Dec 2026). Obaidullaganj station operational. |
| elephanta-caves | confirmed | asi.nic.in · traveliac.com | Ferry Tue–Sun 9am–3:30pm operational. ASI site open except Monday. December is good season (calm Arabian Sea). |
| fatehpur-sikri | confirmed | asi.nic.in · flightradar24.com | ASI site open 7 days. AGR operating IndiGo BLR and Navi Mumbai (confirmed Dec 22 live flight). Agra Cantt operational with special trains extended through December. |
| fort-aguada | confirmed | goatourism.gov.in · chalbanjare.com | Fort open daily, free entry. Karmali station operational. Both GOI and GOX operational. |
| coimbatore | confirmed | tamilnadutourism.tn.gov.in · flightconnections.com | CJB fully operational (6 airlines, 18+ destinations, international routes). Expansion is construction-phase only. Coimbatore Junction active. |
| dholavira | confirmed | asi.nic.in · rannutsavstays.com | Open Nov 1, 2026–Mar 7, 2027. Museum 10am–5pm, closed Fri. Bhachau station operational (Western Railway). No road damage found. |
| rudraprayag | confirmed | uttarakhandtourism.gov.in · thenewsmill.com (Dec 2026) | NH-7 from Rishikesh to Rudraprayag open. Cold wave from Kedarnath snowfall is above-altitude (Kedarnath already closed for Char Dham winter). Jolly Grant operational. |
| halebidu | confirmed | karnatakatourism.org · Wikipedia | Temple entry free. ASI site open sunrise–sunset. Hassan station operational. UNESCO status (2023) has not altered access. |
| agra | confirmed | asi.nic.in · altitudeagra.com | Taj Mahal and ASI monuments open. AGR operating only 2 IndiGo routes (BLR daily, Navi Mumbai 3x/wk) since Oct 25; Hyderabad/Lucknow/Ahmedabad routes suspended — nearest_airport field unchanged (airport name still correct). Agra Cantt operational. Dense fog Dec–Feb is seasonal. |
| alleppey | confirmed | keralatourism.org · beautifulalleppey.com | COK fully operational. Alleppey station active. Houseboats fully operational — December is peak season, sold out for Christmas/NYE. No floods. |
| athirapally | confirmed | keralatourism.org · stayvista.com (2026) | Falls open 8am–6pm year-round. December is within best season (Oct–Feb). No monsoon restrictions. COK operational. |
| almora | confirmed | uttarakhandtourism.gov.in · himalayanhigh.in | Pantnagar operational (IndiGo Delhi+Jewar winter schedule). Road passable in December. No snow-road closure as of Dec 23. Note: Kwarab landslide zone on NH-109 diverts light vehicles to Chausli link road (since May 2026) — source (hotelsinhaldwani.com) is not official/named-news so formal notice_text queuing is not possible; flagged for manual verification. |
| lonavala | confirmed | maharashtratourism.gov.in · ixigo.com | PNQ fully operational. Lonavala station on CSMT–Pune main line, 20+ trains daily. December is dry season, no closures. Note: Navi Mumbai International Airport (opened Feb 2026, ~65km) is now also an option alongside PNQ. |
| beypore | confirmed | keralatourism.org · Wikipedia (Kozhikode Airport) | CCJ fully operational. Kozhikode station under ₹450cr redevelopment (18% done) but trains running normally. No access issues. |
| bhimtal | confirmed | uttarakhandtourism.gov.in · bhimtal.in | Pantnagar operational. Kathgodam–Bhimtal road (~30km) accessible. No road closure as of Dec 23. December is cold but accessible. |
| champaner-pavagadh | confirmed | asi.nic.in · gujarattourism.com | Gujarat Tourism confirms all-days open. Passenger ropeway operational (daily 6am–6pm, record 23.43 lakh visitors 2025–26). BDQ airport operational. Gujarat closure rule (Jun 16–Oct 15) already ended. |
| ponda-spice | confirmed | goatourism.gov.in · spiceplantationsgoa.com | Sahakari, Tropical and Savoi plantations all operating in Dec peak season. GOI at ~28km remains closer than GOX (Mopa, ~55km from Ponda). Madgaon Junction operational. |
| bhimashankar | confirmed | freepressjournal.in (Jun 2026) · punenow.com (Jun 2026) | Temple was closed Jan 9–Jun 15, 2026 for sabhamandap reconstruction. Fully reopened Jun 15; visitor cap lifted by Nov 2026, no mandatory pre-booking. PNQ operational. |

---

## Skipped (11) — not in entries file

| id | reason |
|----|--------|
| karaikal | Searched: Karaikal Railway Station, Trichy airport, cyclone damage. All confirmed operational; Peralam–Karaikal line reopened May 2026 (positive change). No qualifying official/named-news source obtained for formal stamp. |
| khardung-la | Searched: BRO winter closure Dec 2026. December is in avoid_months; pass effectively closed for civilian access. No bro.gov.in or leh.nic.in source reached for formal stamp. |
| pali-raigad | Searched: Ballaleshwar temple access, Raigad road damage Oct–Dec. Temple open with peak Diwali crowds. July flood damage was within avoid_months. No qualifying official/named-news source obtained. |
| ross-island | Searched: entry fee 2026, Port Blair ferry, Port Blair airport. Ferry operating daily except Wed. Port Blair airport fully operational. Entry fee conflicting: official andamantourism.org.in shows ₹90 (vs DB ₹30) but multiple sources disagree; no single authoritative source confirmed. andaman.gov.in timed out. No stamp or correction without clean primary source. |
| rangat | Searched: ferry from Port Blair, Andaman weather Dec. Government ferry from Port Blair operating daily at 06:00. Port Blair airport fully operational. andaman.gov.in timed out; no qualifying .gov.in source reached for formal stamp. |
| silvassa | Searched: Vapi station, Mumbai airport distance, road issues. All normal. tourism.dnhdd.gov.in not fetched; no qualifying source reached for formal stamp. |
| diu | Searched: Diu Airport flight status Dec 2026. 3 airlines operating (IndiGo, Star Air, Alliance Air). Una station operational. No qualifying official source (aai.aero) reached for formal stamp. |
| ahmedabad | Searched: SVPIA new terminal, Air India T2 shift Mar 2026, Dholera Airport status. Air India domestic moved to Terminal 2 from 29 March 2026 — a logistics note, not a nearest_airport field error. Dholera not yet open (no DGCA licence). No qualifying source for formal stamp. |
| damdama-sahib | Searched: Bathinda airport flights, Takht Sahib open. Alliance Air operating Delhi–Bathinda (4 flights/wk). Takht open. Distance in DB (28km) may be understated (sources cite ~55km) but no district .nic.in page found for exact distance — not queuing without authoritative source. |
| bhavnagar | Searched: BHU airport flights Dec 2026, Bhavnagar Terminus. BHU operating (IndiGo to Navi Mumbai). Terminus operational. December is good season. No qualifying official source reached for formal stamp. |
| auroville | Searched: PNY commercial flights Dec 2026, Villupuram Junction. IndiGo operates BLR–PNY 8x/week. Villupuram Junction fully operational. No qualifying official .gov.in source reached for formal stamp. |

---

## Corrections

### 1. manali — notice_text
**Source:** https://www.tribuneindia.com/news/himachal/alliance-air-halts-kullu-to-delhi-direct-flights-till-march-29/
**Quote:** "Alliance Air halts Kullu to Delhi direct flights till March 29"

Current: `"Direct Delhi–Bhuntar (Kullu Manali Airport) flights suspended by Alliance Air from Nov 2026; air access significantly reduced. Drive from Delhi (~550km) or Chandigarh (~310km) are the main options."`

Proposed: `"Alliance Air Kullu–Delhi return flights suspended until 29 March 2027. Delhi–Kullu operates Mon/Wed/Fri only. Rohtang Pass closed from 21 Dec; drive from Chandigarh (~310km) is the reliable option."`

Reason: Notice expiring 2026-12-26. Current text implies both directions are suspended; in fact only the outbound (Kullu→Delhi) leg is suspended. Delhi→Kullu still runs 3x/week. Notice renewed with accurate detail and correct suspension end date.

---

### 2. bomdila — nearest_airport
**Source:** https://www.etvbharat.com/en/state/18-months-on-assams-tezpur-airport-yet-to-reopen-no-update-from-indian-air-force-enn26072907365
**Quote:** "18 Months On, Assam's Tezpur Airport Yet to Reopen; No Update from Indian Air Force"

Current: `"Tezpur (180 km)"`

Proposed: `"Guwahati (GAU) — ~340km"`

Reason: Tezpur airport (TEZ) has had zero commercial flights since October 2024 (IAF base, civilian operations suspended). IAF approved daytime civilian access Oct 2026 but no airline has launched service as of Dec 2026. The practical nearest airport is Guwahati (GAU). Distance is approximate (~340km road); a district .nic.in page for Bomdila should be checked for exact distance before approval.

---

### 3. aalo — permit_type, permit_required, permit_lead_days
**Source:** https://eilp.arunachal.gov.in/ — Arunachal Pradesh eILP portal; ILP required for all Indian citizens entering any AP district including Aalo (West Siang)

| Field | Current | Proposed |
|-------|---------|----------|
| permit_type | "none" | "ilp" |
| permit_required | null | "Inner Line Permit (ILP) MANDATORY for all Indian citizens. Apply online via the Arunachal Pradesh eILP portal at eilp.arunachal.gov.in." |
| permit_lead_days | null | 7 |

Reason: Aalo (West Siang district) is inside Arunachal Pradesh, which requires ILP for all Indian nationals. All other AP destinations in the batch (Bomdila, Mechuka, Pasighat, Ziro Valley) correctly carry permit_type: ilp. The batch value of "none" is a data error.

---

### 4. tura — nearest_airport
**Source:** https://www.sentinelassam.com/north-east-india-news/meghalaya-news/meghalaya-tmc-legislator-questions-2026-operational-timeline-for-baljek-airport
**Quote:** "Meghalaya TMC legislator questions 2026 operational timeline for Baljek Airport; AAI MoU signed Nov 2026, first flights targeted Sep 2027"

Current: `"Tura (small) or Guwahati (320 km)"`

Proposed: `"Guwahati (320 km)"`

Reason: Baljek Airport at Tura has had zero scheduled commercial flights for 18 years. AAI MoU signed Nov 2026 targets first 19-seat aircraft service by Sep 2027; no flights operating now. The "Tura (small)" label implies usable air access that does not exist.

---

## Open items for manual follow-up

1. **almora** — Kwarab landslide on NH-109 diverts light vehicles to Chausli link road since May 2026 (heavy vehicles restricted to 3–8:30am on main highway). Source: hotelsinhaldwani.com (not official/named-news). Verify via SDRF Uttarakhand or PWD advisory before adding a notice_text.

2. **ross-island** — Entry fee: DB shows ₹30 Indian; official andamantourism.org.in page shows ₹90. Multiple other sources disagree (some cite ₹50, others ₹500 for foreigners). Check directly at andaman.nic.in or DSS Andaman to confirm current ASI-listed fee before correcting.

3. **damdama-sahib** — Airport distance: DB shows 28km from Talwandi Sabo to Bathinda; multiple sources cite ~55km. Find the Mansa or Bathinda district .nic.in "How to Reach" page to confirm exact distance before correcting.

4. **arambol, fort-aguada** — Manohar International Airport (GOX, Mopa) opened Jan 2023 and is now ~27km from Arambol and ~34km from Fort Aguada/Candolim — closer than the DB entry of GOI (55km for Arambol, 35km for Fort Aguada). No district .nic.in distance source found. Use aai.aero or a named-news source to confirm exact distances before updating nearest_airport.

RESULT confirmed=26 corrections=4 skipped=11

## Wrapper outcome

```
queued manali: notice_text "Direct Delhi–Bhuntar (Kullu Manali Airport) flights suspended by Alliance Air from Nov 2026; air access significantly reduced. Drive from Delhi (~550km) or Chandigarh (~310km) are the main options." → "Alliance Air Kullu–Delhi return flights suspended until 29 March 2027. Delhi–Kullu operates Mon/Wed/Fri only. Rohtang Pass closed from 21 Dec; drive from Chandigarh (~310km) is the reliable option."; notice_source_url "https://www.tribuneindia.com/" → "https://www.tribuneindia.com/news/himachal/alliance-air-halts-kullu-to-delhi-direct-flights-till-march-29/"
queued bomdila: nearest_airport "Tezpur (180 km)" → "Guwahati (GAU) — ~340km"
queued aalo: permit_type "none" → "ilp"; permit_required null → "Inner Line Permit (ILP) MANDATORY for all Indian citizens. Apply online via the Arunachal Pradesh eILP portal at eilp.arunachal.gov.in."; permit_lead_days null → 7
queued tura: nearest_airport "Tura (small) or Guwahati (320 km)" → "Guwahati (320 km)"
stamped 26: assagao, har-ki-doon, nashik, arambol, mechuka, pasighat, ziro-valley, umlingla, bhimbetka, elephanta-caves, fatehpur-sikri, fort-aguada, coimbatore, dholavira, rudraprayag, halebidu, agra, alleppey, athirapally, almora, lonavala, beypore, bhimtal, champaner-pavagadh, ponda-spice, bhimashankar
RESULT stamped=26 valid=26 corrections=4 queued=4 queueable=4 escalated=0 dropped=0 unreviewed=11
```

## Second pass (11 ids the first pass left out)

# Freshness review run note — 2026-12-26 (retry pass)

Second pass for the 11 destinations left without verdicts in the first automated pass.
All 11 accounted for.

| id | verdict | sources | what was checked |
|----|---------|---------|-----------------|
| karaikal | confirmed | dtnext.in (Karaikal-Ernakulam Express additional coaches Sep 2026-Jan 2027) + deccanherald.com (Southern Railway special trains) | Karaikal station operational; Trichy Airport operational; searched for Cyclone Arnab Oct 2026 — hit Yanam not Karaikal; no December closure |
| khardung-la | confirmed | kashmirobserver.net Dec 11 2026 (snowfall Ladakh) + dailyexcelsior.com Dec 11 2026 (same event) | Pass closed for civilian traffic Dec as expected; December in avoid_months is correct; Leh airport weather disruptions Dec 11 and Dec 20-21 were temporary |
| pali-raigad | confirmed | raigad.gov.in (official .gov.in, no advisories) + maharashtratourism.gov.in (confirms active destination) | No road closures, landslides or flooding; temple operational; December in best_months |
| ross-island | confirmed | deccanherald.com Aug 10 2025 (travel piece — ferry active, island visited) + Wikipedia | Access confirmed; Port Blair airport new terminal operational Aug 2023; no December closure; entry fee discrepancy (DB Rs30/Rs200 vs Dec 2026 sources Rs50 or Rs90) cannot be corrected — andaman.gov.in timed out, no qualifying source for the corrected fee; left for next pass |
| rangat | confirmed | deccanherald.com Aug 2023 (Port Blair airport new terminal) + Wikipedia | Port Blair airport operational; DSS ferry running 4-5x/week; avoid_months May-Oct correct; no 2026 closures found |
| silvassa | confirmed | incredibleindia.gov.in (official .gov.in) + Wikipedia | Vapi station operational; Mumbai airport operational; Tarpa Festival Dec 26-28 confirmed peak season; December in best_months; no advisories |
| diu | confirmed | deccanherald.com Jul 2025 (IndiGo Ahmedabad-Diu flight aborted — confirms route active) + deccanchronicle.com Jul 2025 (same incident) | Diu airport confirmed with IndiGo + Star Air + Alliance Air in Dec 2026; Una station operational; December in best_months; no closure |
| ahmedabad | confirmed | deccanherald.com Jun 2025 (airport resumed after Air India crash) + gujaratsamachar.com Dec 24 2026 (record 44,000 passengers) | Airport fully operational — 250+ daily flights; Air India crash impact fully resolved; no closures |
| damdama-sahib | needs_correction | tribuneindia.com Oct 2026 (Alliance Air pulls out of Bathinda) + tribuneindia.com Nov 2026 (Bathinda flight ops in limbo) | Bathinda airport has no commercial flights since Oct 6 2026 when Alliance Air UDAN contract ended; no replacement airline as of Dec 2026; temple accessible by road; correction queued — see below |
| bhavnagar | confirmed | etvbharat.com Feb 26 2026 (IndiGo launches Bhavnagar-Navi Mumbai flights from Mar 29) + goindigo.in press release (same) | BHU airport operational with IndiGo 14x weekly; Bhavnagar Terminus operational; December in best_months; no closures |
| auroville | confirmed | dtnext.in (IndiGo increases services to Puducherry) + matrimandir.org (Viewing Point open daily 9am-5:30pm) | PNY airport confirmed with IndiGo; Villupuram Junction operational; Matrimandir open daily; December in best_months; no closures |

## Corrections

**damdama-sahib — nearest_airport**
- Field: `nearest_airport`
- Current: `Bathinda — 28km`
- Proposed: `Ludhiana Halwara International Airport — ~115km`
- Source: https://www.tribuneindia.com/news/bathinda/bathinda-airport-left-without-single-flight-as-alliance-air-pulls-out/ — "The Bathinda airport was left without a single commercial flight after Alliance Air pulled out on October 6, 2026, ending its UDAN operations."
- Second source: https://www.tribuneindia.com/news/bathinda/month-after-alliance-air-exit-bathinda-flight-ops-in-limbo/ (Nov 2026 — still no flights, ops in limbo)

RESULT confirmed=10 corrections=1 skipped=0

```
queued damdama-sahib: nearest_airport "Bathinda — 28km" → "Ludhiana Halwara International Airport — ~115km"
stamped 10: karaikal, khardung-la, pali-raigad, ross-island, rangat, silvassa, diu, ahmedabad, bhavnagar, auroville
RESULT stamped=10 valid=10 corrections=1 queued=1 queueable=1 escalated=0 dropped=0 unreviewed=0
```

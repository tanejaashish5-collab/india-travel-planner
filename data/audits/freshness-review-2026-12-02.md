# Freshness Review — 2026-12-02

Batch: 8 destinations. Validator result: `stamped=0 valid=4 corrections=4 queued=0 queueable=4 escalated=0 dropped=0 unreviewed=0`

## Destination table

| id | verdict | sources checked | what was checked |
|----|---------|-----------------|------------------|
| bangus-valley | needs_correction (notice renewal) | thewire.in (Jul 15 2026), greaterkashmir.com (Sep 2026) | Notice expires today. J&K LG closure order confirmed still in force; order runs to 31 Dec 2026 (The Wire quotes official order). No source from last 3 weeks found, but no source reports reopening either. Latest closure confirmation Sep 2026 (Greater Kashmir: "2 years on, Bangus stays shut"). Renewing same notice text. |
| mawlynnong | needs_correction (notice renewal) | etvbharat.com (Jan 29 2026), udayavani.com (2026) | Notice expires today. Sunday day-tripper closure is a permanent Village Dorbar decision from January 2026 — no stated end date. Policy confirmed still active through 2026 by multiple sources. Shillong Umroi airport still operating (expansion delayed but flights continue). Renewing same notice text. |
| pelling | confirmed | theprint.in (Nov 2026 NH-10 closure story), breeziah.com (Sikkim RAP 2026) | Indian nationals free, foreigners need RAP — still accurate. Physical RAP/PAP at checkpoints abolished since 13 Jan 2026; foreigners must apply via e-FRRO online. NH-10 (Coronation Bridge–Rangpo, 52km) closes 9 PM–6 AM nightly until 13 Dec 2026 for landslide mitigation — daytime access unaffected, closure ends in 11 days. No notice needed. Bagdogra operational. No closure found. |
| tawang | confirmed | arunachaltimes.in (Winter Adventure Tawang 2026 prog, Nov 2026), breeziah.com (AP ILP guide 2026) | ILP mandatory for Indian nationals — confirmed. e-ILP portal now 24/7 automated (2–24h processing). Sela Tunnel (opened March 2024) operational, reduces winter road-closure risk. Winter Adventure Tawang 2026 programme running confirms destination open and active. No closure or advisory found. December in avoid_months correct (snowfall risk). |
| tirthan-valley | confirmed | aai.aero/en/airports/kullu-manali (OFFICIAL_HOSTS — Bhuntar airport), greathimalayannationalpark.org (official GHNP site) | Valley floor open and accessible Dec 2026. No permit required for general visitors or GHNP eco-zone. Bhuntar airport operational (AAI-managed, confirmed). Alliance Air ended direct Delhi route 24 Oct 2026 (3 days/week now) — not a structural closure. GHNP core zone requires permit from Sai Ropa/Shamshi office — longstanding requirement. No closure or landslide found. |
| yuksom | confirmed | theprint.in (Nov 2026 NH-10 Sikkim story), bestofnortheast.com (Sikkim permit 2026) | No permit required for Indian nationals in Yuksom or West Sikkim. October 2026 Sikkim permit system change affects North Sikkim/Nathula/Tsomgo only — not Yuksom. Foreigners need RAP via e-FRRO. Bagdogra operational (5 airlines). NH-10 nightly closure (9 PM–6 AM until Dec 13) doesn't affect daytime Sikkim access. No closure found. |
| yusmarg | needs_correction (new notice) | kashmirobserver.net (Sep 4 2026), greaterkashmir.com (Sep 30 2026) | Yusmarg closed since 4 Sep 2026 following security operation (combing operation in Yusmarg-Pir Panjal forests). Top LeT commander Asif Fauji alias Hashim Moosa killed 30 Sep 2026 in Yousmarg forests (Greater Kashmir). Reopened briefly Feb 2026 (one of 14 J&K sites, with heavy restrictions), then closed again Sep 4. Last confirmed closed Nov 4, 2026 (kashmiralmanac.com). No reopening in Dec 2026. No notice in DB — proposing new notice. |
| tamenglong | needs_correction (new notice) | eastmojo.com (Sep 21 2026), sentinelassam.com (Aug–Sep 2026) | Active Naga-Kuki-Zo armed conflict in Manipur since Feb 2026; Tamenglong district specifically affected. 17-year-old Naga student shot in suspected ambush in Tamenglong Sep 21 (EastMojo). Two Naga village volunteers killed in Manipur (Sentinel Assam). Four civilians killed in Tamenglong and Noney districts through Oct 2026 (borderlens.com). Imphal-Tamenglong road reported unsafe by residents (borderlens.com Oct 2026). ILP requirement confirmed unchanged. No notice in DB — proposing new notice. |

## Corrections

### 1. bangus-valley — notice_text renewal
- **Field:** notice_text
- **Current:** "Bangus Valley is closed to tourists under a J&K LG administration order. The closure order ends on 31 December 2026."
- **Proposed:** same (renewal for 21 days)
- **Source:** https://m.thewire.in/article/government/jammu-and-kashmir-30-tourist-destinations-shut-without-explanation — The Wire, 15 Jul 2026: district administration closure order names Bangus Valley ("Bungus Valley in Kupwara") with end date 31-12-2026. https://www.greaterkashmir.com/kashmir/2-years-on-kupwaras-bangus-valley-stays-shut-tourism-economy-suffers-12494255 — Greater Kashmir, Sep 2026: "2 years on, Kupwara's Bangus Valley stays shut, tourism economy suffers."
- **Note:** No source from last 3 weeks found (latest is Sep 2026 Greater Kashmir), but official order explicitly runs to Dec 31. No reopening reported.

### 2. mawlynnong — notice_text renewal
- **Field:** notice_text
- **Current:** "Mawlynnong village is closed to day-trippers every Sunday from January 2026 (Village Dorbar decision). Restaurants, shops, and public toilets are shut on Sundays. Overnight guests are exempt."
- **Proposed:** same (renewal for 21 days)
- **Source:** https://www.etvbharat.com/en/state/asia-cleanest-village-in-meghalaya-to-be-closed-to-tourists-on-sundays-enn26012903986 — ETV Bharat, 29 Jan 2026: Village Dorbar Sunday closure decision. https://udayavani.com/national/asias-cleanest-village-in-meghalaya-to-be-closed-to-tourists-on-sundays-185342 — Udayavani confirms ongoing Sunday closure policy.
- **Note:** Permanent policy (no stated end date). No article from last 3 weeks found, but policy is a standing Dorbar decision in effect since January 2026.

### 3. yusmarg — notice_text (new)
- **Field:** notice_text
- **Current:** null
- **Proposed:** "Yusmarg is closed to tourists since 4 September 2026 following a security operation in Yusmarg forests. No reopening date has been announced."
- **Source:** https://kashmirobserver.net/2026/09/04/budgam-forests-under-massive-search-tourist-movement-restricted/ — Kashmir Observer, 4 Sep 2026: "Budgam Forests Under Massive Search; Tourist Movement Restricted." https://www.greaterkashmir.com/kashmir/top-let-commander-asif-fauji-alias-moosa-killed-in-overnight-operation-in-yousmarg-forests-in-budgam-12592200 — Greater Kashmir, 30 Sep 2026: "Top LeT commander Asif Fauji alias Moosa killed in overnight operation in Yousmarg forests in Budgam."

### 4. tamenglong — notice_text (new)
- **Field:** notice_text
- **Current:** null
- **Proposed:** "Ongoing Naga-Kuki armed conflict in Tamenglong district since February 2026; incidents on the Imphal-Tamenglong road reported through October 2026."
- **Source:** https://eastmojo.com/manipur/2026/09/21/teenage-naga-student-killed-in-suspected-ambush-in-tamenglong/ — EastMojo, 21 Sep 2026: "Teenage Naga student killed in suspected ambush in Tamenglong." https://www.sentinelassam.com/north-east-india-news/manipur/two-naga-village-volunteers-killed-in-manipur-tribal-bodies-blame-kuki-militants — Sentinel Assam: "Two Naga village volunteers killed in Manipur, tribal bodies blame Kuki militants."

## Nothing omitted
All 8 batch destinations are accounted for. No destination was left out of the entries file.

## Wrapper outcome

```
queued bangus-valley: notice_text "Bangus Valley is closed to tourists under a J&K LG administration order. The closure order ends on 31 December 2026." → "Bangus Valley is closed to tourists under a J&K LG administration order. The closure order ends on 31 December 2026."; notice_source_url "https://m.thewire.in/article/government/jammu-and-kashmir-30-tourist-destinations-shut-without-explanation" → "https://m.thewire.in/article/government/jammu-and-kashmir-30-tourist-destinations-shut-without-explanation"
queued mawlynnong: notice_text "Mawlynnong village is closed to day-trippers every Sunday from January 2026 (Village Dorbar decision). Restaurants, shops, and public toilets are shut on Sundays. Overnight guests are exempt." → "Mawlynnong village is closed to day-trippers every Sunday from January 2026 (Village Dorbar decision). Restaurants, shops, and public toilets are shut on Sundays. Overnight guests are exempt."; notice_source_url "https://www.etvbharat.com/en/state/asia-cleanest-village-in-meghalaya-to-be-closed-to-tourists-on-sundays-enn26012903986" → "https://www.etvbharat.com/en/state/asia-cleanest-village-in-meghalaya-to-be-closed-to-tourists-on-sundays-enn26012903986"
queued yusmarg: notice_text null → "Yusmarg is closed to tourists since 4 September 2026 following a security operation in Yusmarg forests. No reopening date has been announced."; notice_source_url null → "https://kashmirobserver.net/2026/09/04/budgam-forests-under-massive-search-tourist-movement-restricted/"
queued tamenglong: notice_text null → "Ongoing Naga-Kuki armed conflict in Tamenglong district since February 2026; incidents on the Imphal-Tamenglong road reported through October 2026."; notice_source_url null → "https://eastmojo.com/manipur/2026/09/21/teenage-naga-student-killed-in-suspected-ambush-in-tamenglong/"
stamped 4: pelling, tawang, tirthan-valley, yuksom
RESULT stamped=4 valid=4 corrections=4 queued=4 queueable=4 escalated=0 dropped=0 unreviewed=0
```

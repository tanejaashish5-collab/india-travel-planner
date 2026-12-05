# Corrections auto-verify 2026-12-05

2 applied, 8 rejected, 22 held for re-check next run.

## shirdi: REJECT (200 Rejected)

notice describes a window that ended 2026-01-01
- notice_text: null -> "Extreme crowds expected Dec 25–Jan 1: ~600,000 devotees; roads closed, time-slot darshan in force, temple open all night Dec 31. Book your darshan slot in advance at the SAI Trust website."
- notice_source_url: null -> "https://www.newindianexpress.com/"

## nathu-la: REJECT (200 Rejected)

notice describes a window that ended 2026-11-13
- nearest_airport: "Pakyong (PYG) — 85 km; Bagdogra — 185 km" -> "Bagdogra (IXB) — 185km (Pakyong/PYG: no scheduled commercial flights since Jun 2024)"
- notice_text: null -> "900+ tourists were stranded at Nathu La on Nov 12–13 2026 and rescued by the Indian Army after sudden heavy snowfall. The pass closes without warning in winter; December visits not recommended."
- notice_source_url: null -> "https://www.tribuneindia.com/"

## dalhousie: HOLD

nearest_airport: A APPROVE, B HOLD, quotes 3/6 | trimmed version also not confirmed (nearest_airport: A APPROVE, B NONE)
- nearest_airport: "Pathankot Airport (80km)" -> "Kangra (Gaggal) — ~106km / Pathankot — ~90km (no scheduled flights)"
- check nearest_airport: A APPROVE (All three claims supported: official Chamba .nic.in confirms Kangra at 106km and Pathankot at 90km; The Tribune (Dec 2025) confirms Pathankot has no current flight operations, corroborated by FlightAware live data showing zero departures in the last 7 days.); B HOLD (Kangra ~106km and Pathankot ~90km are both supported by the official hpchamba.nic.in page, but the 'no scheduled flights' claim for Pathankot is sourced only from a December 2, 2025 Tribune article—over one year old for a dynamic operational status claim.); quotes confirmed 3/6

## hemkund-sahib: HOLD

notice_text: A HOLD, B HOLD, quotes 0/4
- notice_text: "Hemkund Sahib and Lokpal Lakshman Temple closed for winter from 10 October 2026. Reopens approximately May 2027." -> "Hemkund Sahib and Lokpal Lakshman Temple closed for winter from 10 October 2026. Reopens approximately May 2027."
- notice_source_url: "https://www.etvbharat.com/en/bharat/doors-of-shri-hemkund-sahib-in-chamoli-have-been-closed-for-the-winter-season-enn26101003865" -> "https://garhwalpost.in/65-65-lakh-pilgrims-visited-char-dham-shrines-in-2026/"
- check notice_text: A HOLD (Oct 10 2026 closure is confirmed; 'reopens approximately May 2027' is unsupported — neither the ETV Bharat closure article nor the Garhwal Post pilgrimage summary names a 2027 reopening date.); B HOLD (The October 10, 2026 winter closure of both shrines is confirmed by a contemporaneous ETV Bharat report, but no cited source states a reopening date of approximately May 2027.); quotes confirmed 0/4

## mon: HOLD

nearest_airport: A APPROVE, B APPROVE, quotes 2/2; nearest_railhead: A APPROVE, B HOLD, quotes 1/2 | trimmed version also not confirmed (nearest_airport: A APPROVE, B NONE; nearest_railhead: A HOLD, B NONE)
- nearest_airport: "Dimapur 300km" -> "Jorhat (JRH) — ~161km"
- nearest_railhead: "Dimapur 300km" -> "Sonari — ~65km"
- check nearest_airport: A APPROVE (Official Mon district .nic.in explicitly confirms Jorhat as the nearest airport at approximately 161km from Mon.); B APPROVE (The official Mon district .nic.in page explicitly names Jorhat (Assam) as the nearest airport at approximately 161km, directly and fully supporting the single claim in the NEW field.); quotes confirmed 2/2
- check nearest_railhead: A APPROVE (Official Mon district .nic.in explicitly states approximately 65km from Sonari to Mon; Bhojo is the railway station (7km before Sonari), consistent with naming Sonari as the practical railhead reference.); B HOLD (The official Mon .nic.in source names BHOJO Railway Station (not Sonari) as the nearest railhead; the 65km distance from Mon is not stated on the page, and Sonari is described as a town 7km onward from Bhojo, not the station itself.); quotes confirmed 1/2

## lahaul-valley: HOLD

notice_text: A HOLD, B HOLD, quotes 0/6 | trimmed version also not confirmed (notice_text: A HOLD, B NONE)
- notice_text: "Roads beyond Keylong are closed by snowfall as of early November 2026: Keylong–Kaza and Darcha–Sarchu are shut. Atal Tunnel and Manali–Keylong remain open. Check hplahaulspiti.nic.in/road-status before travel." -> "Roads beyond Keylong are closed by snowfall as of November 2026: Keylong–Kaza and Darcha–Sarchu are shut. Atal Tunnel and Manali–Keylong remain open. Check hplahaulspiti.nic.in/road-status before travel."
- notice_source_url: "https://hplahaulspiti.nic.in/road-status/" -> "https://www.etvbharat.com/en/bharat/fresh-snowfall-disrupts-traffic-in-kashmir-himachal-gurez-cut-off-key-mountain-passes-closed-enn26111302712"
- check notice_text: A HOLD (Keylong-Kaza and Darcha-Sarchu closures are supported by ETV Bharat (Nov 13 2026); the claim that Atal Tunnel and Manali-Keylong remain open is not corroborated in the cited source or any other located page.); B HOLD (Darcha-area closures (Baralacha La, Shinku La) are supported by the November 13, 2026 ETV Bharat report, but the Keylong–Kaza road is not explicitly named in the source, and the claim that Atal Tunnel and Manali–Keylong remain open has no support in any cited source.); quotes confirmed 0/6

## vagamon: HOLD

notice_text: A HOLD, B HOLD, quotes 0/9 | trimmed version also not confirmed (notice_text: A HOLD, B NONE)
- notice_text: "Vagamon Adventure Park glass bridge is closed for structural strengthening; a contractor dispute has further delayed reopening beyond the initial one-month estimate from Oct 2026. No confirmed reopening date as of early Nov 2026. All other sites and access roads are open." -> "Vagamon Adventure Park glass bridge is closed pending NIT structural certification and resolution of a contractor dispute. No confirmed reopening date as of late Nov 2026. All other sites and access roads are open."
- notice_source_url: "https://www.onmanorama.com/travel/travel-news/2026/10/02/vagamon-adventure-park-glass-bridge-set-to-reopen-after-strengthening-work.html" -> "https://www.onmanorama.com/travel/travel-news/2026/10/02/vagamon-adventure-park-glass-bridge-set-to-reopen-after-strengthening-work.html"
- check notice_text: A HOLD (NIT certification requirement is confirmed but the contractor dispute claim — present in both OLD and NEW — is absent from the cited source, and 'all other sites open' is also unsourced.); B HOLD (NIT structural certification is supported by the cited article, but 'contractor dispute' and 'all other sites and access roads are open' are absent from both the cited source and every other source checked.); quotes confirmed 0/9

## kinnaur: HOLD

notice_text: A HOLD, B HOLD, quotes 0/4
- notice_text: "NH-5 (the only road into Kinnaur) is in an active landslide zone and suffered three closures of 6–12 days each between late Sep and 2 Nov 2026; it reopened 2 Nov. Carry extra days and verify road status before travel." -> null
- check notice_text: A HOLD (Source confirms the Nov 2 reopening only; no source establishes that no further closures occurred after Nov 2, and winter snowfall closures on NH-5 are a separate seasonal hazard not addressed.); B HOLD (The cited Tribune India article 558935 is confirmed published in October–November 2023, not 2026; it cannot verify that the 2026 monsoon-season closures occurred or have ended.); quotes confirmed 0/4

## daulatabad: HOLD

nearest_airport: A APPROVE, B APPROVE, quotes 0/6 | trimmed version also not confirmed (nearest_airport: A APPROVE, B NONE)
- nearest_airport: "Aurangabad Airport (IXU) — 15km" -> "Chhatrapati Sambhajinagar Airport (IXU) — 15km"
- check nearest_airport: A APPROVE (Official AAI page confirms the renamed airport is 'Chhatrapati Sambhajinagar Airport'; IATA code IXU and 15km distance are unchanged from OLD and the same physical airport.); B APPROVE (Official AAI page confirms the airport is now named Chhatrapati Sambhajinagar Airport per a December 2025 Government of India order; IATA code IXU is confirmed unchanged; distance is unaltered from OLD.); quotes confirmed 0/6

## malvan: HOLD

nearest_airport: A HOLD, B HOLD, quotes 0/9 | trimmed version also not confirmed (nearest_airport: A APPROVE, B NONE)
- nearest_airport: "Goa Airport (Dabolim) — 110km" -> "Sindhudurg Airport (SDW) — 21km. Goa Airport, Dabolim (GOI) — 130km (more flights)"
- check nearest_airport: A HOLD (Fly91 Nov 16 service is confirmed but neither the SDW IATA code, the 21km Malvan distance, nor the revised 130km Goa distance appear in any source fetched.); B HOLD (IATA code SDW and 21 km distance to Malvan are supported, but the Dabolim distance change from 110 km (OLD) to 130 km (NEW) is unsupported by the cited article or any source checked.); quotes confirmed 0/9

## yamunotri: HOLD

notice_text: A HOLD, B APPROVE, quotes 2/7 | trimmed version also not confirmed (notice_text: A APPROVE, B NONE)
- notice_text: null -> "Yamunotri Dham temple closed for winter from 11 November 2026 (Bhai Dooj). Goddess Yamuna's idol moved to Kharsali village (winter seat). Temple reopens approximately May 2027."
- notice_source_url: null -> "https://www.etvbharat.com/en/state/kedarnath-yamunotri-temples-closed-for-winter-enn26111103008"
- check notice_text: A HOLD (Closure date, occasion, and Kharsali winter seat are all confirmed, but 'reopens approximately May 2027' is not in the cited source.); B APPROVE (All three claims — closure on 11 November 2026 at Bhai Dooj, idol transfer to Kharsali winter seat, and approximately May 2027 reopening on Akshaya Tritiya — are confirmed by the cited article and corroborating sources.); quotes confirmed 2/7

## mukteshwar: HOLD

nearest_airport: A APPROVE, B APPROVE, quotes 1/2 | trimmed version also not confirmed (nearest_airport: A APPROVE, B NONE)
- nearest_airport: "Pantnagar — 90km" -> "Pantnagar — 110km"
- check nearest_airport: A APPROVE (The official Nainital District NIC page explicitly gives the distance as 110 KM from Pantnagar airport, directly supporting the correction from 90 km.); B APPROVE (Official Nainital District NIC page explicitly states 110 km from Pantnagar airport, confirming the update from 90 km.); quotes confirmed 1/2

## munsiyari: HOLD

nearest_airport: A HOLD, B HOLD, quotes 0/9 | trimmed version also not confirmed (nearest_airport: A APPROVE, B NONE)
- nearest_airport: "Pantnagar" -> "Naini-Saini Airport, Pithoragarh (NNS) — 125km (Alliance Air; seasonal). Pantnagar — 336km"
- check nearest_airport: A HOLD (Alliance Air at NNS (Pithoragarh) is confirmed since March 2026, but the cited pithoragarh.nic.in page does not mention any distance to Munsiyari; 'seasonal' is unsupported (winter schedule only, service runs year-round); and 336 km for Pantnagar has no source.); B HOLD (NNS code is confirmed; Alliance Air's current operational status at Naini-Saini is unverified on the official NIC page (services have stopped and restarted multiple times); the 125 km figure for Munsiyari and the 336 km figure for Pantnagar each have no verbatim official-source quote.); quotes confirmed 0/9

## tarkarli: REJECT (200 Rejected)

both checks rejected: The Dabolim (Goa) distance of 150 km is contradicted by multiple independent distance sources consistently placing it at approximately 129–137 km, making NEW worse than OLD (120 km). | trimmed version also not confirmed (nearest_airport: A HOLD, B NONE)
- nearest_airport: "Goa Airport (Dabolim) — 120km. Kolhapur Airport — 140km" -> "Sindhudurg Airport (SDW/Chipi) — 20km · Goa Airport (Dabolim) — 150km · Kolhapur Airport — 140km"
- check nearest_airport: A REJECT (The Dabolim (Goa) distance of 150 km is contradicted by multiple independent distance sources consistently placing it at approximately 129–137 km, making NEW worse than OLD (120 km).); B REJECT (Two distance claims in NEW are contradicted by ixigo.com: Dabolim is approximately 130 km from Tarkarli (not 150 km), and Chipi airport is approximately 30 km away (not 20 km).); quotes confirmed 0/9

## bangus-valley: HOLD

notice_text: A APPROVE, B APPROVE, quotes 1/5
- notice_text: "Bangus Valley is closed to tourists under a J&K LG administration order. The closure order ends on 31 December 2026." -> "Bangus Valley is closed to tourists under a J&K LG administration order. The closure order ends on 31 December 2026."
- notice_source_url: "https://m.thewire.in/article/government/jammu-and-kashmir-30-tourist-destinations-shut-without-explanation" -> "https://m.thewire.in/article/government/jammu-and-kashmir-30-tourist-destinations-shut-without-explanation"
- check notice_text: A APPROVE (The Wire (July 2026) explicitly confirms Bangus Valley is listed in the J&K district administration closure order with end date 31-12-2026; closure is still active on 2026-12-04.); B APPROVE (The Wire (Jul 2026) and Greater Kashmir (Sep 2026) both confirm Bangus Valley remains closed under J&K LG administration order until 31 December 2026; the closure is still active as of the check date (2026-12-04).); quotes confirmed 1/5

## tamenglong: HOLD

notice_text: A HOLD, B HOLD, quotes 0/7 | trimmed version also not confirmed (notice_text: A APPROVE, B NONE)
- notice_text: null -> "Ongoing Naga-Kuki armed conflict in Tamenglong district since February 2026; incidents on the Imphal-Tamenglong road reported through October 2026."
- notice_source_url: null -> "https://eastmojo.com/manipur/2026/09/21/teenage-naga-student-killed-in-suspected-ambush-in-tamenglong/"
- check notice_text: A HOLD (Violence in Tamenglong district in 2026 is confirmed, but 'since February 2026' start date is unsupported, the EastMojo source does not label the conflict 'Naga-Kuki', the Sentinel Assam source returned 403, and October violence cited in sources occurred on the Imphal-Tamei road in Kangpokpi rather than explicitly on the Imphal-Tamenglong road.); B HOLD (Violence in Tamenglong and on the Imphal-Tamenglong road is documented in 2026, but the specific 'since February 2026' start date and 'through October 2026' endpoint on that road corridor could not be verified with verbatim quotes from directly fetched pages; the Sentinel Assam source did not load.); quotes confirmed 0/7

## yumthang-valley: REJECT (200 Rejected)

both checks rejected: Ministry of Civil Aviation confirmed no scheduled commercial flights from Pakyong since June 2024; Bagdogra 270km figure is unchanged from OLD and consistent with known routing. / The Naga-Toong road reopened January 1 2026 and Lachung receives ~400 tourist vehicles daily; the notice describes a closure that ended 11 months ago and would actively mislead travelers.
- nearest_airport: "Pakyong (PYG) — 145 km; Bagdogra — 270 km" -> "Bagdogra (IXB) — 270km (Pakyong/PYG: no scheduled commercial flights since Jun 2024)"
- notice_text: null -> "Direct road to Lachung and Yumthang Valley closed until ~Dec 20 2026 (Naga-Toong, BRO rebuild after 2023 GLOF). Valley typically snowbound from mid-Dec; reliable season April 2027 onward."
- notice_source_url: null -> "https://sentinelassam.com/"
- check nearest_airport: A APPROVE (Ministry of Civil Aviation confirmed no scheduled commercial flights from Pakyong since June 2024; Bagdogra 270km figure is unchanged from OLD and consistent with known routing.); B APPROVE (Ministry of Civil Aviation confirmed in a written Rajya Sabha reply that no scheduled commercial flights have operated from Pakyong since June 2024; the Bagdogra 270 km distance is unchanged from OLD and consistent with the standard routing.); quotes confirmed 4/4
- check notice_text: A REJECT (The Naga-Toong road reopened January 1 2026 and Lachung receives ~400 tourist vehicles daily; the notice describes a closure that ended 11 months ago and would actively mislead travelers.); B REJECT (The Naga-Toong road was reopened for tourist traffic by BRO in December 2025 and was running 400 vehicles per day to Lachung by January 2026; attributing a 'closed until Dec 20 2026' status to the BRO rebuild is directly contradicted by current reporting.); quotes confirmed 0/6

## jaisalmer: HOLD

notice_text: A APPROVE, B APPROVE, quotes 4/6 | trimmed version also not confirmed (notice_text: A HOLD, B NONE)
- notice_text: null -> "Sam and Kanoi dunes inside Desert National Park closed after sunset (Oct 2026 Forest Dept order): night camel safaris and activities within the DNP banned. Lakhmana dunes outside DNP remain open."
- notice_source_url: null -> "https://www.freepressjournal.in/"
- check notice_text: A APPROVE (All three claims are supported: Oct 2026 order banning after-sunset activities at Sam and Kanoi dunes within DNP, with Lakhmana confirmed outside DNP and unaffected.); B APPROVE (The October 2026 Forest Department order banning tourist entry and camel safaris after sunset within the DNP boundary (Sam and Kanoi), while exempting Lakhmana outside the DNP, is confirmed verbatim by the cited source dated October 16 2026.); quotes confirmed 4/6

## manali: APPROVE (200 Published)

both checks approved every claim; every claim quote found on its source
- notice_text: null -> "Direct Delhi–Bhuntar (Kullu Manali Airport) flights suspended by Alliance Air from Nov 2026; air access significantly reduced. Drive from Delhi (~550km) or Chandigarh (~310km) are the main options."
- notice_source_url: null -> "https://www.tribuneindia.com/"
- check notice_text: A APPROVE (Direct Delhi-Kullu suspension by Alliance Air is confirmed from late October 2026; notice says 'Nov 2026' but suspension began Oct 24 — minor date discrepancy, core content accurate for current travelers.); B APPROVE (Alliance Air's suspension of direct Delhi–Bhuntar service from November 3 2026 is confirmed by a November 2026 article, and the drive distances and 'significantly reduced' characterisation are consistent with available reporting.); quotes confirmed 4/6

## calangute-baga: REJECT (200 Rejected)

both checks rejected: Beach shacks are explicitly named in the prohibition order; the claim that 'beaches and beach shacks are unaffected' is directly contradicted by the cited source and multiple corroborating reports. | trimmed version also not confirmed (notice_text: A REJECT, B NONE)
- notice_text: null -> "Indoor fireworks and sparklers banned in all North Goa tourist venues (order since Dec 2025, still in force, no expiry stated). Beaches and beach shacks are unaffected."
- notice_source_url: null -> "https://www.tribuneindia.com/"
- check notice_text: A REJECT (Beach shacks are explicitly named in the prohibition order; the claim that 'beaches and beach shacks are unaffected' is directly contradicted by the cited source and multiple corroborating reports.); B REJECT (The North Goa DM order explicitly names beach shacks as a covered establishment, directly contradicting the notice's claim that 'beaches and beach shacks are unaffected'.); quotes confirmed 0/6

## mollem: HOLD

notice_text: A HOLD, B HOLD, quotes 0/9 | trimmed version also not confirmed (notice_text: A HOLD, B NONE)
- notice_text: null -> "Dudhsagar Falls re-opened for 2026-27 with new rules: online GTDC booking required (240 jeep trips/day cap, life jackets compulsory). Walk-ins no longer permitted; book at gtdc.in before visiting."
- notice_source_url: null -> "https://www.goatourism.gov.in/"
- check notice_text: A HOLD (Four operational claims (online booking, 240-cap, life jackets, walk-in ban) are supported by an October 2026 article, but the booking URL 'gtdc.in' does not exist as a domain (ENOTFOUND); official sources point to dudhsagartrekking.com and goa-tourism.com instead.); B HOLD (240-trip cap, mandatory online booking, and life-jacket requirement are confirmed for the 2026-27 season, but the specific booking URL 'gtdc.in' is unconfirmed—the official booking portal appears to be dudhsagarjeeps.com (Dudhsagar Tour Operators Association), and goatourism.gov.in did not load.); quotes confirmed 0/9

## vagator: HOLD

notice_text: A REJECT, B HOLD, quotes 0/10 | trimmed version also not confirmed (notice_text: A HOLD, B NONE)
- notice_text: null -> "Several Vagator clubs sealed for safety violations (Goya, Cafe CO2, Clara, Salud). Statewide ban: liquor sales after 11pm and indoor fireworks banned. Major open-air events (HOME Dec 29, Hilltop NYE) continue."
- notice_source_url: null -> "https://www.deccanchronicle.com/"
- check notice_text: A REJECT (All cited club sealings, the 11pm liquor ban, and the indoor fireworks ban are confirmed December 2025 events following the December 6 2025 Arpora nightclub fire—not December 2026—so the notice presents year-old events as current; HOME and Hilltop NYE claims for 2026 are unverified.); B HOLD (Goya and Cafe CO2 sealed in Vagator are confirmed, the 11pm liquor ban and indoor fireworks ban are supported, but Clara and Salud are cited in sources as 'located in Vagator and Anjuna' without per-venue location confirmation, and the status of HOME Dec 29 / Hilltop NYE events continuing is unsupported by any source found.); quotes confirmed 0/10

## mansarovar-kailash: REJECT (200 Rejected)

both checks rejected: The yatra first resumed in June 2025, not 2026—the notice's claim that it 'resumed in 2026 after a 5-year suspension' is directly contradicted by May 2025 reporting; 2026 was the second consecutive year of operation. | trimmed version also not confirmed (notice_text: A HOLD, B NONE)
- notice_text: null -> "Kailash Mansarovar Yatra resumed in 2026 after a 5-year suspension (Jun–Aug 2026, 20 batches of 50 pilgrims). Season concluded. Next yatra 2027; apply via kmy.gov.in when registration opens."
- notice_source_url: null -> "https://www.tribuneindia.com/"
- check notice_text: A REJECT (The yatra first resumed in June 2025, not 2026—the notice's claim that it 'resumed in 2026 after a 5-year suspension' is directly contradicted by May 2025 reporting; 2026 was the second consecutive year of operation.); B REJECT (The claim that the yatra 'resumed in 2026 after a 5-year suspension' is directly contradicted: the yatra first resumed in 2025 and 2026 was explicitly the second consecutive year of resumption.); quotes confirmed 0/7

## tirumala: REJECT (200 Rejected)

both checks rejected: The notice states e-DIP and VIP suspension apply Dec 20-22, but TTD's own release confirms these measures apply only on Dec 20 and 21 (Vaikunta Ekadasi and Dwadasi); Dec 22 is not an e-DIP day.
- notice_text: null -> "Vaikunta Dwara Darshan Dec 20–29 2026: extreme crowds. Dec 20–22 required pre-registered e-DIP token (registration closed); VIP darshan suspended those days. Sarva Darshan wait 6–9 hours."
- notice_source_url: null -> "https://www.deccanchronicle.com/"
- check notice_text: A REJECT (The notice states e-DIP and VIP suspension apply Dec 20-22, but TTD's own release confirms these measures apply only on Dec 20 and 21 (Vaikunta Ekadasi and Dwadasi); Dec 22 is not an e-DIP day.); B REJECT (Three contradictions: e-DIP tokens are required only for Dec 20-21 (not Dec 20-22); VIP darshan is suspended only Dec 20-21 (not Dec 20-22); and as of Dec 4 e-DIP registration remains open until 5pm Dec 5 and has not yet closed.); quotes confirmed 0/10

## tiruparankundram: HOLD

notice_text: A HOLD, B APPROVE, quotes 3/6 | trimmed version also not confirmed (notice_text: A APPROVE, B NONE)
- notice_text: null -> "Temple under Supreme Court-appointed administration since Nov 28 2026; strict dress code enforced (traditional attire, no shorts or sleeveless); CRPF security present. Check conditions before visiting."
- notice_source_url: null -> "https://www.thenewsminute.com/"
- check notice_text: A HOLD (SC administration, dress code, and CRPF deployment are all confirmed by December 2026 sources, but 'since Nov 28' refers to when CRPF arrived; the receivers formally assumed administrative charge on December 1, not November 28.); B APPROVE (All substantive claims are confirmed: Supreme Court suspended temple trustees and appointed receivers effective Nov 27-28 2026, CRPF security was deployed to the entire hill, and the dress code barring shorts and sleeveless attire is enforced by the court-appointed receivers.); quotes confirmed 3/6

## aritar: HOLD

nearest_airport: A APPROVE, B APPROVE, quotes 2/4 | trimmed version also not confirmed (nearest_airport: A APPROVE, B NONE)
- nearest_airport: "Pakyong (PYG) — 55 km; Bagdogra — 145 km" -> "Bagdogra (IXB) — 145km (Pakyong/PYG: no scheduled commercial flights since Jun 2024)"
- check nearest_airport: A APPROVE (Ministry of Civil Aviation confirmed in a July 2025 Rajya Sabha written reply that no scheduled commercial flights have operated from Pakyong since June 2024 and no airline has applied for slots; Bagdogra IXB distance is unchanged from OLD.); B APPROVE (Ministry of Civil Aviation confirmed no scheduled flights from Pakyong since June 2024; Bagdogra distance unchanged from OLD with no contrary evidence found.); quotes confirmed 2/4

## dzongu: HOLD

nearest_airport: A APPROVE, B APPROVE, quotes 2/4; notice_text: A APPROVE, B APPROVE, quotes 4/5 | trimmed version also not confirmed (nearest_airport: A APPROVE, B NONE; notice_text: A HOLD, B NONE)
- nearest_airport: "Pakyong (PYG) — 90 km; Bagdogra — 165 km" -> "Bagdogra (IXB) — 165km (Pakyong/PYG: no scheduled commercial flights since Jun 2024)"
- notice_text: null -> "From Jan 1 2027, Dzongu entry requires online permit registration under Sikkim Home Dept Notification 127/Home/2026. Homestay visitors via Sankalang or Phedang are fee-exempt but must register."
- notice_source_url: null -> "https://eastmojo.com/"
- check nearest_airport: A APPROVE (Ministry of Civil Aviation confirmed in a July 2025 Rajya Sabha written reply that no scheduled commercial flights have operated from Pakyong since June 2024; Bagdogra IXB distance is unchanged from OLD.); B APPROVE (Ministry of Civil Aviation confirmed no scheduled flights from Pakyong since June 2024; Bagdogra distance unchanged from OLD with no contrary evidence found.); quotes confirmed 2/4
- check notice_text: A APPROVE (All three claims — Notification 127/Home/2026 dated Nov 23 2026, online permit system for Dzongu from Jan 1 2027, Sankalang/Phedang visitors fee-exempt but must register — are confirmed by multiple independent named-news sources.); B APPROVE (Notification 127/Home/2026 dated 23 Nov 2026 is confirmed by multiple sources; online permit requirement from Jan 1 2027 and Sankalang/Phedang fee-exemption clause are both directly supported.); quotes confirmed 4/5

## mangan: REJECT (200 Rejected)

both checks rejected: Ministry of Civil Aviation confirmed in a July 2025 Rajya Sabha written reply that no scheduled commercial flights have operated from Pakyong since June 2024; Bagdogra IXB distance is unchanged from OLD. / The Naga-Toong road was formally reopened by BRO on December 31 2025 and is not closed in 2026; the notice conflates a pre-completion forecast from late 2025 with a current closure and would strand travelers on a detour that is no longer required. | trimmed version also not confirmed (nearest_airport: A APPROVE, B NONE; notice_text: A APPROVE, B NONE)
- nearest_airport: "Pakyong (PYG) — 80 km; Bagdogra — 200 km" -> "Bagdogra (IXB) — 200km (Pakyong/PYG: no scheduled commercial flights since Jun 2024)"
- notice_text: null -> "Mangan–Chungthang (Naga-Toong) road closed until ~Dec 20 2026 (BRO rebuild after Oct 2023 GLOF); onward access to Lachen/Lachung via Sangkalang detour only. NH-10 night closure 9pm–6am through Dec 13."
- notice_source_url: null -> "https://sentinelassam.com/"
- check nearest_airport: A APPROVE (Ministry of Civil Aviation confirmed in a July 2025 Rajya Sabha written reply that no scheduled commercial flights have operated from Pakyong since June 2024; Bagdogra IXB distance is unchanged from OLD.); B APPROVE (Ministry of Civil Aviation confirmed no scheduled flights from Pakyong since June 2024; Bagdogra distance unchanged from OLD with no contrary evidence found.); quotes confirmed 2/4
- check notice_text: A REJECT (The Naga-Toong road was formally reopened by BRO on December 31 2025 and is not closed in 2026; the notice conflates a pre-completion forecast from late 2025 with a current closure and would strand travelers on a detour that is no longer required.); B REJECT (The Naga-Toong road formally reopened on 31 Dec 2025 and has been open for nearly 11 months; the notice describes a resolved closure, would mislead travelers, and the cited sentinelassam.com source is about vehicle entry fees and contains no road-closure information.); quotes confirmed 0/5

## phodong: HOLD

nearest_airport: A APPROVE, B HOLD, quotes 2/4 | trimmed version also not confirmed (nearest_airport: A APPROVE, B NONE)
- nearest_airport: "Pakyong (PYG) — 60 km; Bagdogra — 165 km" -> "Bagdogra (IXB) — 165km (Pakyong/PYG: no scheduled commercial flights since Jun 2024)"
- check nearest_airport: A APPROVE (Ministry of Civil Aviation confirmed no scheduled commercial flights from Pakyong since June 2024 and no airline has applied for slots; Bagdogra is the only functioning commercial option.); B HOLD (The Pakyong flight-suspension claim is well-supported by Ministry of Civil Aviation statements and multiple news sources, but the Bagdogra 165km distance (retained from OLD) was not independently verified against a primary source in this check.); quotes confirmed 2/4

## rinchenpong: HOLD

nearest_airport: A APPROVE, B HOLD, quotes 2/4 | trimmed version also not confirmed (nearest_airport: A APPROVE, B NONE)
- nearest_airport: "Bagdogra — 130 km; Pakyong (PYG) — 110 km" -> "Bagdogra (IXB) — 130km (Pakyong/PYG: no scheduled commercial flights since Jun 2024)"
- check nearest_airport: A APPROVE (Ministry of Civil Aviation confirmed no scheduled commercial flights from Pakyong since June 2024 and no airline has applied for slots; Bagdogra is the only functioning commercial option.); B HOLD (The Pakyong flight-suspension claim is well-supported, but the Bagdogra 130km distance (retained from OLD) was not independently verified against a primary source in this check.); quotes confirmed 2/4

## tashiding: HOLD

nearest_airport: A APPROVE, B HOLD, quotes 2/4 | trimmed version also not confirmed (nearest_airport: A APPROVE, B NONE)
- nearest_airport: "Bagdogra — 150 km; Pakyong (PYG) — 120 km" -> "Bagdogra (IXB) — 150km (Pakyong/PYG: no scheduled commercial flights since Jun 2024)"
- check nearest_airport: A APPROVE (Ministry of Civil Aviation confirmed no scheduled commercial flights from Pakyong since June 2024 and no airline has applied for slots; Bagdogra is the only functioning commercial option.); B HOLD (The Pakyong flight-suspension claim is well-supported, but the Bagdogra 150km distance (retained from OLD) was not independently verified against a primary source in this check.); quotes confirmed 2/4

## shrikhand-mahadev: APPROVE (200 Published)

both checks approved every claim; every claim quote found on its source
- nearest_railhead: "Kullu" -> "Shimla"
- check nearest_railhead: A APPROVE (Two independent trek-guide sources confirm Shimla is the nearest railway station to Jaon (the trek base); Kullu has no railway station so the OLD value was wrong.); B APPROVE (Two independent trek-guide sources confirm Shimla as the nearest railway station to Jaon (trek base); Kullu has no railway station, making the OLD value wrong.); quotes confirmed 4/4

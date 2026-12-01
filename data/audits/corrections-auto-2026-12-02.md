# Corrections auto-verify 2026-12-02

9 applied, 0 rejected, 14 held for re-check next run.

## dalhousie: HOLD

nearest_airport: A APPROVE, B HOLD, quotes 3/6 | trimmed version also not confirmed (nearest_airport: A APPROVE, B HOLD)
- nearest_airport: "Pathankot Airport (80km)" -> "Kangra (Gaggal) — ~106km / Pathankot — ~90km (no scheduled flights)"
- check nearest_airport: A APPROVE (Both distances confirmed by the official Chamba district NIC page; Pathankot's no-flight status confirmed by The Tribune (Dec 2025) naming it among 15 suspended UDAN airports, with FlightRadar24 showing no flights at IXP in the last 7 days corroborating the status is current.); B HOLD (Pathankot 90km and Kangra 106km are confirmed by the official Chamba district page, but the only source for 'no scheduled flights at Pathankot' is a Tribune article dated December 2 2025—twelve months old—with no 2026 source confirming the status is unchanged.); quotes confirmed 3/6

## hemkund-sahib: HOLD

notice_text: A HOLD, B HOLD, quotes 0/5 | trimmed version also not confirmed (notice_text: A APPROVE, B APPROVE)
- notice_text: "Hemkund Sahib and Lokpal Lakshman Temple closed for winter from 10 October 2026. Reopens approximately May 2027." -> "Hemkund Sahib and Lokpal Lakshman Temple closed for winter from 10 October 2026. Reopens approximately May 2027."
- notice_source_url: "https://www.etvbharat.com/en/bharat/doors-of-shri-hemkund-sahib-in-chamoli-have-been-closed-for-the-winter-season-enn26101003865" -> "https://garhwalpost.in/65-65-lakh-pilgrims-visited-char-dham-shrines-in-2026/"
- check notice_text: A HOLD (Closure on 10 October 2026 and both shrines confirmed by ETV Bharat, but no source provides a verbatim reopening date of 'approximately May 2027' for Hemkund Sahib.); B HOLD (The October 10 2026 closure date is confirmed by ETV Bharat, but no source states a reopening date of approximately May 2027; the closure is ongoing and the event is not over, but the reopening claim is unsupported.); quotes confirmed 0/5

## guptkashi: APPROVE (200 Published)

trimmed to its quote-confirmed claims; both fresh checks approved the trimmed text (notice_text: A APPROVE, B APPROVE)
- TRIMMED notice_text: "Kedarnath temple closed for winter from 11 November 2026."
- notice_text: null -> "Kedarnath temple closed for winter from 11 November 2026."
- notice_source_url: null -> "https://www.etvbharat.com/en/state/kedarnath-yamunotri-temples-closed-for-winter-enn26111103008"
- check notice_text: A HOLD (Closure on 11 November 2026 confirmed by ETV Bharat, but '28km from Guptkashi' is unsupported — travel sources consistently indicate ~46km combined road-plus-trek — and 'road to Guptkashi remains open' has no sourced verification.); B HOLD (Kedarnath closure on 11 November 2026 and approximate April/May 2027 reopening are confirmed, but neither the 28km distance from Guptkashi nor 'road to Guptkashi remains open' appears in any source checked.); quotes confirmed 0/8

## imphal: APPROVE (200 Published)

both checks approved every claim; every claim quote found on its source
- notice_text: null -> "Four civilians were killed in an ambush on the Imphal-Ukhrul highway (NH-202) on 13 Nov 2026. Check the security situation before travel."
- notice_source_url: null -> "https://eastmojo.com/manipur/2026/11/13/manipur-four-including-mother-and-son-killed-in-nh-202-ambush/"
- check notice_text: A APPROVE (All stated facts — four civilians killed, NH-202, Imphal-Ukhrul highway, 13 November 2026 — directly confirmed by East Mojo; the Tribune curfew source is from November 2024 and relates to a separate incident, but the notice text does not rely on it.); B APPROVE (The eastmojo article from 13 November 2026 directly confirms four civilians killed in an ambush on the Imphal-Ukhrul highway (NH-202); all factual claims in the notice are supported and the security context is current.); quotes confirmed 3/4

## lahaul-valley: HOLD

notice_text: A APPROVE, B HOLD, quotes 2/7 | trimmed version also not confirmed (notice_text: A HOLD, B HOLD)
- notice_text: "Roads beyond Keylong are closed by snowfall as of early November 2026: Keylong–Kaza and Darcha–Sarchu are shut. Atal Tunnel and Manali–Keylong remain open. Check hplahaulspiti.nic.in/road-status before travel." -> "Roads beyond Keylong are closed by snowfall as of November 2026: Keylong–Kaza and Darcha–Sarchu are shut. Atal Tunnel and Manali–Keylong remain open. Check hplahaulspiti.nic.in/road-status before travel."
- notice_source_url: "https://hplahaulspiti.nic.in/road-status/" -> "https://www.etvbharat.com/en/bharat/fresh-snowfall-disrupts-traffic-in-kashmir-himachal-gurez-cut-off-key-mountain-passes-closed-enn26111302712"
- check notice_text: A APPROVE (ETV Bharat (13 Nov 2026) confirms Baralacha La from Darcha and Kunzum Top from Gramphu suspended, directly supporting the Darcha-Sarchu and Keylong-Kaza closures; Atal Tunnel year-round bypass is confirmed by discoverwithdheeraj (Oct 2026); removing 'early' from 'early November' aligns correctly with the Nov 13 source date.); B HOLD (Keylong–Kaza and Darcha–Sarchu closures are confirmed by ETV Bharat (13 Nov 2026), but neither 'Atal Tunnel remains open' nor 'Manali–Keylong remains open' is mentioned in any source checked.); quotes confirmed 2/7

## mon: HOLD

nearest_airport: A APPROVE, B APPROVE, quotes 1/5; nearest_railhead: A APPROVE, B APPROVE, quotes 1/4 | trimmed version also not confirmed (nearest_airport: A APPROVE, B APPROVE; nearest_railhead: A HOLD, B APPROVE)
- nearest_airport: "Dimapur 300km" -> "Jorhat (JRH) — ~161km"
- nearest_railhead: "Dimapur 300km" -> "Sonari — ~65km"
- check nearest_airport: A APPROVE (Both the nearest-airport identity (Jorhat) and the ~161 km distance are confirmed on the official NIC district page; Dimapur and Dibrugarh as alternatives are also confirmed, making the NEW field unambiguously better than 'Dimapur 300 km'.); B APPROVE (Both the Jorhat ~161km nearest-airport claim and the Dimapur/Dibrugarh alternative-airport claim are verbatim confirmed on mon.nic.in; the OLD Dimapur-300km figure is superseded.); quotes confirmed 1/5
- check nearest_railhead: A APPROVE (The official NIC page confirms Bhojo/Sonari station is the nearest railhead and the ~65 km distance from Mon.); B APPROVE (Sonari ~65km as nearest railhead is confirmed verbatim; page also confirms Bhojo station is 7 km from Sonari, consistent with the Bhojo/Sonari label in the cited quote.); quotes confirmed 1/4

## vagamon: HOLD

notice_text: A HOLD, B HOLD, quotes 0/6 | trimmed version also not confirmed (notice_text: A REJECT, B HOLD)
- notice_text: "Vagamon Adventure Park glass bridge is closed for structural strengthening; a contractor dispute has further delayed reopening beyond the initial one-month estimate from Oct 2026. No confirmed reopening date as of early Nov 2026. All other sites and access roads are open." -> "Vagamon Adventure Park glass bridge is closed pending NIT structural certification and resolution of a contractor dispute. No confirmed reopening date as of late Nov 2026. All other sites and access roads are open."
- notice_source_url: "https://www.onmanorama.com/travel/travel-news/2026/10/02/vagamon-adventure-park-glass-bridge-set-to-reopen-after-strengthening-work.html" -> "https://www.onmanorama.com/travel/travel-news/2026/10/02/vagamon-adventure-park-glass-bridge-set-to-reopen-after-strengthening-work.html"
- check notice_text: A HOLD (NIT structural certification is confirmed but the contractor dispute — the NEW notice's key addition over the OLD — is entirely absent from the cited source, which only mentions a one-month strengthening estimate from Oct 2 2026.); B HOLD (NIT certification requirement is confirmed by the Oct 2 article, but no source mentions a contractor dispute, and the Oct 2 article estimated ~1 month work (implying possible Nov reopening), so 'still closed as of late Nov 2026' has no supporting source.); quotes confirmed 0/6

## pahalgam: APPROVE (200 Published)

trimmed to its quote-confirmed claims; both fresh checks approved the trimmed text (nearest_railhead: A APPROVE, B APPROVE)
- TRIMMED nearest_railhead: "Anantnag Railway Station (Vande Bharat experimental halt)"
- nearest_railhead: "Jammu Tawi" -> "Anantnag Railway Station (Vande Bharat experimental halt)"
- check nearest_railhead: A HOLD (The experimental Vande Bharat halt at Anantnag is confirmed but the ~44 km distance from Pahalgam is absent from the cited source, the Oct 2026 start date is unconfirmed, and the halt remains explicitly experimental with permanency still being sought as of Nov 12 2026.); B HOLD (Vande Bharat experimental halt at Anantnag is confirmed, but the ~44km distance to Pahalgam and the Oct 2026 start date are absent from the cited article; the halt remains explicitly experimental with no permanence confirmed.); quotes confirmed 0/7

## parvati-valley: APPROVE (200 Published)

trimmed to its quote-confirmed claims; both fresh checks approved the trimmed text (notice_text: A APPROVE, B APPROVE)
- TRIMMED notice_text: "Bhuntar (Kullu-Manali) Airport has no scheduled direct flights from Delhi since late October 2026."
- notice_text: null -> "Bhuntar (Kullu-Manali) Airport has no scheduled direct flights from Delhi since late October 2026."
- notice_source_url: null -> "https://www.tribuneindia.com/news/himachal/direct-delhi-kullu-flights-suspended-after-october-24/"
- check notice_text: A HOLD (Direct Delhi-Kullu suspension is confirmed, but 'UDAN scheme suspended' does not appear in the source, and Chandigarh as effective gateway is contradicted by the source showing connecting routes via Jaipur and Dehradun as the stated alternatives.); B HOLD (Flight suspension after Oct 24 is confirmed, but 'UDAN scheme suspended' is not stated in the article (only the specific route was dropped), and 'Chandigarh as effective air gateway' is unsupported — the article names Jaipur and Dehradun as the actual onward-connection options.); quotes confirmed 0/6

## kinnaur: HOLD

notice_text: A HOLD, B HOLD, quotes 0/5
- notice_text: "NH-5 (the only road into Kinnaur) is in an active landslide zone and suffered three closures of 6–12 days each between late Sep and 2 Nov 2026; it reopened 2 Nov. Carry extra days and verify road status before travel." -> null
- check notice_text: A HOLD (The cited Tribune India article describes an October–November 2023 closure and reopening, not 2026; it cannot verify 2026 road conditions or support nulling the notice.); B HOLD (Third closure ending 2 Nov 2026 is supported by the Tribune article, but absence of new NH-5 closures during November 2026 is not confirmed by any fetched source.); quotes confirmed 0/5

## ajanta-caves: APPROVE (200 Published)

both checks approved every claim; every claim quote found on its source
- nearest_airport: "Aurangabad Airport (IXU) — 100km" -> "Chhatrapati Sambhajinagar Airport (IXU) — 100km"
- check nearest_airport: A APPROVE (Official AAI page confirms Chhatrapati Sambhajinagar Airport as the current name; IATA code IXU confirmed unchanged by multiple sources; 100km distance unchanged from OLD.); B APPROVE (Official AAI page confirms the renamed airport is Chhatrapati Sambhajinagar Airport; IATA code IXU and 100 km distance are unchanged from OLD.); quotes confirmed 2/4

## bidar: APPROVE (200 Published)

both checks approved every claim; every claim quote found on its source
- nearest_airport: "Hyderabad Airport — 150km" -> "Rajiv Gandhi International Airport, Hyderabad (HYD) — 150km"
- check nearest_airport: A APPROVE (bidar.nic.in confirms Hyderabad airport at 149km (rounds to 150km); Rajiv Gandhi International Airport (HYD) is the sole international airport serving Hyderabad, confirmed by IATA and multiple authoritative sources.); B APPROVE (Distance 149 km confirmed by bidar.nic.in (rounded to 150 km); official name Rajiv Gandhi International Airport and IATA code HYD confirmed by Wikipedia and IATA registry.); quotes confirmed 4/5

## pithoragarh: APPROVE (200 Published)

trimmed to its quote-confirmed claims; both fresh checks approved the trimmed text (nearest_airport: A APPROVE, B APPROVE)
- TRIMMED nearest_airport: "Naini-Saini Airport (NNS), Pithoragarh (Alliance Air service)"
- nearest_airport: "Pantnagar — 240km" -> "Naini-Saini Airport (NNS), Pithoragarh (Alliance Air service)"
- check nearest_airport: A APPROVE (Naini-Saini Airport existence confirmed by district NIC page; 4-5km distance and Alliance Air winter 2026 service (Delhi and Dehradun) confirmed by travel site; Pantnagar 240km is unchanged from OLD and not contradicted.); B HOLD (Airport location, IATA NNS, and ~5 km distance are supported, but scheduled commercial service operating in winter 2026 is not confirmed by the cited pithoragarh.nic.in page.); quotes confirmed 2/7

## yamunotri: HOLD

notice_text: A APPROVE, B HOLD, quotes 2/7 | trimmed version also not confirmed (notice_text: A HOLD, B APPROVE)
- notice_text: null -> "Yamunotri Dham temple closed for winter from 11 November 2026 (Bhai Dooj). Goddess Yamuna's idol moved to Kharsali village (winter seat). Temple reopens approximately May 2027."
- notice_source_url: null -> "https://www.etvbharat.com/en/state/kedarnath-yamunotri-temples-closed-for-winter-enn26111103008"
- check notice_text: A APPROVE (ETV Bharat confirms temple closed at 10:28 AM on Bhai Dooj 11 November 2026 with idol moved to Kharsali; sacredyatra.com confirms tentative May 2027 reopening, consistent with the 'approximately' hedge in the notice.); B HOLD (11 November 2026 Bhai Dooj closure and Kharsali winter seat are well supported; 'approximately May 2027' reopening is absent from the cited source and official 2027 kapat dates have not yet been announced.); quotes confirmed 2/7

## daulatabad: HOLD

nearest_airport: A APPROVE, B HOLD, quotes 0/5 | trimmed version also not confirmed (nearest_airport: A REJECT, B APPROVE)
- nearest_airport: "Aurangabad Airport (IXU) — 15km" -> "Chhatrapati Sambhajinagar Airport (IXU) — 15km"
- check nearest_airport: A APPROVE (AAI official page heading confirms the rename to Chhatrapati Sambhajinagar Airport; IATA code not shown on fetched page but no evidence of change and name change is government-ordered.); B HOLD (Name change to Chhatrapati Sambhajinagar Airport is confirmed by the official AAI page, but no fetched page returned a verbatim IATA code IXU to support that claim.); quotes confirmed 0/5

## malvan: HOLD

nearest_airport: A APPROVE, B HOLD, quotes 2/7 | trimmed version also not confirmed (nearest_airport: A HOLD, B APPROVE)
- nearest_airport: "Goa Airport (Dabolim) — 110km" -> "Sindhudurg Airport (SDW) — 21km. Goa Airport, Dabolim (GOI) — 130km (more flights)"
- check nearest_airport: A APPROVE (Fly91 daily service from November 16 2026 confirmed by FPJ article; 21km Malvan distance supported by imadtravel table data; Dabolim 130km supported by TripClap; all claims current.); B HOLD (Sindhudurg Airport SDW at 21km from Malvan and Fly91 daily service from November 16 2026 are both confirmed, but the revised Dabolim distance of 130km (changed from 110km in OLD) has no verbatim source.); quotes confirmed 2/7

## tarkarli: HOLD

nearest_airport: A HOLD, B HOLD, quotes 0/7 | trimmed version also not confirmed (nearest_airport: A HOLD, B APPROVE)
- nearest_airport: "Goa Airport (Dabolim) — 120km. Kolhapur Airport — 140km" -> "Sindhudurg Airport (SDW/Chipi) — 20km · Goa Airport (Dabolim) — 150km · Kolhapur Airport — 140km"
- check nearest_airport: A HOLD (Best available source gives Sindhudurg-Tarkarli as 25.4km, not ~20km; Dabolim 150km distance for Tarkarli not confirmed by any fetched source.); B HOLD (Fly91 Sindhudurg Airport service is confirmed, but 20km from Tarkarli has no direct source (Wikipedia places the airport 21km from Malvan; Tarkarli lies south of Malvan placing the airport further away), and revised Dabolim 150km distance is unsupported.); quotes confirmed 0/7

## munsiyari: HOLD

nearest_airport: A HOLD, B HOLD, quotes 0/9 | trimmed version also not confirmed (nearest_airport: A APPROVE, B HOLD)
- nearest_airport: "Pantnagar" -> "Naini-Saini Airport, Pithoragarh (NNS) — 125km (Alliance Air; seasonal). Pantnagar — 336km"
- check nearest_airport: A HOLD (Alliance Air is confirmed at Naini-Saini in 2026 but runs year-round (not seasonal); 125km Munsiyari distance is not stated by cited NIC page; 336km Pantnagar distance is contradicted by Yatra.com (363km).); B HOLD (IATA code NNS and Alliance Air as an operator are confirmed, but 125km distance from Munsiyari, the 'seasonal' qualifier, and 336km Pantnagar distance are all unsupported by any fetched source.); quotes confirmed 0/9

## mukteshwar: HOLD

nearest_airport: A APPROVE, B APPROVE, quotes 0/2
- nearest_airport: "Pantnagar — 90km" -> "Pantnagar — 110km"
- check nearest_airport: A APPROVE (Nainital District NIC official page explicitly states 110km from Pantnagar airport under the By Air section, confirming the correction from 90km.); B APPROVE (Official Nainital District NIC page explicitly states Mukteshwar is 110km from Pantnagar airport, directly confirming the new value.); quotes confirmed 0/2

## bangus-valley: HOLD

notice_text: A APPROVE, B HOLD, quotes 2/6
- notice_text: "Bangus Valley is closed to tourists under a J&K LG administration order. The closure order ends on 31 December 2026." -> "Bangus Valley is closed to tourists under a J&K LG administration order. The closure order ends on 31 December 2026."
- notice_source_url: "https://m.thewire.in/article/government/jammu-and-kashmir-30-tourist-destinations-shut-without-explanation" -> "https://m.thewire.in/article/government/jammu-and-kashmir-30-tourist-destinations-shut-without-explanation"
- check notice_text: A APPROVE (All three claims independently confirmed from a directly read page; end date December 31 2026 is still in the future; OLD equals NEW so this is re-confirmation of a live fact.); B HOLD (The December 31 2026 end date and ongoing closure are confirmed, but the authority is described as 'J&K LG administration order' while The Wire's July 2026 source cites district administration orders — the LG's February 2026 order was specifically for reopening Bangus (once snow clears), not closing it.); quotes confirmed 2/6

## mawlynnong: APPROVE (200 Published)

both checks approved every claim; every claim quote found on its source
- notice_text: "Mawlynnong village is closed to day-trippers every Sunday from January 2026 (Village Dorbar decision). Restaurants, shops, and public toilets are shut on Sundays. Overnight guests are exempt." -> "Mawlynnong village is closed to day-trippers every Sunday from January 2026 (Village Dorbar decision). Restaurants, shops, and public toilets are shut on Sundays. Overnight guests are exempt."
- notice_source_url: "https://www.etvbharat.com/en/state/asia-cleanest-village-in-meghalaya-to-be-closed-to-tourists-on-sundays-enn26012903986" -> "https://www.etvbharat.com/en/state/asia-cleanest-village-in-meghalaya-to-be-closed-to-tourists-on-sundays-enn26012903986"
- check notice_text: A APPROVE (All four sub-claims confirmed by verbatim quotes from two directly read independent sources; policy is stated to be ongoing from January 2026; OLD equals NEW.); B APPROVE (All four claims — January 2026 onset, Village Dorbar authority, services closed on Sundays, and overnight-guest exemption — are confirmed verbatim by Travel Trade Journal and Outlook Traveller with no contradicting evidence found.); quotes confirmed 6/8

## yusmarg: APPROVE (200 Published)

trimmed to its quote-confirmed claims; both fresh checks approved the trimmed text (notice_text: A APPROVE, B APPROVE)
- TRIMMED notice_text: "Yusmarg is closed to tourists since 4 September 2026 following a security operation in Yusmarg forests. Reopening is subject to security clearance with no date announced."
- notice_text: null -> "Yusmarg is closed to tourists since 4 September 2026 following a security operation in Yusmarg forests. Reopening is subject to security clearance with no date announced."
- notice_source_url: null -> "https://kashmirobserver.net/2026/09/04/budgam-forests-under-massive-search-tourist-movement-restricted/"
- check notice_text: A HOLD (The 'since 4 September 2026' start date is contradicted by Kashmir Magazine's statement that Yusmarg was already largely inaccessible since the 2025 Pahalgam attack security measures, predating the September operation; the security operation and no-reopening-date claims are supported, but the framing of a fresh September 4 closure is unresolved.); B APPROVE (Kashmir Observer confirms the September 4 2026 tourist shutdown during a combing operation in Yusmarg forests; no reopening announcement has been found through November 2026, and December is typically snow-inaccessible.); quotes confirmed 3/6

## tamenglong: HOLD

notice_text: A HOLD, B APPROVE, quotes 3/6 | trimmed version also not confirmed (notice_text: A HOLD, B APPROVE)
- notice_text: null -> "Ongoing Naga-Kuki armed conflict in Tamenglong district since February 2026; incidents on the Imphal-Tamenglong road reported through October 2026."
- notice_source_url: null -> "https://eastmojo.com/manipur/2026/09/21/teenage-naga-student-killed-in-suspected-ambush-in-tamenglong/"
- check notice_text: A HOLD (The 'since February 2026' claim is unsupported for Tamenglong district specifically: the February 2026 Naga-Kuki escalation is confirmed but originated in Ukhrul district; specific Tamenglong incidents are confirmed only from September 2026; IT Road incidents through October 2026 are supported.); B APPROVE (Multiple independent sources confirm Naga-Kuki violence in Tamenglong district from early 2026, with documented killings on the Imphal-Tamenglong road through September-October 2026 and no ceasefire found.); quotes confirmed 3/6

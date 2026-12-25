# Corrections auto-verify 2026-12-26

4 applied, 3 rejected, 14 held for re-check next run.

## ratnagiri: REJECT (200 Rejected)

not confirmed by two independent checks across runs for 14+ days; page left as it was: nearest_airport: A HOLD, B APPROVE, quotes 0/7 | trimmed version also not confirmed (nearest_airport: A HOLD, B APPROVE)
- nearest_airport: "No scheduled flights at Ratnagiri. Nearest airports with flights: Kolhapur, Sindhudurg (Chipi)" -> "No scheduled flights at Ratnagiri. Sindhudurg (Chipi) Airport — Fly91 daily to Navi Mumbai, Pune, Hyderabad, Bengaluru (resumed Nov 2026). Kolhapur Airport also has flights."
- check nearest_airport: A HOLD (Fly91 routes to Navi Mumbai, Hyderabad and Bengaluru from Sindhudurg are confirmed operational; the official schedule PDF shows Pune service runs 6 days/week (Mon–Fri + Sun), contradicting the 'daily' qualifier, while the launch article's '28 weekly flights / 4 routes' implies 7 each — conflicting evidence on Pune frequency.); B APPROVE (Free Press Journal confirms Fly91 launched daily Navi Mumbai–Sindhudurg service on 16 Nov 2026 with 28 weekly flights across all four listed destinations.); quotes confirmed 0/7

## badami: REJECT (200 Rejected)

not confirmed by two independent checks across runs for 14+ days; page left as it was: nearest_airport: A REJECT, B HOLD, quotes 0/6
- nearest_airport: "Hubli Airport (HBX) — 105km. Belgaum Airport — 130km" -> "Hubballi Airport (HBX) — 105km. Belagavi Airport (IXG) — 130km"
- check nearest_airport: A REJECT (Airport name changes (Hubballi HBX, Belagavi IXG) are both correct, but the 130km distance for Belagavi is contradicted by multiple road-distance sources that place it at 139–143km.); B HOLD (Belagavi Airport (IXG) rename is confirmed, but the AAI website URL and multiple sources still use 'Hubli Airport' as the airport's listed name — no verbatim authoritative source confirms the airport itself is officially renamed 'Hubballi Airport'.); quotes confirmed 0/6

## kohima: HOLD

notice_text: A APPROVE, B APPROVE, quotes 2/5; permit_required: A APPROVE, B APPROVE, quotes 1/4
- notice_text: "Foreign tourists do not need a Protected Area Permit for Nagaland from 26 November to 15 December 2026, around the Hornbill Festival. The relaxation does not apply to nationals of Afghanistan, China and Pakistan. The Inner Line Permit is still required." -> null
- permit_required: "Inner Line Permit (ILP) required for all Indian citizens. Apply online at eilp.nagaland.gov.in — free, issued within 24 hours. Foreigners need Restricted Area Permit (RAP) from MHA." -> "Inner Line Permit (ILP) required for all Indian citizens. Apply online at ilp.nagaland.gov.in — free, issued within 24 hours. Foreigners need Restricted Area Permit (RAP) from MHA."
- check notice_text: A APPROVE (Hornbill Festival 2026 ended December 10 and the PAP waiver window (Nov 26–Dec 15) expired 10 days before today; the notice describes a past event and must be removed.); B APPROVE (The PAP waiver ran Nov 26–Dec 15 2026 and is confirmed ended; today is Dec 25 2026, so removing the expired notice (null) is correct.); quotes confirmed 2/5
- check permit_required: A APPROVE (eilp.nagaland.gov.in fails DNS resolution entirely (dead domain); ilp.nagaland.gov.in is confirmed live and self-identifies as the official Government of Nagaland ILP portal.); B APPROVE (ilp.nagaland.gov.in is confirmed as the sole official ILP portal; eilp.nagaland.gov.in appears in no authoritative source and does not resolve.); quotes confirmed 1/4

## roopkund: HOLD

nearest_airport: A HOLD, B APPROVE, quotes 0/5
- nearest_airport: "Jolly Grant, Dehradun — 230km to Lohajung" -> "Jolly Grant, Dehradun — 250 km to Lohajung"
- check nearest_airport: A HOLD (The 250km figure comes from only one source; three other named sources give 270km, 294km and 300km respectively, leaving the specific 250km claim insufficiently supported to approve over the existing 230km value.); B APPROVE (The cited guide and cross-checks consistently show ~250–273 km from Jolly Grant to Lohajung; the OLD 230 km figure is understated.); quotes confirmed 0/5

## gangotri: APPROVE (409 Not applied)

trimmed to its quote-confirmed claims; both fresh checks approved the trimmed text (notice_text: A APPROVE, B APPROVE)
- TRIMMED notice_text: "Gangotri Temple closed for winter on 10 November 2026. It is expected to reopen on Akshaya Tritiya, around 8-9 May 2027."
- notice_text: "Gangotri Temple closed for winter on 10 November 2026. It is expected to reopen on Akshaya Tritiya, approximately May 2027." -> "Gangotri Temple closed for winter on 10 November 2026. It is expected to reopen on Akshaya Tritiya, around 8-9 May 2027."
- notice_source_url: "https://www.etvbharat.com/en/state/doors-of-gangotri-dham-in-uttarkashi-are-closed-char-dham-yatra-2026-is-nearing-its-end-enn26111002455" -> "https://www.manchalamushafir.com/gangotri-temple-opening-and-closing-date-2026/"
- check notice_text: A HOLD (Closure on 10 November 2026 is supported, but no source found that names Akshaya Tritiya as the reopening event; the cited article only says the temple 'remains open for six months' without specifying Akshaya Tritiya.); B APPROVE (Both claims (November 10 closure and Akshaya Tritiya approximately May 2027 reopening) are supported by named sources; notice describes an ongoing event that is not yet over.); quotes confirmed 2/4

## guptkashi: HOLD

notice_text: A APPROVE, B HOLD, quotes 3/7 | trimmed version also not confirmed (notice_text: A HOLD, B APPROVE)
- notice_text: "Kedarnath temple closed for winter from 11 November 2026." -> "Kedarnath temple closed for winter from 11 November 2026 (Bhai Dooj). The deity is at Omkareshwar Temple, Ukhimath for winter worship. Expected to reopen approximately May 2027."
- notice_source_url: "https://www.etvbharat.com/en/state/kedarnath-yamunotri-temples-closed-for-winter-enn26111103008" -> "https://newsonair.gov.in/char-dham-yatra-concludes-with-closure-of-badrinath-dham-for-winter/"
- check notice_text: A APPROVE (All NEW claims supported: November 11 2026 Bhai Dooj closure confirmed by NewsonAir; Omkareshwar Temple Ukhimath as winter destination confirmed by NewsonAir Bhai Dooj article and corroborated by multiple independent 2026 sources; six-month closure implies May 2027.); B HOLD (November 11 closure and Omkareshwar Temple winter seat are supported, but no page was fetched that provides a verbatim quote confirming 'approximately May 2027' as Kedarnath's reopening window.); quotes confirmed 3/7

## parvati-valley: APPROVE (409 Not applied)

both checks approved every claim; every claim quote found on its source
- notice_text: "Bhuntar (Kullu-Manali) Airport has no scheduled direct flights from Delhi since late October 2026." -> "Alliance Air suspended direct Delhi–Bhuntar (Kullu-Manali) flights from 24 October 2026 through at least 27 March 2027. Only two routes operate from Bhuntar: Jaipur (Thu/Sat) and Dehradun (Tue/Thu). Reach Parvati Valley via Chandigarh or by road."
- notice_source_url: "https://www.tribuneindia.com/news/himachal/direct-delhi-kullu-flights-suspended-after-october-24/" -> "https://www.tribuneindia.com/news/himachal/direct-delhi-kullu-flights-suspended-after-october-24/"
- check notice_text: A APPROVE (All NEW claims supported by Tribune India: suspension after October 24 confirmed verbatim; Jaipur (Thu/Sat) and Dehradun (Tue/Thu) as only operating routes confirmed verbatim; schedule running until March 27 2027 confirmed by the article.); B APPROVE (All three factual claims (suspension after 24 October, duration through 27 March 2027, Jaipur and Dehradun routes with correct operating days) are supported by Tribune India; notice describes an ongoing suspension not yet over.); quotes confirmed 5/6

## kullu: APPROVE (409 Not applied)

both checks approved every claim; every claim quote found on its source
- notice_text: "The Tribune reported on 25 November 2026 that Alliance Air suspended its Delhi-Kullu (Bhuntar) flight service from 3 November. That may mean no nonstop flight rather than none at all: before booking, check Alliance Air's schedule for your date, including one-stop options." -> "Alliance Air suspended its direct Delhi–Kullu (Bhuntar) service from 24 October 2026; the suspension runs through at least 27 March 2027. Only two routes currently operate from Bhuntar: Jaipur (Thursdays and Saturdays) and Dehradun (Tuesdays and Thursdays). Reach Kullu via Chandigarh or by road from Delhi."
- notice_source_url: "https://www.tribuneindia.com/news/himachal/poor-flight-connectivity-high-fares-hit-kullu-manali-tourism/" -> "https://www.tribuneindia.com/news/himachal/direct-delhi-kullu-flights-suspended-after-october-24/"
- check notice_text: A APPROVE (All NEW claims supported by Tribune India; OLD incorrectly stated 'from 3 November' — Tribune confirms the suspension was after October 24, not November 3, making NEW a correction as well as an improvement.); B APPROVE (All claims are supported by Tribune India; NEW corrects OLD's inaccurate '3 November' suspension date to the evidenced 'after October 24', making NEW strictly better than OLD.); quotes confirmed 5/6

## imphal: APPROVE (409 Not applied)

both checks approved every claim; every claim quote found on its source
- notice_text: "Four civilians were killed in an ambush on the Imphal-Ukhrul highway (NH-202) on 13 Nov 2026. Check the security situation before travel." -> "FCDO advises against all but essential travel to the entire state of Manipur due to ongoing ethnic violence since May 2023. Security incidents have continued through December 2026. Check official travel advisories before booking."
- notice_source_url: "https://eastmojo.com/manipur/2026/11/13/manipur-four-including-mother-and-son-killed-in-nh-202-ambush/" -> "https://eastmojo.com/manipur/2026/11/13/manipur-four-including-mother-and-son-killed-in-nh-202-ambush/"
- check notice_text: A APPROVE (All NEW claims supported verbatim on GOV.UK (updated 7 Oct 2026, still current 25 Dec 2026): all-but-essential-travel advisory for all Manipur including Imphal, ethnic violence since May 2023; December 2026 currency confirmed by FCDO's own 'still current' stamp and December 10 East Mojo follow-up on the November NH-202 killings.); B APPROVE (FCDO advisory against all but essential travel to Manipur is confirmed verbatim on the regional risks page (last reviewed October 2026); security incidents through December 2026 are confirmed by a named news source; NEW is strictly stronger than OLD.); quotes confirmed 5/5

## mawlynnong: APPROVE (409 Not applied)

both checks approved every claim; every claim quote found on its source
- notice_text: "Mawlynnong village is closed to day-trippers every Sunday from January 2026 (Village Dorbar decision). Restaurants, shops, and public toilets are shut on Sundays. Overnight guests are exempt." -> "Mawlynnong village is closed to day-trippers every Sunday from January 2026 (Village Dorbar decision). Restaurants, shops, and public toilets are shut on Sundays. Overnight guests are exempt."
- notice_source_url: "https://www.etvbharat.com/en/state/asia-cleanest-village-in-meghalaya-to-be-closed-to-tourists-on-sundays-enn26012903986" -> "https://www.etvbharat.com/en/state/asia-cleanest-village-in-meghalaya-to-be-closed-to-tourists-on-sundays-enn26012903986"
- check notice_text: A APPROVE (All four claims (Sunday closure from January 2026, Dorbar authority, services shut, overnight-guest exemption) are directly supported by verbatim text in the cited ETV Bharat article; OLD and NEW are identical so no regression risk.); B APPROVE (All claims confirmed verbatim by the cited ETV Bharat article (29 January 2026); OLD equals NEW; this is an ongoing permanent restriction, not an already-over event.); quotes confirmed 5/8

## kotagiri: HOLD

notice_text: A HOLD, B APPROVE, quotes 1/8 | trimmed version also not confirmed (notice_text: A APPROVE, B HOLD)
- notice_text: null -> "Since 1 December 2026, the Mettupalayam–Kotagiri road carries diverted through-traffic after October 2026 landslides on the Coonoor ghat. Heavy vehicles banned 8am–8pm; tourist cars unaffected. Expect elevated through-traffic until the Burliar section is repaired."
- notice_source_url: null -> "https://www.deccanchronicle.com/southern-states/tamil-nadu/curbs-on-heavy-vehicles-on-ooty-kotagiri-coimbatore-road-from-tuesday-2009357"
- check notice_text: A HOLD (Four of five claims are directly supported, but the notice says 'Coonoor ghat' while the cited source names 'Burliar sector of the Ooty-Coimbatore NH'; though these likely describe the same road stretch, the specific term 'Coonoor ghat' is absent from the source and cannot be machine-verified as written.); B APPROVE (All claims confirmed by Deccan Chronicle: effective 1 December 2026, October 24 NH-181 Burliar landslide as cause, 8am–8pm heavy-vehicle ban, tourist cars explicitly exempt.); quotes confirmed 1/8

## badrinath: HOLD

notice_text: A HOLD, B APPROVE, quotes 4/8 | trimmed version also not confirmed (notice_text: A REJECT, B HOLD)
- notice_text: null -> "Badrinath temple closed for winter on 16 November 2026. The deity is at Narasingh Temple, Joshimath for winter worship. Temple expected to reopen approximately May 2027; opening date will be announced on Basant Panchami 2027."
- notice_source_url: null -> "https://newsonair.gov.in/char-dham-yatra-concludes-with-closure-of-badrinath-dham-for-winter/"
- check notice_text: A HOLD (The November 16 closure date is confirmed by the cited source, but three of four claims (deity at Narasingh Temple Joshimath, May 2027 reopening, Basant Panchami announcement) appear in no page successfully fetched; the cited Newsonair article does not mention Joshimath, reopening dates, or Basant Panchami at all.); B APPROVE (Closure date confirmed by Newsonair; deity's winter seat at Narsimha Temple Joshimath, Basant Panchami announcement tradition, and late-April/May reopening all confirmed by pilgrimshabitat.com using 2026-27 data.); quotes confirmed 4/8

## morjim: HOLD

notice_text: A HOLD, B HOLD, quotes 0/8
- notice_text: null -> "Olive Ridley turtle nesting season is active December–March at Morjim beach. Forest Department rules ban torches near nests, sun beds in the intertidal zone, and restrict night visits; enforcement has been inconsistent in recent seasons. Confirm current rules locally before visiting after dark."
- notice_source_url: null -> "https://www.heraldgoa.in/goa/conservationists-livid-as-noise-and-lights-drive-turtle-back-to-sea-at-morjim/461217/"
- check notice_text: A HOLD (Enforcement inconsistency and beach-beds-as-violation are supported, but the specific December–March nesting season date range and the Forest Department torch ban are not found in the cited source; the article confirms the January 2026 incident but does not define the season window or enumerate Forest Department rules.); B HOLD (Nesting season dates, lights/beds restriction violations, and enforcement failures all confirmed by Herald Goa (19 January 2026); however the specific claim that Forest Department rules ban 'torches near nests' has no verbatim source—the article confirms lights broadly but does not name torches.); quotes confirmed 0/8

## trichy: REJECT (200 Rejected)

both checks rejected: Vaikunta Ekadashi (December 20, 2026) already occurred five days before today (December 25); the notice describes a past crowd event that can no longer be acted upon, and the specific claims for Paramapada Vasal opening time (5:15 AM), Ira Pathu festival dates (20–29 December), and HR&CE online lottery are absent from the cited DTNext article. | trimmed version also not confirmed (notice_text: A REJECT, B REJECT)
- notice_text: null -> "Vaikunta Ekadashi on 20 December 2026 draws 1–3 lakh devotees to Srirangam Ranganathaswamy Temple; Paramapada Vasal opens at 5:15 AM and the Ira Pathu festival runs 20–29 December. Free online darshan passes are available via HR&CE lottery. Arrive well before dawn or expect multi-hour queues for general darshan."
- notice_source_url: null -> "https://www.dtnext.in/news/tamilnadu/tulasi-water-for-30000-devotees-on-vaikunta-ekadasi-in-srirangam"
- check notice_text: A REJECT (Vaikunta Ekadashi (December 20, 2026) already occurred five days before today (December 25); the notice describes a past crowd event that can no longer be acted upon, and the specific claims for Paramapada Vasal opening time (5:15 AM), Ira Pathu festival dates (20–29 December), and HR&CE online lottery are absent from the cited DTNext article.); B REJECT (Vaikunta Ekadashi on 20 December 2026 has already passed (today is 25 December); the notice reads in present tense as if the event is upcoming; HR&CE darshan pass claim is unsupported from the cited source, and passes were time-limited to the December 20 event.); quotes confirmed 0/10

## trimbakeshwar: APPROVE (200 Published)

both checks approved every claim; every claim quote found on its source
- notice_text: null -> "Trimbakeshwar Jyotirlinga temple is closed to in-person darshan from 5 December 2026 to 31 January 2027 for Kumbh Mela construction (Nashik District Collector order). Kushavarta Tirth also closed. Online darshan at trimbakeshwartrust.com. No in-person visit before 1 February 2027."
- notice_source_url: null -> "https://www.freepressjournal.in/lifestyle/trimbakeshwar-temple-to-remain-closed-for-58-days-ahead-of-kumbh-mela-check-dates-and-more-details"
- check notice_text: A APPROVE (All claims confirmed by Punekar News (Dec 2 2026 dateline) and the official trust site: exact dates, DC order, Kumbh Mela reason, Kushavart Tirth closure, and trimbakeshwartrust.com as the official portal with online darshan navigation.); B APPROVE (All claims verified: closure dates, Nashik DC order for Kumbh works, Kushavarta Tirth closure, and online darshan at trimbakeshwartrust.com are all confirmed by the official trust site and corroborating news sources; closure is current as of 2026-12-25.); quotes confirmed 8/9

## tosamaidan: HOLD

notice_text: A APPROVE, B HOLD, quotes 4/8 | trimmed version also not confirmed (notice_text: A HOLD, B HOLD)
- notice_text: "Tosamaidan (listed as Tousmaidan) is on the Budgam district list of closed tourist destinations, dated 7 July 2026. The Wire reports that the closure order's end date is 31 December 2026." -> "Tosamaidan remains closed per the Budgam district order dated 7 July 2026, with a stated end date of 31 December 2026. No reopening order confirmed as of December 2026. The Tourism Department has stated that reopening requires security clearance from the LG; no timeline has been given."
- notice_source_url: "https://budgam.nic.in/details-of-closed-tourist-destinations-as-on-07-07-2026/" -> "https://thewire.in/government/jammu-and-kashmir-30-tourist-destinations-shut-without-explanation"
- check notice_text: A APPROVE (End date of 31 December 2026 and Tourism Director's security-assessment statement confirmed by The Wire; December 2026 search returns show appeals still being made, no reopening announcement found; closure active as of Dec 25 2026.); B HOLD (Core closure facts are supported, but the specific claim that 'reopening requires security clearance from the LG' is unsupported — sources identify the Union Home Minister (not the LG) as the relevant authority; the official Budgam NIC page also carries no end date in its table, with the 31-12-2026 figure appearing only in The Wire's reporting.); quotes confirmed 4/8

## aalo: HOLD

permit_type: A APPROVE, B APPROVE, quotes 2/2; permit_required: A APPROVE, B APPROVE, quotes 4/4; permit_lead_days: A APPROVE, B HOLD, quotes 1/2
- permit_type: "none" -> "ilp"
- permit_required: null -> "Inner Line Permit (ILP) MANDATORY for all Indian citizens. Apply online via the Arunachal Pradesh eILP portal at eilp.arunachal.gov.in."
- permit_lead_days: null -> 7
- check permit_type: A APPROVE (ILP mandatory for all Indian citizens across all AP districts including Aalo (West Siang) confirmed by official eILP portal existence and 2026 travel guides explicitly naming Aalo.); B APPROVE (ILP is confirmed as mandatory for all non-resident Indian citizens entering Arunachal Pradesh, including Aalo in West Siang district.); quotes confirmed 2/2
- check permit_required: A APPROVE (ILP mandatory for all Indian citizens entering AP confirmed; eilp.arunachal.gov.in confirmed as the sole official government portal with explicit warning against third-party sites.); B APPROVE (ILP mandatory for Indian citizens is well-supported; eilp.arunachal.gov.in is the confirmed official online application portal.); quotes confirmed 4/4
- check permit_lead_days: A APPROVE (7-day lead time confirmed as the recommended minimum by a 2026 guide; the eILP portal publishes no processing SLA, making 7 days a conservative but accurate advisory.); B HOLD (The 7-day lead time is unsupported by the official eilp.arunachal.gov.in portal, which states no specific figure; independent travel sources consistently cite 3–5 days recommended lead time, and processing is typically same-day to 48 hours.); quotes confirmed 1/2

## tura: APPROVE (200 Published)

trimmed to its quote-confirmed claims; both fresh checks approved the trimmed text (nearest_airport: A APPROVE, B APPROVE)
- TRIMMED nearest_airport: "Guwahati (Gopinath Bordoloi International Airport). Baljek Airport (Tura) is currently non-functional."
- nearest_airport: "Tura (small) or Guwahati (320 km)" -> "Guwahati (Gopinath Bordoloi International Airport). Baljek Airport (Tura) is currently non-functional."
- check nearest_airport: A REJECT (Baljek Airport non-operational claim is supported, but the 320 km Guwahati distance in NEW is contradicted by the official West Garo Hills district government site, which states 220 km by road.); B REJECT (Removal of Tura airport is supported (Baljek non-functional, AAI MoU Nov 2026, Sep 2027 commissioning target), but the 320km Guwahati distance is contradicted by the official West Garo Hills district government website, which states 220km.); quotes confirmed 0/7

## manali: APPROVE (200 Published)

trimmed to its quote-confirmed claims; both fresh checks approved the trimmed text (notice_text: A APPROVE, B APPROVE)
- TRIMMED notice_text: "Alliance Air has suspended direct flights between Delhi and Kullu-Manali Airport (Bhuntar)."
- notice_text: "Direct Delhi–Bhuntar (Kullu Manali Airport) flights suspended by Alliance Air from Nov 2026; air access significantly reduced. Drive from Delhi (~550km) or Chandigarh (~310km) are the main options." -> "Alliance Air has suspended direct flights between Delhi and Kullu-Manali Airport (Bhuntar)."
- notice_source_url: "https://www.tribuneindia.com/" -> "https://www.tribuneindia.com/news/himachal/direct-delhi-kullu-flights-suspended-after-october-24/"
- check notice_text: A REJECT (Rohtang Pass closure date in NEW ('21 Dec') is directly contradicted; multiple sources confirm it closed to tourist vehicles on 13 November 2026, over five weeks earlier.); B REJECT (Rohtang Pass closure date of '21 Dec' is contradicted — multiple sources confirm it closed to tourist traffic on 13 November 2026; the flight suspension claims are supported.); quotes confirmed 0/8

## bomdila: HOLD

nearest_airport: A APPROVE, B HOLD, quotes 2/6 | trimmed version also not confirmed (nearest_airport: A HOLD, B HOLD)
- nearest_airport: "Tezpur (180 km)" -> "Guwahati (GAU) — ~340km"
- check nearest_airport: A APPROVE (Tezpur airport confirmed closed since October 2024 with no reopening timeline as of July 2026; Guwahati dependency and ~340 km distance are both independently supported.); B HOLD (Tezpur closure and Guwahati as the forced alternative are supported, but no primary source confirms ~340km; the best primary citation (Wikipedia) gives 320km, and road-distance sources range from 281–338km.); quotes confirmed 2/6

## damdama-sahib: APPROVE (200 Published)

trimmed to its quote-confirmed claims; both fresh checks approved the trimmed text (nearest_airport: A APPROVE, B APPROVE)
- TRIMMED nearest_airport: "Ludhiana Halwara Airport — ~115km. Bathinda Airport has had no commercial passenger flights since October 6 2026."
- nearest_airport: "Bathinda — 28km" -> "Ludhiana Halwara Airport — ~115km. Bathinda Airport has had no commercial passenger flights since October 6 2026."
- check nearest_airport: A APPROVE (Alliance Air withdrawal from Bathinda on October 6, 2026 confirmed; the same source names Halwara in Ludhiana district as the nearest operating airport and states the ~115 km distance.); B HOLD (Bathinda airport closure and Ludhiana Halwara as nearest are supported, but the 115km figure is Tribune's measurement from Bathinda city; Damdama Sahib is at Talwandi Sabo 28km southeast of Bathinda in the direction away from Ludhiana, and a separate source gives ~99km from Talwandi Sabo to Halwara — the site-specific distance is unverified.); quotes confirmed 0/5

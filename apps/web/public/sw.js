/* ── NakshIQ Service Worker — Offline-First for in-trip use ── */

// Bump when UX/content pages change materially — activate() drops older caches.
// v29: 2026-04-24 Sprint-13a offline-first upgrade — expanded precache (SOS, saved, road-conditions,
//      permits, contact, arrival, methodology), /offline fallback page, HTML network-first with
//      offline HTML fallback, API GETs cached for read-after-signal-drops (POST/PUT/DELETE still skip),
//      message handler for SKIP_WAITING (update prompts from UI).
// v30: 2026-04-27 PWA drift fix — added Sprint-4/9/14 high-traffic routes to precache
//      (corrections, press, india-vs, cost-index, weekend-from) so they're available on
//      first offline visit instead of after second navigation.
// v31: 2026-04-30 More hub launch — precache /en/more + /hi/more so the secondary
//      navigation surface (linked from the dead-button-now-fixed mobile tab bar) is
//      available offline alongside the rest of the in-trip toolset.
// v32: 2026-05-05 Post-deep-QA precache catch-up — add Trip Board, Tourist Traps,
//      Ask NakshIQ shells (and HI counterparts). All three shipped after v31:
//      /trip = saved-itinerary destination so users open it offline mid-trip;
//      /tourist-traps = trust editorial often deep-linked from social, painful to
//      cold-load on bad signal; /ask = primary chat entry, shell-only cache (the
//      stream itself stays network-bound).
// v33: 2026-05-17 S54 cinematic + Tier 1-8 + Phase 4 SEO hardening shipped on
//      web (commits 9f15e042 → a34969bb). Precached HTML in v32 still held the
//      pre-cinematic SaaS layout for the routes below, so returning PWA users
//      saw the old design when network dropped or for cached navigations.
//      Bumping cache version triggers activate handler to purge nakshiq-v32-*
//      caches and re-fetch fresh cinematic HTML on install. Adds /en/vs,
//      /en/india-vs, /en/membership, /en/transparency to precache (Tier 6+7+8
//      surfaces shipped this session).
// v34: 2026-05-21 Booking-handoff revenue work shipped (commit 7a868a21) —
//      the booking card was added to month pages and restyled on destination
//      roots. Destination pages are served Stale-While-Revalidate from
//      nakshiq-v33-data, so returning PWA users saw the pre-booking-card
//      version on the first navigation after the deploy. Bumping to v34 makes
//      activate() purge the v33 caches so every user gets the fresh markup.
// v35: 2026-05-21 Coda newsletter form given a dark backing panel so it is
//      legible over bright full-bleed photos (was faint editorial styling
//      invisible on sunlit frames). Changes destination-page markup, so the
//      bump purges nakshiq-v34-data and serves the fixed Coda to PWA users.
// v36: 2026-05-21 PeakAlertHook removed from the cinematic destination root —
//      it rendered below the absorbed footer and stacked a second email form
//      under the Coda newsletter. Removes a section from destination-page
//      markup, so the bump purges nakshiq-v35-data for returning PWA users.
// v37: 2026-05-21 Kinetic hero title now wraps by word, not by character —
//      the per-character inline-block spans let the browser break mid-word
//      ("Bandipur Nationa / l Park"). Changes landing-page hero markup.
// v38: 2026-05-22 BookingHandoff gained a "Tours and experiences" block and an
//      affiliate disclosure line. Changes destination-page + month-page markup,
//      so the bump purges nakshiq-v37-data for returning PWA users.
// v39: 2026-05-22 Newsletter conversion pass — fixed the false "you're on the
//      list" success message (subscribers must still confirm via email),
//      reworked the sticky tray (mobile parity, slide-in, suppression), and
//      sharpened the offer copy. Changes landing-coda + destination-page +
//      /newsletter markup, so the bump purges nakshiq-v38-data.
// v40: 2026-05-22 Hindi parity for POI + sub-destinations — POISection and the
//      sub-destination cards now render translations.hi on /hi/ pages. Changes
//      /hi/ destination-page text content, so the bump purges nakshiq-v39-data
//      for returning PWA users.
// v41: 2026-05-22 Hindi UI copy rewrite — messages/hi.json reworked into natural,
//      idiomatic Hindi (brand name, de-Hinglished, calques + formality fixed).
//      Changes /hi/ text site-wide, so the bump purges nakshiq-v40-data.
// v42: 2026-05-22 Director's Cut month token now drives a real verdict — the
//      verdict card, score, editor's note and attribution all react to the
//      selected month (was wired to the current month only). Changes
//      landing-page Act V markup, so the bump purges nakshiq-v41-data.
// v43: 2026-05-23 Act 8 collection covers fix — post-mig-047 collections
//      (sapta-puris etc.) 404'd because the raw <img> bypassed Next/Image's
//      r2Loader. Now uses imageUrl() to resolve R2 WebP directly. Landing-
//      page markup change → bump purges nakshiq-v42-data.
// v44: 2026-05-23 Per-festival detail pages — /festivals/[slug] new route
//      (331 rows × 2 locales ≈ 662 indexed URLs). Festival cards on the
//      index, month, state, and state+month list views now link to the
//      detail page instead of the host destination. Fixed a pre-existing
//      bug where list views read f.dates (DB column is approximate_date).
// v45: 2026-05-23 Festival detail Path A enrichment — each /festivals/[slug]
//      page now pulls month-score, stays, eateries, POIs, travel facts,
//      live weather, and related festivals from the host destination.
//      Festival page becomes a planning lens on the destination instead
//      of a 320-char prose stub.
// v46: 2026-05-23 /luxury surface launched — new hub + per-experience detail
//      pages for India's royal trains, iconic palace stays, and curated
//      multi-property itineraries. ~30 rows × 2 locales ≈ 60 indexed URLs.
//      Destination pages gain an "iconic luxury here" rail when a property
//      is anchored to the dest. Bump purges nakshiq-v45-data so the rail
//      ships to returning PWA users.
// v47: 2026-05-23 /luxury detail-page hero videos wired — every
//      published luxury_experiences row now ships with an autoplaying
//      muted-loop <video> hero (R2-hosted, 33 properties live). Detail-
//      page markup changes (new <video> block above the title), so the
//      bump purges nakshiq-v46-html for returning PWA users.
// v49: 2026-05-26 Closes NEW-2026-05-24-001 title-stutter on /luxury +
//      /festivals/[slug] + 15 other surfaces (one main metadata.title
//      string was including " | NakshIQ" on top of the layout template's
//      "%s | NakshIQ" suffix — fixed by stripping the duplicated suffix
//      from each page's own title). Also closes E2E-2026-05-04-B1: the
//      /hi destination/[month] H1 now renders Hindi name + month +
//      "में" (Devanagari) instead of "Old Goa in May." in English. Bump
//      purges nakshiq-v48-html so returning PWA users get the fixed H1
//      + clean titles.

// v50 (2026-05-27): trek-content fill — 25 new destinations (5 Kailashes,
//      5 Prayags, Sabarimala, Tirumala, Palani + Arupadai Veedu temples,
//      Shikharji, Ziro, Kiphire, Betla, Chitrakote, Bhoramdeo, Jampui Hills),
//      31 new treks, 3 new collections (Panch Kailash, Panch Prayag,
//      Arupadai Veedu). Also fixes /treks region filter (state_id was
//      missing from the query → every region returned 0 treks).
// v51 (2026-05-28): scale + crowd + CRO parity bump. Today's web ships changed
//      page markup, so v50-cached HTML (and the SWR destination cache) held the
//      old versions for returning/offline PWA users. Bumping purges nakshiq-v50-*.
//      (1) Score display standardized to the 0–10 scale across ~14 surfaces
//          (where-to-go, region/month, explore, best/[slug], festivals, nav,
//          skip-list, guide) + fixed festivals/[slug] printing raw 0–5 as /10.
//      (2) New PEAK CROWDS caveat on the destination hub + month verdict
//          (crowd_calendar.peak_months backfilled for all 525 destinations).
//      (3) peak-alert-hook converted from a 0%-converting email form to a
//          one-tap Save CTA that feeds the save→email funnel.
//      (4) ziro → ziro-valley duplicate merge (301).
//      Also adds the where-to-go / explore / treks / festivals / states /
//      collections / luxury / guide hubs to precache (drift catch-up — these
//      shipped after the list was last curated at v33).
// v52: 2026-06-30 Festival pages now render a per-slug, festival-SPECIFIC
//      celebration video hero (de-watermarked Flow/Veo clips, {slug}.mp4 in
//      R2) on ~500 /festivals/[slug] pages — markup changed from a static
//      image to a <video> on the long tail that previously had no clip.
// v60: 2026-09-20 /vs/ quick-verdict rewrite. The verdict paragraph is the
//      first prose on every comparison page and Google lifts it as the SERP
//      snippet; on ~49% of pairs it rendered "Both destinations score equally
//      right now (X/10)" — no winner, and at the low end it read as "both
//      places are bad" with no season context. It now always resolves to a
//      direction, breaking current-month ties on year-round score → kids
//      rating → difficulty → safety, and adds the strongest-window months when
//      the current month is weak. Changes text on all 1,674 /vs/ pages in both
//      locales, and /vs/ HTML is runtime-cached, so the bump purges v59 copies.
//   v62 (2026-09-30): Supabase key rotation. The browser bundle now carries the
//      publishable key; the legacy anon key is being disabled, so cached pages
//      and chunks that embed it must be purged or their data calls would fail.
//   v74 (2026-12-30): village pages show "Current status" only with a checked-on
//      date from the last 60 days; purge cached copies carrying old news.
const CACHE_VERSION = "nakshiq-v74";
const STATIC_CACHE = `${CACHE_VERSION}-static`;
const IMAGE_CACHE = `${CACHE_VERSION}-images`;
const DATA_CACHE = `${CACHE_VERSION}-data`;
const HTML_CACHE = `${CACHE_VERSION}-html`;

// Pre-cache essentials + critical in-trip routes that travellers need
// when 4G drops in Spiti / Ladakh / Kinnaur. Pre-fetched on SW install so
// they're available before the user ever visits the route.
const PRECACHE_STATIC = [
  "/icon-192.png",
  "/icon-512.png",
  "/og-image.jpg",
  "/apple-touch-icon.png",
  "/favicon-32x32.png",
  "/favicon-16x16.png",
  "/manifest.json",
];

const PRECACHE_ROUTES = [
  "/en",
  "/en/offline",
  "/en/sos",
  "/en/saved",
  "/en/road-conditions",
  "/en/permits",
  "/en/contact",
  "/en/arrival",
  "/en/methodology",
  "/en/corrections",
  "/en/press",
  "/en/india-vs",
  "/en/cost-index",
  "/en/weekend-from",
  "/en/more",
  "/en/trip",
  "/en/tourist-traps",
  "/en/ask",
  "/en/vs",
  "/en/membership",
  "/en/transparency",
  "/en/where-to-go",
  "/en/explore",
  "/en/treks",
  "/en/festivals",
  "/en/states",
  "/en/collections",
  "/en/luxury",
  "/en/guide",
  "/hi",
  "/hi/sos",
  "/hi/saved",
  "/hi/more",
  "/hi/trip",
  "/hi/tourist-traps",
  "/hi/ask",
  "/hi/where-to-go",
  "/hi/explore",
  "/hi/treks",
  "/hi/festivals",
  "/hi/states",
  "/hi/collections",
  "/hi/luxury",
];

// Install — pre-cache essentials + critical routes.
// Failing on any one route must NOT block install, so we use allSettled per-URL.
self.addEventListener("install", (event) => {
  event.waitUntil(
    Promise.all([
      caches.open(STATIC_CACHE).then((cache) => cache.addAll(PRECACHE_STATIC)),
      caches.open(HTML_CACHE).then((cache) =>
        Promise.allSettled(PRECACHE_ROUTES.map((url) => cache.add(url).catch(() => null)))
      ),
    ])
  );
  self.skipWaiting();
});

// Activate — drop caches from older versions so stale HTML doesn't haunt users.
self.addEventListener("activate", (event) => {
  const currentCaches = [STATIC_CACHE, IMAGE_CACHE, DATA_CACHE, HTML_CACHE];
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(
        keys
          .filter((key) => key.startsWith("nakshiq-") && !currentCaches.includes(key))
          .map((key) => caches.delete(key))
      )
    )
  );
  self.clients.claim();
});

// Message handler — UI can post {type: "SKIP_WAITING"} to trigger update.
self.addEventListener("message", (event) => {
  if (event.data?.type === "SKIP_WAITING") {
    self.skipWaiting();
  }
});

// Helper: offline fallback — serves /offline HTML when no cached match.
async function offlineFallback(request) {
  const accept = request.headers.get("accept") || "";
  if (accept.includes("text/html")) {
    const locale = new URL(request.url).pathname.startsWith("/hi") ? "hi" : "en";
    const fallback = await caches.match(`/${locale}/offline`);
    if (fallback) return fallback;
  }
  return new Response("Offline — please reconnect.", {
    status: 503,
    statusText: "Offline",
    headers: { "content-type": "text/plain" },
  });
}

// Fetch — strategy per resource type.
self.addEventListener("fetch", (event) => {
  const url = new URL(event.request.url);

  // Never intercept non-GET requests (mutations always go to network).
  if (event.request.method !== "GET") return;

  // Cross-origin — NEVER intercept, for two compounding reasons (both scars):
  //   1. Opaque/no-cors responses can't be validated, so caching them risks
  //      pinning error bodies (see the image-block comment below, 2026-08-13).
  //   2. A SW's own fetch() is governed by the CSP's connect-src, which lists
  //      only first-party + analytics origins. A cross-origin subresource that
  //      the browser WOULD allow under its own directive (the Leaflet
  //      stylesheet under style-src) got re-issued here, CSP-blocked, and the
  //      catch-all turned it into a fabricated 503 "Offline" — every Leaflet
  //      map rendered blank with panes in normal flow (NEW-2026-09-01-001,
  //      root-caused 2026-09-02). Staying out of the path lets the browser
  //      load each resource under its correct CSP directive.
  const isOwnOrigin = url.origin === self.location.origin;
  if (!isOwnOrigin) return;

  // Next internal — let it flow.
  if (url.pathname.startsWith("/_next/")) return;

  // POST-mutating API endpoints already filtered above, but skip all /api for caching
  // EXCEPT read-only GET endpoints useful offline (weather, stats). Skip for safety.
  if (url.pathname.startsWith("/api/")) return;

  // Cross-origin images (R2 CDN, weather icons) — PASS THROUGH, never intercept.
  //
  // R2's public endpoint sends no Access-Control-Allow-Origin header, so an
  // <img> load is a no-cors request and its response is OPAQUE: status 0,
  // `ok === false`, body unreadable. Two consequences made the old handler
  // actively harmful on mobile (found 2026-08-13, founder reported images not
  // loading on his phone):
  //
  //   1. `response.ok` is never true for an opaque response, so `cache.put`
  //      never ran — IMAGE_CACHE measured 0 entries on prod despite the
  //      "aggressive cache-first" comment. The offline-images feature was
  //      dead code, not a working cache.
  //   2. The `.catch(() => new Response("", { status: 404 }))` fallback turned
  //      any transient fetch failure into a synthetic, EMPTY 404. The browser
  //      treats that as a valid, authoritative "this image does not exist" and
  //      paints a permanently broken image — where a real network error would
  //      simply have failed retryably. On flaky mobile data this manufactured
  //      broken images out of hiccups, and prod loads showed 20 of 27 landing
  //      images "404" while every one of those URLs returned 200 to curl.
  //
  // We cannot fix the cache without CORS: an opaque 404 from R2 is
  // indistinguishable from an opaque 200, so caching opaque responses would
  // risk pinning error bodies forever. R2 already serves these assets with
  // `Cache-Control: public, max-age=31536000, immutable`, so the browser's own
  // HTTP cache covers repeat views. Staying out of the path is strictly better.
  // (Cross-origin images are already covered by the blanket cross-origin
  // pass-through above; the comment stays because it documents WHY opaque
  // responses must never be cached.)
  const isImageRequest =
    url.pathname.match(/\.(jpg|jpeg|png|webp|avif|svg|ico)$/i) || url.pathname.includes("/images/");

  // Same-origin images — Cache First. Here the response is NOT opaque, so
  // `response.ok` is meaningful and errors are never cached.
  if (isImageRequest) {
    event.respondWith(
      caches.open(IMAGE_CACHE).then((cache) =>
        cache.match(event.request).then((cached) => {
          if (cached) return cached;
          return fetch(event.request).then((response) => {
            if (response.ok) {
              cache.put(event.request, response.clone()).catch(() => {});
            }
            return response;
          }).catch(() => Response.error());
        })
      )
    );
    return;
  }

  // Videos from R2 — no cache (too large), just pass-through.
  if (url.pathname.match(/\.(mp4|webm|mov)$/i)) return;

  // HTML pages — Network-first with HTML cache fallback, /offline final fallback.
  // This is the critical change for in-trip use: any page the user has already
  // visited stays readable offline.
  if (event.request.mode === "navigate" || (event.request.headers.get("accept") || "").includes("text/html")) {
    event.respondWith(
      fetch(event.request)
        .then((response) => {
          if (response.ok && isOwnOrigin) {
            const clone = response.clone();
            caches.open(HTML_CACHE).then((cache) => cache.put(event.request, clone));
          }
          return response;
        })
        .catch(() =>
          caches.match(event.request).then((cached) => cached || offlineFallback(event.request))
        )
    );
    return;
  }

  // Destination HTML (fetched as resource, not navigation) — Stale While Revalidate.
  if (url.pathname.match(/\/destination\//)) {
    event.respondWith(
      caches.open(DATA_CACHE).then((cache) =>
        cache.match(event.request).then((cached) => {
          const fetchPromise = fetch(event.request)
            .then((response) => {
              if (response.ok) cache.put(event.request, response.clone());
              return response;
            })
            .catch(() => cached || offlineFallback(event.request));
          return cached || fetchPromise;
        })
      )
    );
    return;
  }

  // Everything else — Network first, cache fallback, offline fallback last.
  event.respondWith(
    fetch(event.request)
      .then((response) => {
        if (response.ok && isOwnOrigin) {
          const clone = response.clone();
          caches.open(DATA_CACHE).then((cache) => cache.put(event.request, clone));
        }
        return response;
      })
      .catch(() =>
        caches.match(event.request).then((cached) => cached || offlineFallback(event.request))
      )
  );
});

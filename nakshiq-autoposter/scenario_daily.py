#!/usr/bin/env python3
"""scenario_daily.py — the last two steps of the Veo reel pipeline: cut, then publish.

    python3 scenario_daily.py render      # after clips land (run-veo.sh, 09:20 + 14:20)
    python3 scenario_daily.py publish     # the day's slot (run-social-local.sh, ~20:05 IST)
    python3 scenario_daily.py status

WHY THIS EXISTS (founder, 2026-09-23: "just make it fully automated now that we
have formatted reels"). Generation was automatic (LaunchAgent → Cowork →
LaunchAgent) but every reel was cut by hand and none were published.

THE DAY, AS DECIDED WITH THE FOUNDER ON 2026-09-23
  - One Hindi reel and one English reel a day.
  - Hindi → Instagram (@nakshiq). The site's human audience is about half
    India, and Hinglish hooks out-perform English in tier 2/3 cities.
  - English → YouTube Shorts (@naksh-iq).
  - English is in her voice with no captions; Hindi opens on the outcome with
    English captions. Both end on the logo card with that surface's handle.
  - Posting caps stay what they were: one reel a day per surface, enforced in
    autoposter's publish layer from the shared ledger, so the GitHub slot that
    fires at 12:00 IST steps aside once this has published.

STATE lives in ~/Automation/nakshiq-veo/data/reels.json, never in the repo: one
row per reel, keyed by storyboard and language, carrying its file, status
(ready / published / failed) and the platform post id. A storyboard is cut in
ONE language only, so the same story never runs on both surfaces.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
VEO = Path.home() / "Automation" / "nakshiq-veo"
QUEUE = VEO / "veo_queue.json"
LEDGER = VEO / "data" / "reels.json"
REELS = VEO / "reels"

# language → where it goes, and the handle its end card must name.
SURFACE = {
    "hi": {"platform": "instagram", "cta": "follow @nakshiq"},
    "en": {"platform": "youtube", "cta": "follow @naksh-iq"},
}
# Founder 2026-10-20: Hindi on both platforms, no English for YouTube until he says resume.
# While this file exists, the YouTube story slot posts the Hindi cut (see _hindi_for_youtube)
# and v3_daily makes no English cut. Delete the file to go back to English on YouTube.
HINDI_ONLY = HERE / "HINDI_ONLY"
# Founder 2026-10-20: "we need better quality rather than quantity" -> one reel a day on IG/YT.
# While this file exists the 13:05 IST guide reel does not post. Delete it to bring the guide back.
GUIDE_PAUSED = HERE / "GUIDE_PAUSED"
# Founder 2026-11-03 "resume YT guides": the guide reel posts on YouTube only (English guides were
# YouTube's best format: median 105 views vs ~10 for the rest); Instagram keeps one reel a day.
GUIDE_YT_ONLY = HERE / "GUIDE_YT_ONLY"
# Keep this many cut-but-unpublished reels per language. One outage day at
# Cowork (Mac asleep, credits gone) must not mean a day with nothing to post.
BUFFER = 2
# Formats with a six-beat script in BOTH languages. The older landscape formats
# (wrong_month, crowd_pullback, two_places) are English-only and three or four
# beats; they can still be cut in English from the backlog.
BILINGUAL = {"sos_rescue", "fuel_gap", "road_closed", "hospital_run", "food_find",
             "how_hard", "which_two", "real_cost", "quiet_month"}


def _log(msg: str) -> None:
    print(f"[scenario {datetime.now().strftime('%H:%M:%S')}] {msg}", flush=True)


def _load(path: Path, default):
    try:
        return json.loads(path.read_text())
    except Exception:
        return default


def _save_ledger(led: dict) -> None:
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    tmp = LEDGER.with_suffix(".tmp")
    tmp.write_text(json.dumps(led, indent=2, ensure_ascii=False))
    tmp.replace(LEDGER)


def complete_storyboards() -> list[dict]:
    """Storyboards whose every TAKE-ONE clip is live, oldest-queued first.

    Take two is insurance, not a requirement: a storyboard is cuttable the
    moment each beat has one clip. Six-beat storyboards (the ones with `take`
    rows) sort ahead of the older backlog, because they are the reels the
    founder signed off on.
    """
    rows = _load(QUEUE, [])
    order, groups = [], {}
    for r in rows:
        key = (r.get("slug"), r.get("format"))
        if key not in groups:
            groups[key] = []
            order.append(key)
        groups[key].append(r)
    out = []
    for i, key in enumerate(order):
        rs = groups[key]
        primary = [r for r in rs if int(r.get("take") or 1) == 1]
        if not (primary and all(r.get("status") == "live" for r in primary)):
            continue
        if not _footage_matches_script(key[0], key[1], primary):
            continue
        out.append({"slug": key[0], "format": key[1], "six": any("take" in r for r in rs),
                    "pos": i})
    out.sort(key=lambda s: (not s["six"], s["pos"]))
    return out


def _footage_matches_script(slug: str, fmt: str, rows: list) -> bool:
    """Only cut a storyboard whose clips were generated from the prompts the
    code writes TODAY, beat for beat.

    Why this is the gate and not a date or a list of slugs: the queue holds
    footage from three generations of this pipeline. The 2026-09-20 trial clips
    carry claims we withdrew (a 'local contact', a mountain road in Alibaug)
    and must never publish; the 09-21/09-23 clips are four-beat, so under the
    six-beat script the ambulance would play while she says she is opening the
    page. Comparing each clip's prompt to the current prompt for the same beat
    rejects all of that, and any future prompt change, with one rule.
    """
    try:
        sys.path.insert(0, str(HERE))
        import render_storyboard as RS
        import storyboard as SB
        m = datetime.now().month
        dest, months = RS.load_dest(slug, m)
        sb = SB.build_storyboard(fmt, dest, m, months, **_partner_kw(slug, fmt, m))
    except Exception:
        return False
    want = {b["clip"]: b.get("veo") for b in sb["beats"] if b.get("clip") and b.get("veo")}
    have = {r["clip"]: r.get("prompt") for r in rows}
    return bool(want) and set(want) == set(have) and all(have[c] == want[c] for c in want)


def _partner_kw(slug: str, fmt: str, month: int) -> dict:
    """which_two needs its /vs/ partner to rebuild; same rule render_storyboard uses."""
    if fmt != "which_two":
        return {}
    reel = _load(VEO / "data" / "reel-data.json", {})
    pack = _load(Path.home() / "Automation" / "nakshiq-ig" / "data" / "verdicts.json", [])
    named = {r["id"]: r["name"] for r in pack}
    for x, y in reel.get("vs_pairs", []):
        other = y if x == slug else x if y == slug else None
        pm = (reel.get("months", {}).get(other) or {}).get(str(month)) if other else None
        if other and other in named and pm:
            return {"dest_b": {"id": other, "name": named[other],
                               "score": pm.get("score"), "label": pm.get("label")}}
    return {}


def render(dry: bool = False) -> int:
    led = _load(LEDGER, {})
    used = {v["storyboard"] for v in led.values()}
    made = 0
    for lang, surf in SURFACE.items():
        if lang == "en" and HINDI_ONLY.exists():
            continue
        ready = [v for v in led.values() if v["lang"] == lang and v["status"] == "ready"
                 and v.get("kind") != "data_card"]
        need = BUFFER - len(ready)
        if need <= 0:
            continue
        for sb in complete_storyboards():
            if need <= 0:
                break
            key = f"{sb['slug']}__{sb['format']}"
            if key in used:
                continue
            if lang == "hi" and sb["format"] not in BILINGUAL:
                continue
            REELS.mkdir(parents=True, exist_ok=True)
            out = REELS / f"{key}__{lang}.mp4"
            _log(f"cutting {key} in {lang} for {surf['platform']}")
            if dry:
                used.add(key); need -= 1
                continue
            env = dict(os.environ, NAKSHIQ_ENDCARD_CTA=surf["cta"])
            r = subprocess.run([sys.executable, "render_storyboard.py", "--slug", sb["slug"],
                                "--format", sb["format"], "--lang", lang, "--out", str(out)],
                               cwd=str(HERE), env=env, capture_output=True, text=True)
            used.add(key)                      # a refusal is final for this storyboard
            if r.returncode != 0 or not out.exists():
                tail = (r.stdout + r.stderr).strip().splitlines()[-1:] or ["no output"]
                _log(f"  refused/failed: {tail[0][:160]}")
                led[f"{key}__{lang}"] = {"storyboard": key, "lang": lang, "status": "failed",
                                         "error": tail[0][:300],
                                         "at": datetime.now(timezone.utc).isoformat()}
                continue
            led[f"{key}__{lang}"] = {"storyboard": key, "slug": sb["slug"], "format": sb["format"],
                                     "lang": lang, "platform": surf["platform"],
                                     "file": str(out), "status": "ready", "six_beat": sb["six"],
                                     "rendered_at": datetime.now(timezone.utc).isoformat()}
            made += 1
            need -= 1
            _save_ledger(led)
    _save_ledger(led)
    _log(f"cut {made} reel(s)")
    return 0


def _dest_name(slug: str) -> str:
    pack = _load(Path.home() / "Automation" / "nakshiq-ig" / "data" / "verdicts.json", [])
    for r in pack:
        if r.get("id") == slug:
            return r.get("name") or slug
    return slug.replace("-", " ").title()


def _lines(slug: str, fmt: str, lang: str) -> list[str]:
    """The reel's own narration, so the caption can quote its first line."""
    try:
        sys.path.insert(0, str(HERE))
        import render_storyboard as RS
        import storyboard as SB
        dest, months = RS.load_dest(slug, datetime.now().month)
        sb = SB.build_storyboard(fmt, dest, datetime.now().month, months)
        return SB.spec_from_storyboard(sb, lang)["lines"]
    except Exception:
        return []


DATA_CARD_REPEAT_DAYS = 30


def _data_card_row(plat: str, surf: dict, led: dict, dry: bool):
    """The fallback (founder, 2026-09-24, option 1): a day with no scenario reel
    ready posts a HyperFrames data card instead of the old template Short, so
    the one-reel cap is unchanged. Top-ranked place (next month, quiet first)
    not carded in the last 30 days; rendered now with this surface's handle."""
    import data_card as DC
    from datetime import timedelta
    cutoff = (datetime.now(timezone.utc) - timedelta(days=DATA_CARD_REPEAT_DAYS)).isoformat()
    recent = {v.get("slug") for v in led.values()
              if v.get("kind") == "data_card" and (v.get("rendered_at") or "") >= cutoff}
    for slug in DC.candidates():
        if slug in recent:
            continue
        out = REELS / f"{slug}__data_card__{plat}.mp4"
        _log(f"{plat}: no scenario reel ready — data card for {slug}")
        if dry:
            return None
        try:
            DC.render(slug, out, follow=surf["cta"])
        except Exception as e:
            _log(f"  data card {slug} failed: {str(e)[:200]}")
            continue
        f = DC.facts(slug)
        row = {"storyboard": f"{slug}__data_card", "slug": slug, "format": "data_card",
               "kind": "data_card", "lang": "en", "platform": plat, "file": str(out),
               "status": "ready", "six_beat": False,
               "rendered_at": datetime.now(timezone.utc).isoformat(),
               "best": f["best"], "best_score": f["scores"][f["best_i"]], "name": f["name"],
               # what the card shows, for cost_gate (the peak and low figures are the 3-star typical rates)
               "screen_text": [f["hook"], f["facts"], f["note"], f["sub"], f["peak"], f["low"]],
               "cost_basis": [{"category": "hotel-mid", "season": k, "value": int("".join(c for c in f[k] if c.isdigit()))}
                              for k in ("peak", "low")]}
        if not _cost_ok(row, led):
            continue
        led[f"{slug}__data_card__{plat}"] = row
        _save_ledger(led)
        return row
    return None


# Comment-keyword -> DM (growth plan 2026-09-29; Maria Wendt's main engine).
# The DM is a Meta Business Suite "Comment to message" automation on @nakshiq
# (keywords NOVEMBER/November/november/Nov/नवंबर -> /en/where-to-go/november with
# utm_campaign=comment_november). A caption may only promise the DM while that
# automation is live, so each CTA carries an end date and simply stops after it.
# To rotate: create the next month's automation in Business Suite, then add a row.
COMMENT_CTAS = [
    {"until": "2026-11-25", "keyword": "NOVEMBER",
     "en": "Comment NOVEMBER and we'll DM you where to go this November (and what to skip).",
     "hi": "कमेंट करो NOVEMBER, हम DM में भेजेंगे कि नवंबर में कहाँ जाएँ (और कहाँ नहीं)।"},
]


def _comment_cta(lang: str, platform: str) -> str:
    # Instagram only: YouTube has no DMs, so the promise could not be kept there.
    if platform != "instagram":
        return ""
    today = datetime.now(timezone.utc).date().isoformat()
    for c in COMMENT_CTAS:
        if today <= c["until"]:
            return c["hi" if lang == "hi" else "en"] + "\n\n"
    return ""


def caption_for(row: dict) -> tuple[str, str]:
    """(caption, youtube_title). The first line is the reel's own hook, so the
    caption reads as the same voice as the video. Disclosure is in the text:
    the people in these scenes are AI-generated, and saying so costs nothing
    and keeps the account out of the undisclosed-AI-people class."""
    if row.get("voiced") or row.get("kind") in ("map_reveal", "two_months", "tiny_world"):
        import place_reels as PR
        return PR.caption(row)
    if row.get("format") == "longweekend":
        import longweekend_reel as LW
        return LW.caption(row)
    if row.get("kind") == "guide":
        import guide_reel as GR
        name, mon = row["name"], GR.MONTHS[row["month"]]
        url = f"https://www.nakshiq.com/en/destination/{row['slug']}"
        tag = row["slug"].replace("-", "")
        photo_credits = GR.caption_credits(GR.credits(row["slug"], row["month"]))
        kinds = row.get("kinds") or ["gem1", "eat", "swap", "skip", "cost"]
        said = [t for k, t in (("gem1", "the hidden spots and why people miss them"), ("time", "the hour to go"),
                               ("eat", "the local dish worth finding"), ("swap", "the quieter swap"),
                               ("skip", "who should skip it"), ("cost", f"what {mon} really costs"),
                               ("kids", "how it works with kids")) if k in kinds]
        said = (", ".join(said[:-1]) + " and " + said[-1]) if len(said) > 1 else "".join(said)
        opener = GR.hook_line(row["slug"], int(row.get("month") or 0), name, mon)
        cap = (f"{opener}\n\nInside: {said}.\n\n"
               f"Save this for the trip. Send it to whoever's coming with you.\n\n"
               f"Full {name} guide, month by month: {url}\n\n"
               f"Every fact on screen is NakshIQ's real data. "
               + f"{photo_credits}"
               f"\n\n#{tag} #indiatravel #{mon.lower()}travel #NakshIQ")
        return cap, f"{name} in {mon}: the whole guide in {int(round(row.get('seconds') or 45))} seconds | NakshIQ"
    if row.get("kind") == "data_card":
        name, best, sc = row["name"], row["best"], row["best_score"]
        url = f"https://www.nakshiq.com/en/destination/{row['slug']}"
        tag = row["slug"].replace("-", "")
        cap = (f"{name} in {best}: {sc} out of 10. Here is every month, and what the "
               f"same hotel costs in and out of season.\n\n"
               f"Send this to whoever's planning the trip with you.\n\n{_comment_cta('en', row.get('platform', ''))}"
               f"{name}, month by month: {url}\n\n"
               f"Scores and prices are NakshIQ's real data."
               f"\n\n#{tag} #indiatravel #NakshIQ")
        return cap, f"{name} in {best}: {sc}/10 | NakshIQ"
    name = _dest_name(row["slug"])
    lines = _lines(row["slug"], row["format"], row["lang"])
    hook = lines[0] if lines else name
    # A v3 reel is cut from its own hand-written spec, not the v2 storyboard, so its
    # row carries its hook (and title) from that script. The v2 fallback once put
    # "the ambulance reached them without signal" under a reel whose script says
    # he walked until one bar came back (2026-09-26).
    hook = row.get("caption_hook") or hook
    url = f"https://www.nakshiq.com/en/destination/{row['slug']}"
    tag = row["slug"].replace("-", "")
    disclose = "The facts are NakshIQ's real data."   # no AI wording in captions (founder 2026-11-03)
    # Sends (DM shares) are Instagram's top signal for reaching non-followers
    # (Mosseri; growth plan 2026-09-29), and these reels are about deciding a
    # trip WITH someone, so the second line asks for exactly that.
    if row["lang"] == "hi":
        cap = (f"{hook}\n\nये उसे भेजो जिसके साथ ट्रिप प्लान कर रहे हो।\n\n{_comment_cta('hi', row.get('platform', ''))}"
               f"{name} का पूरा हाल, महीने के हिसाब से: {url}\n\n"
               f"{disclose}\n\n#{tag} #indiatravel #NakshIQ")
        return cap, (row.get("yt_title") or f"{name} | NakshIQ")[:100]
    cap = (f"{hook}\n\nSend this to whoever you're going with.\n\n{_comment_cta('en', row.get('platform', ''))}"
           f"Everything we know about {name}, month by month: {url}\n\n"
           f"{disclose}\n\n#{tag} #indiatravel #NakshIQ")
    head = hook[:80].rstrip('.')
    # A hook that already names the place would say it twice ("...Calangute-Baga... | Calangute-Baga").
    title = head if name.lower() in head.lower() else f"{head} | {name}"
    return cap, (row.get("yt_title") or title)[:100]


def _without_editlist(path: Path) -> Path:
    """Instagram rejects MP4s with edit lists (Outstand warning, 2026-09-29).
    Remux losslessly without them, in place; on any failure keep the original."""
    if b"elst" not in path.read_bytes():
        return path
    tmp = path.with_suffix(".noelst.mp4")
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(path), "-map", "0", "-c", "copy",
                        "-use_editlist", "0", "-movflags", "+faststart+negative_cts_offsets", str(tmp)],
                       capture_output=True, text=True)
    if r.returncode == 0 and tmp.exists() and b"elst" not in tmp.read_bytes():
        tmp.replace(path)
        _log(f"stripped MP4 edit lists from {path.name}")
    else:
        tmp.unlink(missing_ok=True)
        _log(f"could not strip edit lists from {path.name}: {r.stderr[-300:]}")
    return path


def publish(dry: bool = False, kind: str = "story") -> int:
    """Publish the oldest ready reel for each surface that has not had one today.

    kind "story" = the 20:05 IST scenario reel (one per platform per day).
    kind "guide" = the 13:05 IST destination guide (guide_reel.py; founder
    2026-10-03: "a second daily post"). Each kind has its OWN once-a-day
    check, so the guide never uses up the story reel's day or the reverse.

    The caller (run-social-local.sh) pulls the shared ledger before this and
    pushes it after, so the GitHub slot and the caps see this post."""
    if (HERE / "REELS_PAUSED").exists() and not dry:
        _log("REELS PAUSED by founder (REELS_PAUSED) — nothing published, nothing rendered")
        return 0
    if os.environ.get("NAKSHIQ_SCENARIO_PUBLISH", "0") != "1" and not dry:
        _log("PUBLISH DISABLED (NAKSHIQ_SCENARIO_PUBLISH!=1) — reels stay 'ready'")
        return 0
    sys.path.insert(0, str(HERE))
    import autoposter as ap
    led = _load(LEDGER, {})
    today = datetime.now(timezone.utc).date().isoformat()
    published = 0
    accounts = {a.get("network"): a for a in ap.get_connected_accounts()}
    _settle_unconfirmed(ap, led)
    is_guide = kind == "guide"
    if is_guide and GUIDE_PAUSED.exists():
        # Founder 2026-10-20: "better quality rather than quantity" -> one strong reel a day.
        _log("guide reel: PAUSED (GUIDE_PAUSED file) — one reel a day, the 20:05 IST story slot")
        return 0
    if is_guide:
        # autoposter's own per-platform cap (default 1/day, Mac-local date) would
        # refuse the day's second reel; the guide is that second reel by design.
        os.environ["NAKSHIQ_IG_DAILY_CAP"] = "2"
        os.environ["NAKSHIQ_YT_DAILY_CAP"] = "2"
    mine = (lambda v: v.get("kind") == "guide") if is_guide else (lambda v: v.get("kind") != "guide")
    surfaces = list(SURFACE.items())
    if is_guide:
        # Founder 2026-11-03: dated long-weekend posts (Diwali, Guru Nanak...) go "on Instagram Facebook
        # YouTube everywhere". Facebook otherwise gets no reels (its own carousel strategy, 09-22), so the
        # Facebook account is fetched here only, and only a long-weekend row ever gets a Facebook twin.
        for k, v in list(led.items()):
            fk = k.rsplit("__", 1)[0] + "__facebook"
            if (v.get("format") == "longweekend" and v.get("platform") == "instagram"
                    and v.get("status") == "ready" and fk not in led):
                led[fk] = {x: y for x, y in v.items() if x not in ("cover",)} | {"platform": "facebook"}
                if not dry:
                    _save_ledger(led)
        if any(v.get("platform") == "facebook" and v.get("status") == "ready" for v in led.values()):
            prev = os.environ.get("NAKSHIQ_FB_ENABLED")
            os.environ["NAKSHIQ_FB_ENABLED"] = "1"
            try:
                fb = [a for a in ap.get_connected_accounts() if a.get("network") == "facebook"]
            finally:
                os.environ.pop("NAKSHIQ_FB_ENABLED") if prev is None else os.environ.update(NAKSHIQ_FB_ENABLED=prev)
            if fb:
                accounts["facebook"] = fb[0]
            surfaces.append(("fb", {"platform": "facebook"}))
    for lang, surf in surfaces:
        plat = surf["platform"]
        # GUIDE_YT_ONLY (11-03): destination guides post on YouTube only; dated long-weekend posts still go
        # everywhere (the filter below keeps only those off YouTube).
        dated_only = is_guide and plat != "youtube" and (GUIDE_YT_ONLY.exists() or plat == "facebook")
        if any(mine(v) and v.get("platform") == plat and v.get("status") in ("published", "unconfirmed")
               and (v.get("published_at") or "").startswith(today) for v in led.values()):
            _log(f"{plat}: already published a {kind} reel today")
            continue
        if is_guide:
            # A dated post (long-weekend forecast, founder 10-05) waits for its day and then
            # goes first; a destination guide fills every other day, oldest first.
            from zoneinfo import ZoneInfo
            ist = datetime.now(ZoneInfo("Asia/Kolkata")).date().isoformat()
            ready = sorted((v for v in led.values() if v.get("kind") == "guide" and v.get("platform") == plat
                            and v["status"] == "ready" and Path(v["file"]).exists()
                            and (v.get("post_on") or "") <= ist
                            and (not dated_only or v.get("format") == "longweekend")),
                           key=lambda v: (v.get("post_on") != ist, v["rendered_at"]))
            if not ready:
                _log(f"{plat}: no guide reel ready" + (" (only long-weekend posts go here)" if dated_only else ""))
                continue
            acct = accounts.get(plat)
            if not acct:
                _no_account(plat, kind, dry)
                continue
            for row in ready:              # a reel cost_gate holds steps aside for the next one
                n = _post(ap, led, row, plat, acct, today, dry)
                published += n
                if n or row.get("status") != "review":
                    break
            continue
        # VOICED PLACE REEL FIRST (founder 2026-10-20: the Chakrata structure is "perfect ... all the
        # future reels for YouTube or Instagram should match this"; one strong reel a day). A ready
        # voiced reel posts before anything else; queue_order keeps both platforms on the same one.
        # Series rules (founder 2026-10-20, "we can't be one trick pony"): never the same series two days
        # running, and "where is it, really" (the map-reveal type) at most once in 7 days.
        from datetime import timedelta as _td
        posted_v = sorted(((v.get("published_at") or ""), v.get("series") or "where_is_it") for v in led.values()
                          if v.get("voiced") and v.get("platform") == plat and v.get("status") in ("published", "unconfirmed"))
        last_series = posted_v[-1][1] if posted_v else None
        week_ago = (datetime.now(timezone.utc) - _td(days=6, hours=12)).isoformat()
        map_recent = any(s == "where_is_it" and t >= week_ago for t, s in posted_v)

        def _series_ok(v):
            s = v.get("series") or "where_is_it"
            return s != last_series and not (s == "where_is_it" and map_recent)
        voiced = sorted((v for v in led.values() if v.get("voiced") and v.get("platform") == plat
                         and v.get("status") == "ready" and Path(v.get("file", "")).exists() and _series_ok(v)),
                        key=lambda v: (v.get("queue_order") or 0, v.get("rendered_at") or ""))
        if voiced:
            acct = accounts.get(plat)
            if not acct:
                _no_account(plat, kind, dry)
                continue
            posted = 0
            for row in voiced:               # one cost_gate hold steps aside for the next reel
                posted = _post(ap, led, row, plat, acct, today, dry)
                if posted or dry:
                    break
            if posted:
                published += 1
                continue
            import cost_gate as _cg
            if _cg._DOWN:      # 12-08/12-09: a ledger blip sent an old cast reel out instead of the voiced one
                _log(f"{plat}: voiced reels ready but the cost ledger is down after retries ({_cg._DOWN[0]}) — "
                     "skipping the slot; the next :35 run tries again, no fallback reel")
                continue
            _log(f"{plat}: voiced reels ready but none posted — falling back to the rotation")
        # FORMAT ROTATION (founder 2026-10-15: "every week we go through all these different
        # format once"). place_reels.slot() names today's format; off until ROTATION_START exists.
        # A place format renders on demand; if it cannot (refused, failed, first-of-format held
        # for review), the day falls back to the cast round robin below, then the data card.
        target = None
        try:
            import place_reels as PR
            from zoneinfo import ZoneInfo
            target = PR.slot(datetime.now(ZoneInfo("Asia/Kolkata")).date())
        except Exception as e:  # noqa: BLE001
            _log(f"{plat}: rotation unavailable ({str(e)[:120]}) — cast round robin")
        if target and target != "cast":
            acct = accounts.get(plat)
            if not acct:
                _no_account(plat, kind, dry)
                continue
            rot = (_data_card_row(plat, surf, led, dry) if target == "data_card"
                   else PR.make_row(target, plat, surf, led, dry, log=_log))
            if rot and target != "data_card":
                _save_ledger(led)
            if rot and rot.get("status") == "ready" and Path(rot["file"]).exists():
                if _post(ap, led, rot, plat, acct, today, dry):
                    published += 1
                    continue
            _log(f"{plat}: rotation slot {target} posted nothing"
                 + (f" ({rot.get('held') or rot.get('status')})" if rot else "") + " — cast round robin")
        if plat == "youtube" and HINDI_ONLY.exists():
            acct = accounts.get(plat)
            if not acct:
                _no_account(plat, kind, dry)
                continue
            key, row = _hindi_for_youtube(led, today)
            if not row:
                _log("youtube: HINDI_ONLY and no cleared Hindi reel left for YouTube — the GitHub slot keeps the day")
                continue
            led[key] = row
            n = _post(ap, led, row, plat, acct, today, dry)
            if not n and (dry or not row.get("failed_post_id")):
                led.pop(key, None)             # not posted and nothing to record: offered again next slot
            published += n
            continue
        # ROUND ROBIN (founder 2026-10-01: "use all angles before repetition so
        # everyday there is new stuff"): the ready reel whose angle was published
        # longest ago goes first; an angle never used yet goes before any that has.
        # Rows without an angle (the early v3 specs) count as the "month" angle.
        last = {}
        for v in led.values():
            if v.get("status") in ("published", "unconfirmed") and v.get("platform") == plat:
                a = v.get("angle") or "month"
                last[a] = max(last.get(a, ""), v.get("published_at") or "")
        ready = sorted((v for v in led.values() if v["lang"] == lang and v["status"] == "ready"
                        and v.get("kind") not in ("data_card", "guide", "map_reveal", "two_months", "tiny_world")
                        and Path(v["file"]).exists() and _cleared(v)),
                       key=lambda v: (last.get(v.get("angle") or "month", ""), not v.get("six_beat"), v["rendered_at"]))
        ready = [v for v in ready if _cost_ok(v, led)]
        if not ready:
            dc = _data_card_row(plat, surf, led, dry)
            if not dc:
                _log(f"{plat}: nothing ready and no data card — the GitHub slot keeps the day")
                continue
            ready = [dc]
        row = ready[0]
        acct = accounts.get(plat)
        if not acct:
            _no_account(plat, kind, dry)
            continue
        published += _post(ap, led, row, plat, acct, today, dry)
    return 0


def _cleared(row: dict) -> bool:
    """A v3 story reel posts only with proof the checks ran on this exact file
    (founder 2026-10-09, after Amritsar): v3_daily's qa_passed stamp (machine checks:
    streams, duration, repeated shot, frozen picture, people glitches) AND the daily
    clip check's clips_eyeballed stamp (a person looked at every clip's frames).
    The stamps are about the file: a re-cut needs both again. A row that is not
    cleared is logged and skipped, never posted; the data card fills the day."""
    if row.get("pipeline") != "v3":
        return True
    qa = row.get("qa_passed") or {}
    why = []
    try:
        mtime = int(Path(row["file"]).stat().st_mtime)
    except OSError:
        return False
    if not qa:
        why.append("no qa_passed stamp (run v3_daily.py requalify)")
    elif qa.get("file_mtime") != mtime:
        why.append("qa_passed is for an older cut of this file")
    if not row.get("clips_eyeballed"):
        why.append("clips not eyeballed yet (daily 15:41 clip check)")
    elif row.get("rendered_at", "")[:10] > str(row["clips_eyeballed"])[:10]:
        why.append("re-cut after the clips were eyeballed")
    if why:
        _log(f"{row.get('platform')}: {row['storyboard']} ready but NOT cleared: {'; '.join(why)}")
    return not why


def _hindi_for_youtube(led: dict, today: str) -> tuple[str, dict | None]:
    """HINDI_ONLY (founder 2026-10-20): YouTube posts the same Hindi story reel as Instagram.
    First choice is the Hindi reel Instagram published today, so both platforms carry the same
    reel that night; else the oldest cleared Hindi reel not yet on YouTube. Reels Instagram
    published before today are not replayed: YouTube already has most of them in English.
    Returns (ledger key, a fresh YouTube row pointing at the Hindi file), or ("", None)."""
    on_yt = {v.get("storyboard") for v in led.values() if v.get("platform") == "youtube"
             and v.get("lang") == "hi" and v.get("status") in ("published", "unconfirmed")}
    skip = ("data_card", "guide", "map_reveal", "two_months", "tiny_world")
    cands = []
    for k, v in led.items():
        if not (k.endswith("__hi") and v.get("pipeline") == "v3" and v.get("kind") not in skip):
            continue
        sb = v.get("storyboard")
        ig_today = v.get("status") in ("published", "unconfirmed") and (v.get("published_at") or "").startswith(today)
        if sb in on_yt or not (ig_today or v.get("status") == "ready"):
            continue
        if not Path(v.get("file", "")).exists() or not _cleared(v):
            continue
        cands.append((not ig_today, v.get("rendered_at", ""), k, v))
    if not cands:
        return "", None
    _, _, hk, hi = min(cands)
    key = f"{hi['storyboard']}__hi_yt"
    old = led.get(key) or {}
    row = {f: x for f, x in hi.items() if f not in ("status", "post_id", "published_at", "confirm",
                                                    "failed_post_id", "last_error", "failed_at", "platform")}
    row.update(platform="youtube", status="ready", mirror_of=hk)
    for f in ("failed_post_id", "last_error", "failed_at"):   # keep a rejected try's record
        if f in old:
            row[f] = old[f]
    try:
        import v3_daily
        spec = json.loads((HERE / "reel_specs" / f"{hi['storyboard']}.json").read_text())
        row["yt_title"] = v3_daily.yt_title(spec) or row.get("yt_title")
    except Exception as e:  # noqa: BLE001 - a missing title falls back to "<Place> | NakshIQ"
        _log(f"youtube: no yt_title for {hi['storyboard']} ({str(e)[:80]})")
    return key, row


def _cost_ok(row: dict, led: dict, caption: str = "") -> bool:
    """cost_gate (founder 2026-10-10: "ensure further reels show the correct numbers from here on always"):
    every rupee figure in the cut and its caption must match today's live ledger. A stale cut is held for a
    re-cut (guide_reel.py daily re-cuts guides itself); an unreachable ledger means skip this slot, not post."""
    import cost_gate
    ok, why = cost_gate.check(row, caption)
    if ok:
        return True
    if ok is False:
        row.update(status="review", held=why)
        if row.get("file") and any(v is row for v in led.values()):
            _save_ledger(led)
    _log(f"{row.get('platform')}: {row.get('storyboard')} NOT posted: {why}")
    return False


def _has_ai_footage(row: dict) -> bool | None:
    """YouTube's "altered or synthetic" flag (founder 2026-10-20 dropped the caption AI line; the upload setting
    is YouTube's actual disclosure, and its policy page says the label won't limit reach). True for any cut with
    Veo footage; None (flag not sent) for photo-only cuts."""
    if row.get("pipeline") == "v3":
        return True
    if row.get("kind") in ("two_months", "tiny_world"):
        return True
    return True if int(row.get("ai_footage") or 0) > 0 else None


def _post(ap, led: dict, row: dict, plat: str, acct: dict, today: str, dry: bool) -> int:
    """Upload, publish, confirm and log one reel. Returns 1 if it posted."""
    cap, title = caption_for(row)
    if not _cost_ok(row, led, cap):        # last check, on the exact caption that would go out
        return 0
    if dry:
        _log(f"DRY {plat} ← {Path(row['file']).name}\n  title: {title}\n{cap}")
        return 0
    media = ap.upload_media_bytes(_without_editlist(Path(row["file"])).read_bytes(),
                                  Path(row["file"]).name, content_type="video/mp4")
    if not media:
        _log(f"{plat}: upload failed")
        return 0
    cover_url = None
    cov = Path(row.get("cover") or "")
    if plat == "instagram" and row.get("cover") and cov.exists():
        cm = ap.upload_media_bytes(cov.read_bytes(), cov.name, content_type="image/jpeg")
        cover_url = (cm or {}).get("url")
        if not cover_url:
            _log(f"{plat}: cover upload failed, posting with Instagram's default frame")
    res = ap.publish_reel(cap, acct, media, dry_run=False, yt_title=title, cover_url=cover_url,
                          synthetic=_has_ai_footage(row) if plat == "youtube" else None)
    if not res:
        _log(f"{plat}: publish refused (cap reached or Outstand error) — stays ready")
        return 0
    post_id = (res.get("post") or {}).get("id") or res.get("id")
    # A YouTube upload takes minutes, and a REJECTED post used to be logged
    # the same as a slow one: 22-24 Sep every YouTube post died on a 401
    # after the Brand Account move while the ledger said "published".
    w = (ap.wait_for_publish(post_id, timeout=240, detail=True) if post_id
         else {"status": "rejected", "error": "no post id"})
    now = datetime.now(timezone.utc).isoformat()
    if w["status"] == "rejected":
        row.update(failed_post_id=post_id, last_error=str(w["error"])[:300], failed_at=now)
        _save_ledger(led)
        _alert(f"{plat} REJECTED {row['slug']}: {str(w['error'])[:160]}")
        return 0                           # stays ready; not logged as a post
    status = "published" if w["status"] == "published" else "queued_unconfirmed"
    ap.append_post_log_entry({
        "timestamp": now, "date": today, "platform": plat, "post_id": post_id,
        "destination": row["slug"], "format": f"scenario_{row['format']}",
        "media_id": media.get("id"),
    })
    ap._log_post_outcome(post_id=post_id, dest_id=row["slug"],
                         fmt=f"scenario_{row['format']}", media_id=media.get("id"),
                         account=acct, caption=cap,
                         cta_url=f"https://www.nakshiq.com/en/destination/{row['slug']}",
                         utm_content=f"scenario_{row['format']}", status=status,
                         audio_type="music" if row.get("kind") == "guide" else "tts", language=row["lang"])
    row.update(status="published" if status == "published" else "unconfirmed",
               post_id=post_id, published_at=now, confirm=status)
    _save_ledger(led)
    _log(f"{plat}: {status} {Path(row['file']).name} (post {post_id})")
    return 1


def _alert(msg: str) -> None:
    """Loud, local, exception-only: a macOS notification plus the log line."""
    _log("ALERT " + msg)
    try:
        subprocess.run(["osascript", "-e", f'display notification {json.dumps(msg[:200])} '
                        f'with title "NakshIQ reel failed"'], timeout=10)
    except Exception:
        pass


def _no_account(plat: str, kind: str, dry: bool) -> None:
    """A reel was due and Outstand gave no account for its platform. 12-13 Oct 2026 the
    Outstand subscription lapsed (402 on /v1/social-accounts): every slot logged
    "account not connected" and exited 0, so nothing posted for 22 hours and nobody knew."""
    msg = (f"{plat}: no connected Outstand account, {kind} reel NOT posted "
           "(subscription lapsed or account disconnected? see ~/.claude/social-local.log)")
    _log(msg) if dry else _alert(msg)


def _settle_unconfirmed(ap, led: dict) -> None:
    """Resolve yesterday's slow posts before today's: confirmed -> published,
    rejected -> ready again (with an alert), still pending -> left alone."""
    for row in led.values():
        if row.get("status") != "unconfirmed" or not row.get("post_id"):
            continue
        w = ap.wait_for_publish(row["post_id"], timeout=10, detail=True)
        if w["status"] == "published":
            row["status"] = "published"
        elif w["status"] == "rejected":
            row.update(status="ready", failed_post_id=row.pop("post_id"),
                       last_error=str(w["error"])[:300], published_at=None)
            _alert(f"{row.get('platform')} REJECTED {row.get('slug')}: {str(w['error'])[:160]}")
    _save_ledger(led)


def status() -> int:
    from collections import Counter
    led = _load(LEDGER, {})
    for (lang, st), n in sorted(Counter((v["lang"], v["status"]) for v in led.values()).items()):
        print(f"  {lang} {st:<20} {n}")
    cut = {v["storyboard"] for v in led.values()}
    waiting = [s for s in complete_storyboards() if f"{s['slug']}__{s['format']}" not in cut]
    print(f"  complete storyboards not yet cut: {len(waiting)}")
    return 0


if __name__ == "__main__":
    ap_ = argparse.ArgumentParser()
    ap_.add_argument("cmd", choices=["render", "publish", "publish-guide", "status"])
    ap_.add_argument("--dry", action="store_true")
    a = ap_.parse_args()
    if a.cmd == "status":
        raise SystemExit(status())
    if a.cmd == "publish-guide":
        raise SystemExit(publish(a.dry, kind="guide"))
    raise SystemExit((render if a.cmd == "render" else publish)(a.dry))

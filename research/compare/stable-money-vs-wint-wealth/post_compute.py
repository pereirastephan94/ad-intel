"""Pair-local fixes to comparison.json after compute.py (run by build.sh; no shared tool is changed).
Rebuild of 12 Dec 2026: Stable Money 92 ads (33 read 19 Nov, 30 read 11 Dec, 29 image ads read 12 Dec from its
image-and-meme view in the default order), Wint Wealth 60 (30 read 19 Nov, 30 read 12 Dec from its video-only view in
relevancy order).
1. Top 30 line. The crawler records two Stable Money views under the same "all" key: the all-ads view sorted by
   impressions (19 Nov) and the all-ads view sorted by relevancy (11 Dec), so compute.py's top 30 mixes them. Here it is
   taken from the 19 Nov view only (ads read on 20 Nov with an "all" rank): 30 ads for each brand.
2. Recent ads. compute.py counts "launched in the last 30 days" against one snapshot date (11 Dec), but the first 33
   Stable Money ads and all 30 Wint Wealth ads were read on 19 Nov (days counted to 20 Nov). An ad is recent here when it
   had run 30 days or fewer on the day it was read (its days live). Wint Wealth's 30 ads read 12 Dec started 9 to 11 Dec.
3. Unfilled catalogue fields. 25 ads (24 Stable Money, 14 of them new image ads, and 1 Wint Wealth) carry "{{product.name}}" as headline and/or
   "{{product.brand}}" as ad text. The field is blanked; an ad left with no text shows a bracketed note. Opening lines
   come from the spoken first line or the words on the image, never from a placeholder.
4. Names beside faces. Spoken or captioned first names of characters (a couple's row in SM-c10, a kitchen skit in
   WW-c01 and WW-c06) and a creator's name and channel in WW-c01's ad text are shown as [name]; the page never identifies
   a person from a face. SM-c38's still carries a captioned name under two faces, so the page shows a copy with the
   caption band blurred (redacted/ in this folder). From the 92-ad build, three card pictures with a sample cardholder
   name on the card beside a woman's face are shown as blurred copies too (make_redacted.py).
5. Scripts in Roman script. Many machine transcripts are in Devanagari or Urdu script, and the standout frame lines came
   from those segments. Each video ad's script and each standout frame line is taken from the timed Roman-script reading
   in its breakdown.md ("Script (verbatim)"), which was checked by hand; [?] marks a word the reading is unsure of. A frame
   with no reading at its time shows no line. No film in this pair was silent before 13 Dec (see 10).
   12 Dec: the readings of Wint Wealth's 11 new videos hold notes where speech was lost (the first 27 to 28 s of three
   videos, most of the director skit). A note cell is never shown as script: it becomes "[speech not recovered]", and a
   read-out disclaimer copied from the first-pass transcript becomes the bracketed disclaimer note. Scripts and opening
   lines holding [?] are labelled doubtful (8, new).
6. Words a minute. For nine Stable Money files the software count used a first-pass transcript that missed most words
   (breakdown.md says so for six); their rate is the second-pass transcript's words over the film's length. Wint Wealth's
   11 videos started 9 to 11 Dec could not be downloaded, so they have no metrics.json: they are left out of every timing
   figure, and the method and pacing notes say how many (13 of its 24 distinct videos are measured).
7. Method lines for three read dates and two Library orders (days_note, snapshot_note, order_note, order_method).
8. Doubtful readings (12 Dec). A script holding [?] opens with "(Doubtful reading: ...)", and an opening line or frame
   line holding [?] is shown as "(doubtful) ..."; the method says what [?] means.
9. Ad text in Devanagari (12 Dec, 92 ads). Two Papa Explaining ads (SM-c14) carry Stable Money's own ad text in
   Devanagari script, which the 63-ad page showed in two appendix panels. It is shown in Roman letters, marked as the
   ad's own words transliterated; no other ad text holds a non-Latin script (checked below).
10. Rebuild of 13 Dec 2026, 100 Stable Money ads: 8 videos (SM-c61 to c68, 6 FD and 2 RD, started 13 Oct to 27 Nov) from
   the all-ads view sorted by lowest impressions, read 13 Dec. The crawler records that view under the same "all" key
   again, so step 1 keeps the first-30 line to ads read on 20 Nov (it marked 3 earlier image ads with an "all" rank too;
   they were read 12 Dec and stay out). One of the eight, the 5 s RD card (1435550015445157), is silent: its breakdown
   "script" is the on-screen text and its machine text was cleared, so it shows no script, no frame lines and no words a
   minute (the software's 246 a minute counts nothing heard). SM-c66 opens on a viewer's comment card that prints a first
   name and town beside the presenter's face: its stills are shown with that line blurred (make_redacted.py) and the
   name is [name] in every text. Recent ads: 42 (SM-c61, started 27 Nov, had run 16 days when read).
11. Rebuild of 13 Dec 2026, 83 Wint Wealth ads: 23 image ads (WW-c30 to c40 and six more on c15, c16, c22, started 15 May
   and 16 Sep to 24 Oct) from the image-and-meme view sorted by lowest impressions, fewest first, read 13 Dec (30 shown,
   7 already held). The crawler records them under `sample_views.meme`, so step 1 is unchanged. All 23 are dynamic
   creative with 3 or 4 cards, and only the first card of each was saved: every image figure counts first cards only.
   Eight of them carry only "{{product.brand}}", "{{product.name}}" and "{{product.description}}" (33 placeholder ads
   in all, 9 of them Wint Wealth). None has a face or a name; none is recent (each had run 50 days or more when read).
12. Rebuild of 13 Dec 2026, 94 Wint Wealth ads: 11 video ads started 12 Dec from the all-ads view sorted by relevancy,
   read 13 Dec (30 shown, 19 already held, all of them 9 to 11 Dec videos). The crawler records that view under the same
   "all" key as the 19 Nov impressions view, so the "all" ranks 1 to 30 appear twice; step 1 already keeps the first-30
   line to ads read on 20 Nov, which is unchanged (19 video, 11 image). Ten of the 11 join older videos (c11 four, c23 to
   c29 one each); one, 1621029136006836, is a split-screen re-edit of c23 with no video file, so 12 of Wint Wealth's 25
   distinct videos are out of the timing figures (13 measured). Recent ads: Wint Wealth 42 (all 11 had run 1 day).
   No new name beside a face: the new upload's man is unnamed, and the new ad texts hold no personal name.
Usage: python3 post_compute.py <comparison.json>"""
import datetime as dt
import json
import re
import sys
from collections import Counter
from pathlib import Path
from statistics import median

p = Path(sys.argv[1])
C = json.loads(p.read_text())
HERE = Path(__file__).resolve().parent
R = HERE.parents[1]
DIRS = {"A": R / "stable-money", "B": R / "wint-wealth"}
raw = {k: json.loads((DIRS[k] / "ads.json").read_text()) for k in "AB"}
ads = C["ads"]


def read_on(a):
    return dt.date.fromisoformat(a["start_date"]) + dt.timedelta(days=int(a["days_running"]))


# 1. Top 30 line from the 19 Nov impressions view
for k in "AB":
    first = [l for l, a in raw[k].items() if (a.get("sample_views") or {}).get("all") and read_on(a) == dt.date(2026, 11, 20)]
    assert len(first) == 30, (k, len(first))
    C["meta"]["brands"][k]["top30_all"] = {"video": sum(ads[l]["medium"] == "video" for l in first),
                                           "image": sum(ads[l]["medium"] == "image" for l in first), "n": 30}
assert C["meta"]["brands"]["A"]["top30_all"] == {"video": 27, "image": 3, "n": 30}
assert C["meta"]["brands"]["B"]["top30_all"] == {"video": 19, "image": 11, "n": 30}

# 2. Recent ads by days live on the day read
for k in "AB":
    recent = [l for l, a in ads.items() if a["brand"] == k and int(raw[k][l]["days_running"]) <= C["meta"]["thresholds"]["now_days"]]
    recent.sort(key=lambda l: ads[l]["start_date"], reverse=True)
    C["now"][k] = {"n": len(recent), "ad_ids": recent, "by_row": dict(Counter(ads[l]["row"] or "unclear" for l in recent))}
assert (C["now"]["A"]["n"], C["now"]["B"]["n"]) == (42, 42), (C["now"]["A"]["n"], C["now"]["B"]["n"])

# 3. Placeholders
PH = re.compile(r"\{\{product\.\w+\}\}")
NONE_TEXT = "(catalogue field left unfilled, no ad text)"
fixed = []
for l, a in ads.items():
    touched = False
    for f in ("headline", "body", "link_description"):
        if "{{" in (a.get(f) or ""):
            assert PH.fullmatch((a[f] or "").strip()), (l, f, a[f])
            a[f] = ""
            touched = True
    if touched:
        fixed.append(l)
        if not (a["headline"] or "").strip() and not (a["body"] or "").strip():
            a["body"] = NONE_TEXT
assert len(fixed) == 33, len(fixed)
assert sum(ads[l]["brand"] == "B" for l in fixed) == 9
assert not any("{{" in (a.get("hook_text") or "") for a in ads.values())


# 5. Roman-script readings from breakdown.md
TIME = re.compile(r"^\s*(\d+(?:\.\d+)?)\s*-\s*(\d+(?:\.\d+)?)\s*s?\s*$")


DISCLAIMER = "[risk disclaimer read out: fixed returns do not constitute guaranteed or assured returns ...]"


NOTE_ROW = re.compile(r"^\s*(?:\(no speech|not recovered|speech not recovered|caption only|\[doubtful:|\[unclear;)", re.I)  # 13 Dec: "[unclear; ...]" in SM-c62
NOT_HEARD = "[speech not recovered]"


def clean(txt):
    """Drops the write-up's notes (caption and machine-text asides in brackets), stray quotation marks, and replaces a
    read-out disclaimer whose machine text is garbled with a plain bracketed note."""
    if NOTE_ROW.match(txt):
        return NOT_HEARD
    if re.match(r"\s*\(disclaimer, from the first-pass transcript\)", txt, re.I):
        return DISCLAIMER
    if re.fullmatch(r"\s*\[\?\]\s*Wint Wealth\s*\[\?\]\s*", txt):
        return NOT_HEARD
    txt = re.sub(r"\s*\((?:caption|captions|machine text)[^()]*(?:\([^()]*\)[^()]*)*\)", "", txt.strip(), flags=re.I)
    txt = re.sub(r"\[caption:[^\]]*\]\s*", "", txt)
    txt = txt.replace('"', "").strip()
    if re.match(r"\W*fixed returns do not constitute", txt, re.I) and not re.search(r"guaranteed or assured returns", txt, re.I):
        txt = DISCLAIMER
    return txt


def reading(asset_dir):
    s = (asset_dir / "breakdown.md").read_text()
    m = re.search(r"^## Script[^\n]*\n(.*?)(?=^## )", s, re.S | re.M)
    rows = []
    for line in (m.group(1) if m else "").splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        t = TIME.match(cells[0]) if len(cells) >= 2 else None
        if t:
            txt = clean(cells[1])
            if rows and txt == NOT_HEARD and rows[-1][2] == NOT_HEARD:
                rows[-1] = (rows[-1][0], float(t.group(2)), txt)
            else:
                rows.append((float(t.group(1)), float(t.group(2)), txt))
    return rows


NONLATIN = re.compile(r"[؀-ۿऀ-ॿ]")
SILENT = {"1435550015445157"}  # 13 Dec: the 5 s RD card; no speech, machine text cleared, on-screen text only
read_cache = {a: [] for a in SILENT}
for l, a in ads.items():
    if a["medium"] != "video" or not a.get("asset"):
        continue
    if a["asset"] in SILENT:
        a["transcript"] = ""
        continue
    d = DIRS[a["brand"]] / "videos" / a["asset"]
    rows = read_cache.setdefault(a["asset"], reading(d))
    assert len(rows) >= 4, (a["asset"], len(rows))
    assert not any(NOTE_ROW.match(r[2]) or "first-pass" in r[2] or "Captions seen" in r[2] for r in rows), a["asset"]
    a["transcript"] = " ".join(r[2] for r in rows)
    assert not NONLATIN.search(a["transcript"]), a["asset"]
for side in "AB":
    for s in C["standouts"][side]:
        a = ads[s["ad_id"]]
        rows = read_cache[a["asset"]]
        first_line = None
        prev = None
        seen_t = set()
        s["frames"] = [f for f in s["frames"] if not (f.get("t") in seen_t or seen_t.add(f.get("t")))]
        for i, f in enumerate(s["frames"]):
            t = f.get("t")
            hit = [r[2] for r in rows if t is not None and r[0] <= t < r[1] + 0.05]
            f["spoken"] = hit[0] if hit else ""
            if i == 0:
                first_line = f["spoken"]
            f["spoken_repeat"] = i > 0 and t is not None and t <= 3 and f["spoken"] == first_line
            if i > 0 and not f["spoken_repeat"] and f["spoken"] == prev:
                f["spoken"] = ""  # the same line under the next still: shown once
            prev = hit[0] if hit else ""
        assert not any(NONLATIN.search(f["spoken"]) for f in s["frames"])

# 4. Names beside faces
NAME = re.compile(r"Anuj Paul|Finance Paulified|\bPaulified\b|\bAnuj\b|\bUrvesh\b|\bMohit\b|\bMoe\b|\bDivyanshu\b|\bRaj\b")


def unname(o, key=""):
    if isinstance(o, dict):
        return {k: unname(v, k) for k, v in o.items()}
    if isinstance(o, list):
        return [unname(v, key) for v in o]
    if isinstance(o, str) and not o.startswith(("http", "data:")) and "url" not in key and key not in ("link", "still", "thumb"):
        return NAME.sub("[name]", o)
    return o


C = unname(C)
ads = C["ads"]
left = [m.group(0) for m in NAME.finditer(json.dumps(C, ensure_ascii=False))]
assert not left, left
red = HERE / "redacted" / "2823870934645524_still02_1s.jpg"
assert red.exists()
for l, a in ads.items():
    if a.get("asset") == "2823870934645524":
        assert a["still"] == "videos/2823870934645524/still02_1s.jpg"
        a["still"] = "../compare/stable-money-vs-wint-wealth/redacted/2823870934645524_still02_1s.jpg"
for side in "AB":
    for s in C["standouts"][side]:
        assert ads[s["ad_id"]].get("asset") != "2823870934645524"
# 12 Dec, 92 ads: three card pictures print a cardholder name on the card beside a woman's face; make_redacted.py
# writes copies with the name band blurred.
for l in ("1111323598488251", "1453015220310707", "1022650000551778"):
    assert (HERE / "redacted" / f"{l}.jpg").exists(), l
    assert ads[l]["still"] == f"images/{l}.jpg", ads[l]["still"]
    ads[l]["still"] = f"../compare/stable-money-vs-wint-wealth/redacted/{l}.jpg"
# 13 Dec, 100 ads: SM-c66's opening stills print a viewer's first name and town on a comment card beside the presenter.
C66 = "1440232277965477"
C66_RED = {f"videos/{C66}/{f}": f"../compare/stable-money-vs-wint-wealth/redacted/{C66}_{f}"
           for f in ("still01_0.5s.jpg", "still02_1s.jpg", "still03_2s.jpg", "still04_3s.jpg")}
for v in C66_RED.values():
    assert (HERE / "redacted" / Path(v).name).exists(), v
c66_swapped = 0


def swap_c66(o):
    global c66_swapped
    if isinstance(o, dict):
        return {k: swap_c66(v) for k, v in o.items()}
    if isinstance(o, list):
        return [swap_c66(v) for v in o]
    if isinstance(o, str) and o in C66_RED:
        c66_swapped += 1
        return C66_RED[o]
    return o


C = swap_c66(C)
ads = C["ads"]
assert c66_swapped >= 1, c66_swapped
assert not any(k in json.dumps(C) for k in C66_RED), "an unblurred SM-c66 opening still is left"

# 13 Dec, 94 Wint Wealth ads: the director skit's 9.1 s caption "abhi" is blurred (make_redacted.py), as it could read
# as a first name beside two faces; the page uses the blurred copy wherever that still appears.
W29 = "videos/4499799726899001/still06_9.1s.jpg"
W29_RED = "../compare/stable-money-vs-wint-wealth/redacted/4499799726899001_still06_9.1s.jpg"
assert (HERE / "redacted" / Path(W29_RED).name).exists()
C = json.loads(json.dumps(C, ensure_ascii=False).replace(json.dumps(W29), json.dumps(W29_RED)))
ads = C["ads"]
assert W29 not in json.dumps(C)
# 13 Dec, 94 ads: the sofa couple (WW-c11) is now a standout; its last two stills (43.2 and 53.1 s) are the same end
# card, so the later one is dropped (line 18: distinct frames).
for s in C["standouts"]["B"]:
    if s["idea"] == "WW-c11":
        s["frames"] = [f for f in s["frames"] if not f["still"].endswith("still06_53.1s.jpg")]

# 6. Words a minute
LOW = {"1164032119285655", "1395729735988861", "1402156101838563", "1509941644220457", "2034608053871587",
       "2234426874179593", "2411352102712369", "25255254630838230", "966609952841691"}
unmeasured = {}
for side in "AB":
    vids = {}
    for a in ads.values():
        if a["brand"] == side and a["medium"] == "video" and a.get("asset"):
            d = DIRS[side] / "videos" / a["asset"]
            if not (d / "metrics.json").exists():
                unmeasured.setdefault(side, set()).add(a["asset"])
                continue
            m = json.loads((d / "metrics.json").read_text())
            w = m.get("words_per_min")
            if a["asset"] in SILENT:
                continue  # no speech: no words a minute
            if a["asset"] in LOW:
                tr = json.loads((d / "transcript.json").read_text())["transcript"]["text"]
                w = round(len(tr.split()) / m["duration_s"] * 60)
            vids[a["asset"]] = (a["row"], w)
    pc = C["pacing"][side]
    pc["all"]["wpm"] = round(median(v for _, v in vids.values()))
    for r, dd in pc["by_row"].items():
        ws = [v for row_, v in vids.values() if row_ == r]
        dd["wpm"] = round(median(ws)) if ws else None
assert "A" not in unmeasured and len(unmeasured["B"]) == 12, unmeasured
nB = C["meta"]["brands"]["B"]["unique_videos"]
assert C["pacing"]["B"]["all"]["videos"] == nB - 12 == 13, (nB, C["pacing"]["B"]["all"]["videos"])
C["meta"]["unmeasured_note"] = (f"Wint Wealth's 11 videos first started 9 to 11 Dec and its split-screen re-edit started 12 Dec could not be "
                                f"downloaded, so their length, cuts and words a minute are not measured and are left out of every timing "
                                f"figure: its medians cover {nB - 12} of its {nB} distinct videos.")

# 7. Method lines
m = C["meta"]
m["days_note"] = ("counted to the day each ad was read: 20 Nov 2026 for the 30 Wint Wealth ads and 33 Stable Money ads read "
                  "19 Nov, 11 Dec 2026 for Stable Money's 30 December videos, and 12 Dec 2026 for Stable Money's 29 image ads read that "
                  "day and Wint Wealth's 30 December videos, and 13 Dec 2026 for Stable Money's 8 videos and Wint Wealth's 23 image ads and 11 video ads read that day.")
m["snapshot_note"] = ("Ads were read live on 19 Nov (days counted to 20 Nov), 11 Dec (Stable Money's December videos) and "
                      "12 Dec 2026 (Stable Money's 29 image ads and Wint Wealth's December videos) and 13 Dec 2026 (Stable Money's 8 videos from its "
                      "all-ads view and Wint Wealth's 23 image ads from its image-and-meme view, both sorted by lowest impressions, and Wint Wealth's 11 video ads started 12 Dec from its all-ads view sorted by relevancy); an ad read on 19 Nov keeps "
                      "its days live to 20 Nov, including the one Stable Money image ad that the 12 Dec view showed again. " + C["meta"]["unmeasured_note"] +
                      " Scripts come from readings checked by hand against the captions; [?] marks a word that could not be "
                      "made out, a script or opening line holding one is labelled doubtful, and [speech not recovered] marks "
                      "stretches the reading lost (the first 27 to 28 s of three Wint Wealth videos, most of its director skit). Stable Money's 5 s RD "
                      "card has no speech, so it shows no script and no words a minute. Wint Wealth's 23 image ads read 13 Dec are dynamic "
                      "creative with 3 or 4 cards each, and only the first card of each was saved: every Wint Wealth image count and "
                      "description is about first cards only.")
m["order_note"] = ("Each brand's 30 December videos come from a view sorted by relevancy (Stable Money all ads, read 11 Dec; "
                   "Wint Wealth video only, read 12 Dec), and Stable Money's 29 image ads read 12 Dec from its image-and-meme "
                   "view in the Library's default order; Stable Money's 8 videos read 13 Dec come from its all-ads view sorted by lowest "
                   "impressions, fewest first, and Wint Wealth's 23 image ads read 13 Dec from its image-and-meme view sorted the same way, "
                   "so both sets are among the ads each brand shows least; Wint Wealth's 11 video ads started 12 Dec come from its all-ads view sorted by relevancy (read 13 Dec), an order the Library does not explain; everything else comes from views sorted by "
                   "impressions, highest first, read 19 Nov.")
m["order_method"] = ""
# 8. Doubtful readings
DOUBT = "(Doubtful reading: [?] marks a word that could not be made out.) "
doubtful = 0
for a in ads.values():
    t = a.get("transcript") or ""
    if "[?]" in t and not t.startswith(DOUBT):
        a["transcript"] = DOUBT + t
        doubtful += 1
    h = a.get("hook_text") or ""
    if "[?]" in h and not h.startswith("(doubtful)"):
        a["hook_text"] = "(doubtful) " + h
for side in "AB":
    for s in C["standouts"][side]:
        for f in s["frames"]:
            if "[?]" in (f.get("spoken") or "") and not f["spoken"].startswith("(doubtful)"):
                f["spoken"] = "(doubtful) " + f["spoken"]
m["doubtful_scripts"] = doubtful
# 9. Devanagari ad text in Roman letters
DEV_BODY = ("Wealth बनानी है तो spread करो—एक जगह नहीं, हर asset में balance रखो Explained by Papa\n\n"
            "Comment “Link” to get in your DM or Checkout in Bio 🔗")
ROMAN_BODY = ("(The ad's own text, written in Devanagari script, shown here in Roman letters:) Wealth banani hai to spread karo, "
              "ek jagah nahi, har asset mein balance rakho. Explained by Papa\n\nComment “Link” to get in your DM or Checkout in Bio 🔗")
dev = [l for l, a in ads.items() if NONLATIN.search(a.get("body") or "")]
assert sorted(dev) == ["1359085176241049", "1690045142234207"], dev
for l in dev:
    assert ads[l]["body"] == DEV_BODY, ads[l]["body"]
    ads[l]["body"] = ROMAN_BODY
assert not NONLATIN.search(json.dumps(C, ensure_ascii=False)), "non-Latin script left in comparison.json"
# 11. Wint Wealth's image ads are dynamic creative and only their first card was saved: every image idea name says so.
wimg = {a["tags"].get("concept_id") for a in ads.values() if a["brand"] == "B" and a["medium"] == "image"}
assert len(wimg) == 21, len(wimg)
for c in wimg:
    C["idea_names"]["B"][c] += " (first card only)"
p.write_text(json.dumps(C, indent=1, ensure_ascii=False))
print("doubtful scripts", doubtful)
print("post_compute: top30", m["brands"]["A"]["top30_all"], m["brands"]["B"]["top30_all"], "now", C["now"]["A"]["n"], C["now"]["B"]["n"],
      "placeholders", len(fixed), "wpm", C["pacing"]["A"]["all"]["wpm"], C["pacing"]["B"]["all"]["wpm"])

"""Pair-local fixes to comparison.json after compute.py (run by build.sh; no shared tool is changed).
1. GIVA's top 30 line. The crawler records every all-ads view under sample_views "all": the default view of
   22 to 23 Nov (ranks 1 to 30), the relevancy view of 8 Dec and the lowest-impressions view of 10 Dec, which also
   added an "all" rank to ads first seen in other views (1618294676370194, a video-view ad, carries all 27 beside the
   default view's own rank 27). The default view is the ads read on 23 Nov (start date + days live) with an "all" rank
   and no "video" rank, plus the one video ad the default view shared with the video view (1796770731264473,
   all 7, video 1, as the crawl log's "27 new" of 28 says). CaratLane's all-ads view never returned an ad, so its
   line stays "not recorded".
2. Faces and names. GIVA's after-party film (GV-c18) prints a first name on a title card, and two CaratLane ads (the
   18-years film CL-c01 and the portrait carousel CL-c15) name a person in their ad text; all three are tagged face
   "celebrity_named". Nothing on screen ties a name to the face shown, and the page must never identify a person from
   a face, so the three are set to "actor_model" and the name (with the carousel's film title) is shown as [name] in
   every text the page prints.
3. Machine text over music. Six GIVA films have no speech (concepts.md, breakdown.md): the machine text is noise
   ("Starting the sketching industry.", a Tamil-script word, an invented Hinglish sentence, a song line). Their
   transcript and frame lines are blanked so the page shows no invented words; GV-c58 keeps its one spoken line.
   CaratLane's 7 silent films already carry empty transcripts.
4. Opening lines a viewer sees. Catalogue ads carry the unfilled template headline "{{product.name}}" (GIVA 46,
   CaratLane 17) and write-ups describe wordless pictures in brackets ("(no text on the image)"). build.py prints
   hook_text, else the headline, in quotation marks, and the first build printed "{{product.name}}" 34 times. Here the
   placeholder headline is blanked, and an opening line that is a placeholder, a bracketed description or machine
   noise becomes the first line of the ad text, the first words a viewer reads above the picture.
5. Words a minute: 0 for a film with no speech (the metrics count music as words: a silent CaratLane grid measured 537).
6. Pull dates and orders for the method lines (snapshot_note, days_note, order_note, order_method).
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
R = Path(__file__).resolve().parents[2]
raw = json.loads((R / "giva" / "ads.json").read_text())
PLACEHOLDER = "{{product.name}}"


def read_on(a):
    return (dt.date.fromisoformat(a["start_date"]) + dt.timedelta(days=int(a["days_running"]))).isoformat()


def views(a):
    v = a.get("sample_views") or {}
    return v if isinstance(v, dict) else eval(v)  # noqa: S307 (crawler wrote a Python dict literal)


# 1. GIVA first 30
default = [k for k, a in raw.items() if read_on(a) == "2026-11-23" and "all" in views(a) and "video" not in views(a)]
default.append("1796770731264473")
assert len(default) == 30 and sorted(views(raw[k])["all"] for k in default) == list(range(1, 31)), len(default)
ads = C["ads"]
assert sum(a["brand"] == "A" for a in ads.values()) == 156 and sum(a["brand"] == "B" for a in ads.values()) == 32
C["meta"]["brands"]["A"]["top30_all"] = {"video": sum(ads[k]["medium"] == "video" for k in default),
                                        "image": sum(ads[k]["medium"] == "image" for k in default), "n": 30}
# CaratLane's all-ads view returned ads once, 27 of 32 sorted by impressions lowest first (11 Dec): not a first-30 line.
C["meta"]["brands"]["B"]["top30_all"] = None

# 7. Roman-script readings (ported 12 Dec 2026 from the Stable Money, Atomberg and Cult.fit rebuilds, COMPARE_RUNBOOK.md
#    step 6). Three GIVA machine transcripts mix Devanagari, Cyrillic, Greek, Japanese and Chinese script with Roman text
#    (GV-c01, GV-c09, GV-c14), and the rest hear GIVA as "Jeeva" or "Jeeba". Every spoken video's script and standout frame
#    line now comes from the timed Roman-script reading in its breakdown.md ("Script (verbatim)"); [?] marks a word the
#    reading is unsure of; a faint line with two or more [?] (or under three words with one) is dropped. Silent films
#    (step 3) stay blank; a film whose reading has fewer than 3 timed lines keeps its transcript.
TIME = re.compile(r"^\s*(\d+(?:\.\d+)?)\s*-\s*(\d+(?:\.\d+)?)\s*s?\s*$")
NONLATIN = re.compile(r"[^\x00-\u024f\u2000-\u206f\u20b9]")
DIRS = {"A": R / "giva", "B": R / "caratlane"}
SILENT_C = {"GV-c10", "GV-c11", "GV-c12", "GV-c21", "GV-c22", "GV-c55", "GV-c57", "GV-c59", "GV-c61", "GV-c78", "GV-c79",
            "CL-c02", "CL-c03", "CL-c04", "CL-c05", "CL-c06"}  # CaratLane's 7 silent films: their readings are on-screen text


def clean(txt):
    txt = re.sub(r"\s*\((?:caption|captions|machine text|first-pass)[^()]*(?:\([^()]*\)[^()]*)*\)", "", txt.strip(), flags=re.I)
    txt = re.sub(r"\[caption:[^\]]*\]\s*", "", txt)
    txt = txt.replace("[Name]", "[name]").replace("[name?]", "[name]").replace("[unclear]", "...")
    txt = re.sub(r"\[(?!\?\]|name\])[^\]]*\]\s*", "", txt)  # write-up notes in brackets; keep [?] and [name]
    txt = re.sub(r"End card, no speech\.?", "", txt)
    txt = re.sub(r"(?<=\w)\s+(,|\.(?!\.))", r"\1", txt)
    return re.sub(r"\s{2,}", " ", txt.replace('"', "")).strip()


def reading(asset_dir):
    f = asset_dir / "breakdown.md"
    if not f.exists():
        return []
    m = re.search(r"^## Script[^\n]*\n(.*?)(?=^## )", f.read_text(), re.S | re.M)
    rows = []
    for line in (m.group(1) if m else "").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("|") else []
        tm = TIME.match(cells[0]) if len(cells) >= 2 else None
        if tm and cells[1] and not cells[1].startswith(("[caption", "(", "[unclear", "No speech", "[no speech", "[music")):
            line = clean(cells[1])
            if line.count("]") > line.count("["):
                line = re.sub(r"\s*\](?!.*\])", "", line).strip()
            unsure = line.count("[?]")
            if not line.strip(" .") or unsure >= 2 or (unsure and len(line.replace("[?]", "").split()) < 3):
                continue
            rows.append((float(tm.group(1)), float(tm.group(2)), line))
    return rows


read_cache, romanised = {}, set()
for k, a in ads.items():
    if a["medium"] != "video" or not a.get("asset") or a["tags"].get("concept_id") in SILENT_C:
        continue
    rows = read_cache.setdefault(a["asset"], reading(DIRS[a["brand"]] / "videos" / a["asset"]))
    if len(rows) < 3:
        continue
    a["transcript"] = " ".join(r[2] for r in rows)
    romanised.add(a["asset"])
for side in "AB":
    for s in C["standouts"][side]:
        a = ads[s["ad_id"]]
        if a.get("asset") not in romanised:
            continue
        rows = read_cache[a["asset"]]
        first_line, prev = None, None
        for i, f in enumerate(s["frames"]):
            tt = f.get("t")
            hit = [r[2] for r in rows if tt is not None and r[0] <= tt < r[1] + 0.05]
            f["spoken"] = hit[0] if hit else ""
            if i == 0:
                first_line = f["spoken"]
            f["spoken_repeat"] = i > 0 and tt is not None and tt <= 3 and f["spoken"] == first_line
            if i > 0 and not f["spoken_repeat"] and f["spoken"] == prev:
                f["spoken"] = ""
            prev = hit[0] if hit else ""
bad = [a["asset"] for a in ads.values() if a["medium"] == "video" and a["tags"].get("concept_id") not in SILENT_C
       and NONLATIN.search(a.get("transcript") or "")]
assert not bad, bad
print("post_compute: Roman readings for", len(romanised), "video assets; kept machine text for",
      sorted({a["tags"]["concept_id"] for a in ads.values() if a["medium"] == "video" and a.get("asset") not in romanised
              and (a.get("transcript") or "").strip() and a["tags"].get("concept_id") not in SILENT_C}))

# 2. Faces and names
named = [k for k, a in ads.items() if a["tags"].get("face") == "celebrity_named"]
assert sorted(ads[k]["tags"]["concept_id"] for k in named) == ["CL-c01", "CL-c15", "GV-c18"], named
for k in named:
    ads[k]["tags"]["face"] = "actor_model"
for side in "AB":
    C["breakdowns"]["face"][side] = dict(Counter(a["tags"].get("face") for a in ads.values()
                                                 if a["brand"] == side and a["tags"].get("face")).most_common())
NAME = re.compile(r"#?@?yami\s*gautam|\byami\b|\bsaloni\b|(?<=Influencer_)surina|chor nikal ke bhaga 2", re.I)


def unname(o, key=""):
    if isinstance(o, dict):
        return {k: unname(v, k) for k, v in o.items()}
    if isinstance(o, list):
        return [unname(v, key) for v in o]
    if isinstance(o, str) and not o.startswith(("http", "data:")) and "url" not in key and key not in ("link", "still"):
        return NAME.sub("[name]", o)
    return o


C = unname(C)
ads = C["ads"]
C["idea_names"]["B"]["CL-c01"] = "18 years of moments, a Hinglish voice film"
C["idea_names"]["B"]["CL-c15"] = "Studio portrait carousel, no offer"

# 3. Silent GIVA films
SILENT = SILENT_C
for k, a in ads.items():
    cid = a["tags"].get("concept_id")
    if cid in SILENT:
        a["transcript"] = ""
    if cid == "GV-c58":
        a["transcript"] = "What's this?!"
NOISE = {ads["1796770731264473"]["hook_text"], ads["1382365270334356"]["hook_text"]}
assert len(NOISE) == 2


# 4. Opening lines
def first_line(text):
    line = (text or "").strip().split("\n")[0].strip()
    if len(line) > 110:  # cut at the first sentence end inside the limit
        m = re.match(r"(.{20,110}?[.!?])(\s|$)", line)
        line = m.group(1) if m else line[:107].rsplit(" ", 1)[0] + "..."
    return line


fixed = Counter()
for k, a in ads.items():
    if a.get("headline") == PLACEHOLDER:
        a["headline"] = ""
    h = (a.get("hook_text") or "").strip()
    if h == PLACEHOLDER or h.startswith("(") or h in NOISE or not h:
        a["hook_text"] = first_line(a.get("body")) or a.get("headline") or ""
        fixed[a["brand"]] += 1
for side in "AB":
    for s in C["standouts"][side]:
        cid = ads[s["ad_id"]]["tags"].get("concept_id")
        if cid in SILENT:
            first = True
            for f in s["frames"]:
                f["spoken"] = ""
                # keep build.py's thinning of near-identical opening stills (first and nearest 3 s stay)
                f["spoken_repeat"] = (not first) and f["t"] <= 3
                first = False
assert not any(PLACEHOLDER in (a.get("hook_text") or "") + (a.get("headline") or "") for a in ads.values())
# Ad text panels: the 6 card-only NEW15 ads carry "{{product.brand}}" as their whole ad text (RUBRIC.md line 17: no "{{").
PH = re.compile(r"\{\{+\s*product\.(\w+)\s*\}\}+")
for a in ads.values():
    for f in ("body", "headline", "link_description", "hook_text"):
        if "{{" in (a.get(f) or ""):
            a[f] = PH.sub(lambda m: "[unfilled brand field]" if m.group(1) == "brand" else "[unfilled product-name field]", a[f])
assert "{{" not in json.dumps(C["ads"], ensure_ascii=False)
assert not NAME.search(json.dumps({k: v for k, v in C.items() if k != "ads"}, ensure_ascii=False))

# 5. Words a minute
for side, b in (("A", "giva"), ("B", "caratlane")):
    vids = {}
    for k, a in ads.items():
        if a["brand"] == side and a["medium"] == "video" and a.get("asset"):
            m = json.loads((R / b / "videos" / a["asset"] / "metrics.json").read_text())
            vids[a["asset"]] = (a["row"], 0 if not (a.get("transcript") or "").strip() else (m.get("words_per_min") or 0))
    pc = C["pacing"][side]
    pc["all"]["wpm"] = round(median(v for _, v in vids.values()), 1)
    for r, d in pc["by_row"].items():
        d["wpm"] = round(median(v for row_, v in vids.values() if row_ == r), 1)

# 6. Method lines
C["meta"]["snapshot_note"] = ("GIVA's ads were read on 22 to 23 Nov, 25 Nov, 8 Dec, 10 Dec, 11 Dec, 12 Dec and 13 Dec 2026, CaratLane's on 3 Dec, "
                              "10 Dec and 11 Dec; an ad read on an earlier day was not checked again unless a later view showed it. "
                              "Every ad both brands' views returned is written up: GIVA 156, CaratLane 32.")
C["meta"]["days_note"] = ("counted to the day each ad was read: 23 Nov for GIVA's first 57, 26 Nov for 17, 8 to 9 Dec for 30, 10 Dec for 10, "
                          "11 Dec for 11, 12 Dec for its 5 Heer ads and 13 Dec for its 26 newest image ads; 3 Dec for CaratLane's 2 November catalogue ads, 10 Dec for its 8 videos "
                          "and 11 Dec for its 22 newest image ads.")
C["meta"]["order_note"] = ("GIVA's sample mixes the Library's default order, its relevancy order, two keyword searches and, for 20 ads, impressions "
                           "lowest first (one more came from its image view sorted highest first); CaratLane's 8 videos come from its video view "
                           "sorted by impressions, highest first, its 21 image-and-meme ads from a view that gave the same 21 by relevancy and by "
                           "impressions, highest first, and its Dhruva ad from its all-ads view sorted lowest first.")
C["meta"]["order_method"] = ("The default and relevancy orders are the Library's own and are not documented, so neither is a ranking by impressions "
                             "or spend; GIVA's 20 ads from the lowest-impressions views are among its least shown. GIVA's all-ads view sorted by "
                             "impressions, highest first, returned 30 ads already in the sample but recorded no ranks, so its 30 most shown cannot "
                             "be marked. CaratLane's views returned 32 of the about 34 its page reports, so for CaratLane the order changes little.")
p.write_text(json.dumps(C, indent=1, ensure_ascii=False))
print("post_compute: GIVA first 30", C["meta"]["brands"]["A"]["top30_all"], "faces", C["breakdowns"]["face"],
      "opening lines from ad text", dict(fixed))

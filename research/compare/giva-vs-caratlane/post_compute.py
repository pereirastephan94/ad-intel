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
assert sum(a["brand"] == "A" for a in ads.values()) == 114 and sum(a["brand"] == "B" for a in ads.values()) == 31
C["meta"]["brands"]["A"]["top30_all"] = {"video": sum(ads[k]["medium"] == "video" for k in default),
                                        "image": sum(ads[k]["medium"] == "image" for k in default), "n": 30}

# 2. Faces and names
named = [k for k, a in ads.items() if a["tags"].get("face") == "celebrity_named"]
assert sorted(ads[k]["tags"]["concept_id"] for k in named) == ["CL-c01", "CL-c15", "GV-c18"], named
for k in named:
    ads[k]["tags"]["face"] = "actor_model"
for side in "AB":
    C["breakdowns"]["face"][side] = dict(Counter(a["tags"].get("face") for a in ads.values()
                                                 if a["brand"] == side and a["tags"].get("face")).most_common())
NAME = re.compile(r"#?@?yami\s*gautam|\byami\b|\bsaloni\b|chor nikal ke bhaga 2", re.I)


def unname(o):
    if isinstance(o, dict):
        return {k: unname(v) for k, v in o.items()}
    if isinstance(o, list):
        return [unname(v) for v in o]
    if isinstance(o, str):
        return NAME.sub("[name]", o)
    return o


C = unname(C)
ads = C["ads"]
C["idea_names"]["B"]["CL-c01"] = "18 years of moments, a Hinglish voice film"
C["idea_names"]["B"]["CL-c15"] = "Studio portrait carousel, no offer"

# 3. Silent GIVA films
SILENT = {"GV-c10", "GV-c11", "GV-c12", "GV-c21", "GV-c55", "GV-c59"}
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
assert not NAME.search(json.dumps(C, ensure_ascii=False))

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
C["meta"]["snapshot_note"] = ("GIVA's ads were read on 22 to 23 Nov, 25 Nov, 8 Dec and 10 Dec 2026, CaratLane's on 3 Dec, "
                              "10 Dec and 11 Dec; an ad read on an earlier day was not checked again unless a later view showed it. "
                              "GIVA's ads.json now holds a 115th ad (started 3 Dec) with no write-up; it is left out.")
C["meta"]["days_note"] = ("counted to the day each ad was read: 23 Nov for GIVA's first 57, 26 Nov for 17, 8 to 9 Dec for 30 "
                          "and 10 Dec for its newest 10; 3 Dec for CaratLane's 2 November catalogue ads, 10 Dec for its 8 videos "
                          "and 11 Dec for its 21 image ads from the image-and-meme view.")
C["meta"]["order_note"] = ("GIVA's sample mixes the Library's default order, its relevancy order and, for 10 ads, impressions "
                           "lowest first; CaratLane's 8 videos come from its video view sorted by impressions, highest first, "
                           "and its 21 newest image ads from the image-and-meme view, which gave the same 21 by relevancy and "
                           "by impressions, highest first.")
C["meta"]["order_method"] = ("The default and relevancy orders are the Library's own and are not documented, so neither is a "
                             "ranking by impressions or spend; GIVA's 10 ads from the lowest-impressions views are among its "
                             "least shown. CaratLane's 8 videos and 21 image-and-meme ads are every ad those two views returned, "
                             "so for CaratLane the order changes nothing.")
p.write_text(json.dumps(C, indent=1, ensure_ascii=False))
print("post_compute: GIVA first 30", C["meta"]["brands"]["A"]["top30_all"], "faces", C["breakdowns"]["face"],
      "opening lines from ad text", dict(fixed))

"""Pair-local fixes to comparison.json after compute.py (run by build.sh; no shared tool is changed).
1. GIVA's top 30 line. The crawler records every all-ads view under sample_views "all": the default view of
   22 to 23 Nov (ranks 1 to 30), the relevancy view of 8 Dec and the lowest-impressions view of 10 Dec, which also
   added an "all" rank to ads first seen in other views (1618294676370194, a video-view ad, carries all 27 beside the
   default view's own rank 27). The default view is the ads read on 23 Nov (start date + days live) with an "all" rank
   and no "video" rank, plus the one video ad the default view shared with the video view (1796770731264473,
   all 7, video 1, as the crawl log's "27 new" of 28 says). CaratLane's all-ads view never returned an ad, so its
   line stays "not recorded".
2. Faces. GIVA's after-party film (GV-c18) prints "STARRING SALONI" and CaratLane's 18-years film (CL-c01) has a name
   in its ad text; both are tagged face "celebrity_named". Nothing ties either name to the face shown, and the page
   must never identify a person from a face, so both are set to "actor_model" in comparison.json only.
3. Machine text over music. Five GIVA films have no speech (concepts.md, breakdown.md): the machine text is noise
   ("Starting the sketching industry.", a Tamil-script word, an invented Hinglish sentence, a song line). Their
   transcript and frame lines are blanked so the page shows no invented words; GV-c58 keeps its one spoken line.
4. Pull dates and orders for the method lines (snapshot_note, days_note, order_note, order_method).
Usage: python3 post_compute.py <comparison.json>"""
import datetime as dt
import json
import sys
from collections import Counter
from pathlib import Path

p = Path(sys.argv[1])
C = json.loads(p.read_text())
R = Path(__file__).resolve().parents[2]
raw = json.loads((R / "giva" / "ads.json").read_text())


def read_on(a):
    return (dt.date.fromisoformat(a["start_date"]) + dt.timedelta(days=int(a["days_running"]))).isoformat()


def views(a):
    v = a.get("sample_views") or {}
    return v if isinstance(v, dict) else eval(v)  # noqa: S307 (crawler wrote a Python dict literal)


default = [k for k, a in raw.items() if read_on(a) == "2026-11-23" and "all" in views(a) and "video" not in views(a)]
default.append("1796770731264473")
assert len(default) == 30 and sorted(views(raw[k])["all"] for k in default) == list(range(1, 31)), len(default)
ads = C["ads"]
C["meta"]["brands"]["A"]["top30_all"] = {"video": sum(ads[k]["medium"] == "video" for k in default),
                                        "image": sum(ads[k]["medium"] == "image" for k in default), "n": 30}

named = [k for k, a in ads.items() if a["tags"].get("face") == "celebrity_named"]
assert sorted(ads[k]["tags"]["concept_id"] for k in named) == ["CL-c01", "GV-c18"], named
for k in named:
    ads[k]["tags"]["face"] = "actor_model"
for side in "AB":
    C["breakdowns"]["face"][side] = dict(Counter(a["tags"].get("face") for a in ads.values()
                                                 if a["brand"] == side and a["tags"].get("face")).most_common())

SILENT = {"GV-c10", "GV-c11", "GV-c12", "GV-c21", "GV-c55", "GV-c59"}
for k, a in ads.items():
    cid = a["tags"].get("concept_id")
    if cid in SILENT:
        a["transcript"] = ""
    if cid == "GV-c58":
        a["transcript"] = "What's this?!"
# Silent films: the first words a viewer reads are the ad text's first line, so that stands in for the machine noise.
NOISE = {ads["1796770731264473"]["hook_text"]: "A little desi, a little extra, exactly the vibe.",
         ads["1382365270334356"]["hook_text"]: "Catching flights while GIVA stays on the itinerary."}
assert all(NOISE) and len(NOISE) == 2
for k, v in NOISE.items():
    assert any(a["body"].startswith(v) for a in ads.values() if a.get("body")), v


def scrub(o):
    """Blank the two machine-noise opening lines (GV-c10, GV-c11) wherever compute.py copied them."""
    if isinstance(o, dict):
        return {k: (NOISE[v] if isinstance(v, str) and v in NOISE
                    else "" if k == "hook_text" and v == "{{product.name}}" else scrub(v)) for k, v in o.items()}
    if isinstance(o, list):
        return [(NOISE[v] if isinstance(v, str) and v in NOISE else scrub(v)) for v in o]
    return o


C = scrub(C)
ads = C["ads"]
# Catalogue ads quote their unfilled headline "{{product.name}}" as an opening line; the picture opens with no words.
for o in [a for a in ads.values()] + [t for k in "AB" for scope in C["lean"][k].values() if isinstance(scope, dict)
                                       for t in scope.get("top", [])]:
    if isinstance(o, dict) and o.get("hook_text") == "{{product.name}}":
        o["hook_text"] = ""
# CaratLane's 18-years film: concepts.md names it after the name in its ad text; the page names it by what it shows.
C["idea_names"]["B"]["CL-c01"] = "18 years of moments, a Hinglish voice film"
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

# Words a minute: the metrics count song lyrics and noise as words (a silent CaratLane grid measures 537), and
# compute.py skips videos with no audio track. A video whose transcript is empty after the fixes above has no speech,
# so it counts as 0 words a minute; the others keep their measured value. Medians over distinct videos, as compute.py.
from statistics import median  # noqa: E402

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

C["meta"]["snapshot_note"] = ("GIVA's ads were read on 22 to 23 Nov, 25 Nov, 8 Dec and 10 Dec 2026, CaratLane's on 3 Dec "
                              "and 10 Dec; an ad read on an earlier day was not checked again unless a later view showed it.")
C["meta"]["days_note"] = ("counted to the day each ad was read: 23 Nov for GIVA's first 57, 26 Nov for 17, 8 to 9 Dec for 30 "
                          "and 10 Dec for its newest 10; 3 Dec for CaratLane's 2 catalogue ads and 10 Dec for its 8 videos.")
C["meta"]["order_note"] = ("GIVA's sample mixes the Library's default order, its relevancy order and, for 10 ads, impressions "
                           "lowest first; CaratLane's 8 videos come from its video view sorted by impressions, highest first.")
C["meta"]["order_method"] = ("The default and relevancy orders are the Library's own and are not documented, so neither is a "
                             "ranking by impressions or spend; GIVA's 10 ads from the lowest-impressions views are among its "
                             "least shown, and CaratLane's 8 videos are the most shown of the about 10 its video view reported.")
p.write_text(json.dumps(C, indent=1, ensure_ascii=False))
print("post_compute: GIVA first 30", C["meta"]["brands"]["A"]["top30_all"], "faces", C["breakdowns"]["face"])

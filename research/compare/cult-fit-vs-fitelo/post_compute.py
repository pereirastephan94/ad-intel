"""Pair-local fixes to comparison.json after compute.py, face_note.py and fix_meta.py (run by build.sh; no shared tool is changed).
Three defect classes found on the Mokobara and GIVA rebuilds (COMPARE_RUNBOOK.md step 6, RUBRIC.md line 17):
1. Unfilled catalogue placeholders. 19 ads (16 Cult.fit videos, 3 Fitelo) carry "{{product.name}}" as headline and
   "{{product.brand}}" (and "{{product.description}}" as link text) as ad text. The placeholders are dropped and the ad
   text panel shows "(catalogue placeholder, no text)". Opening lines already come from the ad's own first line.
2. A person's name beside a face. Fitelo's result ads print a customer's name on a caption, in ad text ("X achieved her
   fitness goals"), in a transcript or in a review card, and one Cult.fit film names a trainer. Nothing on screen ties a
   name to a face and the page never identifies anyone from a face, so every such name (and the idea titles and
   write-up lines built from them) is shown as [name]. Brand names, places and product names are left alone.
3. Machine text over silent or music-only films. Cult.fit's CF-c06 trek montage (two machine words that match nothing on
   screen) and Fitelo's films whose breakdown.md says song lyrics or noise (FT-c04 both cuts, FT-c08, FT-c09, FT-c11,
   FT-c14, FT-c22) have their transcript and frame lines blanked and count 0 words a minute. Two Fitelo films with a
   short spoken end (FT-c46, FT-c50) keep it but lose the machine's "Music" label.
Usage: python3 post_compute.py <comparison.json>"""
import json
import re
import sys
from collections import Counter
from pathlib import Path
from statistics import median

p = Path(sys.argv[1])
C = json.loads(p.read_text())
R = Path(__file__).resolve().parents[2]
ads = C["ads"]
PH = re.compile(r"\{\{product\.\w+\}\}")
NONE_TEXT = "(catalogue placeholder, no text)"

# 1. Placeholders
fixed_ph = 0
for k, a in ads.items():
    touched = False
    for f in ("headline", "body", "link_description"):
        if "{{" in (a.get(f) or ""):
            assert PH.fullmatch((a[f] or "").strip()), (k, f, a[f])
            a[f] = ""
            touched = True
    if touched:
        fixed_ph += 1
        if not (a["headline"] or "").strip() and not (a["body"] or "").strip():
            a["body"] = NONE_TEXT
assert fixed_ph == 19, fixed_ph

# 2. Names beside faces
NAME = re.compile(
    r"\b(?:Milind Soman|Amanpreet Kaur|Amanpreet|Harpreet Kaur|Harpet Kaur|Harpreet|Harpet|Gurmeet Kaur|Gurmeet|"
    r"Ankita Chaturvedi|Ankita|Rupam Singh|Rupam|Kajal Shrougi|Kajal|Neha Tiwari|Gaurav Sharma|Gaurav|Divya Singh|Divya|"
    r"Malika|Mallika|Nistha|Nishtha|Ummi|Vishal|Simran|Bhawana|Samarth|Dhruv|Satinder|Abir|Kanika|Sunita|Meera|Tekkal|"
    r"(?<=Meet )Bright|Rashi|Neha)\b", re.I)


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

# 3. Machine text without speech
SILENT = {"1402061601673758",  # CF-c06
          "1395245032722226", "1515868296878053", "1711522106539363", "992641457088867",  # FT-c04 x2, FT-c08, FT-c09
          "3379887592211321", "1453728330068962", "3900744233401468"}  # FT-c11, FT-c14, FT-c22
MUSIC = {"1701773944816007", "2318592032258221"}  # FT-c50, FT-c46: spoken end kept
LABEL = re.compile(r"\bMusic\b[\s,.]*")
for k, a in ads.items():
    if a.get("asset") in SILENT:
        a["transcript"] = ""
    elif a.get("asset") in MUSIC:
        a["transcript"] = LABEL.sub("", a["transcript"]).strip()
for side in "AB":
    for s in C["standouts"][side]:
        asset = ads[s["ad_id"]].get("asset")
        if asset in SILENT:
            first = True
            for f in s["frames"]:
                f["spoken"] = ""
                f["spoken_repeat"] = (not first) and f["t"] is not None and f["t"] <= 3
                first = False
        elif asset in MUSIC:
            for f in s["frames"]:
                f["spoken"] = LABEL.sub("", f["spoken"]).strip()
for side, b in (("A", "cult-fit"), ("B", "fitelo")):
    vids = {}
    for a in ads.values():
        if a["brand"] == side and a["medium"] == "video" and a.get("asset"):
            mp = R / b / "videos" / a["asset"] / "metrics.json"
            if not mp.exists():
                continue
            m = json.loads(mp.read_text())
            if m.get("has_audio", True):
                vids[a["asset"]] = (a["row"], 0 if a["asset"] in SILENT else m.get("words_per_min"))
    pc = C["pacing"][side]
    pc["all"]["wpm"] = median(v for _, v in vids.values())
    for r, d in pc["by_row"].items():
        d["wpm"] = median(v for row_, v in vids.values() if row_ == r)

blob = json.dumps(C, ensure_ascii=False)
assert not NAME.search(blob) and "{{" not in blob
p.write_text(json.dumps(C, indent=1, ensure_ascii=False))
print("post_compute: placeholders", fixed_ph, "wpm", C["pacing"]["A"]["all"]["wpm"], C["pacing"]["B"]["all"]["wpm"])

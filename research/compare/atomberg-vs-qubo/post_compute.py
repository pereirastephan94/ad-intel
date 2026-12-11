"""Pair-local fixes to comparison.json after compute.py and first_view.py (run by build.sh; no shared tool is changed).
Three defect classes found on the Mokobara and GIVA rebuilds (COMPARE_RUNBOOK.md step 6, RUBRIC.md line 17):
1. Unfilled catalogue placeholders. 30 ads (17 Atomberg, 13 Qubo; 11 Dec refresh) carry "{{product.name}}" as headline,
   "{{product.brand}}" as ad text and/or "{{product.description}}" as link text; 15 Atomberg catalogue cards carry nothing else.
   A placeholder is dropped; an ad left with no text at all shows "(catalogue placeholder, no text)" in its ad text panel.
   Opening lines come from the words on the image or the ad's own first line (hook_text); two Atomberg fan feed ads
   (AT-c62, AT-c77) had "{{product.name}}" as hook_text, which becomes the first line of their ad text.
4. (11 Dec) A reviewer's handle printed beside a small photo inside one Atomberg card (AT-c70, 1098587432759678): the page
   shows a copy with that header blurred (redacted/1098587432759678.jpg in this folder), so no name sits beside a face.
2. A person's name beside a face. Six Qubo air-purifier ads print a tech expert's name in their ad text, which tagged them
   face "celebrity_named"; nothing on screen ties that name to the face shown and the page never identifies a person from
   a face, so they are set to "actor_model" and the name is shown as [name] everywhere. Two spoken first names (a skit's
   friend, a Hinglish line addressing "Kishore ji"), a jar's name spoken as if a person's, and two names machine text
   invents inside noise are shown as [name] too.
3. Machine text over silent or music-only films. Atomberg's AT-c16 film (one machine word, "theme", 24 s) and its music-bed
   Diwali cut of AT-c36, and Qubo's QB-c13 and QB-c14 (breakdown.md: "No intelligible speech", machine text is noise) and the
   QB-c05 clip (machine line contradicts the picture) have their transcript and frame lines blanked, and count 0 words a
   minute. Two Atomberg mixer films whose speech is unreadable (AT-c21, AT-c22; breakdown.md "No usable script") lose their
   transcript and bracketed opening line too, and the opening line becomes the first line of the ad text; their measured
   words a minute stay.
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


def first_line(text):
    line = (text or "").strip().split("\n")[0].strip()
    if len(line) > 110:
        m = re.match(r"(.{20,110}?[.!?])(\s|$)", line)
        line = m.group(1) if m else line[:107].rsplit(" ", 1)[0] + "..."
    return line


# 1. Placeholders
fixed_ph = 0
for k, a in ads.items():
    touched = False
    for f in ("headline", "body", "link_description"):
        if "{{" in (a.get(f) or ""):
            a.setdefault("unfilled", []).append(f)  # kept so the plan's count of unfilled lock ads still reads from the data
            assert PH.fullmatch((a[f] or "").strip()), (k, f, a[f])
            a[f] = ""
            touched = True
    if touched:
        fixed_ph += 1
        if not (a["headline"] or "").strip() and not (a["body"] or "").strip():
            a["body"] = NONE_TEXT
assert fixed_ph == 30, fixed_ph
for k, a in ads.items():
    if "{{" in (a.get("hook_text") or ""):
        assert k in ("1155894097412500", "1700453278334466"), k
        a["hook_text"] = first_line(a["body"])

# 4. Name beside a face inside a card
assert ads["1098587432759678"]["still"] == "images/1098587432759678.jpg"
assert (Path(__file__).resolve().parent / "redacted" / "1098587432759678.jpg").exists()
ads["1098587432759678"]["still"] = "../compare/atomberg-vs-qubo/redacted/1098587432759678.jpg"

# 2. Names beside faces
named = [k for k, a in ads.items() if a["tags"].get("face") == "celebrity_named"]
assert len(named) == 6 and {ads[k]["tags"]["concept_id"] for k in named} == {"QB-c27"}, named
for k in named:
    ads[k]["tags"]["face"] = "actor_model"
for side in "AB":
    C["breakdowns"]["face"][side] = dict(Counter(a["tags"].get("face") for a in ads.values()
                                                 if a["brand"] == side and a["tags"].get("face")).most_common())
NAME = re.compile(r"Rajiv Makhni|\bKishore ji\b|\bRohan\b|(?<=door )Anna\b|\bRasika\b|\bKristin\b|\bMoses\b|\bPayal\b", re.I)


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
SILENT = {"1319508746204797", "905488495942553", "1323906797467619", "1579443713377183", "1526726438372330"}
UNREADABLE = {"1675193090238607", "4557774807878977"}
for k, a in ads.items():
    if a.get("asset") in SILENT | UNREADABLE:
        a["transcript"] = ""
    h = (a.get("hook_text") or "").strip()
    if a.get("asset") in UNREADABLE | {"1319508746204797"} and (h.startswith(("[unintelligible", "unclear (")) or h == "theme"):
        a["hook_text"] = first_line(a["body"]) or a["headline"]
for side in "AB":
    for s in C["standouts"][side]:
        if ads[s["ad_id"]].get("asset") in SILENT | UNREADABLE:
            first = True
            for f in s["frames"]:
                f["spoken"] = ""
                f["spoken_repeat"] = (not first) and f["t"] is not None and f["t"] <= 3
                first = False
for side, b in (("A", "atomberg"), ("B", "qubo")):
    vids = {}
    for a in ads.values():
        if a["brand"] == side and a["medium"] == "video" and a.get("asset"):
            m = json.loads((R / b / "videos" / a["asset"] / "metrics.json").read_text())
            if m.get("has_audio", True):
                vids[a["asset"]] = (a["row"], 0 if a["asset"] in SILENT else m.get("words_per_min"))
    pc = C["pacing"][side]
    pc["all"]["wpm"] = median(v for _, v in vids.values())
    for r, d in pc["by_row"].items():
        d["wpm"] = median(v for row_, v in vids.values() if row_ == r)

left = [m.group(0) for m in NAME.finditer(json.dumps(C, ensure_ascii=False))]
assert not left, left
assert "{{" not in json.dumps(C, ensure_ascii=False)
p.write_text(json.dumps(C, indent=1, ensure_ascii=False))
print("post_compute: placeholders", fixed_ph, "named-face ads", len(named), "wpm", C["pacing"]["A"]["all"]["wpm"], C["pacing"]["B"]["all"]["wpm"])

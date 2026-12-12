"""Pair-local fixes to comparison.json after compute.py (run by build.sh; no shared tool is changed).
Rebuild of 12 Dec 2026: SSB 60 ads (30 read 20 Nov from its all-ads view in the default order, 30 read 12 Dec from its
video-only view in the relevance order), Mesa 249 (read 18 and 19 Nov, unchanged). Fixes the other pairs' rebuilds
found, ported here (COMPARE_RUNBOOK.md step 6):
1. Recent ads. compute.py counts "launched in the last 30 days" against one snapshot date (12 Dec), but SSB's first 30
   and all of Mesa's ads were read on 18 to 20 Nov. An ad is recent here when it had run 30 days or fewer on the day it
   was read (its days live).
2. Scripts in Roman script, from the hand-checked readings. Each video ad's script and each standout frame line is
   taken from the timed reading in its breakdown.md ("Script (verbatim)"), not from the machine transcript (which heard
   "50 lakh copies" for the caption's "50 lakh rupees" and drifted into Devanagari on the Hinglish film). Mesa videos
   whose breakdown has no timed table keep their English machine transcript (checked: Latin script only). Note cells
   are never shown as script: end-card and no-speech rows are dropped, a summarised middle becomes
   "[middle of the film summarised in the write-up, not quoted]", a garbled line becomes "[speech not recovered]".
3. Silent film. SSB-c22 (2680567339104781) has no speech; its "reading" is the on-screen caption, so its script and
   words a minute are blank (the caption stays as the opening line, the words a viewer reads).
4. The hand-built Hinglish script. SSB-c16 (1469731695268560): the machine passes are garbled and the second drifts
   into Devanagari, so the breakdown's reading was built by hand with [?] on every line after 4 s it is unsure of. Its
   script opens with a note saying so.
5. Doubtful readings. A script holding [?] opens with "(Doubtful reading: ...)", an opening line or frame line holding
   one is shown as "(doubtful) ...".
6. Names beside faces. Names in Mesa ad texts (graduates beside their photos, a co-founder beside his) and in
   transcripts (a public figure named in a Mesa film and misheard) show as [name]; stills that print a name beside a face point at blurred copies (make_redacted.py).
7. Words a minute and method lines for two read dates and two Library orders.
8. Face tags. Seven tags say "celebrity_named" (SSB-c04's 4 ads, from a caption naming the quoted man; 3 Mesa ads),
   which the page would print as "named celebrity": a name on screen or in the text does not identify a face. They are
   shown as "presenter" here, and the face counts are recomputed.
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
DIRS = {"A": R / "scaler-school-of-business", "B": R / "mesa"}
raw = {k: json.loads((DIRS[k] / "ads.json").read_text()) for k in "AB"}
ads = C["ads"]
SILENT = {"2680567339104781"}
HAND = "1469731695268560"


def read_on(k, l):
    a = raw[k][l]
    return dt.date.fromisoformat(a["start_date"]) + dt.timedelta(days=int(a["days_running"]))


# 1. Recent ads by days live on the day read
reads = Counter((k, read_on(k, l).isoformat()) for k in "AB" for l in raw[k])
assert reads == {("A", "2026-11-20"): 30, ("A", "2026-12-12"): 30, ("B", "2026-11-19"): reads[("B", "2026-11-19")],
                 ("B", "2026-11-20"): reads[("B", "2026-11-20")]}, reads
for k in "AB":
    recent = [l for l, a in ads.items() if a["brand"] == k and int(raw[k][l]["days_running"]) <= C["meta"]["thresholds"]["now_days"]]
    recent.sort(key=lambda l: ads[l]["start_date"], reverse=True)
    C["now"][k] = {"n": len(recent), "ad_ids": recent, "by_row": dict(Counter(ads[l]["row"] or "unclear" for l in recent))}
assert C["now"]["A"]["n"] == 60, C["now"]["A"]["n"]

# 2 to 4. Readings
TIME = re.compile(r"^\s*(\d+(?:\.\d+)?)\s*-\s*(\d+(?:\.\d+)?)\s*s?\s*$")
DROP = re.compile(r"^\s*(?:no speech|end card|silent end card|intro montage)", re.I)
MIDDLE = "[middle of the film summarised in the write-up, not quoted]"
LOST = "[speech not recovered]"


def clean(txt):
    if DROP.match(txt):
        return None
    if re.match(r"\s*\(middle", txt, re.I):
        return MIDDLE
    if re.search(r"\[garbled", txt, re.I):
        return LOST
    txt = re.sub(r"\s*\[caption\]", "", txt, flags=re.I)
    txt = re.sub(r"\s*End card(?:, (?:near )?silent)?\.?\s*$", "", txt, flags=re.I)
    txt = txt.replace('"', "").strip()
    return txt or None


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
            if txt and rows and txt == LOST and rows[-1][2] == LOST:
                rows[-1] = (rows[-1][0], float(t.group(2)), txt)
            elif txt:
                rows.append((float(t.group(1)), float(t.group(2)), txt))
    return rows


NONLATIN = re.compile(r"[؀-ۿऀ-ॿ]")
HAND_NOTE = ("(Script rebuilt by hand from the captions and two machine passes, both garbled; [?] marks every line the "
             "reading is unsure of, and speech is partly lost between 28 and 65 s.) ")
read_cache = {}
from_reading = {"A": set(), "B": set()}
for l, a in ads.items():
    if a["medium"] != "video" or not a.get("asset"):
        continue
    if a["asset"] in SILENT:
        a["transcript"] = ""
        read_cache[a["asset"]] = []
        continue
    rows = read_cache.setdefault(a["asset"], reading(DIRS[a["brand"]] / "videos" / a["asset"]))
    if len(rows) >= 3:
        a["transcript"] = " ".join(r[2] for r in rows)
        from_reading[a["brand"]].add(a["asset"])
    else:
        assert a["brand"] == "B", a["asset"]
    assert not NONLATIN.search(a["transcript"] or ""), a["asset"]
    if a["asset"] == HAND:
        a["transcript"] = HAND_NOTE + a["transcript"]
assert len(from_reading["A"]) == 27, len(from_reading["A"])
for side in "AB":
    for s in C["standouts"][side]:
        a = ads[s["ad_id"]]
        rows = read_cache.get(a["asset"])
        if not rows:
            continue
        first_line = None
        prev = None
        for i, f in enumerate(s["frames"]):
            t = f.get("t")
            hit = [r[2] for r in rows if t is not None and r[0] <= t < r[1] + 0.05]
            f["spoken"] = hit[0] if hit else ""
            if i == 0:
                first_line = f["spoken"]
            f["spoken_repeat"] = i > 0 and t is not None and t <= 3 and f["spoken"] == first_line
            if i > 0 and not f["spoken_repeat"] and f["spoken"] == prev:
                f["spoken"] = ""
            prev = hit[0] if hit else ""
        assert not any(NONLATIN.search(f["spoken"]) for f in s["frames"])

# 5. Doubtful readings
DOUBT = "(Doubtful reading: [?] marks a word that could not be made out.) "
doubtful = 0
for l, a in ads.items():
    t = a.get("transcript") or ""
    if "[?]" in t and DOUBT not in t:
        if not t.startswith(HAND_NOTE):  # the hand-built script's own note already says what [?] means
            a["transcript"] = DOUBT + t
        doubtful += 1
    if a["medium"] == "video" and a.get("asset") in read_cache and read_cache[a["asset"]]:
        r0 = read_cache[a["asset"]][0][2]
        if "[?]" in r0 and "[?]" not in (a.get("hook_text") or ""):
            a["hook_text"] = r0
    h = a.get("hook_text") or ""
    if "[?]" in h and not h.startswith("(doubtful)"):
        a["hook_text"] = "(doubtful) " + h
for side in "AB":
    for s in C["standouts"][side]:
        for f in s["frames"]:
            if "[?]" in (f.get("spoken") or "") and not f["spoken"].startswith("(doubtful)"):
                f["spoken"] = "(doubtful) " + f["spoken"]

# 6. Names beside faces
NAME = re.compile(r"Varun Limaye|\bLimaye\b|\bVarun\b|\bSadhvi\b|\bNidhish\b|\bHarshal\b|\bAnkit Agarwal\b|\bAnupam Mittal\b|"
                  r"\bStephan Pereira\b|\bNikhil Kama(?:th|r)\b|\bDhriti\b|\bApoorva\b|\bAmisha\b|\bOm(?= built)")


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
left = [m.group(0) for m in NAME.finditer(json.dumps({k: v for k, v in C.items() if k != "meta"}, ensure_ascii=False))
        if True]
left = [x for x in left if x]
RED = HERE / "redacted"
REL = "../compare/scaler-school-of-business-vs-mesa/redacted/"


def red_name(side, still):
    parts = still.split("/")
    base = parts[-1] if parts[0] == "images" else f"{parts[1]}_{parts[2]}"
    return ("ssb_" if side == "A" else "mesa_") + base


swapped = 0
for l, a in ads.items():
    n = red_name(a["brand"], a["still"])
    if (RED / n).exists():
        a["still"] = REL + n
        swapped += 1
for side in "AB":
    for s in C["standouts"][side]:
        for f in s["frames"]:
            n = red_name(side, f["still"])
            if (RED / n).exists():
                f["still"] = REL + n
                swapped += 1
C["meta"]["redacted"] = swapped

# 7. Words a minute without the silent film; method lines
for side in "AB":
    vids = {}
    for a in ads.values():
        if a["brand"] == side and a["medium"] == "video" and a.get("asset") and a["asset"] not in SILENT:
            m = json.loads((DIRS[side] / "videos" / a["asset"] / "metrics.json").read_text())
            vids[a["asset"]] = (a["row"], m.get("words_per_min"))
    pc = C["pacing"][side]
    pc["all"]["wpm"] = round(median(v for _, v in vids.values() if v is not None))
    for r, dd in pc["by_row"].items():
        ws = [v for row_, v in vids.values() if row_ == r and v is not None]
        dd["wpm"] = round(median(ws)) if ws else None
m = C["meta"]
m["days_note"] = ("counted to the day each ad was read: 20 Nov 2026 for SSB's first 30 ads and all of Mesa's (read 18 and 19 "
                  "Nov), 12 Dec 2026 for SSB's 30 ads started 5 to 10 Dec. Whether SSB's November ads still run on 12 Dec "
                  "is not known: the December view did not show them.")
m["snapshot_note"] = ("SSB's ads were read on 19 and 20 Nov and on 12 Dec 2026, Mesa's on 18 and 19 Nov 2026 only; the 30-day "
                      "window for recent ads is counted from each ad's own read day. Scripts come from readings checked by "
                      "hand against the captions; [?] marks a word that could not be made out, and a script or opening line "
                      "holding one is labelled doubtful. SSB's Hinglish film 1469731695268560 has a script rebuilt by hand "
                      "(said above its script), and its silent caption film 2680567339104781 has no script.")
m["order_note"] = ("SSB's November ads come from its all-ads view in the Library's default order (20 Nov), its December ads "
                   "from its video-only view in the relevance order (12 Dec); Mesa's from many views on 18 and 19 Nov, some "
                   "sorted by impressions. None of these orders ranks results.")
m["order_method"] = ("SSB's 60 ads come from two Library orders on two days (default order on 20 Nov, relevance order on 12 "
                     "Dec), Mesa's 249 from many views and orders on 18 and 19 Nov; the page never ranks by impressions.")
m["doubtful_scripts"] = doubtful
# 8. Face tags
moved = 0
for a in ads.values():
    if a["tags"].get("face") == "celebrity_named":
        a["tags"]["face"] = "presenter"
        moved += 1
assert moved == 7, moved
for k in "AB":
    C["breakdowns"]["face"][k] = dict(Counter(a["tags"].get("face") for a in ads.values() if a["brand"] == k and a["tags"].get("face")).most_common())
assert not NONLATIN.search(json.dumps(C, ensure_ascii=False)), "non-Latin script left"
dump = json.dumps(C, ensure_ascii=False)
assert "{{product." not in dump
p.write_text(json.dumps(C, indent=1, ensure_ascii=False))
print("post_compute: now", C["now"]["A"]["n"], C["now"]["B"]["n"], "doubtful", doubtful, "redacted swaps", swapped,
      "wpm", C["pacing"]["A"]["all"]["wpm"], C["pacing"]["B"]["all"]["wpm"], "names left", left[:5])

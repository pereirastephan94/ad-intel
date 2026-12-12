"""Pair-local fixes to comparison.json after compute.py (run by build.sh; no shared tool is changed).
1. Mokobara's ads.json records one "all" rank per ad, but two all-ads views fed it: the default order on 22 Nov
   (ranks 1 to 30) and the impressions-sorted view on 8 Dec (28 new ads plus the grey catalogue card, whose
   image-only ad took rank 1 there, and the 24k travel wallet film, which kept its 22 Nov rank). compute.py sorts the
   ranks together, so its top 30 line mixes both views. Here it is set from the 22 Nov default view only, which is
   what build.py's wording ("first 30 in the Library's all-ads view") says.
2. compute.py counts "launched in the last 30 days" against one snapshot date, but the ads were pulled on several dates
   (22 to 23 Nov, 8, 10 and 11 Dec). Here an ad is recent when it had run 30 days or fewer on the day it was pulled
   (its days_running), so the first 30 or 31 of each brand are read as of 23 Nov, Mokobara's 28 as of 8 Dec,
   DailyObjects' 30 (relevancy-sorted video view) as of 10 Dec, and Mokobara's 8 new videos and 8 new image ads (a meme
   view sorted by impressions) and DailyObjects' 7 image ads as of 11 Dec.
3. DailyObjects' artist film (DO-c16) is tagged face "celebrity_named" because its ad text names the artist it is about;
   nothing on the page should call him a celebrity, so the face is set to "presenter" (one person speaking on camera)
   in comparison.json only, as research/compare/cult-fit-vs-fitelo/face_note.py does for its pair.
Usage: python3 post_compute.py <comparison.json>"""
import datetime as dt
import json
import sys
from collections import Counter
from pathlib import Path

p = Path(sys.argv[1])
C = json.loads(p.read_text())
R = Path(__file__).resolve().parents[2]
raw = json.loads((R / "mokobara" / "ads.json").read_text())


def pulled(a):
    return (dt.date.fromisoformat(a["start_date"]) + dt.timedelta(days=a["days_running"])).isoformat()


default_view = [l for l, a in raw.items() if pulled(a) <= "2026-11-23" and "image" not in (a.get("sample_views") or {})]
assert len(default_view) == 30 and sorted(raw[l]["sample_views"]["all"] for l in default_view) == list(range(1, 31))
new = [l for l, a in raw.items() if pulled(a) == "2026-12-08"]
assert len(new) == 28
assert sum(1 for a in raw.values() if pulled(a) == "2026-12-11") == 16  # 8 videos (video view) and 8 image ads (meme view)
assert sorted(l for l, a in raw.items() if pulled(a) == "2026-12-12") == sorted(["1200485455880553", "1716421936804832", "1574504888020246", "4715405065356664"])  # 12 Dec: 4 Jeanius cards (keyword view)
ads = C["ads"]
C["meta"]["brands"]["A"]["top30_all"] = {
    "video": sum(1 for l in default_view if ads[l]["medium"] == "video"),
    "image": sum(1 for l in default_view if ads[l]["medium"] == "image"), "n": 30}
for k in ("A", "B"):
    recent = [l for l, a in ads.items() if a["brand"] == k and a["days"] is not None and int(a["days"]) <= C["meta"]["thresholds"]["now_days"]]
    recent.sort(key=lambda l: ads[l]["start_date"], reverse=True)
    C["now"][k] = {"n": len(recent), "ad_ids": recent, "by_row": dict(Counter(ads[l]["row"] or "unclear" for l in recent))}
art = [l for l, a in ads.items() if a["brand"] == "B" and a["tags"].get("face") == "celebrity_named"]
assert [ads[l]["tags"]["concept_id"] for l in art] == ["DO-c16"]
for l in art:
    ads[l]["tags"]["face"] = "presenter"
C["breakdowns"]["face"]["B"] = dict(Counter(a["tags"].get("face") for a in ads.values() if a["brand"] == "B" and a["tags"].get("face")).most_common())
# 4. Opening lines. Mokobara's catalogue image ad MK-c11 and DailyObjects' two briefcase catalogue cards (DO-c59, DO-c64)
#    carry the unfilled template headline "{{product.name}}" as their hook, which build.py prints in quotation marks as an opening line. Its hook becomes the first line of its own ad
#    text, the first words a viewer reads above the picture (as research/compare/giva-vs-caratlane/post_compute.py does).
#    The headline and body are left as they are so the collapsed Ad text panel still shows the literal ad text.
for a in ads.values():
    if (a.get("hook_text") or "").strip() == "{{product.name}}":
        line = (a.get("body") or "").strip().split("\n")[0].strip()
        assert line and "{{" not in line
        a["hook_text"] = line
assert not any("{{" in (a.get("hook_text") or "") for a in ads.values())
# 5. Machine text over music (as research/compare/giva-vs-caratlane/post_compute.py does). Silent films carry machine
#    transcripts of their music ("What exactly did we have today?" on the Taiga pack-up, an invented Hinglish ad on the
#    Array film). DailyObjects' silent ads are the concepts.md "Silent films" list; Mokobara's are the 21 of its 30
#    video assets with no voice (concepts.md "Language"; a voice is 20 or more transcript words). Their transcripts and
#    standout frame lines are blanked, and words a minute counts 0 for them.
import re
from statistics import median
cm = (R / "dailyobjects" / "concepts.md").read_text()
sil_line = next(x for x in cm.splitlines() if x.startswith("- **Silent films**"))
SILENT_B = {f"DO-{c}" for c in re.findall(r"c\d\d", sil_line.split("c43 has")[0])}
silent = {k for k, a in ads.items() if a["brand"] == "B" and a["tags"].get("concept_id") in SILENT_B}
# 11 Dec (83 ads): concepts.md 'Added on 11 Dec' lists 8 more videos with no speech (two carry a sung pop track the
# machine read as lyrics, one a single garbled word in Chinese script), so 40 of DailyObjects' 74 video ads are silent.
new_line = next(x for x in cm.splitlines() if x.startswith("- **Silent or music-only**"))
SILENT_NEW = {f"DO-{c}" for c in re.findall(r"c\d\d", new_line.split("have no speech")[1].split(";")[0])}
assert len(SILENT_NEW) == 8, SILENT_NEW
assert len(silent) == 32, len(silent)
silent |= {k for k, a in ads.items() if a["brand"] == "B" and a["tags"].get("concept_id") in SILENT_NEW}
assert len(silent) == 40, len(silent)
spoke_a = {a["asset"] for a in ads.values() if a["brand"] == "A" and a["medium"] == "video" and len((a.get("transcript") or "").split()) >= 20}
vid_a = {a["asset"] for a in ads.values() if a["brand"] == "A" and a["medium"] == "video"}
assert (len(vid_a), len(spoke_a)) == (30, 9)
silent |= {k for k, a in ads.items() if a["brand"] == "A" and a["medium"] == "video" and a["asset"] not in spoke_a}
for k in silent:
    ads[k]["transcript"] = ""
for side in "AB":
    for st in C["standouts"][side]:
        if st["ad_id"] in silent:
            first = True
            for f in st["frames"]:
                f["spoken"] = ""
                f["spoken_repeat"] = (not first) and f["t"] <= 3
                first = False
for side, b in (("A", "mokobara"), ("B", "dailyobjects")):
    vids = {}
    for k, a in ads.items():
        if a["brand"] == side and a["medium"] == "video" and a.get("asset"):
            m = json.loads((R / b / "videos" / a["asset"] / "metrics.json").read_text())
            vids[a["asset"]] = (a["row"], 0 if not (a.get("transcript") or "").strip() else (m.get("words_per_min") or 0))
    pc = C["pacing"][side]
    pc["all"]["wpm"] = round(median(v for _, v in vids.values()), 1)
    for r, d in pc["by_row"].items():
        d["wpm"] = round(median(v for row_, v in vids.values() if row_ == r), 1)

# 7. Roman-script readings (Stable Money vs Wint Wealth rebuild, COMPARE_RUNBOOK.md step 6). Six video ads' machine
#    transcripts mix Devanagari, Urdu or Japanese script with Roman text (Mokobara's 24k shoot riff; DailyObjects' Loop test
#    and its re-list, a Stack review, the artist film and the cat-shrine gift scene), and the appendix printed them as the
#    ad's script. Each is replaced by the timed reading in its breakdown.md "Script (verbatim)" table (column 2), with
#    write-up notes in brackets or parentheses dropped ([?] kept) and unrecovered lines left out.
NONLATIN = re.compile(r"[\u0600-\u06ff\u0900-\u097f\u3040-\u30ff\u4e00-\u9fff]")
TIME = re.compile(r"^\s*(about\s+)?\d+(\.\d+)?(\s*-\s*\d+(\.\d+)?)?\s*s?\s*$")


def clean(t):
    t = re.sub(r"\((?:caption|captions|japanese|hindi|english caption|machine text)[^()]*\)", "", t, flags=re.I)
    t = re.sub(r"\[(?!\?\]|name\])[^\]]*\]", "", t)
    t = re.sub(r"^\s*caption only:\s*", "", t, flags=re.I)
    t = t.replace('"', "").replace(" / ", " ")
    return re.sub(r"\s{2,}", " ", t).strip(" ;")


# 11 Dec (83 ads): the six new English videos with a voice (DO-c70, c71, c72, c75, c77, c78) also take their breakdown's
# reading, which the write-up checked against the burned-in captions; the machine text misheard the product and brand
# ("No-Dego System by Daisy Objects", "RIP Stop Metal", "the TV that daily objects loft") and the Node creator's name.
READ_NEW = {"DO-c70", "DO-c71", "DO-c72", "DO-c75", "DO-c77", "DO-c78"}
romanised = 0
for k, a in ads.items():
    if a["medium"] != "video" or not (NONLATIN.search(a.get("transcript") or "") or a["tags"].get("concept_id") in READ_NEW):
        continue
    bd = (R / ("mokobara" if a["brand"] == "A" else "dailyobjects") / "videos" / a["asset"] / "breakdown.md").read_text()
    sec = re.search(r"^## Script[^\n]*\n(.*?)(?=^## )", bd, re.S | re.M).group(1)
    lines = []
    for row in sec.splitlines():
        cells = [c.strip() for c in row.strip().strip("|").split("|")] if row.startswith("|") else []
        if len(cells) >= 2 and TIME.match(cells[0]) and not cells[1].lower().startswith("not recovered"):
            line = clean(cells[1])
            if line:
                lines.append(line)
    assert len(lines) >= 3, k
    a["transcript"] = " ".join(lines)
    assert not NONLATIN.search(a["transcript"]), k
    romanised += 1
# 11 Dec (83 ads): the Hinglish Link Steel film (DO-c67) is the seventh non-Latin one (13 with the six above). Its machine text turned to Devanagari from 28 s and
# the write-up romanised that half by hand, marking every such line [?]. The page keeps each [?] and says so first, so
# the half reads as doubtful, not as clean script (brief of the 83-ad rebuild).
assert romanised == 13, romanised
c67 = next(k for k, a in ads.items() if a["tags"].get("concept_id") == "DO-c67")
assert ads[c67]["transcript"].count("[?]") >= 10, ads[c67]["transcript"].count("[?]")
ads[c67]["transcript"] = ("(Doubtful reading: from 28 s the machine text came back in another script and was romanised by hand; "
                          "every line marked [?] is uncertain.) " + ads[c67]["transcript"])
assert not any(NONLATIN.search(a.get("transcript") or "") or NONLATIN.search(a.get("hook_text") or "") for a in ads.values())

# 6. Names beside faces. DailyObjects' artist-collection ads name the artists in their ad text, handles and product
#    lines, two films show an artist on screen, a transcript mishears one name, and a creator's discount code carries a
#    first name. The page never identifies a person from a face, so every such name is shown as [name] in the texts the
#    page prints (link URLs are left as they are, so the links still open).
NAME = re.compile(r"@painterkafeelartist|Kafeel Ahmed Ansari|\bKafeel\b|\bKaffir\b|Amrit Pal Singh|Amrit Pal|Amrit Bal|"
                  r"\bAmrit\b|Amit Balsing|\bBalsing\b|Hey Mady!?|@yashpradhan|Yash Pradhan|@mechibaz|(?<=DOX)NABEEL|\bkaito\b|\brashi\b|\bManvi\b|\bMadly\b", re.I)  # last two: the Node creator's captioned first name and its machine mishearing (DO-c70)


def unname(o, key=""):
    if isinstance(o, dict):
        return {k: unname(v, k) for k, v in o.items()}
    if isinstance(o, list):
        return [unname(v, key) for v in o]
    if isinstance(o, str) and not o.startswith("http") and "url" not in key and key not in ("link", "still", "thumb"):
        return NAME.sub("[name]", o)
    return o


C = unname(C)
ads = C["ads"]
left = [m.group(0) for a in ads.values() for f in ("body", "headline", "hook_text", "transcript", "link_description")
        for m in [NAME.search(a.get(f) or "")] if m]
assert not left, left
# 8. Stills that print a name beside a face (11 Dec, 83 ads): make_redacted.py writes blurred copies to redacted/ in this
#    folder; every ad still and standout frame that uses one of those stills is pointed at the copy (the builder reads
#    stills relative to the brand folder). The Hinglish Link Steel opening line keeps the [?] its write-up gives it.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_redacted import BOX, out_name  # noqa: E402
red = 0
for still in BOX:
    assert (Path(__file__).resolve().parent / "redacted" / out_name(still)).exists(), still
    new = "../compare/mokobara-vs-dailyobjects/redacted/" + out_name(still)
    for a in ads.values():
        if a["brand"] == "B" and a.get("still") == still:
            a["still"] = new
            red += 1
    for st in C["standouts"]["B"]:
        for f in st["frames"]:
            if f.get("still") == still:
                f["still"] = new
                red += 1
assert red >= 1, red
if not ads[c67]["hook_text"].endswith("[?]"):
    ads[c67]["hook_text"] += " [?]"
p.write_text(json.dumps(C, indent=1, ensure_ascii=False))
print("post_compute: redacted", red, "A top30", C["meta"]["brands"]["A"]["top30_all"], "now", C["now"]["A"]["n"], C["now"]["B"]["n"])

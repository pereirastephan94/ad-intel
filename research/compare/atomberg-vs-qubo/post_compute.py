"""Pair-local fixes to comparison.json after compute.py and first_view.py (run by build.sh; no shared tool is changed).
Three defect classes found on the Mokobara and GIVA rebuilds (COMPARE_RUNBOOK.md step 6, RUBRIC.md line 17):
1. Unfilled catalogue placeholders. 30 ads (17 Atomberg, 13 Qubo; 11 Dec refresh) carry "{{product.name}}" as headline,
   "{{product.brand}}" as ad text and/or "{{product.description}}" as link text; 15 Atomberg catalogue cards carry nothing else.
   A placeholder is dropped; an ad left with no text at all shows "(catalogue placeholder, no text)" in its ad text panel.
   Opening lines come from the words on the image or the ad's own first line (hook_text); two Atomberg fan feed ads
   (AT-c62, AT-c77) had "{{product.name}}" as hook_text, which becomes the first line of their ad text.
4. (11 Dec) A reviewer's handle printed beside a small photo inside one Atomberg card (AT-c70, 1098587432759678): the page
   shows a copy with that header blurred (redacted/1098587432759678.jpg in this folder), so no name sits beside a face.
2. A person's name beside a face. Seven Qubo air-purifier ads (six until the 72-ad pull added a seventh on the same video) print a tech expert's name in their ad text, which tagged them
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
5. (72-ad rebuild, 11 Dec) Roman-script readings, as on the Stable Money and Cult.fit rebuilds (COMPARE_RUNBOOK.md step 6).
   16 Qubo and 47 Atomberg video assets' machine transcripts mix Devanagari or Urdu script with Roman text, and the 60-ad
   page printed them as scripts. Each video ad's script and each standout frame line now comes from the timed
   Roman-script reading in its breakdown.md ("Script (verbatim)"); [?] marks a word the reading is unsure of; write-up
   notes in brackets or parentheses are dropped. Silent and unreadable films (step 3) stay blank. Runs before step 2, so
   names in the readings become [name] too.
7. (128-ad rebuild, 12 Dec evening) Speech the machine could not read: AT-c88 and AT-c90 show "(No script: ...)", never
   machine text, and open on their ad text's first line; AT-c82 and AT-c86 are scripted from burned-in English captions and
   AT-c83 in part, each labelled before the first line; all five are left out of the words a minute medians.
9. (95-ad Qubo pull, 13 Dec) Three Qubo videos first read 13 Dec have no video file (the host was blocked), so no
   metrics.json: they are left out of every timing median (NOT_MEASURED). The Puro Max car film's speech was lost and its
   machine text is noise in four scripts: its script is its burned-in captions, labelled, and it opens on its headline.
   A reading cell "[garbled]" becomes "..." (a whole garbled cell is dropped), never "garbled [?]", which the 128-ad page
   printed twice from Atomberg readings.
6. (114-ad rebuild, 12 Dec) Doubtful readings: scripts, opening lines and standout frame lines holding [?] are labelled
   doubtful, as on the Stable Money vs Wint Wealth rebuild; the method says what [?] means.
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
assert fixed_ph == 32, fixed_ph  # 32 since the 114-ad pull: two new Atomberg catalogue cards (c58 twin, a c79 juice card)
for k, a in ads.items():
    if "{{" in (a.get("hook_text") or ""):
        assert k in ("1155894097412500", "1700453278334466"), k
        a["hook_text"] = first_line(a["body"])

# 4. Name beside a face inside a card
assert ads["1098587432759678"]["still"] == "images/1098587432759678.jpg"
assert (Path(__file__).resolve().parent / "redacted" / "1098587432759678.jpg").exists()
ads["1098587432759678"]["still"] = "../compare/atomberg-vs-qubo/redacted/1098587432759678.jpg"
# (128-ad pull) A channel handle watermarked beside a man's face in the Telugu Intellon film's still (make_redacted.py)
assert ads["2183846322173122"]["still"] == "videos/969111965558719/still02_1s.jpg"
assert (Path(__file__).resolve().parent / "redacted" / "969111965558719_still02_1s.jpg").exists()
ads["2183846322173122"]["still"] = "../compare/atomberg-vs-qubo/redacted/969111965558719_still02_1s.jpg"

# 5. Roman-script readings from breakdown.md (before the name pass)
TIME = re.compile(r"^\s*(\d+(?:\.\d+)?)\s*-\s*(\d+(?:\.\d+)?)\s*s?\s*$")
NONLATIN = re.compile(r"[\u0600-\u06ff\u0900-\u0dff]")
DIRS = {"A": R / "atomberg", "B": R / "qubo"}
SILENT = {"1319508746204797", "905488495942553", "1323906797467619", "1579443713377183", "1526726438372330",
          "1434575702182418", "1460594576049356", "793609329730468"}  # QB-c25, QB-c26, QB-c18: text over road clips or a card, no voice
UNREADABLE = {"1675193090238607", "4557774807878977", "29404366079252584",  # AT-c24 Tamil cut: "No full script" in breakdown.md
              "4182735358692262", "969111965558719"}  # 128-ad pull: AT-c88 (Malayalam) and AT-c90 (Telugu), "Speech lost", no script
# 128-ad pull: speech the machine could not read, scripted from the burned-in English captions (AT-c82 Tamil voice, AT-c86
# Malayalam), and the Hindi skit AT-c83 recovered only in part. Their scripts say so before the first line.
CAPTIONED = {"1629033565256962": "(From the burned-in English captions; the Tamil speech could not be read.) ",
             "2915953265436745": "(From the burned-in English captions; the Malayalam speech could not be read.) "}
PARTIAL = {"1712781976519585": "(Partial reading: most of the Hindi speech could not be made out; only the lines below were.) "}
NO_SCRIPT = "(No script: the speech could not be read.)"
# 95-ad Qubo pull: the Puro Max car film (QB-c59): speech lost, captions only (breakdown.md "Caption seen" table, in order)
CAPTION_ONLY = {"1516501400031251": "(From the burned-in captions only; the speech could not be read.) Aa gaya aa gaya. "
                "AQI dekh rahi hai? Car mein sukoon se. Isme 30 CADR (Clean Air Delivery Rate). Normal C-type port hai isme. "
                "Auto on off hota jaata hai."}
NOT_MEASURED = {"1520963059639803", "993904206772678", "1516501400031251"}  # no video file, no metrics.json
OPEN_FROM_TEXT = {"4182735358692262", "969111965558719", "1712781976519585", "1516501400031251"}  # no readable first line: the headline
# Reading cells that mix a caption with a stage direction, and a bleeped brand name: the words heard or read, exactly.
CELL_FIX = {("1371336388298948", '"Oh, it\'s so hot." The young man on the sofa scrolls his phone; she asks for the fan to be switched on. [?]'): "Oh, it's so hot. [?]",
            ("29121706244188212", '"Oh, it\'s so hot." [Hinglish line unclear] Then: "Hey, switch on the fan." [?]'): "Oh, it's so hot. Hey, switch on the fan. [?]",
            ("1387116693404534", "Oh, same, main bhi 10,000 ka liya hai. [Brand] ka hai?"): "Oh, same, main bhi 10,000 ka liya hai. (beep) brand ka hai?",
            ("2915953265436745", "I don't believe in your [... cut off]"): "I don't believe in your ...",
            ("2915953265436745", "We will get a great [... cut off]"): "We will get a great ...",
            ("2915953265436745", "Let's buy a new fan. / Instagram. [?] / No. / with a remote."): "Let's buy a new fan. Instagram. [?] No. With a remote."}
NOSPEECH = re.compile(r"^(no (spoken|clear|text|speech|usable)|none$|end card|on screen:|\(no |music|lost\b|not recovered)", re.I)


GUESS = re.compile(r"\[(?!name\])([A-Za-z]+)\??\](?!\w)")  # [name] stays [name] (128-ad pull: a caption in AT-c82)


def clean(txt):
    txt = re.sub(r"\s*\((?:caption|captions|machine text|gasp|laughs?|music|sfx)[^()]*(?:\([^()]*\)[^()]*)*\)", "", txt.strip(), flags=re.I)
    txt = re.sub(r"\[caption:[^\]]*\]\s*", "", txt, flags=re.I)
    txt = re.sub(r"\[garbled\]", "...", txt, flags=re.I)  # 95-ad pull: never "garbled [?]"
    txt = GUESS.sub(lambda m: m.group(1) + " [?]", txt)  # a guessed word, [stuffy?] or [Sensor]: the word, marked unsure
    txt = re.sub(r"\[(?!\?\]|name\])[^\]]*\]\s*", "", txt)  # write-up notes in brackets; keep [?] and [name]
    txt = re.sub(r"\s*\((?!\?\))[^()]*\)", "", txt)  # write-up notes in parentheses
    txt = re.sub(r"^Caption:\s*", "", txt)
    return re.sub(r"\s{2,}", " ", txt.replace('"', "")).strip(" ;")


def reading(asset_dir):
    f = asset_dir / "breakdown.md"
    if not f.exists():
        return []
    m = re.search(r"^## Script[^\n]*\n(.*?)(?=^## )", f.read_text(), re.S | re.M)
    rows = []
    for line in (m.group(1) if m else "").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("|") else []
        tm = TIME.match(cells[0]) if len(cells) >= 2 else None
        if tm and cells[1] and not NOSPEECH.match(cells[1]):
            fix = CELL_FIX.get((asset_dir.name, cells[1]))
            c = fix if fix else clean(cells[1])
            if c and c not in ("[?]", "...", "... [?]"):
                rows.append((float(tm.group(1)), float(tm.group(2)), c))
    return rows


read_cache = {}
romanised = set()
for k, a in ads.items():
    if a["medium"] != "video" or not a.get("asset") or a["asset"] in SILENT | UNREADABLE:
        continue
    if a["asset"] in CAPTION_ONLY:
        a["transcript"] = CAPTION_ONLY[a["asset"]]
        continue
    rows = read_cache.setdefault(a["asset"], reading(DIRS[a["brand"]] / "videos" / a["asset"]))
    if len(rows) < 3:
        assert not NONLATIN.search(a.get("transcript") or ""), (k, a["asset"])
        continue
    a["transcript"] = CAPTIONED.get(a["asset"], "") + PARTIAL.get(a["asset"], "") + " ".join(r[2] for r in rows)
    romanised.add(a["asset"])
    assert not NONLATIN.search(a["transcript"]), a["asset"]
for side in "AB":
    for s in C["standouts"][side]:
        a = ads[s["ad_id"]]
        if a.get("asset") not in romanised:
            continue
        rows = read_cache[a["asset"]]
        opening, prev = None, None
        for i, f in enumerate(s["frames"]):
            tt = f.get("t")
            hit = [r[2] for r in rows if tt is not None and r[0] <= tt < r[1] + 0.05]
            f["spoken"] = hit[0] if hit else ""
            if i == 0:
                opening = f["spoken"]
            f["spoken_repeat"] = i > 0 and tt is not None and tt <= 3 and f["spoken"] == opening
            if i > 0 and not f["spoken_repeat"] and f["spoken"] == prev:
                f["spoken"] = ""
            prev = hit[0] if hit else ""

# Opening lines are quoted on the page: keep only words heard or read, as the transcripts above.
for k, a in ads.items():
    h = a.get("hook_text") or ""
    if re.search(r"\[(?!\?\]|name\])|\(", h):
        a["hook_text"] = clean(h)
# (128-ad pull) An opening line tagged without the [?] its reading carries ("zabardast [?]" in the monsoon skit) takes the
# reading's line, so it is labelled doubtful below and never reads as a sure quote.
UNSURE = 0
for k, a in ads.items():
    rows = read_cache.get(a.get("asset"))
    h = a.get("hook_text") or ""
    if rows and "[?]" in rows[0][2] and "[?]" not in h and re.sub(r"\s+", " ", rows[0][2].replace(" [?]", "")) == h:
        a["hook_text"] = rows[0][2]
        UNSURE += 1

# 2. Names beside faces
named = [k for k, a in ads.items() if a["tags"].get("face") == "celebrity_named"]
assert len(named) == 7 and {ads[k]["tags"]["concept_id"] for k in named} == {"QB-c27"}, named
for k in named:
    ads[k]["tags"]["face"] = "actor_model"
for side in "AB":
    C["breakdowns"]["face"][side] = dict(Counter(a["tags"].get("face") for a in ads.values()
                                                 if a["brand"] == side and a["tags"].get("face")).most_common())
NAME = re.compile(r"Rajiv Makhni|\bKishore ji\b|\bRohan\b|(?<=door )Anna\b|\bRasika\b|\bKristin\b|\bMoses\b|\bPayal\b|@?SimpleGharTelugu", re.I)  # the last: AT-c90's watermark handle (128-ad pull)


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

# 3. Machine text without speech (SILENT and UNREADABLE are defined in step 5)
for k, a in ads.items():
    if a.get("asset") in SILENT | UNREADABLE:
        a["transcript"] = NO_SCRIPT if a.get("asset") in UNREADABLE else ""
    if a.get("asset") in OPEN_FROM_TEXT:  # the headline: words the viewer reads, with no dash or emoji from the long text
        a["hook_text"] = a["headline"] or first_line(a["body"])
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
            mf = R / b / "videos" / a["asset"] / "metrics.json"
            if a["asset"] in NOT_MEASURED:
                assert not mf.exists(), a["asset"]
                continue
            m = json.loads(mf.read_text())
            # 128-ad pull: speech that was not read (UNREADABLE, CAPTIONED, PARTIAL) has no reliable words a minute; left out
            if m.get("has_audio", True) and a["asset"] not in UNREADABLE | set(CAPTIONED) | set(PARTIAL):
                vids[a["asset"]] = (a["row"], 0 if a["asset"] in SILENT else m.get("words_per_min"))
    pc = C["pacing"][side]
    pc["all"]["wpm"] = median(v for _, v in vids.values())
    for r, d in pc["by_row"].items():
        vs = [v for row_, v in vids.values() if row_ == r]
        d["wpm"] = median(vs) if vs else None

# 6. Doubtful readings (12 Dec, 114 Atomberg ads; ported from the Stable Money and Cult.fit rebuilds). A script holding [?]
# opens with a lead-in saying so; an opening line or standout frame line holding [?] is shown as "(doubtful) ...";
# the method says what [?] means. No line with an unsure word reads as a sure quote.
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
C["meta"]["order_method"] = (C["meta"].get("order_method", "") + " Scripts come from each write-up's reading checked against the captions; "
                             "[?] marks a word that could not be made out, and a script, opening line or frame line holding one is labelled doubtful.").strip()
C["meta"]["doubtful_scripts"] = doubtful

left = [m.group(0) for m in NAME.finditer(json.dumps(C, ensure_ascii=False))]
assert not left, left
assert "{{" not in json.dumps(C, ensure_ascii=False)
assert not NONLATIN.search(json.dumps(C["ads"], ensure_ascii=False) + json.dumps(C["standouts"], ensure_ascii=False))
assert not re.search(r"garbled \[\?\]", json.dumps(C, ensure_ascii=False), re.I)
assert not re.search(r"[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]", json.dumps(C["ads"], ensure_ascii=False))  # no CJK or Korean machine text
p.write_text(json.dumps(C, indent=1, ensure_ascii=False))
print("post_compute: doubtful scripts", doubtful, "unsure openings", UNSURE, "romanised assets", len(romanised), "placeholders", fixed_ph, "named-face ads", len(named), "wpm", C["pacing"]["A"]["all"]["wpm"], C["pacing"]["B"]["all"]["wpm"])

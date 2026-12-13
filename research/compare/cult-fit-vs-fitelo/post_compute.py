"""Pair-local fixes to comparison.json after compute.py, face_note.py and fix_meta.py (run by build.sh; no shared tool is changed).
Three defect classes found on the Mokobara and GIVA rebuilds (COMPARE_RUNBOOK.md step 6, RUBRIC.md line 17):
1. Unfilled catalogue placeholders. 22 ads (16 Cult.fit videos, 3 Cult.fit franchise images of 10 Dec, 3 Fitelo) carry "{{product.name}}" as headline and
   "{{product.brand}}" (and "{{product.description}}" as link text) as ad text. The placeholders are dropped and the ad
   text panel shows "(catalogue placeholder, no text)". Opening lines already come from the ad's own first line.
2. A person's name beside a face. Fitelo's result ads print a customer's name on a caption, in ad text ("X achieved her
   fitness goals"), in a transcript or in a review card, and one Cult.fit film names a trainer. Nothing on screen ties a
   name to a face and the page never identifies anyone from a face, so every such name (and the idea titles and
   write-up lines built from them) is shown as [name]. Brand names, places and product names are left alone.
3. Machine text over silent or music-only films. Cult.fit's CF-c06 trek montage (two machine words that match nothing on
   screen) and Fitelo's films whose breakdown.md says song lyrics or noise (FT-c04 both cuts, FT-c08, FT-c09, FT-c11,
   FT-c14, FT-c22) have their transcript and frame lines blanked and count 0 words a minute. Two Fitelo films with a
   short spoken end (FT-c46, FT-c50) keep it but lose the machine's "Music" label. The 11 Dec pull adds three silent
   films (FT-c72 and FT-c73, text over music; FT-c83, a song under photos). The 12 Dec Cult.fit pull (90 ads) adds 13 silent
   December videos (the Power Up, Price Drop and Goal Rush cards, CF-c13 to c17, and the empty-gym tour, CF-c18), whose
   breakdown readings are on-screen text, not speech; they stay blank. The 120-ad pull adds a 4.1 s square Power Up card
   (1117949984623495), silent too, and the 150-ad pull (13 Dec) 13 silent Year End Sale cards (CF-c35 to c37).
4. Names printed inside stills (11 Dec rebuild, RUBRIC.md line 17). 35 Fitelo stills (29, plus four from the 138-ad pull: c89's lower-third,
   the payees on c90's and c93's cheques with c90's lower-third, and c91's coat and desk plate; plus two from the 149-ad pull: the
   payee on c103's cheque and the lettering on c98's coat) print a name, or text that may be one, beside a face (caption,
   lower-third, review card, a public figure's possessive line over the man holding the scale, payees on prop cheques).
   The 149-ad pull also adds three first names in ad texts (c96, c100, c102) and the payee on c103's cheque to the name list.
   The 166-ad pull (12 Dec) adds three stills (38 in all): the lower-thirds of c105 and c107 and c112's caption naming a public
   figure beside the presenter and a composite image; and to the name list two first names in ad texts (c104, c107), c107's
   surname and the two public figures c112 names aloud (with the machine's misspellings).
   make_redacted.py writes copies with that band blurred to redacted/ in this folder; every ad still and standout frame
   that uses one of those files is pointed at the copy.
5. Roman-script readings (Stable Money vs Wint Wealth rebuild, COMPARE_RUNBOOK.md step 6). 31 video assets' machine
   transcripts mix Devanagari or Urdu script with Roman text. Each video ad's script and each standout frame line is
   taken from the timed Roman-script reading in its breakdown.md ("Script (verbatim)"); [?] marks a word the reading is
   unsure of. Silent films (step 3) stay blank; a film whose reading has fewer than 3 timed lines keeps its transcript.
   Runs before step 2, so names in the readings become [name] too.
6. Doubtful readings (12 Dec rebuild on 166 Fitelo ads). Scripts holding [?] get a "Doubtful reading" lead-in, and the
   method line says what [?] means.
8. The 12 videos first seen on 13 Dec (174 Cult.fit ads, 13 ads, CF-c38 to c44). The first 174-ad build blanked them as "video not
   seen" (no file could be downloaded; the puller had left stills and a machine transcript, never checked). bde57fb rewrote their
   write-ups from those stills and transcripts (captions checked, [?] for doubtful words) and split the eight Delhi centre cards
   into three cuts (c42 Noida 3, c43 Ghaziabad and Gurugram 4, c44 Faridabad 1). So they now count in rows, stills, opening lines
   and scripts; their scripts come from the breakdowns' readings (step 5), two silent ones (c39 pool montage, c40 class card) stay
   blank like the other silent cards, and a reading note "(machine: ...)" is dropped. They still have no metrics.json, so they stay
   out of every timing figure (pacing, words a minute) and are counted there by name.
7. Near-duplicate standout frames (12 Dec rebuild on 120 Cult.fit ads): a Cult.fit standout frame that repeats the last kept
   frame is dropped (the 4.1 s Power Up carousel card, now the lead ad of the highest-scoring idea, settles at 2 s).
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
assert fixed_ph == 22, fixed_ph  # 19, plus three Cult.fit franchise cards of 10 Dec (c24, c26, c27)

# 1b. Image ads (12 Dec, 120 Cult.fit ads). The four c30 stills have no words on the image and their tag says so in brackets;
# a note must not print as a quoted opening line, so the hook becomes the ad's own headline.
noword = 0
for k, a in ads.items():
    if a["medium"] == "image" and (a.get("hook_text") or "").startswith("("):
        a["hook_text"] = a.get("headline") or ""
        noword += 1
assert noword == 4, noword

# 5. Roman-script readings from breakdown.md (before the name pass)
TIME = re.compile(r"^\s*(\d+(?:\.\d+)?)\s*-\s*(\d+(?:\.\d+)?)\s*s?\s*$")
NONLATIN = re.compile(r"[\u0600-\u06ff\u0900-\u097f]")
DIRS = {"A": R / "cult-fit", "B": R / "fitelo"}
SILENT = {"1402061601673758",  # CF-c06
          "1395245032722226", "1515868296878053", "1711522106539363", "992641457088867",  # FT-c04 x2, FT-c08, FT-c09
          "3379887592211321", "1453728330068962", "3900744233401468",  # FT-c11, FT-c14, FT-c22
          "1631680115666414", "2209155616678455",  # FT-c47, FT-c48 (captions only)
          "1184394750612779", "2356756761844083", "3289994264535092",  # FT-c72, FT-c73, FT-c83 (11 Dec)
          # Cult.fit, 12 Dec (90 ads): the 13 silent December cards and the empty-gym tour; their breakdown "readings" are on-screen text, not speech
          "1202062189162909", "1204766692081607", "1447985973732304", "29254324077556750", "1497066075822001", "1635894741024550",  # CF-c13
          "1153188803969941", "1703097818216865", "1178220318246971", "1472595077612759",  # CF-c14, CF-c15
          "1495162452375902", "1967886830762227", "1299756541308215",  # CF-c16, CF-c17, CF-c18
          "1117949984623495",  # CF-c13 square carousel card ("ENDS TONIGHT"), 12 Dec images-and-memes view: on-screen text only
          # Cult.fit, 13 Dec (150 ads): the 13 silent six-second Year End Sale cards (CF-c35 PLAY, c36 ELITE, c37 PRO)
          "995458093296635", "1040564261664071", "1204370922022607", "2300526330845245",  # CF-c35
          "1559079196020440", "2395697477866233", "1217053994120979", "1172069061983662", "1687009479568606",  # CF-c36
          "1031515949939417", "1188246220283944", "3265922960269506", "2029101588051304",  # CF-c37
          # Cult.fit, 13 Dec (174 ads, write-ups redone from stills in bde57fb): the silent pool montage (CF-c39, machine text
          # "Whoopeeuesta") and the silent class card (CF-c40, machine text one Chinese character); their readings are on-screen text
          "1658393145914205", "477865905086828"}


def clean(txt):
    txt = re.sub(r"\s*\((?:caption|captions|machine text|first-pass)[^()]*(?:\([^()]*\)[^()]*)*\)", "", txt.strip(), flags=re.I)
    txt = re.sub(r"\[caption:[^\]]*\]\s*", "", txt)
    txt = re.sub(r"\s*\(machine: [^()]*\)", "", txt)  # CF-c38: "(machine: \"Tray back to back meetings\"; no caption in the 3 s still)"
    txt = txt.replace("[Name]", "[name]").replace("[celebrity name]", "[name]").replace("[named person]", "[name]")  # c112 names two public figures
    txt = txt.replace("[unclear]", "...")  # an unheard stretch inside a line (FT-c101) reads as a gap, not a stray full stop
    txt = re.sub(r"\[(?!\?\]|name\])[^\]]*\]\s*", "", txt)  # write-up notes in brackets; keep [?] and [name]
    txt = re.sub(r"End card, no speech\.?", "", txt)
    txt = re.sub(r"(?<=\w)\s+(,|\.(?!\.))", r"\1", txt)  # a space left before punctuation by a dropped note ("78 kgs [tha], abhi")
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
        if tm and cells[1] and cells[1].lower() not in ("english",) and not cells[1].startswith(("[caption", "(", "[unclear", "No speech")):
            line = clean(cells[1])
            if line.count("]") > line.count("["):  # a note's closing bracket left behind
                line = re.sub(r"\s*\](?!.*\])", "", line).strip()
            # A faint line the reading could only guess at (three or more [?], or under three words with one) is dropped,
            # not printed as a script: "Aur baa[?] ... bhi [?]; [?] function mein [?]" (FT-c21), "Thank [?]".
            unsure = line.count("[?]")
            if unsure >= 3 or (unsure and len(line.replace("[?]", "").split()) < 3):
                continue
            rows.append((float(tm.group(1)), float(tm.group(2)), line))
    return rows


read_cache = {}
romanised = set()
for k, a in ads.items():
    if a["medium"] != "video" or not a.get("asset") or a["asset"] in SILENT:
        continue
    rows = read_cache.setdefault(a["asset"], reading(DIRS[a["brand"]] / "videos" / a["asset"]))
    if len(rows) < 3:
        continue
    a["transcript"] = " ".join(r[2] for r in rows)
    romanised.add(a["asset"])
    assert not NONLATIN.search(a["transcript"]), a["asset"]
assert not any(NONLATIN.search(a.get("transcript") or "") for a in ads.values() if a.get("asset") not in SILENT)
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
# FT-c86 (1124882623422909): the opener's reading is a half-heard first pass ("lose 20 kg by New Year [?]"); its captions say
# "Want to lose 20kg" and "Listen to his story", and the story from 3 to 35 s is captions with no speech (concepts.md). Use the captions.
for a in ads.values():
    if a.get("asset") == "1124882623422909":
        t = a["transcript"]
        assert t.startswith("lose 20 kg by New Year? Listen to his story. [?] "), t[:60]
        a["transcript"] = "Want to lose 20kg? Listen to his story. " + t[len("lose 20 kg by New Year? Listen to his story. [?] "):]
# FT-c86 is a standout from 13 Dec (175 ads): its first frames carried the half-heard opener ("lose 20 kg by New Year"); the
# captions on those frames read "Want to lose 20kg" (0 to 1 s) and "Listen to his story" (2 to 3 s), so the frame lines follow them.
for s in C["standouts"]["B"]:
    if ads[s["ad_id"]].get("asset") == "1124882623422909":
        for f in s["frames"]:
            t = f.get("t")
            if t is not None and t < 2:
                f["spoken"], f["spoken_repeat"] = "Want to lose 20kg?", False
            elif t is not None and t <= 3:
                f["spoken"], f["spoken_repeat"] = "Listen to his story.", False
# CF-c10 (2474498146331108): its one spoken line is stamped 0 to 23.4 s by a first-pass transcript; breakdown.md says the
# woman speaks it to the lens at about 15 s and the rest is captions, so only frames from 15 s to the end card carry it.
for s in C["standouts"]["A"]:
    if ads[s["ad_id"]].get("asset") == "2474498146331108":
        for f in s["frames"]:
            f["spoken"] = "It's always fun to try new formats." if f.get("t") is not None and 15 <= f["t"] < 23.2 else ""
            f["spoken_repeat"] = False

# 6. Doubtful readings (12 Dec, 166 ads). Many of the new readings carry [?] where a word was not clearly heard. A script
# with one or more [?] is shown with a lead-in that says so, and the method says what [?] means, so no doubtful line reads as
# a sure quote. Opening lines and frame lines keep their [?] in place.
DOUBT = "(Doubtful reading: [?] marks a word that could not be made out.) "
doubtful = 0
for a in ads.values():
    t = a.get("transcript") or ""
    if "[?]" in t and not t.startswith(DOUBT):
        a["transcript"] = DOUBT + t
        doubtful += 1
C["meta"]["order_method"] = (C["meta"].get("order_method", "") + " Scripts come from a reading checked against the captions; "
                             "[?] marks a word that could not be made out, and a script holding one is labelled doubtful.").strip()

# 2. Names beside faces
NAME = re.compile(
    r"\b(?:Milind Soman|Amanpreet Kaur|Amanpreet|Harpreet Kaur|Harpet Kaur|Harpreet|Harpet|Gurmeet Kaur|Gurmeet|"
    r"Ankita Chaturvedi|Ankita|Rupam Singh|Rupam|Kajal Shrougi|Kajal|Neha Tiwari|Gaurav Sharma|Gaurav|Divya Singh|Divya|"
    r"Jasminder|Sharmila Das|Sharmila|Aarshdeep|Arshdeep|Dhruv Mahajan|Mahajan|Malika|Mallika|Nistha|Nishtha|Ummi|Vishal|Simran|Bhawana|Samarth|Dhruv|Satinder|Abir|Kanika|Sunita|Meera|Tekkal|"
    r"Neeru Bajwa|Bajwa|Millen Suman|Milin Suman|Milind|Soman|Prabhjot|Sachin Shinde|Sachin|Shinde|"
    r"(?<=Meet )Bright|Rashi|Neha|Mac Singh|Ajay Pal Singh|Ajay|Santoor Mumma|Dhruv|Bhawana|Bhawna|Bhavna|Charu|Anushka|Deepali|Kanika|Amanpreet)\b", re.I)


def unname(o, key=""):
    if isinstance(o, dict):
        return {k: unname(v, k) for k, v in o.items()}
    if isinstance(o, list):
        return [unname(v, key) for v in o]
    if isinstance(o, str) and not o.startswith(("http", "data:")) and "url" not in key and key not in ("link", "still", "thumb"):
        return NAME.sub("[name]", o).replace("[celebrity name]", "[name]").replace("[named person]", "[name]")
    return o


C = unname(C)
ads = C["ads"]

# 3. Machine text without speech (SILENT is defined in step 5 above)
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

# 4. Stills with a printed name beside a face
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from make_redacted import BOX, out_name  # noqa: E402
red = 0
used = set()
for still in BOX:
    assert (HERE / "redacted" / out_name(still)).exists(), still
    new = "../compare/cult-fit-vs-fitelo/redacted/" + out_name(still)
    for a in ads.values():
        if a["brand"] == "B" and a.get("still") == still:
            a["still"] = new
            red += 1
            used.add(still)
    for s in C["standouts"]["B"]:
        for f in s["frames"]:
            if f.get("still") == still:
                f["still"] = new
                red += 1
                used.add(still)
assert used == set(BOX), set(BOX) - used

# 7. Near-duplicate standout frames (12 Dec, 120 Cult.fit ads). The Power Up dumbbell card is now Cult.fit's highest-scoring
# idea and its lead ad is the 4.1 s square carousel card, whose stills at 2, 3 and 3.8 s are the same settled frame (mean
# grey-level difference under 1 of 255). RUBRIC.md line 18 asks for distinct frames, so a frame that repeats the last kept one
# is dropped (Cult.fit standouts only; Fitelo's frames are unchanged from the shipped page).
from PIL import Image, ImageChops  # noqa: E402


def _grey(p):
    return Image.open(p).convert("L").resize((120, 120))


dropped = 0
for s in C["standouts"]["A"]:
    kept, last = [], None
    for f in s["frames"]:
        g = _grey(R / "cult-fit" / f["still"]) if f.get("still") else None
        if g is not None and last is not None:
            d = ImageChops.difference(g, last)
            if sum(d.getdata()) / (120 * 120) < 2:
                dropped += 1
                continue
        kept.append(f)
        last = g if g is not None else last
    s["frames"] = kept
assert dropped == 2, dropped

# 8. The 12 videos first seen 13 Dec (174 ads): written up from stills and readings in bde57fb, so they keep their stills, rows and
# readings; no video file, so no metrics and no timing figure; never a standout here (compute.py ranks them below the workhorses)
LATE = {"905322355934805", "1464305952558944", "1526049099581777", "1839950230484512", "1408678058007591",
        "2194586124532271", "1157070366720375", "1129010933447659",  # CF-c42 to c44, eight Delhi-region centre cards
        "1126406819995788", "1658393145914205", "477865905086828", "2988554681353579"}  # CF-c38 to c41
late = 0
for k, a in ads.items():
    if a["brand"] == "A" and a.get("asset") in LATE:
        assert not a["tags"].get("video_not_seen") and a.get("row") in ("V1", "V2") and a.get("still"), k
        assert not (R / "cult-fit" / "videos" / a["asset"] / "metrics.json").exists(), k
        assert (a["asset"] in SILENT) == (not a["transcript"]), k
        late += 1
assert late == 13, late
assert sum(1 for a in ads.values() if a.get("asset") in LATE and a["transcript"]) == 11
assert not any("Kull" in (a.get("transcript") or "") or "machine:" in (a.get("transcript") or "") for a in ads.values())
assert not any(ads[s["ad_id"]].get("asset") in LATE for s in C["standouts"]["A"])
# Opening lines take the reading's [?]: the Ghaziabad and Gurugram cut hears "same same" and the Faridabad cut "a little same", which
# no still shows (the Noida cut's first line, "Hey guys, I'm at the cult gym in Noida.", is sure).
hookq = 0
for a in ads.values():
    if a.get("asset") in LATE:
        h0 = a["hook_text"] or ""
        a["hook_text"] = h0.replace("same same,", "same same [?],").replace("a little same,", "a little same [?],")
        hookq += a["hook_text"] != h0
assert hookq == 5, hookq
IN = C["idea_names"]["A"]
assert not any("Top" in IN[k] for k in ("CF-c42", "CF-c43", "CF-c44")), [IN[k] for k in ("CF-c42", "CF-c43", "CF-c44")]

blob = json.dumps(C, ensure_ascii=False)
assert not NAME.search(blob) and "{{" not in blob
p.write_text(json.dumps(C, indent=1, ensure_ascii=False))
print("post_compute: late videos with stills and readings", late, "wordless image hooks", noword, "doubtful scripts", doubtful, "placeholders", fixed_ph, "romanised", len(romanised), "redacted stills", red, "wpm", C["pacing"]["A"]["all"]["wpm"], C["pacing"]["B"]["all"]["wpm"])

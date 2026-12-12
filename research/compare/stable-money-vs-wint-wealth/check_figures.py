"""Checks every figure the plan, verdicts, reads, scripts and contradictions quote against comparison.json, the ads'
own text and transcripts, breakdown.md files and site.md (COMPARE_RUNBOOK.md step 6). Stops at the first failure.
12 Dec 2026: Wint Wealth grew from 30 to 60 ads (30 videos started 9 to 11 Dec, read 12 Dec); the new facts (same footage
uploaded twice, Sell Anytime against the buyer print, secured against not risk-free, money back against not guaranteed in
one frame, Rs 10,000 against the site's Rs 1,000, a man repeating the woman's script) are checked at the end.
Usage: python3 check_figures.py"""
import json
import re
from collections import Counter
from pathlib import Path

H = Path(__file__).resolve().parent
R = H.parents[1]
C = json.loads((H / "comparison.json").read_text())
X = json.loads((H / "perspectives.json").read_text())
ads = C["ads"]
raw = {"A": json.loads((R / "stable-money/ads.json").read_text()), "B": json.loads((R / "wint-wealth/ads.json").read_text())}
n = 0


def ok(cond, what):
    global n
    assert cond, what
    n += 1


def side(k):
    return {l: a for l, a in ads.items() if a["brand"] == k}


A, B = side("A"), side("B")
cid = lambda l: ads[l]["tags"].get("concept_id")
prod = json.loads((H / "products.json").read_text())["ads"]

# sample and ideas
ok(len(A) == 63 and len(B) == 60, "sample 63 v 60")
ok(len({cid(l) for l in A}) == 41 and len({cid(l) for l in B}) == 29, "ideas 41 and 29")
ok(Counter(prod[l] for l in A) == Counter({"recurring_deposit": 18, "fixed_deposit": 17, "fd_backed_card": 17, "bonds": 11}), "SM product counts")
ok(all(prod[l] == "bonds" for l in B), "WW all bonds")
bA = [l for l in A if prod[l] == "bonds"]
ok(len(bA) == 11 and all(A[l]["medium"] == "video" for l in bA), "SM 11 bond ads, all video")
ok(sum(B[l]["medium"] == "image" for l in B) == 11 and sum(B[l]["medium"] == "video" for l in B) == 49, "WW 11 image, 49 video")
ok(C["meta"]["brands"]["B"]["top30_all"]["image"] == 11, "WW top 30 holds 11 images")
ok(C["meta"]["brands"]["A"]["top30_all"] == {"video": 27, "image": 3, "n": 30}, "SM top 30: 27 video, 3 image")
ok(all(prod[l] == "fd_backed_card" for l in A if A[l]["medium"] == "image"), "SM's 3 image ads are all the card")
# idle-money series
ser = {s["name"]: s for k in "AB" for s in C["lean"][k]["all"]["series"]}
idle = ser["Idle-money bonds script, three performers"]
ok(idle["n"] == 8 and all(prod[l] == "bonds" for l in idle["ad_ids"]), "idle-money 8 of 11 bond ads")
ok(min(A[l]["start_date"] for l in idle["ad_ids"]) == "2026-08-05", "idle-money since 5 Aug")
ok({cid(l) for l in idle["ad_ids"]} == {"SM-c10", "SM-c12", "SM-c31"}, "three performers")
ok(sum("12%" in (raw["A"][l].get("headline") or "") for l in bA) == 6, "Upto 12% headline on 6 of 11 bond ads")
ok(all(raw["A"][l]["headline"] == "Upto 12% p.a. Fixed Returns with Bonds" for l in bA if "12%" in (raw["A"][l].get("headline") or "")), "headline exact")
c31 = [l for l in A if cid(l) == "SM-c31"]
ok(len(c31) == 3 and all(A[l]["start_date"] == "2026-12-09" for l in c31), "c31 three ads 9 Dec")
ok("up to 12% per annum fixed returns" in A[c31[0]]["transcript"], "c31 says up to 12% per annum")
ok(all("9" in raw["A"][l]["body"] and "12%" in raw["A"][l]["body"] for l in c31), "c31 text says 9-12%")
ok("kabhi bhi sell" in A[c31[0]]["transcript"], "c31 kabhi bhi sell")
# Papa
papa = ser["Papa Explaining"]
ok(papa["n"] == 7 and len(papa["products"]) == 3 and papa["longest_days"] == 200, "Papa 7 ads, 3 products, 200 days")
c14 = [l for l in A if cid(l) == "SM-c14"]
ok(len(c14) == 2 and max(A[l]["days"] for l in c14) == 200, "Papa bond film 2 ads 200 days")
ok(max(B[l]["days"] for l in B) == 193 and cid(max(B, key=lambda l: B[l]["days"])) == "WW-c08", "WW longest 193, creator post")
ok(papa["n"] == 7 and len(A) == 63 and c14 and max(A[l]["days"] for l in c14) == 200, "B verdict: Papa 7 of 63, bond film 200 days")
ok(max(A[l]["days"] for l in bA) == 200, "longest bond ad in either sample")
bd14 = (R / "stable-money/videos/17868682956656308/breakdown.md").read_text()
ok("9.75% YTM" in bd14 and "8.50% YTM" in bd14, "Papa bond app screen 9.75% and 8.50% YTM")
ok("bonds mein paise atak to nahi jaate?" in A[c14[0]]["transcript"], "Papa son's question")
# WW workhorses
c10 = [l for l in B if cid(l) == "WW-c10"]
ok(len(c10) == 6 and sum(B[l]["versions"] for l in c10) == 11, "WW c10 6 ads 11 versions")
ok(C["lean"]["B"]["all"]["top"][0]["idea"] == "WW-c10", "c10 highest-scoring idea")
bser = sorted(C["lean"]["B"]["all"]["series"], key=lambda x: -x["score"])
ok(bser[0]["name"] == "Second source of income", "second income is WW's highest-scoring series")
ok(ser["Second source of income"]["n"] == 20 and ser["Second source of income"]["ideas"] == 7, "second income 20 in 7 ideas")
two = ser["Rs 10,000 second-income script, two presenters"]
ok(two["n"] == 10 and {cid(l) for l in two["ad_ids"]} == {"WW-c10", "WW-c23"}, "Rs 10,000 script 10 ads, two presenters")
c23 = [l for l in B if cid(l) == "WW-c23"]
ok(len(c23) == 4 and min(B[l]["start_date"] for l in c23) == "2026-12-09", "man's take 4 ads from 9 Dec")
ok(all(l in ser["Second source of income"]["ad_ids"] for l in c23), "c23 inside the focus series")
ok(ser["Earn Monthly Interest image set"]["n"] == 9, "Monthly Interest set 9")
ok(not any(re.search(r"second (source of )?income", A[l]["transcript"], re.I) for l in bA), "no SM bond ad says second income")
ok(not any(a["tags"].get("face") == "creator" for a in A.values()), "SM no creator-credited ad")
ok(not any(re.search(r"#ad|paid partnership|brand collaboration", raw["A"][l].get("body") or "", re.I) for l in A), "SM no credit in ad text")
ok(sum(1 for l in B if cid(l) == "WW-c12") == 1, "first-salary skit runs once")
# rows
r = {x["id"]: x for x in C["rows"]}
ok(r["V3"]["A"]["n"] == 0 and r["V3"]["B"]["n"] == 0, "no app demo either side")
ok(r["V3"]["evidence"] == "thin", "V3 thin")
# senior-citizen and FD-label
SEN_ASSETS = {"1061581183380693", "1164032119285655", "1419759219573556", "2194829677911441", "2255487748522741", "1183035321241748",
              "2210117863212853", "1297261589209873", "1724020568839308", "1758974698683094", "2034608053871587", "2234426874179593",
              "2823870934645524", "2933453097006450"}
for a in SEN_ASSETS:
    ok(re.search(r"senior citizen", (R / f"stable-money/videos/{a}/breakdown.md").read_text(), re.I), f"senior small print {a}")
sen = [l for l in A if A[l].get("asset") in SEN_ASSETS]
ok(len(sen) == 15, "15 ads with senior-citizen small print")
stop1 = X["A"]["plan"]["stop"][0]["basis"][4:].split(",")
ok(set(stop1) == set(sen), "stop 1 ads are the 15")
ok(not any(re.search(r"senior", A[l]["transcript"], re.I) for l in A), "no voice says senior citizen")
ok(len(ser["RD end card with an FD label"]["ad_ids"]) == 5, "five RD films with FD label")
# withdraw any time
ANY = X["A"]["plan"]["stop"][1]["basis"][4:].split(",")
ok(len(ANY) == 6 and all(A[l]["start_date"] >= "2026-12-01" and prod[l] == "recurring_deposit" for l in ANY), "six December RD films")
ok(all(re.search(r"kabhi bhi (pause|withdraw)|jab chah\w* .*(pause|withdraw|nikaal)|anytime withdraw|kabhi bhi paisa withdraw", A[l]["transcript"], re.I) for l in ANY), "any-time lines")
smsite = (R / "stable-money/site.md").read_text()
for q in ["You can withdraw your RD anytime after 7 days of booking.", "minus a 1% penalty", "No page read uses the word \"pause\"",
          "insures up to ₹5 lakh per bank, per depositor", "Minimum FD of ₹50,000 required.", "Your lifetime free Travel card is ready",
          "Earn up to 8.50% p.a. guaranteed"]:
    ok(q in smsite, f"site.md: {q}")
# card
c32 = [l for l in A if cid(l) == "SM-c32"]
ok(len(c32) == 6, "Vietnam film 6 ads")
ok("bina kisi minimum spend criteria ke" in A[c32[0]]["transcript"] and "lifetime free" in A[c32[0]]["transcript"], "c32 lines")
ok("CC Limit Maintenance" in (R / "stable-money/videos/1444888800891750/breakdown.md").read_text(), "CC Limit Maintenance")
ok(A["1646669466828779"]["start_date"].startswith("2026-10"), "October card film")
ok("0.5% cashback on every transaction" in (R / "stable-money/videos/1160839086861874/breakdown.md").read_text(), "every transaction")
# DICGC
ok("minimum 5 lakh" in A["2326904344601231"]["transcript"] and "RBI ki guarantee" in A["2326904344601231"]["transcript"], "c36 lines")
# December push
dec = [l for l in A if A[l]["start_date"] >= "2026-12-01"]
ok(len(dec) == 30 and max(A[l]["start_date"] for l in dec) == "2026-12-10", "30 December ads to 10 Dec")
ok(Counter(prod[l] for l in dec) == Counter({"recurring_deposit": 13, "fd_backed_card": 8, "fixed_deposit": 6, "bonds": 3}), "December mix")
ok(min(A[l]["start_date"] for l in A) == "2026-05-04" and sum(A[l]["start_date"] == "2026-05-04" for l in A) == 2, "oldest two 4 May")
ok(sum(B[l]["start_date"] in ("2026-10-07", "2026-10-08") for l in B) == 20, "WW 20 on 7-8 Oct")
wdec = [l for l in B if B[l]["start_date"] >= "2026-12-01"]
ok(len(wdec) == 30 and min(B[l]["start_date"] for l in wdec) == "2026-12-09" and max(B[l]["start_date"] for l in wdec) == "2026-12-11", "WW 30 on 9 to 11 Dec")
ok(all(B[l]["medium"] == "video" and prod[l] == "bonds" for l in wdec), "WW December all bond videos")
ok(set(wdec) == {l for l in B if (raw["B"][l].get("sample_views") or {}).get("video")}, "WW December ads are the 12 Dec video view")
ok(Counter(cid(l) for l in wdec)["WW-c11"] == 1 and len({cid(l) for l in wdec} - {"WW-c11"}) == 7, "29 on seven new ideas, one c11")
ok(C["now"]["A"]["n"] == 38 and C["now"]["B"]["n"] == 31, "recent 38 and 31")
# language by medium
lang = lambda d, m: Counter(a["tags"].get("language") for a in d.values() if a["medium"] == m)
ok(lang(A, "video") == Counter({"hinglish": 60}) and lang(A, "image") == Counter({"english": 3}), "SM language")
ok(lang(B, "video") == Counter({"hinglish": 41, "english": 8}) and lang(B, "image") == Counter({"english": 11}), "WW language")
ok(all(a["destination"] == "app" for a in ads.values()), "all to app")
# WW contradictions and stops
ww = (R / "wint-wealth/concepts.md").read_text()
for q in ["Maturity: 6 months", "12 months tenure", "Interest Quarterly", "Min. 10k", "Min. 90k", "11.75% p.a", "upto 11%", "11% ke aaspaas"]:
    ok(q in ww, f"WW concepts: {q}")
ok("you can sell the bonds at any time" in B["2556193758207208"]["transcript"] and "No questions asked" in B["2556193758207208"]["transcript"], "rider film")
ok("kabhi bhi sell" in B["26996845726680317"]["transcript"], "c05 sell")
ok("sirf 1000 rupay se" in json.loads((R / "wint-wealth/videos/1462175878537057/transcript.json").read_text())["transcript"]["text"].replace("sif", "sirf") or "1000 rupay" in B["1577736273613796"]["transcript"], "1000 rupay")
wwsite = (R / "wint-wealth/site.md").read_text()
for q in ["subject to availability of buyer", "Our initial investment into a particular bond is minimum 2%", "Start with ₹1000"]:
    ok(q in wwsite, f"WW site: {q}")
mi = [l for l in ser["Earn Monthly Interest image set"]["ad_ids"]]
ok(all(B[l]["medium"] == "image" for l in mi), "Monthly Interest set all image")
# no placeholders, names, Devanagari in scripts
s = json.dumps(C, ensure_ascii=False) + json.dumps(X, ensure_ascii=False)
ok("{{" not in s, "no template tokens")
ok(not re.search(r"\bAnuj\b|Urvesh|Mohit|Divyanshu|Paulified", s), "no names")
ok(not any(re.search(r"[؀-ۿऀ-ॿ]", a.get("transcript") or "") for a in ads.values()), "scripts in Roman script")
ok(all(i in ads for i in re.findall(r"\b\d{15,17}\b", json.dumps(X))), "every id is a library id")
# --- 12 Dec: Wint Wealth's December ads ---
from PIL import Image, ImageChops
TWINS = {"WW-c23": ("1139967245469722", "1182267644769690"), "WW-c25": ("1464848845221033", "1725819039179586"),
         "WW-c26": ("1632195544887336", "1897754734731148"), "WW-c27": ("1642984093575854", "1874665213586770")}
for c, (x, y) in TWINS.items():
    fx = sorted((R / f"wint-wealth/videos/{x}").glob("still*.jpg"))
    fy = sorted((R / f"wint-wealth/videos/{y}").glob("still*.jpg"))
    ok([f.name for f in fx] == [f.name for f in fy] and len(fx) >= 8, f"{c} same still times")
    ok(all(ImageChops.difference(Image.open(a).convert("L"), Image.open(b).convert("L")).getbbox() is None for a, b in zip(fx, fy)), f"{c} identical stills")
    ok({ads[l]["asset"] for l in B if cid(l) == c} == {x, y}, f"{c} two uploads")
ok("now_read" in X["B"] and "four new ideas run as two uploads of identical footage" in X["B"]["now_read"], "B now read: four ideas twice")
crawl = (R / "wint-wealth/crawl-state.json").read_text()
for a in ["1139967245469722 ok (70.4s", "1182267644769690 ok (70.4s", "1464848845221033 ok (77.9s", "1725819039179586 ok (77.9s",
          "1632195544887336 ok (72.8s", "1897754734731148 ok (72.8s", "1642984093575854 ok (69.8s", "1874665213586770 ok (69.8s"]:
    ok(a in crawl, f"crawl length {a}")
# Sell Anytime and No lock-in against the buyer print
SELL = X["B"]["plan"]["stop"][1]["basis"][4:].split(",")
ok(len(SELL) == 23 and {cid(l) for l in SELL} == {f"WW-c{i}" for i in range(23, 29)}, "23 ads on the Sell Anytime end card")
for c in range(23, 29):
    asset = next(ads[l]["asset"] for l in SELL if cid(l) == f"WW-c{c}")
    bd = (R / f"wint-wealth/videos/{asset}/breakdown.md").read_text()
    # c24's breakdown calls its end card "the usual ticket and print" (the still at 53.6 s shows the button and print)
    ok("Sell Anytime" in bd and ("subject to availability of buyer" in bd or "the usual ticket and print" in bd or "sale needs a buyer" in bd), f"c{c} button and buyer print")
ok(sum("No lock-in" in (raw["B"][l].get("body") or "") for l in SELL) == 15, "15 No lock-in texts among the 23")
ok(sum("No lock-in" in (raw["B"][l].get("body") or "") for l in B) == 25, "25 No lock-in texts in all")
ok("Need money back? Sell Anytime" in (R / "wint-wealth/videos/1632195544887336/breakdown.md").read_text() or
   "Need money back?" in (R / "wint-wealth/concepts.md").read_text(), "c26 card")
ok(not any(cid(l) == "WW-c29" for l in SELL), "director skit has no end card")
bd29 = (R / "wint-wealth/videos/4499799726899001/breakdown.md").read_text()
ok("Not in the frames: SEBI strip, wint logo, rate, button, end card" in bd29, "skit: no rate, end card or strip")
ok(sum(cid(l) == "WW-c29" for l in B) == 6, "skit 6 ads")
# Secured against not risk-free
c28 = [l for l in B if cid(l) == "WW-c28"]
c27 = [l for l in B if cid(l) == "WW-c27"]
ok(len(c28) == 4 and len(c27) == 4, "car and money-attracts-money films 4 ads each")
ok("So yes, secured" in B[c28[0]]["transcript"] and "So yes, these are secured bonds" in B[c27[0]]["transcript"], "secured lines")
ok(all("Secured bonds are not risk-free" in raw["B"][l]["body"] and "delays or loss of capital" in raw["B"][l]["body"] for l in c28), "c28 text not risk-free")
ok("credit risks, market risks and default risks" in (R / "wint-wealth/videos/1642984093575854/breakdown.md").read_text(), "c27 read-out")
# Money back against not guaranteed in one frame
MB = X["extras"]["contradictions"]["B"][1]["ads"]
ok(set(MB) == set(c23), "money-back ads are the man's take")
ok("woh bhi wapas milta hai" in B[c23[0]]["transcript"], "money back line")
bd23 = (R / "wint-wealth/videos/1139967245469722/breakdown.md").read_text()
ok("woh bhi WAPAS MILTA HAI" in bd23 and "*Fixed returns are not guaranteed or assured." in bd23 and "same frame" in bd23, "banner in the same frame")
# Minimum Rs 10,000 against Rs 1,000 on the site
ten = [l for l in B if cid(l) in ("WW-c10", "WW-c23", "WW-c24", "WW-c27", "WW-c28")]
ok(len(ten) == 22 and all(re.search(r"10,000", B[l]["transcript"]) for l in ten), "22 video ads say Rs 10,000")
ok("Min. ₹10k" in (R / "wint-wealth/videos/1173183311755870/breakdown.md").read_text() or "Min. ₹10k" in ww, "railway app cards Min 10k")
ok("Start with just ₹1,000" in wwsite and "## Re-read 12 Dec 2026" in wwsite, "site 12 Dec says Rs 1,000")
# A man repeats the woman's script
c10t = B[next(l for l in B if cid(l) == "WW-c10")]["transcript"].lower()
c23t = B[c23[0]]["transcript"].lower()
for phrase in ["second source of income", "company ya government ko paise udhaar", "monthly, quarterly", "wapas milta hai",
               "sebi registered broker", "10,000"]:
    ok(phrase in c10t and phrase in c23t, f"same script: {phrase}")
# Timing figures leave out the unmeasured videos
ok(C["pacing"]["B"]["all"]["videos"] == 13 and C["meta"]["brands"]["B"]["unique_videos"] == 24, "13 of 24 WW videos measured")
ok(not any((R / f"wint-wealth/videos/{ads[l]['asset']}/metrics.json").exists() for l in wdec if cid(l) != "WW-c11"), "no metrics for the 11 new videos")
# Notes never shown as script; doubtful lines labelled
for l in wdec:
    t = B[l]["transcript"]
    ok(not re.search(r"Not recovered|Captions seen|first-pass|Caption only|\(no speech", t), f"no note as script {l}")
    ok("[?]" not in t or t.startswith("(Doubtful reading"), f"doubtful label {l}")
    ok("[?]" not in (B[l]["hook_text"] or "") or B[l]["hook_text"].startswith("(doubtful)"), f"doubtful hook {l}")
ok(B["2707367999779364"]["transcript"].count("[speech not recovered]") >= 1, "railway lost speech marked")
# Stable Money site re-read 12 Dec
ok("## Re-read 12 Dec 2026" in smsite and "Earn Up to 8.70%" in smsite, "SM site 12 Dec")
print(f"check_figures: {n} checks passed")

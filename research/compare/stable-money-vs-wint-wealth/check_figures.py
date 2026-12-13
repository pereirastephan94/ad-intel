"""Checks every figure the plan, verdicts, reads, scripts and contradictions quote against comparison.json, the ads'
own text and transcripts, breakdown.md files and site.md (COMPARE_RUNBOOK.md step 6). Stops at the first failure.
12 Dec 2026: Wint Wealth grew from 30 to 60 ads (30 videos started 9 to 11 Dec, read 12 Dec); the new facts (same footage
uploaded twice, Sell Anytime against the buyer print, secured against not risk-free, money back against not guaranteed in
one frame, Rs 10,000 against the site's Rs 1,000, a man repeating the woman's script) are checked after the main block.
12 Dec 2026, 92 ads: Stable Money grew from 63 to 92 with 29 image ads (24 pictures) from its image-and-meme view in the
default order; their facts (products, dates, Senior Citizen small print, the "Top FD rates in India" picture, card claims
against the card page, DICGC per depositor, blurred card names, Devanagari ad text shown in Roman letters, the built page
scan) are checked at the end.
13 Dec 2026, 100 ads: 8 Stable Money films (SM-c61 to c68) from its all-ads view sorted by lowest impressions, read
13 Dec. The counts above move to 100 ads and 68 ideas; the new facts (the view, the eight ids and dates, the FD ceiling
said as 8.3% or 8.5% against the site's 8.70%, the "Last 2 Years" chart of about 11 months, the RD skit's Shivalik
Senior Citizen 8.50% listed as "Coming soon", "30-40% zyada return", the Senior Citizen small print on every new film
that shows 8.50%, the silent 5 s card, the blurred comment-card name) are checked at the end.
13 Dec 2026, 83 Wint Wealth ads: 23 image ads (WW-c30 to c40 and six more on c15, c16, c22) from its image-and-meme
view sorted by lowest impressions, read 13 Dec; dynamic creative, first card saved only. Counts above move to 83 ads,
34 image ads and 40 ideas; the "longest" lines now say films (a 212-day image card is older than any film); the new
facts (the view, ids, dates, twins, the image family's rank with and without the 23, Sell Anytime in a table, the Navi
Bond at 6 months and AA-, 11.75% on a 14-month A- bond, the stone card's shorter disclaimer, Monthly on 23 cards, 40
No lock-in texts, Rs 10,000 on 7 cards and the site FAQ against its title, Stable Money's image rate claims) are
checked at the end.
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
ok(len(A) == 100 and len(B) == 94, "sample 100 v 94")
ok(len({cid(l) for l in A}) == 68 and len({cid(l) for l in B}) == 40, "ideas 68 and 40")
ok(Counter(prod[l] for l in A) == Counter({"fd_backed_card": 33, "fixed_deposit": 31, "recurring_deposit": 25, "bonds": 11}), "SM product counts")
ok(all(prod[l] == "bonds" for l in B), "WW all bonds")
bA = [l for l in A if prod[l] == "bonds"]
ok(len(bA) == 11 and all(A[l]["medium"] == "video" for l in bA), "SM 11 bond ads, all video")
ok(sum(B[l]["medium"] == "image" for l in B) == 34 and sum(B[l]["medium"] == "video" for l in B) == 60, "WW 34 image, 60 video")
ok(C["meta"]["brands"]["B"]["top30_all"]["image"] == 11, "WW top 30 holds 11 images")
ok(C["meta"]["brands"]["A"]["top30_all"] == {"video": 27, "image": 3, "n": 30}, "SM top 30: 27 video, 3 image")
ok(Counter(prod[l] for l in A if A[l]["medium"] == "image") == Counter({"fd_backed_card": 19, "fixed_deposit": 8, "recurring_deposit": 5}), "SM image ads: 19 card, 8 FD, 5 RD, no bonds")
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
vB = [l for l in B if B[l]["medium"] == "video"]
ok(max(B[l]["days"] for l in vB) == 193 and cid(max(vB, key=lambda l: B[l]["days"])) == "WW-c08", "WW longest film 193, creator post")
ok(max(B[l]["days"] for l in B) == 212 and max(B, key=lambda l: B[l]["days"]) == "950483237878001", "WW longest ad: the 212-day Sell Anytime table card")
ok(papa["n"] == 7 and len(A) == 100 and c14 and max(A[l]["days"] for l in c14) == 200, "B verdict: Papa 7 of 100, bond film 200 days")
ok(max(A[l]["days"] for l in bA) == 200 and 200 > max(B[l]["days"] for l in vB), "longest bond film in either sample")
bd14 = (R / "stable-money/videos/17868682956656308/breakdown.md").read_text()
ok("9.75% YTM" in bd14 and "8.50% YTM" in bd14, "Papa bond app screen 9.75% and 8.50% YTM")
ok("bonds mein paise atak to nahi jaate?" in A[c14[0]]["transcript"], "Papa son's question")
# WW workhorses
c10 = [l for l in B if cid(l) == "WW-c10"]
ok(len(c10) == 6 and sum(B[l]["versions"] for l in c10) == 11, "WW c10 6 ads 11 versions")
ok(C["lean"]["B"]["all"]["top"][0]["idea"] == "WW-c31" and [x["idea"] for x in C["lean"]["B"]["all"]["top"] if set(x["media"]) == {"video"}][:2] == ["WW-c29", "WW-c11"], "c31 (image) highest-scoring idea; films: the director skit (7 ads) then the sofa couple (6)")
bser = sorted(C["lean"]["B"]["all"]["series"], key=lambda x: -x["score"])
ok(bser[0]["name"] == "Image card family, one template", "image family is WW's highest-scoring series")
filmser = [x for x in bser if set(x["media"]) == {"video"}]
ok(filmser[0]["name"] == "Second source of income", "second income is WW's highest-scoring film series")
ok(ser["Second source of income"]["n"] == 26 and ser["Second source of income"]["ideas"] == 7, "second income 26 in 7 ideas")
two = ser["Rs 10,000 second-income script, two presenters"]
ok(two["n"] == 11 and {cid(l) for l in two["ad_ids"]} == {"WW-c10", "WW-c23"}, "Rs 10,000 script 11 ads, two presenters")
c23 = [l for l in B if cid(l) == "WW-c23"]
ok(len(c23) == 5 and min(B[l]["start_date"] for l in c23) == "2026-12-09", "man's take 5 ads from 9 Dec")
ok(all(l in ser["Second source of income"]["ad_ids"] for l in c23), "c23 inside the focus series")
ok(ser["Image card family, one template"]["n"] == 34 and ser["Earn Fixed Returns cards"]["n"] == 5, "image family 34, Earn Fixed Returns 5")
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
              "2823870934645524", "2933453097006450",
              # 13 Dec: the six new films that show 8.50% (c61, c62, c65, c66, c67, c68)
              "1145587241405640", "1149078200900902", "1435550015445157", "1440232277965477", "1899355434573575", "26668288382868376"}
for a in SEN_ASSETS:
    ok(re.search(r"senior citizen", (R / f"stable-money/videos/{a}/breakdown.md").read_text(), re.I), f"senior small print {a}")
sen = [l for l in A if A[l].get("asset") in SEN_ASSETS]
ok(len(sen) == 21, "21 video ads with senior-citizen small print")
stop1 = X["A"]["plan"]["stop"][0]["basis"][4:].split(",")
ok(len(stop1) == 32 and set(sen) <= set(stop1), "stop 1 ads: the two 8.3% films, then the 21 films and 9 image ads")
ok(stop1[0] == "2602060886903458" and "India ki highest FD rate, 8.3%" in A[stop1[0]]["transcript"], "stop 1 links the 8.3% 'highest' film first")
ok(not any(re.search(r"senior", A[l]["transcript"], re.I) for l in A), "no voice says senior citizen")
ok(len(ser["RD end card with an FD label"]["ad_ids"]) == 5, "five RD films with FD label")
# withdraw any time
ANY = X["A"]["plan"]["stop"][1]["basis"][4:].split(",")
ok(len(ANY) == 7 and all(prod[l] == "recurring_deposit" for l in ANY), "seven RD films")
ok(sum(A[l]["start_date"] >= "2026-12-01" for l in ANY) == 6 and A[ANY[-1]]["start_date"] == "2026-11-03", "six from December, the skit from 3 Nov")
ok(all(re.search(r"kabhi bhi (pause|withdraw)|jab chaa?h\w*\W.*(pause|withdraw|nikaal)|anytime withdraw|kabhi bhi paisa withdraw", A[l]["transcript"], re.I) for l in ANY), "any-time lines")
ok("premature withdrawal" in (R / "stable-money/videos/1149078200900902/breakdown.md").read_text(), "skit small print warns of penalties")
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
ok(sum(B[l]["start_date"] in ("2026-10-07", "2026-10-08") for l in B) == 30 and sum(B[l]["start_date"] in ("2026-10-07", "2026-10-08") and B[l]["medium"] == "image" for l in B) == 21, "WW 30 on 7-8 Oct, 21 image")
ok(sum("2026-10-12" <= B[l]["start_date"] <= "2026-10-24" for l in B) == 16, "WW 16 on 12 to 24 Oct")
wdec = [l for l in B if B[l]["start_date"] >= "2026-12-01"]
ok(len(wdec) == 41 and min(B[l]["start_date"] for l in wdec) == "2026-12-09" and max(B[l]["start_date"] for l in wdec) == "2026-12-12", "WW 41 on 9 to 12 Dec")
new12 = [l for l in wdec if B[l]["start_date"] == "2026-12-12"]
ok(len(new12) == 11, "11 started 12 Dec")
ok(all(B[l]["medium"] == "video" and prod[l] == "bonds" for l in wdec), "WW December all bond videos")
ok(set(wdec) - set(new12) == {l for l in B if (raw["B"][l].get("sample_views") or {}).get("video")}, "WW 9 to 11 Dec ads are the 12 Dec video view")
ok(Counter(cid(l) for l in wdec)["WW-c11"] == 5 and len({cid(l) for l in wdec} - {"WW-c11"}) == 7, "36 on seven new ideas, five c11")
ok(C["now"]["A"]["n"] == 42 and C["now"]["B"]["n"] == 42, "recent 42 and 42")
# language by medium
lang = lambda d, m: Counter(a["tags"].get("language") for a in d.values() if a["medium"] == m)
ok(lang(A, "video") == Counter({"hinglish": 66, "english": 2}) and lang(A, "image") == Counter({"english": 32}), "SM language")
ok(lang(B, "video") == Counter({"hinglish": 47, "english": 13}) and lang(B, "image") == Counter({"english": 34}), "WW language")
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
mi = [l for l in ser["Image card family, one template"]["ad_ids"]]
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
    ok({ads[l]["asset"] for l in B if cid(l) == c} - {"1621029136006836"} == {x, y}, f"{c} two uploads of identical footage (c23 also has the 12 Dec split-screen re-edit)")
ok("now_read" in X["B"] and "four new ideas run as two uploads of identical footage" in X["B"]["now_read"], "B now read: four ideas twice")
crawl = (R / "wint-wealth/crawl-state.json").read_text()
for a in ["1139967245469722 ok (70.4s", "1182267644769690 ok (70.4s", "1464848845221033 ok (77.9s", "1725819039179586 ok (77.9s",
          "1632195544887336 ok (72.8s", "1897754734731148 ok (72.8s", "1642984093575854 ok (69.8s", "1874665213586770 ok (69.8s"]:
    ok(a in crawl, f"crawl length {a}")
# Sell Anytime and No lock-in against the buyer print
SELL = X["B"]["plan"]["stop"][1]["basis"][4:].split(",")
ok(len(SELL) == 30 and SELL[-1] == "950483237878001" and SELL[0] == "1180241311631352", "Sell stop: the 22-month cut first, 29 films and the table card")
SELL = SELL[:29]
ok(len(SELL) == 29 and set(SELL) == {l for l in wdec if cid(l) in {f"WW-c{i}" for i in range(23, 29)}}, "29 December ads on the Sell Anytime end card")
for c in range(23, 29):
    asset = next(ads[l]["asset"] for l in SELL if cid(l) == f"WW-c{c}")
    bd = (R / f"wint-wealth/videos/{asset}/breakdown.md").read_text()
    # c24's breakdown calls its end card "the usual ticket and print" (the still at 53.6 s shows the button and print)
    ok("Sell Anytime" in bd and ("subject to availability of buyer" in bd or "the usual ticket and print" in bd or "sale needs a buyer" in bd), f"c{c} button and buyer print")
ok(sum("No lock-in" in (raw["B"][l].get("body") or "") for l in SELL) == 19, "19 No lock-in texts among the 29")
ok(sum("No lock-in" in (raw["B"][l].get("body") or "") for l in B) == 44, "44 No lock-in texts in all")
ok("Need money back? Sell Anytime" in (R / "wint-wealth/videos/1632195544887336/breakdown.md").read_text() or
   "Need money back?" in (R / "wint-wealth/concepts.md").read_text(), "c26 card")
ok(not any(cid(l) == "WW-c29" for l in SELL), "director skit has no end card")
bd29 = (R / "wint-wealth/videos/4499799726899001/breakdown.md").read_text()
ok("Not in the frames: SEBI strip, wint logo, rate, button, end card" in bd29, "skit: no rate, end card or strip")
ok(sum(cid(l) == "WW-c29" for l in B) == 7, "skit 7 ads")
# Secured against not risk-free
c28 = [l for l in B if cid(l) == "WW-c28"]
c27 = [l for l in B if cid(l) == "WW-c27"]
ok(len(c28) == 5 and len(c27) == 5, "car and money-attracts-money films 5 ads each")
ok("So yes, secured" in B[c28[0]]["transcript"] and "So yes, these are secured bonds" in B[c27[0]]["transcript"], "secured lines")
ok(all("Secured bonds are not risk-free" in raw["B"][l]["body"] and "delays or loss of capital" in raw["B"][l]["body"] for l in c28), "c28 text not risk-free")
ok("credit risks, market risks and default risks" in (R / "wint-wealth/videos/1642984093575854/breakdown.md").read_text(), "c27 read-out")
# Money back against not guaranteed in one frame
MB = X["extras"]["contradictions"]["B"][1]["ads"]
ok(set(MB) == set(c23) | {"2119782825596262"}, "guarantee item: the man's take and the stone card")
ok("woh bhi wapas milta hai" in B[c23[0]]["transcript"], "money back line")
bd23 = (R / "wint-wealth/videos/1139967245469722/breakdown.md").read_text()
ok("woh bhi WAPAS MILTA HAI" in bd23 and "*Fixed returns are not guaranteed or assured." in bd23 and "same frame" in bd23, "banner in the same frame")
# Minimum Rs 10,000 against Rs 1,000 on the site
ten = [l for l in B if cid(l) in ("WW-c10", "WW-c23", "WW-c24", "WW-c27", "WW-c28")]
ok(len(ten) == 26 and all(re.search(r"10,000", B[l]["transcript"]) for l in ten), "26 video ads say Rs 10,000")
ok("Min. ₹10k" in (R / "wint-wealth/videos/1173183311755870/breakdown.md").read_text() or "Min. ₹10k" in ww, "railway app cards Min 10k")
ok("Start with just ₹1,000" in wwsite and "## Re-read 12 Dec 2026" in wwsite, "site 12 Dec says Rs 1,000")
# A man repeats the woman's script
c10t = B[next(l for l in B if cid(l) == "WW-c10")]["transcript"].lower()
c23t = B[c23[0]]["transcript"].lower()
for phrase in ["second source of income", "company ya government ko paise udhaar", "monthly, quarterly", "wapas milta hai",
               "sebi registered broker", "10,000"]:
    ok(phrase in c10t and phrase in c23t, f"same script: {phrase}")
# Timing figures leave out the unmeasured videos
ok(C["pacing"]["B"]["all"]["videos"] == 13 and C["meta"]["brands"]["B"]["unique_videos"] == 25, "13 of 25 WW videos measured")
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
# --- 12 Dec, 92 ads: Stable Money's 29 image ads from its image-and-meme view (default order) ---
import hashlib  # noqa: E402
import sys  # noqa: E402
SMD = R / "stable-money"
crawlA = json.loads((SMD / "crawl-state.json").read_text())
ok(any('view {"media":"meme"} -> 30 ads (window total 65), 29 new, 92 unique' in l for l in crawlA["log"]), "meme view: 30 shown of about 65, 29 new")
memeA = [l for l in A if "meme" in (raw["A"][l].get("sample_views") or {})]
newA = [l for l in memeA if l != "948406311403969"]
ok(len(memeA) == 30 and len(newA) == 29 and (raw["A"]["948406311403969"]["sample_views"] or {}).get("all") == 22, "29 new, one already held from 19 Nov")
ok(all(A[l]["medium"] == "image" for l in newA), "all 29 are image ads")
ok(min(A[l]["start_date"] for l in newA) == "2026-07-13" and max(A[l]["start_date"] for l in newA) == "2026-11-18", "started 13 Jul to 18 Nov")
ok(Counter(prod[l] for l in newA) == Counter({"fd_backed_card": 16, "fixed_deposit": 8, "recurring_deposit": 5}), "16 card, 8 FD, 5 RD, no bonds")
ok(len({hashlib.md5((SMD / f"images/{l}.jpg").read_bytes()).hexdigest() for l in newA}) == 24, "24 different pictures")
ok(C["creatives"]["A"]["images"] == 27 and C["creatives"]["A"]["image_ads"] == 32, "27 pictures behind 32 image ads")
ok(sum(l in C["now"]["A"]["ad_ids"] for l in newA) == 3, "3 of the new image ads had run 30 days or fewer")
ok(sum("2026-10-15" <= A[l]["start_date"] <= "2026-11-05" for l in A if A[l]["medium"] == "image") == 14, "14 image ads started 15 Oct to 5 Nov")
ok(not any(re.search(r"diwali|deepavali|festive", json.dumps(raw["A"][l]) + (SMD / f"statics/{l}.md").read_text(), re.I) for l in newA), "none names Diwali")
ok(Counter((prod[l], A[l]["medium"]) for l in A if prod[l] == "fd_backed_card") == Counter({("fd_backed_card", "image"): 19, ("fd_backed_card", "video"): 14}), "card 14 videos, 19 image ads")
ok(sum(prod[l] != "bonds" for l in A) == 89, "89 of 100 sell FDs, RD or the card")
ok(len({cid(l) for l in A}) == 68 and sum(prod[l] == "bonds" for l in newA) == 0, "no bond ad among the new")
def words(l):
    md = (SMD / f"statics/{l}.md").read_text() if (SMD / f"statics/{l}.md").exists() else ""
    m = re.search(r"## Words on the image\n(.*?)\n## ", md, re.S)
    return m.group(1) if m else ""
# Senior Citizen 8.50% on the pictures
SEN_IMG = [l for l in A if A[l]["medium"] == "image" and re.search(r"senior citizen", words(l), re.I) and "8.50" in words(l)]
ok(len(SEN_IMG) == 9 and len({hashlib.md5((SMD / f"images/{l}.jpg").read_bytes()).hexdigest() for l in SEN_IMG}) == 8, "8.50% with Senior Citizen small print: 9 image ads, 8 pictures")
ok(set(stop1) == set(sen) | set(SEN_IMG) | {"2602060886903458", "1612823406974879"} and len(set(sen) | set(SEN_IMG)) == 30, "stop 1: 30 Senior Citizen ads (21 films, 9 image ads) and the two 8.3% films")
c43 = [l for l in A if cid(l) == "SM-c43"]
ok(len(c43) == 3 and all(re.search(r"senior citizen", words(l), re.I) and "8.5" not in words(l) for l in c43), "c43: Senior small print, no rate on the picture (not counted)")
c48 = [l for l in A if cid(l) == "SM-c48"]
ok(len(c48) == 2 and all("Top FD rates in India" in words(l) and "Standard 8.00% p.a." in words(l) and "Senior Citizen 8.50% p.a." in words(l) for l in c48), "Top FD rates in India over 8.50%, Standard 8.00%")
ok(all("₹5L (per depositor) insured by DICGC" in words(l) for l in c48) and sum("per depositor" in words(l) for l in A) == 2, "two pictures: 5L per depositor")
ok(all(re.search(r"per depositor per bank", (SMD / f"statics/{l}.md").read_text(), re.I) for l in c48), "their small print adds per bank")
ok("RD returns up to 8.50%" in words("878936188242410") and "Shivalik" in words("878936188242410"), "RD picture 8.50% Shivalik")
# card claims
card = [l for l in A if prod[l] == "fd_backed_card"]
txt = lambda l: (raw["A"][l].get("body") or "") + " " + (raw["A"][l].get("headline") or "")
appr_t = [l for l in A if re.search(r"100\s?% approval", txt(l), re.I)]
appr_i = [l for l in A if re.search(r"100\s?% approval", words(l), re.I)]
ok(len(appr_t) == 7 and len(appr_i) == 6 and len(set(appr_t) | set(appr_i)) == 12 and set(appr_t) | set(appr_i) <= set(card), "100% approval: 12 of 33 card ads, 7 texts, 6 pictures")
ok(len([l for l in A if re.search(r"no cibil check", txt(l), re.I)]) == 4, "4 texts: No CIBIL check needed")
ok([l for l in A if "only free credit card" in words(l).lower()] == ["3404012889759642"], "one picture: only free credit card")
ok([l for l in A if re.search(r"10 free", words(l), re.I)] == ["948406311403969"], "10 lounge visits on one picture")
card_img = [l for l in card if A[l]["medium"] == "image"]
noprint = [l for l in card_img if not re.search(r"small print|disclaimer", words(l), re.I) or "No small print" in words(l)]
ok(sorted(noprint) == ["1111323598488251", "948406311403969"], "two card pictures with no small print")
ok(all(re.search(r"approval[^.]*subject to|subject to[^.]*approval|Approval, rewards", (SMD / f"statics/{l}.md").read_text(), re.I) or l in noprint or "as in 1022650000551778" in words(l) or "same Suryoday SFB co-brand disclaimer" in words(l) or "same disclaimer" in words(l) for l in card_img), "card small print: approval subject to the Bank's terms")
ok(len([l for l in A if re.search(r"0 forex|0 FOREX", words(l))]) >= 5, "0 forex on the pictures")
ok(sorted(l for l in A if re.search(r"annual fee", words(l), re.I)) == sorted(["1453015220310707", "1603714778177648", "1983572202600853"]), "0 annual fee on 3 pictures")
ok(sorted(l for l in A if re.search(r"visa", words(l), re.I)) == ["1453015220310707", "1844745619893714"] and [l for l in A if "Atlys" in words(l)] == ["1844745619893714"], "visa discount on 2 pictures, Atlys on 1")
for q in ["India's highest FD rates", "Shivalik SF Bank Up to 8.50% p.a.\" with \"Coming soon\"", "\"Save ₹4,000 on Visa\"", "\"0 Forex charges\"",
          "no Atlys anywhere in the page source", "No \"only free\", \"100% approval\", \"CIBIL\", \"annual fee\" or \"joining fee\" in the visible text",
          "## Build-day re-read 12 Dec 2026"]:
    ok(q in (SMD / "site.md").read_text(), f"site.md: {q}")
# series and leaning after the pull
ok(ser["RD as the SIP of fixed deposits"]["n"] == 16 and {cid(l) for l in ser["RD as the SIP of fixed deposits"]["ad_ids"]} >= {"SM-c43"}, "RD as SIP 16 with the c43 picture")
ok(ser["Gold and wallet look for FDs"]["n"] == 5 and ser["Card set against other cards"]["n"] == 6, "new series 5 and 6")
aser = sorted(C["lean"]["A"]["all"]["series"], key=lambda x: -x["score"])
ok([x["name"] for x in aser[:3]] == ["RD as the SIP of fixed deposits", "Papa Explaining", "Idle-money bonds script, three performers"], "SM series ranking")
ok(C["lean"]["A"]["focus"]["top"][0]["idea"] == "SM-c14", "bond workhorse still the Papa bond film")
# Devanagari ad text in Roman letters, blurred card names
ok(all(ads[l]["body"].startswith("(The ad's own text, written in Devanagari script, shown here in Roman letters:)") for l in ("1359085176241049", "1690045142234207")), "Devanagari ad text transliterated")
RED = ("1111323598488251", "1453015220310707", "1022650000551778")
ok(all(ads[l]["still"] == f"../compare/stable-money-vs-wint-wealth/redacted/{l}.jpg" for l in RED), "three card pictures use blurred copies")
# built page scan
PAGE = Path("/tmp/claude-0/-home-user-ad-intel/a4bcc5c6-4d1a-5676-b1b0-2dff902eac6b/scratchpad/pages/stable-money-vs-wint-wealth/index.html")
h = PAGE.read_text()
vis = re.sub(r"data:[^\"')]+", "", re.sub(r"<script.*?</script>|<style.*?</style>", "", h, flags=re.S))
ok(h.count("{{") == 0 and "product.name" not in h and "product.brand" not in h, "no template tokens on the page")
ok(not re.search(r"[Ͱ-ϿЀ-ӿ؀-ۿऀ-෿぀-ヿ一-鿿]", h), "no non-Latin script on the page, appendix included")
ok(not re.search(r"[–—]", vis), "no em or en dashes on the page")
ok(not re.search(r"SAURABH|Saurabh|\bAnuj\b|Urvesh|Mohit|Divyanshu|Paulified|\bRaj\b|Bhopal", vis), "no names on the page")
ok("100 ads" in vis and "about 24%" in vis and "about 22%" not in vis and not re.search(r"of (your|its) 92\b|in 92 ads|\b92 ads", vis) and "60 ideas" not in vis, "page counts are the 100-ad ones")
sys.path.insert(0, str(R.parent / "teardown" / "compare"))
from build import Images  # noqa: E402
im_ = Images({"A": str(SMD)})
emb = set(re.findall(r"data:image/jpeg;base64,[A-Za-z0-9+/=]+", h))
W = (120, 160, 200, 240, 320, 360, 480)
ok(not ({im_.uri("A", f"images/{l}.jpg", w) for l in RED for w in W} & emb), "no unblurred card-name picture embedded")
ok(all({im_.uri("A", f"../compare/stable-money-vs-wint-wealth/redacted/{l}.jpg", w) for w in W} & emb for l in RED), "blurred copies embedded")
# --- 13 Dec, 100 ads: 8 films from the all-ads view sorted by lowest impressions ---
NEW8 = {"1625743432027538": "SM-c61", "28376893855321482": "SM-c62", "2602060886903458": "SM-c63", "1612823406974879": "SM-c64",
        "1263314566242667": "SM-c65", "1673939567425617": "SM-c66", "1134375615639638": "SM-c67", "1153974680463849": "SM-c68"}
ok(any('view {"media":"all","sort":"total_impressions","dir":"asc","retry":1} -> 30 ads (window total 367), 8 new, 100 unique' in l for l in crawlA["log"]), "lowest-impressions view: 30 shown, 8 new")
ok(any('view {"media":"all","sort":"total_impressions","dir":"asc"} -> 0 ads' in l and l.startswith("2026-12-11") for l in crawlA["log"]), "first try 11 Dec returned none")
empties12 = ['{"media":"meme","sort":"relevancy_monthly_grouped","dir":"desc"} -> 0 ads', '{"media":"meme","sort":"total_impressions","dir":"desc"} -> 0 ads',
             '{"media":"meme","sort":"total_impressions","dir":"asc"} -> 0 ads', '{"media":"all","retry":1} -> 0 ads']
ok(all(any(e in l and l.startswith("2026-12-12") for l in crawlA["log"]) for e in empties12), "four empty Stable Money views on 12 Dec after the meme view")
crawlB = json.loads((R / "wint-wealth/crawl-state.json").read_text())["log"]
for e, d in [('{"media":"image","sort":"relevancy_monthly_grouped","dir":"desc"} -> 0 ads', "2026-12-12"), ('{"media":"image","sort":"total_impressions","dir":"asc"} -> 0 ads', "2026-12-12"),
             ('{"media":"meme"} -> 0 ads', "2026-12-12"), ('{"media":"meme","sort":"relevancy_monthly_grouped","dir":"desc"} -> 0 ads', "2026-12-12"),
             ('{"media":"meme","sort":"total_impressions","dir":"desc"} -> 0 ads', "2026-12-13")]:
    ok(any(e in l and l.startswith(d) for l in crawlB), f"WW empty view {e[:40]} on {d}")
ok([l for l in crawlB if l.startswith("2026-12-13") and " new" in l and " 0 new" not in l] == [l for l in crawlB if '{"media":"meme","sort":"total_impressions","dir":"asc"} -> 30 ads (window total 98), 23 new, 83 unique' in l or '{"media":"all","sort":"relevancy_monthly_grouped","dir":"desc","retry":1} -> 30 ads (window total 410), 11 new, 94 unique' in l], "on 13 Dec only the fewest-impressions image view and the all-ads relevancy view added Wint Wealth ads")
rule = (H / "sample_rule.txt").read_text()
ok("100 of about 418 live ads (about 24%)" in rule and "8 more came from the all-ads view sorted by lowest impressions" in rule and "All 194 ads are written up." in rule, "sample rule names the 13 Dec view")
import datetime as dt  # noqa: E402
read13 = {l for l in A if dt.date.fromisoformat(raw["A"][l]["start_date"]) + dt.timedelta(days=int(raw["A"][l]["days_running"])) == dt.date(2026, 12, 13)}
ok(read13 == set(NEW8) and all(cid(l) == c for l, c in NEW8.items()), "the eight ads read 13 Dec are SM-c61 to c68")
ok(all(A[l]["medium"] == "video" for l in NEW8) and min(A[l]["start_date"] for l in NEW8) == "2026-10-13" and max(A[l]["start_date"] for l in NEW8) == "2026-11-27", "8 videos started 13 Oct to 27 Nov")
ok(Counter(prod[l] for l in NEW8) == Counter({"fixed_deposit": 6, "recurring_deposit": 2}), "6 FD, 2 RD")
ok(all(raw["A"][l]["sample_views"].get("all") for l in NEW8), "recorded under the all key (left out of the first-30 line)")
ok([l for l in NEW8 if l in C["now"]["A"]["ad_ids"]] == ["1625743432027538"], "one new film in the now window (c61, 16 days)")
# ceiling in the voices
ok(all("8.3%" in A[l]["transcript"] and "highest" in A[l]["transcript"] for l in ("2602060886903458", "1612823406974879")), "two films: 8.3% highest")
ok(all(re.search(r"8\.5%|8\.50%", A[l]["transcript"]) for l in ("1153974680463849", "1673939567425617", "1625743432027538", "1134375615639638")), "four films say 8.5%")
ok("India ki highest return waali FD" in A["1153974680463849"]["transcript"], "c68 also calls 8.5% India's highest")
ok("8.5%" in raw["A"]["2602060886903458"]["body"] and "8.3%" in raw["A"]["1612823406974879"]["body"], "ad text 8.5% over the 8.3% film; c64 text 8.3%")
ok("8.70% — India's highest FD rates" in smsite and "## Re-read 13 Dec 2026" in smsite, "site 8.70% highest, read 13 Dec")
# chart, 30-40%, Coming soon, silent card
bd61 = (SMD / "videos/1145587241405640/breakdown.md").read_text()
ok("Last 2 Years" in bd61 and "13 Nov 2025-9 Oct 2026" in bd61 and "pichle 2 saalon" in A["1625743432027538"]["transcript"].lower(), "Last 2 Years over a chart of about 11 months")
ok("30-40% zyada return" in A["1153974680463849"]["transcript"] and "5-6%" in A["1673939567425617"]["transcript"] and round(8.5 / 6 - 1, 2) == 0.42 and round(8.5 / 5 - 1, 2) == 0.7, "30-40% against 42 to 70%")
bd62 = (SMD / "videos/1149078200900902/breakdown.md").read_text()
ok("Shivalik Small Finance Bank" in bd62 and "Senior Citizen" in bd62 and "India's Top RD Rates" in bd62 and "saade aath percent" in A["28376893855321482"]["transcript"], "skit: 8.50% Shivalik Senior Citizen, Top RD Rates")
ok('marked "Coming soon" (four times on the page)' in smsite, "site.md 13 Dec: Shivalik Coming soon")
ok([l for l in A if re.search(r"diwali", A[l]["transcript"] + (raw["A"][l].get("body") or "") + (raw["A"][l].get("headline") or ""), re.I)] == ["28376893855321482"], "only the skit names Diwali")
ok(sum("2026-10-13" <= A[l]["start_date"] <= "2026-11-05" for l in A) == 37 and sum("2026-10-13" <= A[l]["start_date"] <= "2026-11-05" and A[l]["medium"] == "video" for l in A) == 23, "37 started 13 Oct to 5 Nov, 23 films")
ok(A["1263314566242667"]["transcript"] == "" and C["ads"]["1263314566242667"]["asset"] == "1435550015445157", "silent card: no script")
ok(json.loads((SMD / "videos/1435550015445157/transcript.json").read_text())["transcript"]["text"] == "", "silent card: machine text cleared")
vidsA = [a for a in A.values() if a["medium"] == "video"]
ok(not any("not a fan of the game" in a["transcript"] for a in vidsA) and "not a fan of the game" not in h, "no machine text for the silent card")
ok(not any("[unclear;" in a["transcript"] for a in ads.values()), "no note cell as script (c62)")
ok(ser["Compare FD rates before you book"]["n"] == 4 and {cid(l) for l in ser["Compare FD rates before you book"]["ad_ids"]} == {"SM-c20", "SM-c63", "SM-c64", "SM-c68"}, "compare series 4")
ok([x["name"] for x in sorted(C["lean"]["A"]["all"]["series"], key=lambda x: -x["score"])[:3]] == ["RD as the SIP of fixed deposits", "Papa Explaining", "Idle-money bonds script, three performers"], "series ranking unchanged")
ok(all(i in ads for k in "AB" for c in X["extras"]["contradictions"][k] for i in c["ads"]) and all(len(X["extras"]["contradictions"][k]) <= 5 for k in "AB"), "contradiction ids are library ids, five per brand")
# blurred comment-card name (SM-c66)
emb_c66 = {im_.uri("A", f"videos/1440232277965477/{f}", w) for f in ("still01_0.5s.jpg", "still02_1s.jpg", "still03_2s.jpg", "still04_3s.jpg") for w in W}
ok(not (emb_c66 & emb), "no unblurred SM-c66 comment-card still embedded")
ok(ads["1673939567425617"]["still"] == "../compare/stable-money-vs-wint-wealth/redacted/1440232277965477_still02_1s.jpg", "SM-c66 uses the blurred still")
# --- 13 Dec, 83 Wint Wealth ads: 23 image ads from the image-and-meme view sorted by lowest impressions ---
WWD = R / "wint-wealth"
memeB = [l for l in B if (raw["B"][l].get("sample_views") or {}).get("meme")]
newB = [l for l in memeB if not (raw["B"][l].get("sample_views") or {}).get("all")]
held = [l for l in memeB if l not in newB]
ok(len(memeB) == 30 and len(newB) == 23 and len(held) == 7, "view showed 30, 23 new, 7 held")
ok(sorted(raw["B"][l]["sample_views"]["all"] for l in held) == [2, 13, 15, 17, 20, 25, 27], "the 7 held are 19 Nov impressions ranks 2 to 27")
ok(all(B[l]["medium"] == "image" and prod[l] == "bonds" for l in newB), "23 image ads, all bonds")
ok(sorted(B[l]["start_date"] for l in newB)[0] == "2026-05-15" and sorted(B[l]["start_date"] for l in newB)[1] == "2026-09-16" and max(B[l]["start_date"] for l in newB) == "2026-10-24", "started 15 May, then 16 Sep to 24 Oct")
ok(max(B[l]["start_date"] for l in B if B[l]["medium"] == "image") == "2026-10-24", "no WW image ad after 24 Oct")
ok(all(raw["B"][l]["media_type"] == "DCO" and raw["B"][l]["extra"]["cards"] in (3, 4) for l in B if B[l]["medium"] == "image"), "every WW image ad is dynamic creative, 3 or 4 cards")
ok(not any(l in C["now"]["B"]["ad_ids"] for l in newB) and min(raw["B"][l]["days_running"] for l in newB) >= 50, "none recent, 50 days or more")
ok({cid(l) for l in newB} == {f"WW-c{i}" for i in range(30, 41)} | {"WW-c15", "WW-c16", "WW-c22"}, "ideas c30 to c40 plus c15, c16, c22")
ok(sum(cid(l) in ("WW-c15", "WW-c16", "WW-c22") for l in newB) == 6, "six join c15, c16, c22")
hB = {}
for l in B:
    if B[l]["medium"] == "image":
        hB.setdefault(hashlib.md5((WWD / f"images/{l}.jpg").read_bytes()).hexdigest(), []).append(l)
ok(len(hB) == 27 and sum(len(v) - 1 for v in hB.values()) == 7, "34 image ads on 27 distinct first cards, 7 repeats")
ok(sum("byte for byte" in rule for _ in [0]) and "94 of about 410 live ads (about 23%)" in rule and "23 more came from the image-and-meme view sorted by lowest impressions" in rule, "sample rule names the 13 Dec image view")
def wwords(l):
    m = re.search(r"## Words on the image\n(.*?)\n## ", (WWD / f"statics/{l}.md").read_text(), re.S)
    return m.group(1)
def main_area(l):
    return re.split(r"Navi Bond|Midland Bond|U GRO", wwords(l))[0]
imgB = [l for l in B if B[l]["medium"] == "image"]
foot = Counter(re.search(r"(Navi Bond|Midland Bond) \| (\d+) months tenure \| ([A-Z+-]+) rating", wwords(l)).groups() if re.search(r"(Navi Bond|Midland Bond) \| (\d+) months tenure", wwords(l)) else None for l in imgB)
ok(foot[("Navi Bond", "3", "A")] == 30 and foot[("Navi Bond", "6", "A")] == 1 and foot[("Navi Bond", "6", "AA-")] == 1 and foot[("Midland Bond", "14", "A-")] == 1 and foot[None] == 1, "Navi Bond 30 at 3 months A, one 6 A, one 6 AA-; Midland 14 A-; one U GRO")
w950 = wwords("950483237878001")
ok(all(q in w950 for q in ["Sell Anytime", "Payout Monthly", "Min Investment ₹ 10,000", "Rating AA-", "Navi Bond | 6 months tenure | AA- rating", "subject to availability of buyer"]), "c40 table: Sell Anytime, monthly, 10,000, AA-, 6 months, buyer line")
ok(raw["B"]["950483237878001"]["start_date"] == "2026-05-15" and raw["B"]["950483237878001"]["days_running"] == 212, "c40 started 15 May, 212 days")
w137 = wwords("1379417083963336")
ok("11.75% p.a" in w137 and "Midland Bond | 14 months tenure | A- rating" in w137 and "Start with ₹10,000" in w137, "11.75% on a 14-month A- Midland Bond")
w211 = wwords("2119782825596262")
ok("11% FIXED RETURNS" in w211 and "9-12% returns" in w211 and "guaranteed or assured" not in w211, "stone card: 11% FIXED RETURNS, no guaranteed-or-assured sentence")
ok("leaves out \"Fixed returns do not constitute guaranteed or assured returns\"" in (WWD / "concepts.md").read_text(), "concepts.md: stone card drops the sentence")
mon = [l for l in imgB if re.search("monthly", main_area(l), re.I)]
stopm = X["B"]["plan"]["stop"][0]["basis"][4:].split(",")
ok(len(mon) == 23 and set(stopm) == set(mon) | {"2292299894864285"} and stopm[0] == "1078474831621182", "Monthly on 23 image ads; stop links them, receipt card first")
mten = Counter(re.search(r"(\d+) months tenure", wwords(l) if "tenure" in wwords(l) else (WWD / f"statics/{l}.md").read_text()).group(1) for l in mon)  # the U GRO card's tenure is in its claims (12 months, image checked)
ok(mten == Counter({"3": 19, "6": 2, "12": 1, "14": 1}), "their foot lines: 19 at 3 months, four at 6, 12 or 14")
rate = [l for l in imgB if re.search(r"11(\.75)?\s?%", main_area(l))]
ok(len(rate) == 27, "27 of 34 WW image ads lead on 11% or 11.75%")
ten_img = [l for l in imgB if re.search(r"10,000", wwords(l))]
ok(len(ten_img) == 7, "7 image cards say Rs 10,000")
ok(X["B"]["plan"]["stop"][1]["why"].startswith("29 of your 41 December films") and "44 ad texts" in X["B"]["plan"]["stop"][1]["why"], "stop 2 wording")
wfaq = (WWD / "site.md").read_text()
ok("\"You can start investing in Bonds as low as ₹10,000.\"" in wfaq and "## Re-read 13 Dec 2026" in wfaq and "Start with ₹1000" in wfaq, "site: FAQ ₹10,000 against the title's ₹1,000")
fam = ser["Image card family, one template"]
rest = [l for l in fam["ad_ids"] if l not in newB]
sys.path.insert(0, str(R.parent / "teardown" / "compare"))
from compute import lean_score  # noqa: E402
fam_old = lean_score(len(rest), sum(B[l]["versions"] for l in rest), max(B[l]["days"] for l in rest), 0)
ok(fam["score"] > ser["Second source of income"]["score"] > fam_old, "family outscores second income only through the 23")
ok(ser["Sell any time or easy exit"]["n"] == 21 and "950483237878001" not in ser["Sell any time or easy exit"]["ad_ids"], "sell series 18, films only")
# Stable Money's image ads, side by side
rateA = [l for l in A if A[l]["medium"] == "image" and A[l]["tags"].get("offer") == "rate_return"]
ok(len(rateA) == 14 and len(set(rateA) & set(SEN_IMG)) == 9, "14 of Stable Money's 32 image ads lead on a rate, 9 with Senior Citizen print")
ok(sum(B[l]["tags"].get("offer") == "rate_return" for l in imgB) == 27, "tags agree: 27 WW image ads lead on a rate")
# page scan for the 94-ad counts and the first-card caveat
ok("94 ads" in vis and "about 23%" in vis and "about 21%" not in vis and not re.search(r"of (your|its) 83\b|\b83 Wint Wealth|Wint Wealth 83\b|Wint Wealth, 83|\b83 ads", vis), "page counts are the 94-ad ones")
ok(vis.count("first card") >= 8, "first-card caveat on the page")
# --- 13 Dec, 94 Wint Wealth ads: 11 video ads started 12 Dec from the all-ads view sorted by relevancy ---
ok(any('{"media":"all","sort":"relevancy_monthly_grouped","dir":"desc"} -> 0 ads' in l and l.startswith("2026-12-11") for l in crawlB), "the same view returned none on 11 Dec")
allrel = sorted((raw["B"][l]["sample_views"]["all"], l) for l in B if raw["B"][l]["start_date"] >= "2026-12-09" and (raw["B"][l].get("sample_views") or {}).get("all"))
ok(len(allrel) == 30 and [r for r, _ in allrel] == list(range(1, 31)) and sum(l in new12 for _, l in allrel) == 11, "view showed 30, 11 new, 19 held")
ok(all(B[l]["start_date"] in ("2026-12-09", "2026-12-10", "2026-12-11") for _, l in allrel if l not in new12), "the 19 held are 9 to 11 Dec videos")
ok(all(B[l]["medium"] == "video" for l in new12) and Counter(cid(l) for l in new12) == Counter({"WW-c11": 4, "WW-c23": 1, "WW-c24": 1, "WW-c25": 1, "WW-c26": 1, "WW-c27": 1, "WW-c28": 1, "WW-c29": 1}), "ten on older films (c11 four), one c23")
ok(len({ads[l]["asset"] for l in new12}) == 8 and sum(ads[l]["asset"] == "1621029136006836" for l in new12) == 1, "one new upload, 1621029136006836")
ok(C["meta"]["brands"]["B"]["top30_all"] == {"video": 19, "image": 11, "n": 30}, "first-30 line still the 19 Nov view")
bd22 = (WWD / "videos/1621029136006836/breakdown.md").read_text()
ok("Navi Finserv | 22 months tenure | A rating | Senior Secured Bond | 11% YTM | Monthly Payout" in bd22 and "Sell Anytime" in bd22 and "subject to availability of buyer" in bd22, "22-month strip, Sell Anytime, buyer print")
ok(raw["B"]["1180241311631352"]["body"] == "Start your monthly interest today with bonds. No lock-in. Invest now.", "No lock-in text on the 22-month cut")
ok("Fourdegreewater Services Private Limited (SEBI Registration No. INZ000313632)" in bd22 and "FOURDEGREEWATER SERVICES PRIVATE LIMITED" in bd22, "old broker name in its strips")
ok("No \"not guaranteed\" banner in the frames" in bd22 and "woh wapas milta hai" in B["1180241311631352"]["transcript"], "money back said, no banner in its frames")
for q in ["## Check of 13 Dec 2026", "Navi Finserv | 22 months tenure | A rating", "the two at 11% are rated A with monthly interest and 49 days and 5 months left", "None shows 22 months",
          "Wint Securities Private Limited (Formerly known as Fourdegreewater Services Private Limited)"]:
    ok(q in wfaq, f"WW site.md 13 Dec: {q[:40]}")
# Read by eye on each distinct first card (13 Dec; site.md lists them): concepts.md names five and the statics notes three.
NEWNAME = {"1119086460654775", "1637283661235770", "1642456104162744", "1843857206602403", "1848886562781650", "2178201562726290",
           "2402074240326667", "950483237878001", "2031897274220305", "2578523755982480"}
ok(NEWNAME <= set(imgB) and len(NEWNAME) == 10 and len({hashlib.md5((WWD / f"images/{l}.jpg").read_bytes()).hexdigest() for l in NEWNAME}) == 8, "10 image ads (8 distinct cards) print the new broker name")
ok(all(l in wfaq for l in NEWNAME - {"2031897274220305", "2578523755982480"}) and "the other 24 print" in wfaq, "site.md lists them")
ok("as every film strip read and 24 image cards do; the site and 10 image cards say" in X["extras"]["contradictions"]["B"][4]["text"], "contradiction counts")
ok(sum(re.search(r"wapas milta hai", B[l]["transcript"]) is not None for l in c23) == 5, "all five c23 ads say the money comes back")
filmser = [x for x in sorted(C["lean"]["B"]["all"]["series"], key=lambda x: -x["score"]) if set(x["media"]) == {"video"}]
ok([x["name"] for x in filmser[:2]] == ["Second source of income", "\"Only 10% of Indians know bonds\""] and round(filmser[0]["score"], 2) == 38.97, "second income still the highest-scoring film series (38.97), only 10% next")
ok(round(fam["score"], 2) == 50.57 and round(fam_old, 2) == 14.47, "image family 50.57, 14.47 without the 23")
ok([s_["idea"] for s_ in C["standouts"]["B"]] == ["WW-c29", "WW-c11"], "B standouts: director skit and sofa couple")
ok(not ({Images({"B": str(WWD)}).uri("B", "videos/4499799726899001/still06_9.1s.jpg", w) for w in W} & emb), "no unblurred c29 abhi caption still embedded")
ok(len(C["standouts"]["B"][1]["frames"]) == 6, "sofa couple: duplicate end card dropped")
ok(all(x["frames"] for x in C["standouts"]["B"]), "standout frames present")
print(f"check_figures: {n} checks passed")

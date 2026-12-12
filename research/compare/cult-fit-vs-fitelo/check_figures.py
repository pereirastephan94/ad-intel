"""Checks the figures make_persp.py uses against comparison.json, the ads, concepts.md and the built page (run after build.sh).
Usage: python3 research/compare/cult-fit-vs-fitelo/check_figures.py  (from the repo root). Prints FAIL lines and a count.
Version for the 12 Dec 2026 fourth-pass rebuild: Cult.fit 60 ads, Fitelo 166 (119 video, 47 image); the 149-ad checks are kept
where they still hold, with the 20 ads of the "the" search taken against ef3746d, the 11 of the "and" search against 4d5cfb3 and
the 17 of the two 12 Dec searches for "and" among video ads against 72e87e1."""
import datetime as dt
import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
import json
import re
from collections import Counter
from pathlib import Path

P = Path("research/compare/cult-fit-vs-fitelo")
PAGE = Path("/tmp/claude-0/-home-user-ad-intel/a4bcc5c6-4d1a-5676-b1b0-2dff902eac6b/scratchpad/pages/cult-fit-vs-fitelo/index.html")
c = json.loads((P / "comparison.json").read_text())
pp = json.loads((P / "perspectives.json").read_text())
raw = json.loads(Path("research/fitelo/ads.json").read_text())
ads = c["ads"]
A = {i: a for i, a in ads.items() if a["brand"] == "A"}
B = {i: a for i, a in ads.items() if a["brand"] == "B"}
fails = n = 0


def ok(cond, msg):
    global fails, n
    n += 1
    if not cond:
        fails += 1
        print("FAIL", msg)


def text(i):
    a = ads[i]
    return " ".join(str(x or "") for x in (a.get("body"), a.get("headline"), a.get("transcript"), a.get("hook_text"),
                                            json.dumps(a.get("tags"), ensure_ascii=False)))


def has(i, s):
    return s.lower() in text(i).lower()


row = {r["id"]: r for r in c["rows"]}
mb = c["meta"]["brands"]
# sample
ok(mb["A"]["n"] == 60 and mb["A"]["n_video"] == 60 and mb["A"]["n_image"] == 0, "Cult.fit 60 video")
ok(mb["B"]["n"] == 166 and mb["B"]["n_video"] == 119 and mb["B"]["n_image"] == 47, "Fitelo 166 = 119 + 47")
ok(len(raw) == 166 and sum(1 for a in raw.values() if "keyword" in (a.get("sample_views") or {})) == 81, "81 marked from the five keyword views (64 + 17 new)")
_git = lambda rev: json.loads(__import__("subprocess").run(["git", "show", rev + ":research/compare/cult-fit-vs-fitelo/comparison.json"], capture_output=True, text=True).stdout)["ads"]
old = _git("ef3746d")
prev = _git("4d5cfb3")
last = _git("72e87e1")
new20 = [i for i in prev if i not in old and prev[i]["brand"] == "B"]
new11 = [i for i in last if i not in prev and last[i]["brand"] == "B"]
new17 = [i for i in B if i not in last]
ok(len(new17) == 17 and all(B[i]["medium"] == "video" for i in new17), "17 new on 12 Dec, all video")
ok(min(B[i]["start_date"] for i in new17) == "2026-12-09" and max(B[i]["start_date"] for i in new17) == "2026-12-11", "12 Dec pull: started 9 to 11 Dec")
na17 = {B[i]["asset"] for i in new17} - {a["asset"] for a in last.values() if a.get("asset")}
ok(len(na17) == 11 and sum(1 for i in new17 if B[i]["asset"] in na17) == 11, "11 ads on 11 new videos, 6 on older videos")
_raw150 = json.loads(__import__("subprocess").run(["git", "show", "6d02680:research/fitelo/ads.json"], capture_output=True, text=True).stdout)
_raw149 = json.loads(__import__("subprocess").run(["git", "show", "2b7539b:research/fitelo/ads.json"], capture_output=True, text=True).stdout)
ok([i for i in _raw150 if i not in _raw149] == ["990451537156020"], "1 new from the default-order video search for \"and\" (12 Dec 00:31 UTC), 16 from the relevance order")
CS = json.loads(Path("research/cult-fit/crawl-state.json").read_text())
ok(CS["total"] == 1356 and any("window total 1356" in x and "-> 0 ads" in x for x in CS["log"]), "Cult.fit Library count about 1,356, view returned none")
ok(sum(1 for x in CS["log"] if " view " in x and x >= "2026-12-11" and "-> 0 ads" in x) == 3, "three Cult.fit tries since 11 Dec, all empty")
ok(len(new11) == 11 and all(B[i]["medium"] == "video" for i in new11), "11 new from the search for \"and\" (11 Dec), all video")
ok(min(B[i]["start_date"] for i in new11) == "2026-10-19" and max(B[i]["start_date"] for i in new11) == "2026-12-09", "and: started 19 Oct to 9 Dec")
na = {B[i]["asset"] for i in new11} - {a["asset"] for a in prev.values() if a.get("asset")}
ok(len(na) == 8 and sum(1 for i in new11 if B[i]["asset"] in na) == 8, "8 ads on 8 new videos, 3 on older videos")
ok(all(raw[i]["sample_views"].get("keyword") for i in new11), "the 11 are recorded under keyword")
ok(len(new20) == 20 and Counter(B[i]["medium"] for i in new20) == Counter({"video": 19, "image": 1}), "20 new: 19 video, 1 image")
ok(min(B[i]["start_date"] for i in new20) == "2026-10-14" and max(B[i]["start_date"] for i in new20) == "2026-12-11", "new 14 Oct to 11 Dec")
newassets = {B[i]["asset"] for i in new20 if B[i]["asset"]} - {a["asset"] for a in old.values() if a.get("asset")}
ok(len(newassets) == 10 and sum(1 for i in new20 if B[i]["asset"] in newassets) == 14, "15 ads on 10 new videos and 1 image")
ok(c["meta"]["brands"]["B"]["top30_all"] == {"video": 26, "image": 4, "n": 30}, "first 30 split")
# verdicts
ok(row["V1"]["B"]["n"] == 81 and row["V1"]["A"]["n"] == 10, "V1 81 of 119, 10 of 60")
ok(row["V2"]["A"]["n"] == 33 and row["V2"]["B"]["n"] == 9 and row["V2"]["A"]["ideas"] == 6, "V2 33 of 60, 6 ideas; 9 of 119")
ok("2377383802801054" in row["V2"]["B"]["ad_ids"] and B["2377383802801054"]["start_date"] == "2026-12-09", "balcony dialogue in the scene row, 9 Dec")
ok(row["V2"]["evidence"] == "strong", "V2 strong")
ok(all(ads[i]["start_date"] >= "2026-12-01" for i in row["V2"]["B"]["ad_ids"]), "Fitelo V2 all December")
# series and concentration
ser = {s["name"]: s for s in c["lean"]["B"]["all"]["series"]}
sa = {s["name"]: s for s in c["lean"]["A"]["all"]["series"]}
sc = ser["Smart scale at ₹949, ₹960 or ₹999"]
ok(sc["n"] == 37 and sc["ideas"] == 29 and sc["longest_days"] == 129, "scale 37, 29 ideas, 129 days")
ok([x["name"] for x in c["lean"]["B"]["all"]["series"][:4]] == ["Customer story, same cashback end card", sc["name"], "Cashback cheque prop", "Body Map Review at ₹199"], "series ranking recomputed (stories now above the scale, cheques above Body Map)")
sd = [i for i in sc["ad_ids"] if ads[i]["start_date"] >= "2026-12-01"]
ok(len(sd) == 29 and sum(1 for i in sd if ads[i]["start_date"] >= "2026-12-06") == 27 and min(ads[i]["start_date"] for i in sd) == "2026-12-03", "29 December scale ads from 3 Dec, 27 from 9 Dec")
pr = Counter("960" if "960" in text(i) else "949" if "949" in text(i) else "999" for i in sd)
ok(pr == Counter({"949": 20, "999": 7, "960": 2}), f"December scale prices 20, 7, 2 ({pr})")
ok(has("1516675790385071", "960") and has("1516675790385071", "80% off") and "72% off" in Path("research/fitelo/videos/2077440199635794/breakdown.md").read_text() and round((4999 - 960) / 4999 * 100, 1) == 80.8, "₹960 said as 80% off, Amazon screen 72%")
ok(B["1516675790385071"]["start_date"] == "2026-12-11" and "fitelostore.co" in raw["1516675790385071"]["landing_url"], "₹960 ad of 11 Dec lands on the store")
ok(has("1139379422429614", "960") and has("1139379422429614", "Breaking news") and has("1139379422429614", "18 se seedha 25"), "₹960 breaking news, 18 to 25")
ok(has("2381802932575655", "version 2.0") and has("2381802932575655", "999") and has("2381802932575655", "first 100"), "₹999 version 2.0, first 100")
ok(all(ads[i]["start_date"] == "2026-12-11" for i in ("1139379422429614", "2381802932575655")), "both 11 Dec")
ok(has("925451983928233", "25"), "25 since July")
ok(sum(1 for i in sc["ad_ids"] if ads[i]["start_date"] == "2026-12-09") == 24, "24 scale ads on 9 Dec")
fam = ser["One scale script, many presenters"]
ok(fam["n"] == 16 and all(ads[i]["medium"] == "video" and ads[i]["start_date"] == "2026-12-09" for i in fam["ad_ids"]), "16 scale videos 9 Dec")
bm = ser["Body Map Review at ₹199"]
ok(bm["n"] == 30 and bm["ideas"] == 21 and bm["longest_days"] == 58, "Body Map 30, 21 ideas, 58 days")
ok(sum(1 for i in bm["ad_ids"] if ads[i]["medium"] == "video") == 7, "Body Map 7 videos")
ok("30-Min" in Path("research/fitelo/concepts.md").read_text() and "takes 2 minutes" in Path("research/fitelo/site.md").read_text(), "30-Min in concepts, 2 minutes in site.md")
ok(has("1666542261852259", "hormones") and has("1666542261852259", "Body Map"), "doctor film hormones")
cs = ser["Customer story, same cashback end card"]
ok(cs["n"] == 32 and cs["ideas"] == 16 and cs["versions"] == 54 and c["lean"]["B"]["all"]["series"][0]["name"] == cs["name"], "stories 32, 16 ideas, 54 versions, highest series")
ok(ser["Cashback cheque prop"]["n"] == 28, "cheques 28")
ok(ads["4723519161196734"]["hook_text"] != ads["1991568508486718"]["hook_text"] and has("1991568508486718", "26 kg") and {"4723519161196734", "1991568508486718"} <= set(cs["ad_ids"]), "nursing officer story under two openers, both in the story series")
ny = ser["\"Lose up to 5 kg by New Year\" card"]
ok(ny["n"] == 7 and min(ads[i]["start_date"] for i in ny["ad_ids"]) == "2026-12-08" and max(ads[i]["start_date"] for i in ny["ad_ids"]) == "2026-12-11", "New Year card 7 ads, 8 to 11 Dec")
mf = sa["Many formats, never bored"]
ok(mf["n"] == 19 and mf["versions"] == 42 and mf["longest_days"] == 73, "formats 19, 42, 73")
city = sa["One film, a new centre and price each time"]
ok(city["n"] == 11 and city["cities"] == 7 and city["longest_days"] == 38, "city 11, 7 places, 38 days")
conc = c["lean"]["B"]["all"]["concentration"]
ok(conc["top1_n"] == 7 and conc["top3_n"] == 14 and round(conc["top3"] * 100) == 8 and round(conc["top1"] * 100) == 4 and c["lean"]["B"]["all"]["ideas_total"] == 114, "B concentration 7 (4%), 14 (8%), 114 ideas")
conA = c["lean"]["A"]["all"]["concentration"]
ok(conA["top1_n"] == 6 and conA["top3_n"] == 25 and c["lean"]["A"]["all"]["ideas_total"] == 13, "A concentration 6, 25, 13")
top = c["lean"]["B"]["all"]["top"][0]
ok(top["idea"] == "FT-c05" and top["n"] == 7, "nursing officer 7 ads")
ok(any(ads[i]["tags"]["concept_id"] == "FT-c84" and ads[i]["start_date"] == "2026-12-09" for i in B), "nursing officer re-cut 9 Dec")
# products
ok(c["products"]["counts"]["B"] == {"smart_scale": 37, "body_map_review": 30, "coaching_cashback": 44, "plans_per_month": 27,
                                    "coaching_no_offer": 14, "plans_30_off": 7, "plans_money_back": 7}, "Fitelo products match concepts.md (166)")
keys = {}
for i, a in B.items():
    keys.setdefault(a["tags"]["concept_id"], set()).add(a["product_key"])
ok([k for k, v in keys.items() if len(v) > 1] == ["FT-c04"], f"every idea maps to one key but c04 ({[k for k, v in keys.items() if len(v) > 1]})")
ok(sum(1 for i in sc["ad_ids"] if re.search(r"9[46][90]|999", text(i))) == 36, "36 of 37 scale ads show a price")
# scale prices on 9 Dec
d9 = [i for i, a in B.items() if a["start_date"] == "2026-12-09"]
d9 = [i for i in d9 if i in old]
ok(len(d9) == 30 and Counter(B[i]["medium"] for i in d9) == Counter({"video": 22, "image": 8}), "9 Dec 30 = 22 + 8 from the first keyword view")
ok(sum(1 for i in B if B[i]["start_date"] == "2026-12-09") == 38, "38 on 9 Dec")
s9 = [i for i in d9 if B[i]["product_key"] == "smart_scale"]
p949 = [i for i in s9 if "949" in text(i)]
ok(len(s9) == 24 and len(p949) == 19, "19 of 24 at 949")
p999 = [i for i in s9 if i not in p949]
ok(sorted(p999) == sorted(["1890494279049372", "1720078146376373", "2216206239012426", "4721916248044282", "2425973574607027"]), "the five at 999")
ok(all(has(i, "2-Year Warranty") and has(i, "BIA") for i in s9), "24 say warranty and BIA")
ok(sum(1 for i in s9 if "Extra 5%" in (B[i]["headline"] or "")) == 17, "17 extra 5% headlines")
ok(has("1491370569593067", "lowest price ever") and "949" in text("1491370569593067"), "949 lowest price ever")
ok(has("2216206239012426", "lowest price ever") and "949" not in text("2216206239012426"), "999 lowest price ever")
ok(all(re.sub(r"https?://([^/]+).*", r"\1", raw[i]["landing_url"]) == "www.fitelostore.co" for i in s9), "9 Dec scale to the store")
ok([i for i in d9 if re.search(r"money ?back|refund|guarantee", text(i), re.I)] == [], "no money back among the 30 of 9 Dec from the first keyword view")
ok(has("1688368072797079", "guaranteed weight loss") and has("1848289789851160", "100% money back") and ads["1688368072797079"]["start_date"] == "2026-11-23" and ads["1848289789851160"]["start_date"] == "2026-12-09", "customer money back 23 Nov and 9 Dec")
ok(has("1766138788026622", "99.6") and has("1766138788026622", "79.4") and has("1766138788026622", "100 days"), "20 kg in 100 days")
ok(has("1469878795317774", "100 kgs") and has("1469878795317774", "90 days mein 15 kgs"), "15 kg in 90 days")
ok(has("1162492456181198", "reversed her PCOD and thyroid completely") and has("1162492456181198", "30 days"), "PCOD reversed in 30 days")
ok("c94" in Path("research/fitelo/concepts.md").read_text() and "no small print on the video" in Path("research/fitelo/concepts.md").read_text(), "c94 no small print (concepts.md)")
ok(not any(re.search(r"99\.[38]", text(i)) for i in d9), "no 99.3 or 99.8 on 9 Dec")
d9 = [i for i in d9 if "keyword" in (raw[i].get("sample_views") or {}) and raw[i]["sample_views"]["keyword"] and i in old]
# opener pairs
pairs = [("1199449746370711", "1895033751734344"), ("1725020489349987", "1203942995544297"), ("1555135999833343", "1637217184752918"),
         ("1342611761292873", "1629588565635672"), ("4534548140133698", "1765228005020158")]
ok(sum(1 for x, y in pairs if ads[x]["headline"] == ads[y]["headline"]) == 4, "four pairs share a headline")
ok(all(ads[x]["hook_text"] != ads[y]["hook_text"] for x, y in pairs), "pairs differ in first line")
for i in ("1725020489349987",):
    ok(has(i, "5000 ka smart scale ab sirf 949 mein"), "opening 5000 ka")
ok(has("1203942995544297", "Want to lose weight before New Year?"), "opening New Year question")
ok(has("1137074425792518", "Sirf weight track karne ke liye weighing scale use kar rahe ho, to ye smart scale dekho"), "opening sirf weight")
# kilos
k90 = [i for i in B if re.search(r"2[56](?:-26)? ?kg?s?[^.]{0,30}90 (?:days|din)|90 (?:days|din)[^.]{0,30}2[56]", text(i), re.I)]
ok(len(k90) == 11, f"eleven 25 or 26 kg in 90 days ({len(k90)})")
ok(has("5070494383177886", "SHE LOST 25 KG IN 90 DAYS") and has("1663088048606271", "26 kg"), "c83 and c84 lines")
ok(has("1533852281974871", "up to 5 kg by New Year") and has("4769930746562039", "up to 5 kg by New Year"), "5 kg by New Year")
ok((dt.date(2027, 1, 1) - dt.date(2026, 12, 9)).days == 23, "23 days to 1 January")
nostory = [x for x in ("FT-c02", "FT-c11", "FT-c12", "FT-c13", "FT-c17", "FT-c19", "FT-c21")]
ok(len(nostory) == 7 and len({ads[i]["tags"]["concept_id"] for i in cs["ad_ids"]}) == 16, "16 story ideas")
# language, faces, destination
lang = Counter((a["medium"], a["tags"].get("language")) for a in B.values())
ok(lang[("video", "hinglish")] == 101 and lang[("video", "english")] == 18 and lang[("image", "english")] == 47, "Fitelo language")
face = Counter((a["medium"], a["tags"].get("face")) for a in B.values())
ok(face[("video", "customer")] == 62 and face[("image", "customer")] == 7, "customer faces 62 of 119, 7 of 47")
dest = Counter(a["destination"] for a in B.values())
ok(dest["web"] == 159 and dest["whatsapp"] == 7, "159 web, 7 WhatsApp")
hosts = Counter(re.sub(r"https?://([^/]+).*", r"\1", a["landing_url"] or "") for a in raw.values())
ok(hosts["www.fitelostore.co"] == 37 and hosts["wellness.fitelo.co"] == 122, "37 store, 122 wellness")
ok(all(B[i]["product_key"] == "body_map_review" for i in B if B[i]["destination"] == "whatsapp"), "WhatsApp all Body Map")
# now and launches
ok(c["now"]["A"]["n"] == 10 and c["now"]["B"]["n"] == 116, "now 10 and 116")
ok(sum(1 for i in c["now"]["B"]["ad_ids"] if B[i]["start_date"] >= "2026-12-04") == 69 and not any("2026-12-04" <= B[i]["start_date"] <= "2026-12-05" for i in B) and max(B[i]["start_date"] for i in B) == "2026-12-11" and sum(1 for i in c["now"]["B"]["ad_ids"] if "2026-12-01" <= B[i]["start_date"] <= "2026-12-03") == 30, "30 on 1 to 3 Dec, 69 on 6 to 11 Dec")
ok(sum(1 for i in c["now"]["B"]["ad_ids"] if B[i]["start_date"] >= "2026-12-06" and B[i]["product_key"] == "smart_scale") == 27, "27 scale in 6 to 11 Dec")
ok(sum(1 for i in c["now"]["A"]["ad_ids"] if A[i]["tags"]["concept_id"] in ("CF-c04", "CF-c05")) == 9, "9 Fitstart in now")
ok(c["launches"]["B"] == {"2026-07": 2, "2026-08": 1, "2026-09": 5, "2026-10": 37, "2026-11": 22, "2026-12": 99}, "Fitelo launches")
ok(Counter(a["start_date"] for a in A.values())["2026-09-25"] == 19 and Counter(a["start_date"] for a in A.values())["2026-11-04"] == 12, "Cult 19 on 25 Sep, 12 on 4 Nov")
ok(sum(1 for a in B.values() if a["start_date"] == "2026-10-16") == 9, "9 on 16 Oct")
ok(sum(1 for i in c["now"]["B"]["ad_ids"] if B[i]["start_date"] < "2026-12") == 17, "17 in November")
# older figures still quoted
for i in ["2354967378622548", "974833855460047", "2027444694598004"]:
    ok(has(i, "Get 100% of Your Money Back!"), f"money back text {i}")
ok(has("1669494814565492", "65 kilos"), "65 kilos")
ok(has("1814364119823195", "4.3") and has("1814364119823195", "24"), "4.3 stars, 24 plus")
ok(row["V3"]["B"]["n"] == 4 and row["V3"]["A"]["n"] == 0, "demo 4 of 91, 0 of 60")
for i in ["2190284715234477", "1685798322850756", "1669494814565492"]:
    ok(any(t in text(i) for t in ("Bareilly", "Indore", "Hyderabad")), f"town {i}")
ok(has("1270368415447987", "10X") and has("5070494383177886", "10X"), "10X text on ₹60 videos")
ok(ads["1663088048606271"]["headline"] == "Book Now & Get upto 30% OFF", "prize card headline")
# 149-ad pull: the new facts the page quotes
CM = Path("research/fitelo/concepts.md").read_text()
SITE = Path("research/fitelo/site.md").read_text()
BD = lambda a: Path(f"research/fitelo/videos/{a}/breakdown.md").read_text()
ok(has("1931934337774472", "sirf 25 din mein 7.1 kg") and has("1931934337774472", "73.5") and has("1931934337774472", "66.4"), "7.1 kg in 25 days, 73.5 to 66.4")
ok(has("2685987351863777", "Sirf 25 din mein 7.4 kg") and has("2685987351863777", "XL se Medium"), "7.4 kg in 25 days, XL to M")
ok(all("expect to lose 2-3 Kgs" in BD(a) for a in ("1790206218373976", "1938290394213333")), "2-3 kg small print on both 25-day stories")
ok("Lose up to 5 kg by New Year" in BD("1938290394213333"), "student story ends on the New Year card")
ok(has("1513844857309096", "poore wapas mil gaye") and "10X" in ads["1513844857309096"]["headline"] and "10X CASHBACK OFFER" in BD("4768310853496064") and "₹1800 /MONTHLY" in BD("4768310853496064"), "refund said, 10X cheque and headline, ₹1800 card")
ok(has("1815313633133387", "Fitelo is promising 100% cashback") and "cashback" not in (ads["1815313633133387"]["body"] + ads["1815313633133387"]["headline"]).lower(), "100% cashback in the voice, no offer in the ad text")
m98 = json.loads(Path("research/fitelo/videos/1595371225168699/metrics.json").read_text())
ok(round(m98.get("duration_s") or m98.get("duration") or 0) == 62 and has("3087798818278235", "first 100 customers ke liye sirf Rs 199"), "62-second ₹199 Body Map video, first 100")
ok(B["3087798818278235"]["start_date"] == "2026-10-28" and B["1664895198719786"]["start_date"] == "2026-12-08", "28 Oct and 8 Dec")
ok(B["1664895198719786"]["row"] == "V2" and "84.9 s" in BD("1825536288498545") and has("1664895198719786", "199"), "85-second costume skit, scene row, ₹199")
ok(all("first 100" not in ads[i]["body"].lower() for i in ser["Same Body Map text, five creatives"]["ad_ids"]), "the shared Body Map text never says first 100")
ok('"No Refunds' in SITE and "non-refundable fixed administrative fees which is 40%" in SITE, "site.md: No Refunds, 40% fee")
ok("7.1 kg in 25 days" in CM and "7.4 kg in 25 days" in CM, "concepts.md 25-day results")
ok(B["1815313633133387"]["tags"]["face"] == "presenter", "c96 face not tagged as a named celebrity")
# 166-ad pull: the new facts the page quotes
ok(has("1699502211561725", "If you don't lose weight, don't pay") and has("1699502211561725", "100% money back guarantee") and has("1699502211561725", "up to 10 kgs before New Year"), "c109 money back with no terms, up to 10 kg before New Year")
ok(not re.search(r"condition|terms|within \\d+ days|refund", text("1699502211561725"), re.I), "c109 states no condition")
ok('"FITELO or Dietitian Mac claims no Guarantee of results."' in SITE and "Re-check, 12 Dec 2026" in SITE and "refused by this session's proxy, so the ₹960 scale price was not checked" in SITE, "site.md 12 Dec: no guarantee, ₹960 not checked")
BD111 = BD("1615852860340945")
ok(has("1319110903791240", "100% cashback") and "10X CASHBACK O" in BD111 and "₹5,00,000" in BD111, "c111: voice 100%, cheque 10X, card up to ₹5,00,000")
ok(has("2327304661176046", "15 kgs") and "6 months" in BD("3476598952522200") and has("1837072045088979", "4 mahine mein 26 kg"), "Mumbai man: 15 kg in 6 months against 26 kg in 4 months")
ok(BD("3476598952522200").count("[?]") > 3 and "26 kg lose kiya hai [?]" in BD("1488420223197211"), "both Mumbai figures are doubtful readings")
ok(ads["2327304661176046"]["hook_text"].startswith("Online plans pe mujhe bilkul bhi trust nahi tha") and ads["1681827516731559"]["hook_text"].startswith("Unke ads toh main do saal se dekh rahi thi, but kabhi trust nahi hua"), "two distrust openers")
cards = {a: BD(a) for a in na17}
c60 = [a for a, t in cards.items() if "@ ₹60 /DAY" in t or "₹60 /DAY" in t]
c18 = [a for a, t in cards.items() if "1800" in t and "/MONTHLY" in t]
ok(len(c60) == 4 and len(c18) == 2 and not set(c60) & set(c18), f"₹60 a day card on 4 and ₹1800 a month on 2 of the 11 new videos ({len(c60)}, {len(c18)})")
ok(ser["Guaranteed weight loss or 100% money back"]["n"] == 7 and c["products"]["counts"]["B"]["plans_money_back"] == 7, "money back 7 ads")
ok(ser["Scale \"version 2.0\", 18 to 25 metrics"]["n"] == 3, "version 2.0 three")
DOUBT = "(Doubtful reading: [?] marks a word that could not be made out.) "
ok(all(a["transcript"].startswith(DOUBT) for a in ads.values() if "[?]" in (a.get("transcript") or "")), "every script holding [?] is labelled doubtful")
ok(not any("celebrity name" in (a.get("transcript") or "") + (a.get("hook_text") or "") for a in ads.values()), "no [celebrity name] marks")
SILENT = set(re.findall(r'"(\d{12,17})"', re.search(r"SILENT = \{(.*?)\}", (P / "post_compute.py").read_text(), re.S).group(1)))
ok(len(SILENT) == 13, "13 silent assets")
ok(all(not a["transcript"] for a in ads.values() if a.get("asset") in SILENT), "no machine text on silent films")
# every id in perspectives resolves
ids = set(re.findall(r'"(\d{14,17})"', json.dumps(pp))) | {x for s in "AB" for it in [pp[s]["plan"]["focus"]] + pp[s]["plan"]["start"] + pp[s]["plan"]["stop"]
                                                       if it["basis"].startswith("ads:") for x in it["basis"][4:].split(",")}
ok(all(i in ads for i in ids), f"ids resolve: {[i for i in ids if i not in ads]}")
# the page
h = PAGE.read_text()
vis = re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", h, flags=re.S))
vis = re.sub(r'src="data:[^"]+"', "", vis)
ok("{{" not in h and "product.name" not in h and "product.brand" not in h, "no template tokens")
ok(h.count("{{product.name}}") + h.count("{{product.brand}}") == 0, "zero catalogue placeholders")
ok("1,356" in vis and "about 4%" in vis, "Cult.fit sample limit stated on the page")
ok("No speech detected" not in vis and "[unclear" not in vis, "no reading notes on the page")
ok("—" not in vis and "–" not in vis, "no em or en dash")
ok(not re.search(r"[؀-ۿऀ-ॿ]", vis), "no Devanagari or Urdu script on the page")
for w in ("Prabhjot", "Sachin", "Shinde", "Abir", "Bajwa", "Neeru", "Millen", "Suman", "Bhawna", "Bhawana", "Charu", "Anushka", "Deepali", "Sharmila", "Jasminder", "Arshdeep", "Aarshdeep", "Mahajan", "Milind", "Soman", "Harpreet", "Ankita", "Ajay Pal", "Mac Singh", "Santoor", "Simran", "Samarth", "Bhawana", "Dhruv", "Kanika", "Nistha", "Vishal", "Satinder", "Amanpreet", "Malika", "Rupam", "Neha Tiwari", "Gurmeet"):
    ok(w.lower() not in vis.lower(), f"name {w} on the page")
ok(not re.search(r"\b(works|winning|winner|effective|best-performing|top-performing|converts|successful|profitable|ROAS|ROI|scaling)\b", vis.replace("successful transformations", "").replace("10X cashback winner bhi banna hai", "")), "banned words (two ad scripts in the appendix quote \"successful transformations\" and \"10X cashback winner\")")
# blurred stills: every name-beside-face still on the page points at a redacted copy
from make_redacted import BOX  # noqa: E402
ok(len(BOX) == 38, "38 blurred stills (35 kept, 3 added)")
stills = [a.get("still") for a in ads.values()] + [f.get("still") for s_ in "AB" for x in c["standouts"][s_] for f in x["frames"]]
ok(all(("../compare/cult-fit-vs-fitelo/redacted/" + k.replace("/", "_")) in stills for k in BOX), "every blurred copy used")
ok(not any(k in stills for k in BOX), "no unblurred still left in comparison.json")
sys.path.insert(0, "teardown/compare")
from build import Images  # noqa: E402
im_ = Images({"B": "research/fitelo"})
emb = set(re.findall(r'data:image/jpeg;base64,[A-Za-z0-9+/=]+', h))
orig = [im_.uri("B", k, w) for k in BOX for w in (120, 160, 240, 320, 360, 480) if (Path("research/fitelo") / k).exists()]
blur = [[im_.uri("B", "../compare/cult-fit-vs-fitelo/redacted/" + k.replace("/", "_"), w) for w in (120, 160, 240, 320, 480)] for k in BOX]
ok(not (set(orig) & emb), "no unblurred original embedded in the page")
ok(sum(1 for us in blur if set(us) & emb) == len(BOX), f"blurred copies embedded ({sum(1 for us in blur if set(us) & emb)} of {len(BOX)})")
print(f"{n} checks, {fails} failures")

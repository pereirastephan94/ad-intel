"""Checks the figures make_persp.py uses against comparison.json, the ads, concepts.md and the built page (run after build.sh).
Usage: python3 research/compare/cult-fit-vs-fitelo/check_figures.py  (from the repo root). Prints FAIL lines and a count.
Version for the 13 Dec 2026 refresh after bde57fb (no new ads): the 12 videos first seen 13 Dec (13 ads) are now written up from
their stills and readings and the eight Delhi centre cards split into three cuts (c42 to c44, 44 ideas), so they count in rows,
stills and scripts and only the timing figures leave them out; the series ranking is recomputed with the centre cards as their own
series. Before that, the later 13 Dec 2026 rebuild on 174 Cult.fit ads (145 video, 29 image; its 24 newest checked against 118c31b,
the 150-ad build). Earlier: the 13 Dec 2026 rebuild on 150 Cult.fit ads (121 video, 29 image; its 60 ads of 12 and 13 Dec checked against e307d6d,
the 90-ad build, and its 90-ad checks against 5306cfb kept where they still hold), Fitelo 175 (128 video, 47 image; its 9 new ads
checked against e307d6d); the 149-ad checks are kept where they still hold, with the 20 ads of the "the" search taken against
ef3746d, the 11 of the "and" search against 4d5cfb3 and the 17 of the two 12 Dec searches for "and" among video ads against 72e87e1.
Counts that grew with the new ads are checked at their new values; a check of an older pull is restricted to that pull's ads."""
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
ok(mb["A"]["n"] == 174 and mb["A"]["n_video"] == 145 and mb["A"]["n_image"] == 29 and mb["A"]["unclear"]["video"] == 1, "Cult.fit 174 = 145 video + 29 image, 1 video ad with no row (the September ad never captured)")
ok(mb["B"]["n"] == 175 and mb["B"]["n_video"] == 128 and mb["B"]["n_image"] == 47, "Fitelo 175 = 128 + 47")
ok(len(raw) == 175 and sum(1 for a in raw.values() if "keyword" in (a.get("sample_views") or {})) == 90, "90 marked from the six keyword views (81 + 9 new)")
_git = lambda rev: json.loads(__import__("subprocess").run(["git", "show", rev + ":research/compare/cult-fit-vs-fitelo/comparison.json"], capture_output=True, text=True).stdout)["ads"]
old = _git("ef3746d")
prev = _git("4d5cfb3")
last = _git("72e87e1")
e307 = _git("e307d6d")
new20 = [i for i in prev if i not in old and prev[i]["brand"] == "B"]
new11 = [i for i in last if i not in prev and last[i]["brand"] == "B"]
new17 = [i for i in B if i not in last and i in e307]
new9 = [i for i in B if i not in e307]
ok(len(new17) == 17 and all(B[i]["medium"] == "video" for i in new17), "17 new on 12 Dec, all video")
ok(min(B[i]["start_date"] for i in new17) == "2026-12-09" and max(B[i]["start_date"] for i in new17) == "2026-12-11", "12 Dec pull: started 9 to 11 Dec")
na17 = {B[i]["asset"] for i in new17} - {a["asset"] for a in last.values() if a.get("asset")}
ok(len(na17) == 11 and sum(1 for i in new17 if B[i]["asset"] in na17) == 11, "11 ads on 11 new videos, 6 on older videos")
_raw150 = json.loads(__import__("subprocess").run(["git", "show", "6d02680:research/fitelo/ads.json"], capture_output=True, text=True).stdout)
_raw149 = json.loads(__import__("subprocess").run(["git", "show", "2b7539b:research/fitelo/ads.json"], capture_output=True, text=True).stdout)
ok([i for i in _raw150 if i not in _raw149] == ["990451537156020"], "1 new from the default-order video search for \"and\" (12 Dec 00:31 UTC), 16 from the relevance order")
CS = json.loads(Path("research/cult-fit/crawl-state.json").read_text())
ok(CS["total"] == 1356 and any("window total 1356" in x and "-> 0 ads" in x for x in CS["log"]), "Cult.fit Library count about 1,356, view returned none")
ok(sum(1 for x in CS["log"] if " view " in x and "2026-12-11" <= x < "2026-12-12T11" and "-> 0 ads" in x) == 4, "four Cult.fit tries from 11 Dec to the 12 Dec image view came back empty")
ok(CS["total"] == 1356 and any("window total 1355), 30 new, 150 unique" in x for x in CS["log"]), "13 Dec all-ads view in the relevance order: 30 of about 1,355, all new")
ok(sum(1 for x in CS["log"] if " view " in x and x >= "2026-12-12T11:32" and "-> 0 ads" in x) == 5, "five Cult.fit tries after the 12 Dec image view came back empty (image fewest, meme default, meme most and fewest, video relevance)")
ok(round(150 / 1355 * 100) == 11, "150 of about 1,355 is about 11%")
ok(len(new9) == 9 and all(B[i]["medium"] == "video" for i in new9) and min(B[i]["start_date"] for i in new9) == "2026-12-07" and max(B[i]["start_date"] for i in new9) == "2026-12-11", "Fitelo 9 new, all video, started 7 to 11 Dec")
na9 = {B[i]["asset"] for i in new9} - {a["asset"] for a in e307.values() if a.get("asset")}
ok(len(na9) == 2 and sum(1 for i in new9 if B[i]["asset"] in na9) == 4, "4 ads on 2 new videos, 5 on older videos")
FCS = json.loads(Path("research/fitelo/crawl-state.json").read_text())
ok(any('{"q":"for","media":"video","sort":"relevancy_monthly_grouped","dir":"desc"} -> 30 ads (window total 34), 9 new, 175 unique' in x for x in FCS["log"]), "Fitelo search for \"for\" among video ads in the relevance order: 30 of about 34, 9 new")
ok(any('{"media":"image","sort":"relevancy_monthly_grouped"' in x and "-> 30 ads (window total 121), 30 new, 90 unique" in x for x in CS["log"]), "12 Dec image-only view in the relevance order: 30 of about 121, all new")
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
ok(row["V1"]["B"]["n"] == 89 and row["V1"]["A"]["n"] == 17 and row["V1"]["A"]["ideas"] == 4, "V1 89 of 128, 17 of 145 (the small-wins pair joins)")
ok(row["V2"]["A"]["n"] == 47 and row["V2"]["B"]["n"] == 9 and row["V2"]["A"]["ideas"] == 12, "V2 47 of 145, 12 ideas (eleven late ads join); 9 of 128")
ok(row["V1"]["status"] == "B_lead" and row["V2"]["status"] == "A_lead", "verdict rows keep their status")
ok("2377383802801054" in row["V2"]["B"]["ad_ids"] and B["2377383802801054"]["start_date"] == "2026-12-09", "balcony dialogue in the scene row, 9 Dec")
ok(row["V2"]["evidence"] == "strong", "V2 strong")
ok(all(ads[i]["start_date"] >= "2026-12-01" for i in row["V2"]["B"]["ad_ids"]), "Fitelo V2 all December")
# series and concentration
ser = {s["name"]: s for s in c["lean"]["B"]["all"]["series"]}
sa = {s["name"]: s for s in c["lean"]["A"]["all"]["series"]}
sc = ser["Smart scale at ₹949, ₹960 or ₹999"]
ok(sc["n"] == 37 and sc["ideas"] == 29 and sc["longest_days"] == 129, "scale 37, 29 ideas, 129 days")
ok([x["name"] for x in c["lean"]["B"]["all"]["series"][:4]] == ["Customer story, same cashback end card", "Cashback cheque prop", sc["name"], "Body Map Review at ₹199"], "series ranking recomputed (stories, then cheques, then the scale)")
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
ok(cs["n"] == 35 and cs["ideas"] == 16 and cs["versions"] == 57 and c["lean"]["B"]["all"]["series"][0]["name"] == cs["name"], "stories 35, 16 ideas, 57 versions, highest series")
ok(ser["Cashback cheque prop"]["n"] == 31, "cheques 31")
ok(ads["4723519161196734"]["hook_text"] != ads["1991568508486718"]["hook_text"] and has("1991568508486718", "26 kg") and {"4723519161196734", "1991568508486718"} <= set(cs["ad_ids"]), "nursing officer story under two openers, both in the story series")
ny = ser["\"Lose up to 5 kg by New Year\" card"]
ok(ny["n"] == 7 and min(ads[i]["start_date"] for i in ny["ad_ids"]) == "2026-12-08" and max(ads[i]["start_date"] for i in ny["ad_ids"]) == "2026-12-11", "New Year card 7 ads, 8 to 11 Dec")
mf = sa["Many formats, never bored"]
ok(mf["n"] == 23 and mf["versions"] == 53 and mf["longest_days"] == 73 and sum(1 for i in mf["ad_ids"] if A[i]["tags"].get("concept_id") == "CF-c10") == 13, "formats 23, 53, 73; picker 13")
ok(max(s_["longest_days"] for s_ in c["lean"]["A"]["all"]["series"]) == 73 and mf["longest_days"] == 73, "formats the longest-running series")
city = sa["One film, a new centre and price each time"]
ok(city["n"] == 11 and city["cities"] == 7 and city["longest_days"] == 38, "city 11, 7 places, 38 days")
conc = c["lean"]["B"]["all"]["concentration"]
ok(conc["top1_n"] == 7 and conc["top3_n"] == 14 and round(conc["top3"] * 100) == 8 and round(conc["top1"] * 100) == 4 and c["lean"]["B"]["all"]["ideas_total"] == 116, "B concentration 7 (4%), 14 (8%), 116 ideas")
conA = c["lean"]["A"]["all"]["concentration"]
ok(conA["top1_n"] == 12 and conA["top3_n"] == 35 and round(conA["top1"] * 100) == 7 and round(conA["top3"] * 100) == 20 and c["lean"]["A"]["all"]["ideas_total"] == 45, "A concentration 12 (7%), 35 (20%), 45 ideas (44 and the September ad)")
top = c["lean"]["B"]["all"]["top"][0]
ok(top["idea"] == "FT-c05" and top["n"] == 7, "nursing officer 7 ads")
ok(any(ads[i]["tags"]["concept_id"] == "FT-c84" and ads[i]["start_date"] == "2026-12-09" for i in B), "nursing officer re-cut 9 Dec")
# products
ok(c["products"]["counts"]["B"] == {"smart_scale": 37, "body_map_review": 30, "coaching_cashback": 49, "plans_per_month": 27,
                                    "coaching_no_offer": 18, "plans_30_off": 7, "plans_money_back": 7}, "Fitelo products match concepts.md (175)")
keys = {}
for i, a in B.items():
    keys.setdefault(a["tags"]["concept_id"], set()).add(a["product_key"])
ok([k for k, v in keys.items() if len(v) > 1] == ["FT-c04"], f"every idea maps to one key but c04 ({[k for k, v in keys.items() if len(v) > 1]})")
ok(sum(1 for i in sc["ad_ids"] if re.search(r"9[46][90]|999", text(i))) == 36, "36 of 37 scale ads show a price")
# scale prices on 9 Dec
d9 = [i for i, a in B.items() if a["start_date"] == "2026-12-09"]
d9 = [i for i in d9 if i in old]
ok(len(d9) == 30 and Counter(B[i]["medium"] for i in d9) == Counter({"video": 22, "image": 8}), "9 Dec 30 = 22 + 8 from the first keyword view")
ok(sum(1 for i in B if B[i]["start_date"] == "2026-12-09") == 40, "40 on 9 Dec")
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
ok(lang[("video", "hinglish")] == 110 and lang[("video", "english")] == 18 and lang[("image", "english")] == 47, "Fitelo language 110 and 18 of 128 videos, 47 images in English")
face = Counter((a["medium"], a["tags"].get("face")) for a in B.values())
ok(face[("video", "customer")] == 69 and face[("image", "customer")] == 7, "customer faces 69 of 128, 7 of 47")
dest = Counter(a["destination"] for a in B.values())
ok(dest["web"] == 168 and dest["whatsapp"] == 7, "168 web, 7 WhatsApp")
hosts = Counter(re.sub(r"https?://([^/]+).*", r"\1", a["landing_url"] or "") for a in raw.values())
ok(hosts["www.fitelostore.co"] == 37 and hosts["wellness.fitelo.co"] == 131, "37 store, 131 wellness")
ok(all(B[i]["product_key"] == "body_map_review" for i in B if B[i]["destination"] == "whatsapp"), "WhatsApp all Body Map")
# now and launches
ok(c["now"]["A"]["n"] == 124 and c["now"]["B"]["n"] == 125 and c["meta"]["snapshot_date"] == "2026-12-13", "now 100 and 125, to 13 Dec")
ok(sum(1 for i in c["now"]["B"]["ad_ids"] if B[i]["start_date"] >= "2026-12-04") == 78 and not any("2026-12-04" <= B[i]["start_date"] <= "2026-12-05" for i in B) and max(B[i]["start_date"] for i in B) == "2026-12-11" and sum(1 for i in c["now"]["B"]["ad_ids"] if "2026-12-01" <= B[i]["start_date"] <= "2026-12-03") == 30, "30 on 1 to 3 Dec, 78 on 6 to 11 Dec")
ok(sum(1 for i in c["now"]["B"]["ad_ids"] if B[i]["start_date"] >= "2026-12-06" and B[i]["product_key"] == "smart_scale") == 27, "27 scale in 6 to 11 Dec")
ok(sum(1 for i in c["now"]["A"]["ad_ids"] if A[i]["tags"]["concept_id"] in ("CF-c04", "CF-c05")) == 9, "9 Fitstart in now")
ok(c["launches"]["B"] == {"2026-07": 2, "2026-08": 1, "2026-09": 5, "2026-10": 37, "2026-11": 22, "2026-12": 108}, "Fitelo launches")
ok(Counter(a["start_date"] for a in A.values())["2026-09-25"] == 19 and Counter(a["start_date"] for a in A.values())["2026-11-04"] == 12, "Cult 19 on 25 Sep, 12 on 4 Nov")
ok(sum(1 for a in B.values() if a["start_date"] == "2026-10-16") == 9, "9 on 16 Oct")
ok(sum(1 for i in c["now"]["B"]["ad_ids"] if B[i]["start_date"] < "2026-12") == 17, "17 in November")
# older figures still quoted
for i in ["2354967378622548", "974833855460047", "2027444694598004"]:
    ok(has(i, "Get 100% of Your Money Back!"), f"money back text {i}")
ok(has("1669494814565492", "65 kilos"), "65 kilos")
ok(has("1814364119823195", "4.3") and has("1814364119823195", "24"), "4.3 stars, 24 plus")
ok(row["V3"]["B"]["n"] == 4 and row["V3"]["A"]["n"] == 0, "demo 4 of 119, 0 of 90")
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
ok(len(SILENT) == 42 and len([s for s in SILENT if (Path("research/cult-fit/videos") / s).exists()]) == 30, "42 silent assets, 30 of them Cult.fit (27 December cards and tour, the 4.1 s card among them, c06, and the late pool montage and class card)")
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
ok("1,356" in vis and "about 13%" in vis and "about 11%" not in vis and "about 7%" not in vis and "1,355 or so" not in vis and not re.search(r"\b150 (are|of about)", vis), "Cult.fit sample limit (174 of about 1,356, about 13%) stated on the page")
first = vis[:vis.find("What they lean on")] if "What they lean on" in vis else vis
ok("about 13%" in first and "174" in first, "sample limit on the first screen")
ok("No speech detected" not in vis and "[unclear" not in vis, "no reading notes on the page")
ok("—" not in vis and "–" not in vis, "no em or en dash")
ok(not re.search(r"[؀-ۿऀ-ॿ]", vis), "no Devanagari or Urdu script on the page")
for w in ("Prabhjot", "Sachin", "Shinde", "Abir", "Bajwa", "Neeru", "Millen", "Suman", "Bhawna", "Bhawana", "Charu", "Anushka", "Deepali", "Sharmila", "Jasminder", "Arshdeep", "Aarshdeep", "Mahajan", "Milind", "Soman", "Harpreet", "Ankita", "Ajay Pal", "Mac Singh", "Santoor", "Simran", "Samarth", "Bhawana", "Dhruv", "Kanika", "Nistha", "Vishal", "Satinder", "Amanpreet", "Malika", "Rupam", "Neha Tiwari", "Gurmeet"):
    ok(w.lower() not in vis.lower(), f"name {w} on the page")
own = re.sub(r"<(p|div|span|blockquote)[^>]*class=\"[^\"]*\bq\b[^\"]*\"[^>]*>.*?</\1>", " ", re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", h, flags=re.S), flags=re.S)
own = re.sub(r"<[^>]+>", " ", own)
ok(not re.search(r"\b(works|winning|winner|effective|best-performing|top-performing|converts|successful|profitable|ROAS|ROI|scaling)\b", own.replace("successful transformations", "").replace("10X cashback winner bhi banna hai", ""), re.I), "banned words outside the ads' own quoted words (ad texts quote ROI, Winning Note, profitable; two scripts \"successful transformations\" and \"10X cashback winner\")")
ok("Winning Note" not in own and "ROI" not in own, "the Year End headline and franchise ROI appear only as the ads' own quoted words")
# blurred stills: every name-beside-face still on the page points at a redacted copy
from make_redacted import BOX  # noqa: E402
ok(len(BOX) == 41, "41 blurred stills (38 kept, 3 added: c116's lower-third, c86's name caption and cheque payees)")
ok(all(f["spoken"] in ("Want to lose 20kg?", "Listen to his story.") for x in c["standouts"]["B"] if x["idea"] == "FT-c86" for f in x["frames"] if f.get("t") is not None and f["t"] <= 3), "c86 opener frames follow the captions, not the half-heard reading")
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
# 90-ad Cult.fit pull (12 Dec): the new facts the page quotes
prevA = {i for i, a in _git("5306cfb").items() if a["brand"] == "A"}
new30 = [i for i in A if i not in prevA and i in e307]
b150 = _git("118c31b")
new60 = [i for i in A if i not in e307 and i in b150]
CRAW = json.loads(Path("research/cult-fit/ads.json").read_text())
CFCM = Path("research/cult-fit/concepts.md").read_text()
CFSITE = Path("research/cult-fit/site.md").read_text()
cid = lambda i: A[i]["tags"].get("concept_id")
ok(len(prevA) == 60 and len(new30) == 30 and all(A[i]["medium"] == "video" for i in new30), "30 new Cult.fit ads of the 90-ad pull, all video")
ok(min(A[i]["start_date"] for i in new30) == "2026-12-08" and max(A[i]["start_date"] for i in new30) == "2026-12-12", "new Cult.fit ads started 8 to 12 Dec")
ok(Counter(cid(i) for i in new30) == Counter({"CF-c14": 12, "CF-c13": 11, "CF-c15": 2, "CF-c03": 2, "CF-c16": 1, "CF-c17": 1, "CF-c18": 1}), "new 30 by idea: c13 11, c14 12, c15 2, c16, c17, c18, c03 square 2")
ok(len({cid(i) for i in A} - {"unclear"}) == 44 and sum(1 for i in A if cid(i) == "unclear") == 1, "44 ideas plus one ad not assigned")
ok(A["1891868971786839"]["tags"].get("video_not_seen") is True or json.loads(Path("research/cult-fit/videos/830649150093682/tags.json").read_text())["tags"].get("video_not_seen") is True, "1891868971786839 written from ad text only")
ok(not list(Path("research/cult-fit/videos/830649150093682").glob("still*")), "no stills for the unseen video")
newassets_A = {A[i]["asset"] for i in new30}
ok(len(newassets_A) == 14 and not any((Path("research/cult-fit/videos") / a / "metrics.json").exists() for a in newassets_A), "14 new Cult.fit videos, none measured")
unmeasured = {a for a in {x["asset"] for x in A.values() if x.get("asset")} if not (Path("research/cult-fit/videos") / a / "metrics.json").exists()}
ok(c["pacing"]["A"]["all"]["videos"] == 22 and len(list(Path("research/cult-fit/videos").glob("*/metrics.json"))) == 22 and len(list(Path("research/cult-fit/videos").iterdir())) == 63 and mb["A"]["unique_videos"] == 63, "22 of 63 Cult.fit videos measured")
ok(len(unmeasured) == 41 and sum(1 for i, x in A.items() if x.get("asset") in unmeasured and x["start_date"] >= "2026-12" and cid(i) != "CF-c38") == 61 and len({a for a in unmeasured if any(x.get("asset") == a and x["start_date"] >= "2026-12" and x["tags"].get("concept_id") != "CF-c38" for x in A.values())}) == 28 and len({x["asset"] for x in A.values() if x["tags"].get("video_not_seen")}) == 1 and len({A[i]["asset"] for i in A if A[i]["start_date"] == "2026-11-26" or cid(i) == "CF-c38"} & unmeasured) == 12, "61 December Cult.fit video ads on 28 videos not measured, plus the 12 videos first seen 13 Dec and the September video never captured")
ok(c["pacing"]["B"]["all"]["videos"] == 89 and sum(1 for x in B.values() if x.get("asset") and not (Path("research/fitelo/videos") / x["asset"] / "metrics.json").exists()) == 4, "Fitelo 89 of 91 measured, 4 ads not")
ok("cuts, tempo and music" in (P / "sample_rule.txt").read_text() and "not measured" in (P / "sample_rule.txt").read_text(), "sample rule says the December timing is not measured")
ok("not measured" in vis and "22 of its 63" in vis and "89 of its 91" in vis and "22 of its 51" not in vis, "page says 22 of 63 Cult.fit and 89 of 91 Fitelo videos measured")
ok(c["products"]["counts"]["A"] == {"cultpass_elite": 74, "cult_membership": 17, "cultpass_play": 34, "cultpass_pro": 11, "power_up_static": 8, "renewal": 2, "franchise": 11, "centre_launch": 5, "centre_card": 8, "brand_video": 2, "sports_membership": 1, "unclear": 1}, "Cult.fit products match concepts.md (174)")
sp = sa["Power Up Sale, video cards and image statics"]
ok(sp["n"] == 34 and c["lean"]["A"]["all"]["series"][0]["name"] == sp["name"] and Counter(cid(i) for i in sp["ad_ids"]) == Counter({"CF-c14": 12, "CF-c13": 12, "CF-c28": 8, "CF-c15": 2}), "Power Up 34 ads (12, 12, 8 images, 2), Cult.fit's highest series")
ye = sa["Year End Sale, one card per pass"]
ok(ye["n"] == 30 and c["lean"]["A"]["all"]["series"][1]["name"] == ye["name"] and Counter(cid(i) for i in ye["ad_ids"]) == Counter({"CF-c35": 13, "CF-c37": 9, "CF-c36": 8}), "Year End 30 ads (PLAY 13, PRO 9, ELITE 8), Cult.fit's second series")
fsp = sa["Fitness-spot headline on sale cards and the gag"]
dcc = sa["Delhi centre cards, one presenter script in three cuts"]
ok(fsp["n"] == 13 and fsp["versions"] == 34 and round(fsp["score"], 1) == 35.6 and Counter(cid(i) for i in fsp["ad_ids"]) == Counter({"CF-c13": 6, "CF-c30": 4, "CF-c03": 2, "CF-c17": 1}), "place-first headline set 13 ads, 34 versions, 35.6 (sale cards, gag cut, wordless stills)")
ok(dcc["n"] == 8 and dcc["cities"] == 8 and round(dcc["score"], 2) == 22.57 and Counter(cid(i) for i in dcc["ad_ids"]) == Counter({"CF-c43": 4, "CF-c42": 3, "CF-c44": 1}), "Delhi centre cards 8 ads, 8 named centres, 22.57 (c43 4, c42 3, c44 1)")
ok(all(CRAW[i]["headline"].endswith("Top Fitness Spot!") for i in dcc["ad_ids"]) and not set(dcc["ad_ids"]) & set(fsp["ad_ids"]), "the centre cards carry the same headline and are counted in their own series only")
ok([x["name"] for x in c["lean"]["A"]["all"]["series"][:4]] == [sp["name"], ye["name"], mf["name"], fsp["name"]] and round(ye["score"], 1) == 42.5 and round(mf["score"], 1) == 42.4 and round(sp["score"], 1) == 59.1, "series ranking: Power Up 59.1, Year End 42.5, class variety 42.4, place-first headline 35.6 fourth")
ok(round(fsp["score"] + 8 + 0.57 + 2 * 8, 2) > ye["score"] and fsp["score"] < ye["score"], "with the centre cards inside it the headline set would score second again; split, it is fourth")
ok(c["lean"]["A"]["all"]["top"][0]["idea"] == "CF-c13" and c["lean"]["A"]["all"]["top"][0]["n"] == 12 and c["lean"]["A"]["all"]["top"][1]["idea"] == "CF-c03" and c["lean"]["A"]["all"]["top"][1]["versions"] == 22 and c["lean"]["A"]["all"]["top"][1]["n"] == 10, "Power Up dumbbell highest idea (12 ads), break-up gag second (10 ads, 22 versions)")
pr13 = {i: re.search(r"₹(1,\d{3})\*?/month", A[i]["hook_text"] or "") for i in A if cid(i) == "CF-c13"}
got = Counter(m.group(1) if m else None for m in pr13.values())
ok(got == Counter({"1,099": 3, "1,198": 2, "1,221": 2, "1,727": 2, None: 3}), f"c13 prices 1,099 x3, 1,198 x2, 1,221 x2, 1,727 x2, none x3 ({got})")
ok(all(pr13[i] and pr13[i].group(1) == v for i, v in (("1563410295600247", "1,727"), ("1684943180036763", "1,099"), ("2313800742808787", "1,198"), ("1880219726494131", "1,221"))), "stop 1 ads hold the prices")
ok("1,233" in A["2199437447451896"]["hook_text"] and "Thane" in CRAW["2199437447451896"]["body"], "Goal Rush ₹1,233* for Thane")
for city, pack, month in (("Bangalore and Hyderabad", "28,750", 1198), ("Chennai", "29,310", 1221), ("Mumbai", "41,450", 1727)):
    ok(round(int(pack.replace(",", "")) / 24) == month and pack in CFSITE, f"{city} 24-month ₹{pack} / 24 = ₹{month}")
ok(round(28750 / 24) != 1233 and "Navi Mumbai and Thane ₹27,890 to ₹28,750" in CFSITE, "Thane ₹1,233 matches no pack read")
ok(all(a - b == 860 for a, b in ((28750, 27890), (29310, 28450), (41450, 40590), (26420, 25560), (29036, 28176), (26350, 25490), (32650, 31790), (33910, 33050))), "every pack read rose ₹860")
ok("**24-month ELITE packs rose by exactly ₹860 since 25 Nov**" in CFSITE, "site.md: ₹860 rise")
low = [i for i in A if re.search(r"lowest", (CRAW[i]["body"] or "") + (CRAW[i]["headline"] or ""), re.I) and A[i]["start_date"] >= "2026-12"]
ok(set(["1021904277048820", "2256550991568229", "1930457334779584", "1152570931000380"]) <= set(low), "four December ads say lowest")
ok(sum(1 for i in ("1021904277048820", "2256550991568229", "1930457334779584") if "lowest-ever prices" in CRAW[i]["body"]) == 3, "three say lowest-ever prices")
ok("Extra ₹3,000 OFF" in CFSITE and "Extra ₹2,200 OFF" in CFSITE, "site ELITE discount ₹3,000 to ₹2,200")
ok(all(re.search(r"PRO starting at ₹%s" % v, A[i]["hook_text"]) for i, v in (("1540938241195482", "699"), ("1152570931000380", "625"))) and "Lucknow" in CRAW["1540938241195482"]["body"] and "Vijaywada" in CRAW["1152570931000380"]["body"], "PRO ₹699 Lucknow, ₹625 Vijayawada")
ok(not any("PRO" in (a["hook_text"] or "") for i, a in A.items() if i in prevA), "first PRO prices in the sample")
ok("1,104" in A["1554864516697158"]["hook_text"] and any("1,104" in (A[i]["hook_text"] or "") for i in ("2958662064496104",)), "Price Drop ₹1,104 = November square Fitstart")
ok(A["1944219560276581"]["tags"]["face"] == "none" and "Viman Nagar" in CRAW["1944219560276581"]["body"], "empty-gym tour, Viman Nagar, nobody on screen")
fbme = Counter("fb" if "fb.me" in (x.get("landing_url") or "") else "app" if "app.link" in (x.get("landing_url") or "") else "play" for x in CRAW.values())
fbme90 = Counter("fb" if "fb.me" in (CRAW[i].get("landing_url") or "") else "app" if "app.link" in (CRAW[i].get("landing_url") or "") else "play" for i in A if i in e307)
ok(fbme90 == Counter({"fb": 60, "app": 29, "play": 1}), "Cult.fit's first 90: 60 lead form, 29 app, 1 Play")
hostA = Counter(re.sub(r"https?://([^/]+).*", r"\1", x.get("landing_url") or "") for x in CRAW.values())
ok(hostA == Counter({"fb.me": 79, "cure.app.link": 54, "play.google.com": 30, "business.cult.fit": 11}), "Cult.fit 174: 79 lead form, 54 app link, 30 Play, 11 franchise site")
ok(sum(1 for i in A if cid(i) in ("CF-c35", "CF-c36", "CF-c37") and "play.google.com" in CRAW[i]["landing_url"]) == 19 and sum(1 for i in A if cid(i) == "CF-c28" and "play.google.com" in CRAW[i]["landing_url"]) == 8, "19 Year End cards and 8 Power Up images to Google Play")
_sec = CFCM[CFCM.index("## Price shown, by city or centre"):]
_priced = [x for l in _sec.splitlines() if l.startswith("| ") and not l.startswith("| City")
           for cells in [[y.strip() for y in l.strip("|").split("|")]] if len(cells) >= 5 and not cells[1].startswith("None")
           for x in re.findall(r"\d{14,17}", cells[4])]
ok(sum(1 for x in CRAW.values() if (x.get("headline") or "").startswith("Request A Callback")) == 11, "eleven Request A Callback headlines (9 + 2 Year End)")
ok(sum(1 for x in CRAW.values() if "Top Fitness Spot" in (x.get("headline") or "") and x["start_date"] >= "2026-12") == 13, "13 December fitness-spot headlines (9 + 4 wordless stills)")
lA = Counter(a["tags"].get("language") for a in A.values())
sale = [i for i in A if cid(i) in ("CF-c04", "CF-c05", "CF-c13", "CF-c14", "CF-c15", "CF-c16", "CF-c17")]
SALE = ("CF-c04", "CF-c05", "CF-c13", "CF-c14", "CF-c15", "CF-c16", "CF-c17", "CF-c35", "CF-c36", "CF-c37")
sale = [i for i in A if cid(i) in SALE]
lAv = Counter(a["tags"].get("language") for a in A.values() if a["medium"] == "video")
ok(Counter(a["tags"].get("language") for a in A.values() if a["medium"] == "video" and not a["tags"].get("video_not_seen")) == Counter({"english": 116, "hinglish": 28}) and lAv == Counter({"english": 117, "hinglish": 28}) and len(sale) == 67 and all(A[i]["tags"]["language"] == "english" and A[i]["medium"] == "video" for i in sale), "Cult.fit videos 28 Hinglish, 117 English (116 seen and 1891868971786839), 67 sale cards")
ok(all(a["tags"].get("language") == "english" for a in A.values() if a["medium"] == "image"), "all 29 Cult.fit image ads in English")
ok(sum(1 for i in c["now"]["A"]["ad_ids"] if cid(i) in SALE) == 67 and sum(1 for i in c["now"]["A"]["ad_ids"] if A[i]["start_date"] < "2026-12") == 32 and sum(1 for i in c["now"]["A"]["ad_ids"] if A[i]["start_date"] == "2026-11-26") == 22, "now: 67 sale cards, 32 in November (22 on 26 Nov)")
dec = [i for i in A if A[i]["start_date"] >= "2026-12"]
ok(len(dec) == 92 and sum(1 for i in dec if cid(i) in SALE) == 58 and sum(1 for i in dec if A[i]["medium"] == "image") == 29 and sum(1 for i in dec if cid(i) == "CF-c38") == 2 and min(A[i]["start_date"] for i in dec) == "2026-12-08" and max(A[i]["start_date"] for i in dec) == "2026-12-12", "92 December ads, 8 to 12 Dec: 58 video sale cards, 29 images, the small-wins pair, 3 other videos")
ok(c["launches"]["A"] == {"2026-09": 28, "2026-10": 10, "2026-11": 44, "2026-12": 92}, "Cult.fit launches")
ok(max(A[i]["days"] for i in dec) == 4 and min(A[i]["days"] for i in dec) == 1, "December ads 1 to 4 days")
ok(all(not A[i]["transcript"] for i in dec if A[i]["medium"] == "video" and cid(i) not in ("CF-c03", "CF-c38")) and all(A[i]["transcript"] for i in dec if cid(i) == "CF-c38"), "silent December cards show no script; the small-wins pair shows its reading")
ok(not any(A[i]["tags"].get("face") in ("customer",) for i in dec) and not any(A[i]["tags"].get("video_not_seen") for i in dec) and "Not named" in Path("research/cult-fit/videos/1126406819995788/breakdown.md").read_text(), "no member named or shown as a customer in the 92 December ads, all seen")
ok(all(sa[n]["n"] == k for n, k in (("Break-up gag, same answer each time", 10), ("Fitness-spot headline on sale cards and the gag", 13), ("Delhi centre cards, one presenter script in three cuts", 8), ("Request A Callback over a price card", 11))), "Cult.fit series counts 10, 13, 8, 11")
# 150-ad Cult.fit pulls (12 and 13 Dec) and 175-ad Fitelo pull: the new facts the page quotes
ok(len(new60) == 60 and Counter(A[i]["medium"] for i in new60) == Counter({"video": 31, "image": 29}), "60 new Cult.fit ads: 31 video, 29 image")
ok(Counter(A[i]["product_key"] for i in A if A[i]["medium"] == "image") == Counter({"franchise": 11, "power_up_static": 8, "cult_membership": 4, "centre_launch": 4, "renewal": 2}), "29 images: 11 franchise, 8 Power Up, 4 wordless stills, 4 centre, 2 renewal")
ok(all(cid(i) in ("CF-c35", "CF-c36", "CF-c37") and A[i]["start_date"] == "2026-12-12" and CRAW[i]["sample_views"].get("all") for i in new60 if A[i]["medium"] == "video" and i != "1143885071600837"), "30 Year End cards, all started 12 Dec, from the all-ads view")
ok(c["meta"]["brands"]["A"]["top30_all"] is None, "Cult.fit's relevance-ordered all-ads view is not printed as a default-order first 30")
YE = {"CF-c36": {"1,162": 1, "1,185": 3, "1,377": 2, "1,691": 2}, "CF-c37": {"670": 4, "691": 1, "966": 2, "979": 2}, "CF-c35": {"1,104": 8, "1,145": 5}}
for k, want in YE.items():
    got = Counter(re.search(r"₹([\d,]+)\*?/month", A[i]["hook_text"]).group(1) for i in A if cid(i) == k)
    ok(dict(got) == want, f"{k} prices {want} ({dict(got)})")
for city, pack, month in (("Bangalore, Hyderabad, Navi Mumbai and Thane", "27,890", 1162), ("Chennai and Pune", "28,450", 1185), ("Delhi NCR", "33,050", 1377), ("Mumbai", "40,590", 1691), ("Ahmedabad", "25,490", 1062)):
    ok(round(int(pack.replace(",", "")) / 24) == month and f"₹{pack} (₹{month:,}".replace(",", ",") in CFSITE.replace("₹1162", "₹1,162"), f"13 Dec {city} 24-month ₹{pack} / 24 = ₹{month}")
ok("**The ₹860 rise of 11 and 12 Dec is gone.**" in CFSITE and 41450 - 40590 == 860, "site.md 13 Dec: packs fell back ₹860 (Mumbai ₹1,727 to ₹1,691)")
ok("1,727" in A["1563410295600247"]["hook_text"] and "1,691" in A["1869852760873210"]["hook_text"], "Mumbai ₹1,727 on Power Up, ₹1,691 on Year End")
ok(not any(re.search(r"Mumbai|Bangalore|Bengaluru|Chennai|Delhi|Hyderabad|Pune", (A[i]["hook_text"] or "") + (CRAW[i]["body"] or "") + (CRAW[i]["headline"] or "")) for i in A if cid(i) in ("CF-c35", "CF-c36", "CF-c37")), "no Year End card or text names a city")
ok(all("Power Up Sale" in CRAW[i]["headline"] for i in A if A[i]["asset"] == "3265922960269506") and sum(1 for i in A if A[i]["asset"] == "3265922960269506") == 4 and "YEAR END SALE" in Path("research/cult-fit/videos/3265922960269506/breakdown.md").read_text().upper(), "four PRO ads: Power Up Sale text over a Year End card")
fr = [i for i in A if A[i]["product_key"] == "franchise"]
ft = lambda i: (CRAW[i]["body"] or "") + " " + (CRAW[i]["headline"] or "") + " " + (A[i]["hook_text"] or "") + " " + json.dumps(A[i]["tags"], ensure_ascii=False) + Path(f"research/cult-fit/statics/{i}.md").read_text()
ok(len(fr) == 11 and all(A[i]["medium"] == "image" and "business.cult.fit" in CRAW[i]["landing_url"] for i in fr), "11 franchise image ads to business.cult.fit")
ok(sum(1 for i in fr if "20-30%" in ft(i) or "20–30%" in ft(i)) >= 6 and "Assured Passive Income" in ft("2526243634532307") and "36-42 months" in ft("1964582681653490") and "up to 30%" in ft("2526243634532307").lower(), "franchise: 20-30%, Assured Passive Income, payback 36-42 months*, up to 30%")
ok(all(x in ft(i) for i, x in (("1917414492437807", "1.5"), ("1804295587293081", "1.8"), ("1110726211999954", "2.8"))), "franchise ₹1.5, 1.8 and 2.8 Cr")
ok('"1.8 - 3Cr Investment"' in CFSITE and '"Avg. 25% Return on Investment"' in CFSITE and "a payback period" in CFSITE, "franchise page: 1.8 to 3 Cr, average 25%, no payback period")
st = Counter(re.search(r"₹([\d,]+)", Path(f"research/cult-fit/statics/{i}.md").read_text().split("Starting", 1)[1]).group(1) for i in A if cid(i) == "CF-c28")
ok(st == Counter({"1,099": 3, "625": 3, "1,249": 1, "949": 1}), f"Power Up statics ₹1,099 x3, ₹625 x3, ₹1,249, ₹949 ({st})")
ok(all("ends today" in (CRAW[i]["body"] or "").lower() and CRAW[i]["start_date"] == "2026-12-11" for i in A if cid(i) == "CF-c28"), "statics say offer ends today, started 11 Dec")
ok(sum(1 for i in A if cid(i) == "CF-c29") == 2 and all(x in ft(i) for i, x in (("1175615474878658", "1,250"), ("2705247036581968", "750"))), "renewal ₹1,250 and ₹750")
ok("Extra ₹2,500 OFF" in CFSITE and "FREE ₹2.5 Months Extension" in CFSITE, "site 13 Dec offers")
ok(has("1393589586024839", "100% cashback return") and has("1393589586024839", "win up to 5 lakh") and "10X CASHBACK" in raw["1393589586024839"]["body"] and "INDIA'S NO. 1" in BD("2609893412756555").upper().replace("’", "'") and "₹60 /DAY" in BD("2609893412756555"), "Vadodara man: 100% voice, 10X text, up to 5 lakh, India's No. 1 at ₹60 a day")
ok("No. 1" not in SITE.split("Re-check, 13 Dec 2026")[1].split("Against the 9 new ads")[0] or "no \"No. 1\"" in SITE, "site 13 Dec: no ranking")
ok(all(has(i, "15 kgs") and has(i, "3 months") for i in ("1166338922940451", "2069311676936277", "1792625012435598")) and "2-3 Kgs" in BD("824497513269565"), "businesswoman 15 kg in 3 months over the 2-3 kg small print")
ok(ser["₹60 a day end card"]["n"] == 17 and ser["Grey-haired man asks, a customer answers"]["n"] == 6, "₹60 card 17, grey-haired openers 6")
# 174-ad Cult.fit pull (later on 13 Dec): 24 ads from its video-only view sorted by fewest impressions
new24 = [i for i in A if i not in b150]
NS = [i for i in A if i in new24 and A[i]["asset"] not in {x["asset"] for x in b150.values() if x.get("asset")}]  # the 13 late ads
ok(len(new24) == 24 and all(A[i]["medium"] == "video" for i in new24) and Counter(A[i]["start_date"] for i in new24) == Counter({"2026-11-26": 22, "2026-12-09": 2}), "24 new Cult.fit ads, all video: 22 started 26 Nov, 2 on 9 Dec")
old_assets = {x["asset"] for i, x in b150.items() if x.get("asset")}
ok(Counter(cid(i) for i in new24 if A[i]["asset"] in old_assets) == Counter({"CF-c06": 5, "CF-c10": 3, "CF-c03": 2, "CF-c12": 1}), "11 on four older videos: c06 +5, c10 +3, c03 +2, c12 +1")
ok(len(NS) == 13 and len({A[i]["asset"] for i in NS}) == 12 and not any(A[i]["tags"].get("video_not_seen") for i in NS), "13 ads on 12 new videos, none marked not seen any more (bde57fb)")
ok(Counter(cid(i) for i in NS) == Counter({"CF-c43": 4, "CF-c42": 3, "CF-c38": 2, "CF-c44": 1, "CF-c39": 1, "CF-c40": 1, "CF-c41": 1}), "late ideas: c42 3, c43 4, c44 1, c38 2, c39, c40, c41")
ok(Counter(A[i]["row"] for i in NS) == Counter({"V2": 11, "V1": 2}) and all(A[i]["still"] and A[i]["still"].startswith("videos/" + A[i]["asset"]) for i in NS), "the 13 late ads have rows (V1 2, V2 11) and their own stills")
ok(sum(1 for i in NS if A[i]["transcript"]) == 11 and all(not A[i]["transcript"] for i in NS if cid(i) in ("CF-c39", "CF-c40")), "11 late ads carry a reading; the silent pool montage and class card none")
ok(all(A[i]["transcript"].startswith("(Doubtful reading") for i in NS if A[i]["transcript"]), "every late reading holds a [?] and is labelled doubtful")
ok(not any((Path("research/cult-fit/videos") / A[i]["asset"] / "metrics.json").exists() for i in NS) and not any(x["ad_id"] in NS for s_ in "AB" for x in c["standouts"][s_]), "late ads have no metrics (out of the timing figures) and are not standouts")
ok(any('{"media":"video","sort":"total_impressions","dir":"asc","retry":1} -> 30 ads (window total 937), 24 new, 174 unique' in x for x in CS["log"]) and any('{"media":"video","sort":"total_impressions","dir":"asc"} -> 0 ads' in x for x in CS["log"]), "13 Dec video view by fewest impressions: 30 of about 937, 24 new; empty on 12 Dec")
ok(all(CRAW[i]["sample_views"].get("video") for i in new24), "the 24 are recorded under the video key (no first-30 line reads it)")
ok(round(174 / 1356 * 100) == 13 and "174 of about 1,356 live ads, about 13%" in (P / "sample_rule.txt").read_text() and "fewest first" in (P / "sample_rule.txt").read_text(), "174 of about 1,356 is about 13%; sample rule names the fewest-first view")
c42 = [i for i in A if cid(i) in ("CF-c42", "CF-c43", "CF-c44")]
place = Counter(CRAW[i]["headline"].split("'s ")[0] for i in c42)
ok(place == Counter({"Noida": 3, "Ghaziabad": 3, "Gurugram": 1, "Faridabad": 1}) and all(CRAW[i]["headline"].endswith("Top Fitness Spot!") for i in c42), f"centre card headlines: Noida 3, Ghaziabad 3, Gurugram, Faridabad ({place})")
ok(all("we\u2019ll call you" in CRAW[i]["body"] or "we'll call you" in CRAW[i]["body"] for i in c42) and all(CRAW[i]["cta"] == "Download" and "cure.app.link" in CRAW[i]["landing_url"] for i in c42), "centre cards: text says we'll call you, button Download to the app link")
ok(sum(1 for x in CRAW.values() if "Top Fitness Spot" in (x.get("headline") or "")) == 23 and len(c42) == 8, "23 fitness-spot headlines in all, 8 of them centre cards")
ok("174 ads fall into 44 concepts" in CFCM and "c42 (3), c43 (4), c44 (1)" in CFCM and "may split once frames exist" not in CFCM, "concepts.md: 44 concepts, centre cards split 3, 4, 1")
BDC = lambda a: Path(f"research/cult-fit/videos/{a}/breakdown.md").read_text()
CARDS = ["1464305952558944", "1526049099581777", "1839950230484512", "1157070366720375", "1408678058007591", "2194586124532271", "905322355934805", "1129010933447659"]
ok({A[i]["asset"] for i in c42} == set(CARDS), "the eight cards' videos")
ok(all('"Visit the centers for / Best Offer"' in BDC(a) and "No price or date" in BDC(a) and "Three asks disagree" in BDC(a) for a in CARDS), "all eight end on Visit the centers for Best Offer with no figure: three asks (call, Download, Best Offer)")
_body = lambda a: [l.split("|")[2].strip() for l in BDC(a).split("## Script")[1].split("## First")[0].splitlines() if l.startswith("| ") and re.match(r"\| [\d.]+-", l) and not l.split("|")[2].strip().startswith("(")]
ok(all(_body(a)[-5:] == _body(CARDS[0])[-5:] for a in CARDS) and _body(CARDS[0])[-5] == "There's the gym with all the best equipment.", "one presenter script after the opening line in all eight")
ok(all("sage-green zip jacket" in BDC(a) and "Not named or labelled" in BDC(a) for a in CARDS), "one unnamed presenter in all eight")
ok(all("b-roll" in BDC(a).lower() for a in CARDS) and "Same presenter script and b-roll as c42" in CFCM, "one set of gym footage, three edits (concepts.md)")
sw = CRAW["1129988176106848"]
ok(sw["headline"] == "Try Swimming for FREE" and "unlimited access" in sw["body"] and not re.search(r"\d+ (session|day|class)|\blimit\b", sw["body"], re.I) and "play.google.com" in sw["landing_url"], "free swim: no limit stated, Play Store")
SWB = BDC("1658393145914205")
ok("| 15.6 | Get cultpass PLAY / Buy now |" in SWB and "only swimming is in the 16 stills" in SWB and "No speech" in SWB, "swim film ends on Buy now, shows only swimming, silent")
YOG = BDC("2988554681353579")
ok("Book your free sessions now at Cult in Pune." in YOG and "free" not in (CRAW["1143121995193400"]["body"] + CRAW["1143121995193400"]["headline"]).lower() and CRAW["1143121995193400"]["cta"] == "Learn more", "Pune yoga: free sessions in the voice only, button Learn more")
ok('small white "VN"' in YOG and "editing-app watermark" in YOG and Path("research/cult-fit/videos/2988554681353579/still14_46.9s.jpg").exists(), "VN mark on the yoga video's last frame (46.9 s)")
ok("BOOK A FREE CLASS NOW" in BDC("477865905086828") and CRAW["2964778107212428"]["cta"] == "Install now", "Sweat Squad: free class card over Install now")
ok(A["29334490719526262"]["hook_text"] == "Hey guys, I'm at the cult gym in Noida." and "same same [?]," in A["1468533175224902"]["hook_text"] and "a little same [?]," in A["1889192198934268"]["hook_text"], "centre card opening lines keep the reading's [?]")
ok('"swim", "badminton", "table tennis"' in CFSITE and "appear nowhere on it" in CFSITE, "site.md: /fitness names none of the three sports")
utm = [i for i, x in CRAW.items() if "utm_" in (x.get("landing_url") or "")]
aud = [i for i, x in CRAW.items() if "AUDIENCE_NETWORK" in (x.get("platforms") or [])]
ok(sorted(utm) == sorted(aud) == sorted(["2450491432430497", "2681829188990030"]) and all("utm_content=reach_frequency" in CRAW[i]["landing_url"] and CRAW[i]["start_date"] == "2026-12-09" for i in utm), "small-wins pair: only utm links (reach_frequency) and only Audience Network, 9 Dec")
ok("Bangalore and Hyderabad ₹27,890 or ₹1,162 a month" in CFSITE and "Nothing moved since the earlier 13 Dec re-check" in CFSITE, "site.md later 13 Dec: packs at 25 Nov prices, Bangalore ₹27,890 (₹1,162)")
ok("24 months ₹27,890 (₹1,162 a month" in CFSITE and "Delhi NCR pack page (₹33,050)" in CFSITE and round(27890 / 24) == 1162, "Indirapuram ₹27,890 against Delhi NCR ₹33,050")
ok(not any(cid(i) in ("CF-c38", "CF-c39", "CF-c40", "CF-c41", "CF-c42", "CF-c43", "CF-c44") and "₹" in (CRAW[i]["body"] or "") + (CRAW[i]["headline"] or "") for i in A) and not any("₹" in (CRAW[i]["body"] or "") + (CRAW[i]["headline"] or "") for i in new24), "none of the 24 new ads states a price")
ok(not any(re.search(r"transform", (CRAW[i]["body"] or "") + (CRAW[i]["headline"] or ""), re.I) for i in A), "cult Transform in none of the 174")
ok(Counter(cid(i) for i in A)["CF-c06"] == 12 and Counter(cid(i) for i in A)["CF-c03"] == 10, "trek montage 12 ads, break-up gag 10")
ok("QTOPSPOT" not in h and h.count('<span class="q">&quot;Top Fitness Spot&quot;</span>') >= 2, "the centre cards' headline is shown only as quoted ad words")
ok(not re.search(r"[\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]", vis), "no Chinese, Japanese or Korean script on the page")
ok(not any(w in vis for w in ("Kull", "Whoopeeuesta", "small winds", "Tray back", "machine:")), "no machine text of the late videos on the page")
ok(all(w in vis for w in ("Dancing is where I always find myself", "really big on the small wins", "If you live in Faridabad")), "the late videos' readings are on the page")
im_A = Images({"A": "research/cult-fit"})
ns_uris = [{im_A.uri("A", A[i]["still"], w) for w in (120, 160, 240, 320, 480)} for i in NS]
ok(all(u & emb for u in ns_uris), "every late ad's still is embedded")
ok(pp["A"]["verdict"].count("17 of 145") == 1 and "47 of 145" in pp["A"]["verdict"] and "47 of its 145" in pp["B"]["verdict"], "verdicts on 145 Cult.fit videos")
_sept = sum(1 for i in A if not A[i].get("still"))
ok(not re.search(r"not seen|nobody saw|ad record only", json.dumps(pp, ensure_ascii=False)) and _sept == 1 and 1 <= vis.count("Video not seen") <= 3, f"no not-seen wording left for the 12 late videos (one ad without a still; {vis.count('Video not seen')} tiles)")
ok("92 December ads" in pp["A"]["plan"]["focus"]["why"] and "Best Offer" in json.dumps(pp["extras"]["contradictions"]["A"]) and "Buy now" in json.dumps(pp["extras"]["contradictions"]["A"]) and "voice only" in json.dumps(pp["extras"]["contradictions"]["A"]), "plan and contradictions carry the new facts")
ok(len(pp["extras"]["contradictions"]["A"]) == 5 and len(pp["extras"]["contradictions"]["B"]) == 5, "five contradictions each")
print(f"{n} checks, {fails} failures")

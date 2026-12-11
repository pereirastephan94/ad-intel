"""Checks the figures make_persp.py uses against comparison.json, the ads, concepts.md and the built page (run after build.sh).
Usage: python3 research/compare/cult-fit-vs-fitelo/check_figures.py  (from the repo root). Prints FAIL lines and a count.
Version for the 11 Dec 2026 rebuild: Cult.fit 60 ads, Fitelo 118 (72 video, 46 image)."""
import datetime as dt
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
ok(mb["B"]["n"] == 118 and mb["B"]["n_video"] == 72 and mb["B"]["n_image"] == 46, "Fitelo 118 = 72 + 46")
ok(len(raw) == 118 and sum(1 for a in raw.values() if "keyword" in (a.get("sample_views") or {})) == 30, "30 from the keyword view")
ok(c["meta"]["brands"]["B"]["top30_all"] == {"video": 26, "image": 4, "n": 30}, "first 30 split")
# verdicts
ok(row["V1"]["B"]["n"] == 42 and row["V1"]["A"]["n"] == 10, "V1 42 of 72, 10 of 60")
ok(row["V2"]["A"]["n"] == 33 and row["V2"]["B"]["n"] == 6 and row["V2"]["A"]["ideas"] == 6, "V2 33 of 60, 6 ideas; 6 of 72")
ok(row["V2"]["evidence"] == "strong", "V2 strong")
ok(all(ads[i]["start_date"] >= "2026-12-01" for i in row["V2"]["B"]["ad_ids"]), "Fitelo V2 all December")
# series and concentration
ser = {s["name"]: s for s in c["lean"]["B"]["all"]["series"]}
sa = {s["name"]: s for s in c["lean"]["A"]["all"]["series"]}
sc = ser["Smart scale at ₹949 or ₹999"]
ok(sc["n"] == 34 and sc["ideas"] == 26 and sc["longest_days"] == 129 and c["lean"]["B"]["all"]["series"][0] is not None
   and c["lean"]["B"]["all"]["series"][0]["name"] == sc["name"], "scale 34, 26 ideas, 129 days, highest series")
ok(sum(1 for i in sc["ad_ids"] if ads[i]["start_date"] == "2026-12-09") == 24, "24 scale ads on 9 Dec")
fam = ser["One scale script, many presenters"]
ok(fam["n"] == 16 and all(ads[i]["medium"] == "video" and ads[i]["start_date"] == "2026-12-09" for i in fam["ad_ids"]), "16 scale videos 9 Dec")
bm = ser["Body Map Review at ₹199"]
ok(bm["n"] == 25 and bm["ideas"] == 16 and bm["longest_days"] == 57, "Body Map 25, 16 ideas, 57 days")
ok(not any(ads[i]["start_date"] == "2026-12-09" for i in bm["ad_ids"]), "no Body Map ad on 9 Dec")
ok(sum(1 for i in bm["ad_ids"] if ads[i]["medium"] == "video") == 3, "Body Map 3 videos")
cs = ser["Customer story, same cashback end card"]
ok(cs["n"] == 21 and cs["ideas"] == 11 and cs["versions"] == 38, "stories 21, 11 ideas, 38 versions")
ok(ser["Cashback cheque prop"]["n"] == 18, "cheques 18")
mf = sa["Many formats, never bored"]
ok(mf["n"] == 19 and mf["versions"] == 42 and mf["longest_days"] == 73, "formats 19, 42, 73")
city = sa["One film, a new centre and price each time"]
ok(city["n"] == 11 and city["cities"] == 7 and city["longest_days"] == 38, "city 11, 7 places, 38 days")
conc = c["lean"]["B"]["all"]["concentration"]
ok(conc["top1_n"] == 7 and conc["top3_n"] == 14 and c["lean"]["B"]["all"]["ideas_total"] == 84, "B concentration 7, 14, 84 ideas")
conA = c["lean"]["A"]["all"]["concentration"]
ok(conA["top1_n"] == 6 and conA["top3_n"] == 25 and c["lean"]["A"]["all"]["ideas_total"] == 13, "A concentration 6, 25, 13")
top = c["lean"]["B"]["all"]["top"][0]
ok(top["idea"] == "FT-c05" and top["n"] == 7, "nursing officer 7 ads")
ok(any(ads[i]["tags"]["concept_id"] == "FT-c84" and ads[i]["start_date"] == "2026-12-09" for i in B), "nursing officer re-cut 9 Dec")
# products
ok(c["products"]["counts"]["B"] == {"smart_scale": 34, "body_map_review": 25, "coaching_cashback": 24, "plans_per_month": 16,
                                    "coaching_no_offer": 9, "plans_30_off": 7, "plans_money_back": 3}, "Fitelo products match concepts.md")
# scale prices on 9 Dec
d9 = [i for i, a in B.items() if a["start_date"] == "2026-12-09"]
ok(len(d9) == 30 and Counter(B[i]["medium"] for i in d9) == Counter({"video": 22, "image": 8}), "9 Dec 30 = 22 + 8")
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
ok(not any(re.search(r"money ?back|refund|guarantee", text(i), re.I) for i in d9), "no money back on 9 Dec")
ok(not any(re.search(r"99\.[38]", text(i)) for i in d9), "no 99.3 or 99.8 on 9 Dec")
ok(sum(1 for i in d9 if re.search("new year", text(i), re.I)) == 8, "eight name New Year")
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
ok(len(k90) == 10, f"ten 25 or 26 kg in 90 days ({len(k90)})")
ok(has("5070494383177886", "SHE LOST 25 KG IN 90 DAYS") and has("1663088048606271", "26 kg"), "c83 and c84 lines")
ok(has("1533852281974871", "up to 5 kg by New Year") and has("4769930746562039", "up to 5 kg by New Year"), "5 kg by New Year")
ok((dt.date(2027, 1, 1) - dt.date(2026, 12, 9)).days == 23, "23 days to 1 January")
nostory = [x for x in ("FT-c02", "FT-c11", "FT-c12", "FT-c13", "FT-c17", "FT-c19", "FT-c21")]
ok(len(nostory) == 7 and len({ads[i]["tags"]["concept_id"] for i in cs["ad_ids"]}) == 11, "7 of 11 no timeframe")
# language, faces, destination
lang = Counter((a["medium"], a["tags"].get("language")) for a in B.values())
ok(lang[("video", "hinglish")] == 54 and lang[("video", "english")] == 18 and lang[("image", "english")] == 46, "Fitelo language")
face = Counter((a["medium"], a["tags"].get("face")) for a in B.values())
ok(face[("video", "customer")] == 35 and face[("image", "customer")] == 7, "customer faces 35 of 72, 7 of 46")
dest = Counter(a["destination"] for a in B.values())
ok(dest["web"] == 111 and dest["whatsapp"] == 7, "111 web, 7 WhatsApp")
hosts = Counter(re.sub(r"https?://([^/]+).*", r"\1", a["landing_url"] or "") for a in raw.values())
ok(hosts["www.fitelostore.co"] == 34 and hosts["wellness.fitelo.co"] == 77, "34 store, 77 wellness")
ok(all(B[i]["product_key"] == "body_map_review" for i in B if B[i]["destination"] == "whatsapp"), "WhatsApp all Body Map")
# now and launches
ok(c["now"]["A"]["n"] == 10 and c["now"]["B"]["n"] == 73, "now 10 and 73")
ok(sum(1 for i in c["now"]["A"]["ad_ids"] if A[i]["tags"]["concept_id"] in ("CF-c04", "CF-c05")) == 9, "9 Fitstart in now")
ok(c["launches"]["B"] == {"2026-07": 2, "2026-08": 1, "2026-09": 5, "2026-10": 33, "2026-11": 17, "2026-12": 60}, "Fitelo launches")
ok(Counter(a["start_date"] for a in A.values())["2026-09-25"] == 19 and Counter(a["start_date"] for a in A.values())["2026-11-04"] == 12, "Cult 19 on 25 Sep, 12 on 4 Nov")
ok(sum(1 for a in B.values() if a["start_date"] == "2026-10-16") == 9, "9 on 16 Oct")
ok(sum(1 for i in c["now"]["B"]["ad_ids"] if B[i]["start_date"] < "2026-12") == 13, "13 in November")
# older figures still quoted
for i in ["2354967378622548", "974833855460047", "2027444694598004"]:
    ok(has(i, "Get 100% of Your Money Back!"), f"money back text {i}")
ok(has("1669494814565492", "65 kilos"), "65 kilos")
ok(has("1814364119823195", "4.3") and has("1814364119823195", "24"), "4.3 stars, 24 plus")
ok(row["V3"]["B"]["n"] == 4 and row["V3"]["A"]["n"] == 0, "demo 4 of 72, 0 of 60")
for i in ["2190284715234477", "1685798322850756", "1669494814565492"]:
    ok(any(t in text(i) for t in ("Bareilly", "Indore", "Hyderabad")), f"town {i}")
ok(has("1270368415447987", "10X") and has("5070494383177886", "10X"), "10X text on ₹60 videos")
ok(ads["1663088048606271"]["headline"] == "Book Now & Get upto 30% OFF", "prize card headline")
# every id in perspectives resolves
ids = set(re.findall(r'"(\d{14,17})"', json.dumps(pp))) | {x for s in "AB" for it in [pp[s]["plan"]["focus"]] + pp[s]["plan"]["start"] + pp[s]["plan"]["stop"]
                                                       if it["basis"].startswith("ads:") for x in it["basis"][4:].split(",")}
ok(all(i in ads for i in ids), f"ids resolve: {[i for i in ids if i not in ads]}")
# the page
h = PAGE.read_text()
vis = re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", h, flags=re.S))
vis = re.sub(r'src="data:[^"]+"', "", vis)
ok("{{" not in h, "no template tokens")
ok("—" not in vis and "–" not in vis, "no em or en dash")
ok(not re.search(r"[؀-ۿऀ-ॿ]", vis), "no Devanagari or Urdu script on the page")
for w in ("Milind", "Soman", "Harpreet", "Ankita", "Ajay Pal", "Mac Singh", "Santoor", "Simran", "Samarth", "Bhawana", "Dhruv", "Kanika", "Nistha", "Vishal", "Satinder", "Amanpreet", "Malika", "Rupam", "Neha Tiwari", "Gurmeet"):
    ok(w.lower() not in vis.lower(), f"name {w} on the page")
ok(not re.search(r"\b(works|winning|winner|effective|best-performing|top-performing|converts|successful|profitable|ROAS|ROI|scaling)\b", vis.replace("successful transformations", "")), "banned words (one ad script quotes \"successful transformations\")")
print(f"{n} checks, {fails} failures")

"""Checks the figures make_persp.py uses against comparison.json and the ads (run after build.sh).
Usage: python3 check_figures.py  (from the repo root). Prints FAIL lines and a count."""
import json, re
from collections import Counter
from pathlib import Path
P = Path("research/compare/cult-fit-vs-fitelo")
c = json.loads((P / "comparison.json").read_text())
ads = c["ads"]
A = {i: a for i, a in ads.items() if a["brand"] == "A"}
B = {i: a for i, a in ads.items() if a["brand"] == "B"}
fails = 0
n = 0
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
# sample sizes
ok(mb["A"]["n"] == 60 and mb["A"]["n_video"] == 60 and mb["A"]["n_image"] == 0, "Cult.fit 60 video")
ok(mb["B"]["n"] == 88 and mb["B"]["n_video"] == 50 and mb["B"]["n_image"] == 38, "Fitelo 88 = 50 + 38")
# verdicts
ok(row["V1"]["B"]["n"] == 25 and row["V1"]["A"]["n"] == 10, "V1 25 of 50, 10 of 60")
ok(row["V2"]["A"]["n"] == 33 and row["V2"]["B"]["n"] == 5 and row["V2"]["A"]["ideas"] == 6, "V2 33 of 60, 6 ideas; 5 of 50")
ok(row["V2"]["evidence"] == "strong", "V2 strong")
ok(all(ads[i]["start_date"] in ("2026-12-02", "2026-12-03") for i in row["V2"]["B"]["ad_ids"]), "Fitelo V2 all 2 or 3 Dec")
# series
ser = {s["name"]: s for s in c["lean"]["B"]["all"]["series"]}
sa = {s["name"]: s for s in c["lean"]["A"]["all"]["series"]}
bm = ser["Body Map Review at ₹199"]
ok(bm["n"] == 25 and bm["ideas"] == 16 and bm["longest_days"] == 57, "Body Map 25, 16 ideas, 57 days")
cs = ser["Customer story, same cashback end card"]
ok(cs["n"] == 19 and cs["ideas"] == 10 and cs["versions"] == 36, "stories 19, 10 ideas, 36 versions")
mf = sa["Many formats, never bored"]
ok(mf["n"] == 19 and mf["versions"] == 42 and mf["longest_days"] == 73, "formats 19, 42, 73")
city = sa["One film, a new centre and price each time"]
ok(city["n"] == 11 and city["cities"] == 7 and city["longest_days"] == 38, "city 11, 7 places, 38 days")
conc = c["lean"]["B"]["all"]["concentration"]
ok(conc["top1_n"] == 7 and conc["top3_n"] == 13 and c["lean"]["B"]["all"]["ideas_total"] == 62, "B concentration 7, 13, 62 ideas")
conA = c["lean"]["A"]["all"]["concentration"]
ok(conA["top1_n"] == 6 and conA["top3_n"] == 25 and c["lean"]["A"]["all"]["ideas_total"] == 13, "A concentration 6, 25, 13")
top = c["lean"]["B"]["all"]["top"][0]
ok(top["idea"] == "FT-c05" and top["n"] == 7 and top["versions"] == 13, "nursing officer 7 ads 13 versions")
# products
pc = c["products"]["counts"]["B"]
ok(pc == {"body_map_review": 25, "coaching_cashback": 22, "plans_per_month": 13, "smart_scale": 10,
          "coaching_no_offer": 9, "plans_30_off": 6, "plans_money_back": 3}, "Fitelo products match concepts.md")
# now and launches
ok(c["now"]["A"]["n"] == 22 and c["now"]["B"]["n"] == 46, "now 22 and 46")
dec = [i for i, a in B.items() if a["start_date"] >= "2026-12"]
ok(len(dec) == 30 and Counter(a["medium"] for i, a in B.items() if i in dec) == Counter({"video": 20, "image": 10}), "30 Dec = 20 + 10")
nov = [i for i, a in B.items() if "2026-11-03" < a["start_date"] < "2026-12"]
ok(len(nov) == 16 and sum(B[i]["medium"] == "image" for i in nov) == 15, "Nov 16, 15 images")
ok(Counter(B[i]["product_key"] for i in dec) == Counter({"body_map_review": 10, "plans_per_month": 8, "coaching_no_offer": 7, "plans_money_back": 3, "smart_scale": 2}), "Dec products")
ok(c["launches"]["B"] == {"2026-07": 2, "2026-08": 1, "2026-09": 5, "2026-10": 33, "2026-11": 17, "2026-12": 30}, "Fitelo launches")
ok(sum(1 for a in B.values() if a["start_date"] == "2026-10-16") == 9, "9 on 16 Oct")
# language and destination
lang = Counter((a["medium"], a["tags"].get("language")) for a in B.values())
ok(lang[("video", "hinglish")] == 36 and lang[("video", "english")] == 14 and lang[("image", "english")] == 38, "Fitelo language")
dest = Counter(a["destination"] for a in B.values())
ok(dest["web"] == 81 and dest["whatsapp"] == 7, "Fitelo 81 web 7 WhatsApp")
ok(all(B[i]["product_key"] == "body_map_review" for i, a in B.items() if a["destination"] == "whatsapp"), "WhatsApp all Body Map")
face = Counter((a["medium"], a["tags"].get("face")) for a in B.values())
ok(face[("video", "customer")] == 31 and face[("image", "customer")] == 7, "customer faces 31 of 50 videos, 7 of 38 images")
# quoted lines
for i in ["2354967378622548", "974833855460047", "2027444694598004"]:
    ok(has(i, "Get 100% of Your Money Back!"), f"money back text {i}")
ok(has("2363923857729146", "₹199") and has("2363923857729146", "78 Slots Left At ₹499"), "78 slots ₹499 image, ₹199 text")
ok(has("1474654654512585", "78 Slots Left"), "78 slots on ₹199 image")
ok(has("4625697561053252", "949"), "scale 949")
ok(has("1669494814565492", "65 kilos"), "65 kilos")
ok(has("2027444694598004", "46 kg"), "46 kg")
ok(has("1011828508669939", "20 KG DOWN IN 2 MONTHS"), "20 kg in 2 months caption")
for i in ["1270368415447987", "1174228541777322", "1657016806438803", "1135138142616004", "1134654099604572"]:
    a = ads[i]
    ok("Get 10X CASHBACK" in (a["body"] or "") and not re.search(r"cashback|10x", a.get("transcript") or "", re.I), f"10X text, no cashback spoken {i}")
ok((dt := (__import__("datetime").date.fromisoformat(ads["2363923857729146"]["start_date"]) -
           __import__("datetime").date.fromisoformat(ads["1474654654512585"]["start_date"])).days) in range(32, 38), "five weeks apart")
ok(ads["1635294828221300"]["days"] == 57, "first 100 ran 57 days")
ok(sum(1 for i in ser["Smart scale at ₹999 or ₹949"]["ad_ids"] if "999" in text(i)) >= 8, "eight scale ads say 999")
ok(row["V3"]["B"]["n"] == 2 and row["V3"]["A"]["n"] == 0, "demo 2 of 50, 0 of 60")
for i in ["1669494814565492", "1134654099604572", "1823901278917711"]:
    ok(any(t in text(i) for t in ("Hyderabad", "Mumbai", "Haryana")), f"December town {i}")
ok(c["meta"]["brands"]["B"]["top30_all"] == {"video": 26, "image": 4, "n": 30}, "first 30 split")
print(f"{n} checks, {fails} failures")

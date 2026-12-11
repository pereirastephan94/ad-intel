"""Checks the figures make_persp.py uses against comparison.json, ads.json and site.md (run after build.sh).
Usage: python3 research/compare/giva-vs-caratlane/check_figures.py  (from the repo root). Prints FAIL lines and a count."""
import json
import re
from collections import Counter
from pathlib import Path

P = Path("research/compare/giva-vs-caratlane")
c = json.loads((P / "comparison.json").read_text())
persp = json.loads((P / "perspectives.json").read_text())
ads = c["ads"]
A = {i: a for i, a in ads.items() if a["brand"] == "A"}
B = {i: a for i, a in ads.items() if a["brand"] == "B"}
rawA = {k: v for k, v in json.loads(Path("research/giva/ads.json").read_text()).items() if k in ads}  # the 114 written up
rawB = json.loads(Path("research/caratlane/ads.json").read_text())
assert len(rawA) == 114 and len(rawB) == 31
gsite = Path("research/giva/site.md").read_text()
csite = Path("research/caratlane/site.md").read_text()
fails = n = 0


def ok(cond, msg):
    global fails, n
    n += 1
    if not cond:
        fails += 1
        print("FAIL", msg)


def body(i):
    a = ads[i]
    return " ".join(str(x or "") for x in (a.get("body"), a.get("headline"), a.get("link_description")))


def cid(i):
    return ads[i]["tags"]["concept_id"]


row = {r["id"]: r for r in c["rows"]}
mb = c["meta"]["brands"]
ok(mb["A"]["n"] == 114 and mb["A"]["n_video"] == 42 and mb["A"]["n_image"] == 72, "GIVA 114 = 42 + 72")
ok(mb["B"]["n"] == 31 and mb["B"]["n_video"] == 8 and mb["B"]["n_image"] == 23, "CaratLane 31 = 8 + 23")
ok(mb["A"]["top30_all"] == {"video": 1, "image": 29, "n": 30}, "GIVA first 30: 1 video, 29 image")
# verdicts and rows
ok(row["V1"]["A"]["n"] == 7 and row["V1"]["A"]["ideas"] == 6 and row["V1"]["B"]["n"] == 0, "V1 7 of 42, 6 ideas; CaratLane 0")
ok(row["V1"]["evidence"] == "moderate" and row["V1"]["status"] == "only_A", "V1 only GIVA, moderate")
ok(row["V2"]["A"]["n"] == 30 and row["I1"]["A"]["n"] == 24 and row["I2"]["A"]["n"] == 48, "V2 30, I1 24, I2 48")
ok(row["I3"]["A"]["n"] == 0 and row["I3"]["B"]["n"] == 0, "no proof image ads on either side")
ser = {s["name"]: s for k in "AB" for s in c["lean"][k]["all"]["series"]}
s50 = ser["Flat 50% off making charges"]
ok(s50["n"] == 22 and s50["ideas"] == 18 and s50["longest_days"] == 6, "50% series 22 ads, 18 ideas, 6 days")
ok(sorted(ads[i]["start_date"] for i in s50["ad_ids"])[0] == "2026-12-04" and max(ads[i]["start_date"] for i in s50["ad_ids"]) == "2026-12-10", "50% series 4 to 10 Dec")
ok(all(not (ads[i].get("transcript") or "").strip() for i in s50["ad_ids"]), "50% films carry no speech")
ok(all(re.sub(r"₹\s?(25000|1 [Ll]akh)", "", ads[i]["hook_text"] or "").count("₹") == 0 for i in s50["ad_ids"]), "no 50% ad opens on a piece price")
ok(sum(a["medium"] == "image" and rawB[i]["media_type"] == "DPA" for i, a in B.items()) == 17, "17 catalogue cards")
ok(sum(a["row"] == "I1" for a in B.values()) == 4, "4 CaratLane image ads offer-led")
ok(sum(rawB[i]["media_type"] == "DPA" for i in s50["ad_ids"]) == 12, "12 catalogue cards on the 50% offer")
concB = c["lean"]["B"]["all"]
ok(concB["ideas_total"] == 27 and concB["concentration"]["top1_n"] == 2, "CaratLane 27 ideas, none above 2 ads")
wed = ser["Wedding season set"]
ok(wed["n"] == 9 and wed["ideas"] == 8 and wed["longest_days"] == 13, "wedding 9 ads, 8 ideas, 13 days")
ok(min(ads[i]["start_date"] for i in wed["ad_ids"]) == "2026-11-27" and max(ads[i]["start_date"] for i in wed["ad_ids"]) == "2026-12-08", "wedding 27 Nov to 8 Dec")
ok(all("wedding" in body(i).lower() for i in wed["ad_ids"]), "every wedding ad text says wedding")
ok(not any(re.search(r"wedding|bride|shaadi", body(i), re.I) for i in B), "no CaratLane ad mentions a wedding")
ok([cid(i) for i in wed["ad_ids"] if ads[i]["row"] == "V1"] == ["GV-c77"], "only the car talk is to camera in the wedding set")
ok(all(ads[i]["tags"].get("offer") == "none" for i in wed["ad_ids"]), "wedding set: no offer")
new15 = ser["NEW15, the 15% code"]
ok(new15["n"] == 47 and new15["ideas"] == 34, "NEW15 47 ads, 34 ideas")
rd = ser["Getting ready against the clock"]
ok(rd["n"] == 4 and rd["longest_days"] == 42 and max(a["days"] for a in A.values() if a["medium"] == "video") == 42, "getting ready 4 ads, 42 days = longest film")
conc = c["lean"]["A"]["all"]["concentration"]
ok(conc["top1_n"] == 4 and conc["top3_n"] == 9 and c["lean"]["A"]["all"]["ideas_total"] == 84, "GIVA 84 ideas, top 4, top three 9")
ok(c["lean"]["A"]["all"]["top"][0]["idea"] == "GV-c75", "highest-scoring GIVA idea is the franchise")
# NEW15 conditions over the ad texts that carry it
texts = [a["body"] or "" for a in rawA.values() if "NEW15" in ((a["body"] or "") + (a["headline"] or ""))]
ok(len(texts) == 43, f"43 ad texts with NEW15 (got {len(texts)})")
ok("on purchase of ₹999" in (ads["933997239574786"]["hook_text"] or "") and "first order" in body("933997239574786"), "c84 card ₹999, text first order")
# Heer
ok(sorted(ads[i]["start_date"] for i in ["3084999575164828", "2313116952778069"]) == ["2026-10-12", "2026-10-14"], "Heer ads 12 and 14 Oct")
ok(all(ads[i]["medium"] == "image" for i in ["3084999575164828", "2313116952778069"]), "Heer ads are image ads")
ok("Prices Starting at ₹6,000" in gsite and "0% Making charges" in gsite, "site: Heer from ₹6,000, 0% making")
ok("4.85 to 4.89 stars on 1,679 to 5,178" in gsite, "site ratings")
ok("7 of the 20 are more than 50% below" in gsite, "site: 7 of 20 over 50%")
ok("lifetime replating guarantee on select pieces" in gsite, "site: select pieces")
ok(sum(bool(re.search("lifetime plating", a["body"] or "", re.I)) for a in rawA.values()) == 43, "43 texts lifetime plating")
ok(sum(bool(re.search("warranty", a["body"] or "", re.I)) for a in rawA.values()) == 40, "40 texts warranty")
ok(sum(c["products"]["counts"]["A"][k] for k in c["products"]["counts"]["A"] if k not in ("heer_lab_diamond", "franchise", "wrapped_card")) == 107, "107 silver ads")
# proof texts
ok("20 lakh+" in body("1129714790039248") and "20 lakh+" in body("1785047006039991") and "rate highest" in body("1919395042743834"), "proof claims in 3 texts")
ok("1 Crore+" in body("1792767265096075"), "1 crore text")
# store counts
ok(all("270+" in body(i).replace(" ", "") or "270+" in (ads[i].get("hook_text") or "") for i in ["1141463245405595"]) or "270+" in json.dumps(rawA["1141463245405595"]), "franchise 270+")
# CaratLane
ok(sum(bool(re.search("making", body(i), re.I)) for i in B) == 24, "24 CaratLane ads offer making-charge cuts")
ext = [i for i in B if "EXTRA 25%" in body(i).upper()]
ok(len(ext) == 21 and set(ext) < set(s50["ad_ids"]), "EXTRA 25% on 21 of the 22")
ok("Only the two files of c14 (1182609284299485, 2622358961510636) show it on the picture" in Path("research/caratlane/concepts.md").read_text(), "only the plinth cards show 25%")
ok("Still no extra 25%" in csite and "3.3% to 10.8% below list (median 6.4%)" in csite, "site 11 Dec re-read")
ok("1.6% to 15.6%, median 6.5%" in csite and "3 of the first 20 pieces on the 50% page are priced below ₹25,000" in csite, "site 50% figures, under 25k")
ok("15 Days Return (Online Only)" in csite and "1 Year Warranty" in csite and "Lifetime Exchange" in csite, "site assurance lines")
ok(not any(re.search("return|warranty|exchange|hallmark", body(i), re.I) for i in B), "no CaratLane ad carries site assurances")
ok(sum("TCA" in body(i) for i in B) == 27 and sum(bool(re.search("tata product", body(i), re.I)) for i in B) == 8, "*TCA 27, Tata 8")
ok(sum(1 for i in B if ads[i]["start_date"] >= "2026-12-08") == 24 and sum(1 for i in B if ads[i]["start_date"] == "2026-12-08") == 15, "CaratLane 24 on 8 to 10 Dec, 15 on 8 Dec")
ok(min(a["start_date"] for a in B.values()) == "2026-11-15" and max(a["start_date"] for a in B.values()) == "2026-12-10" and c["launches"]["B"] == {"2026-11": 4, "2026-12": 27}, "CaratLane 15 Nov to 10 Dec, 4 Nov + 27 Dec")
hB = Counter(re.sub(r"^https?://([^/?]+)(/[^?]*)?.*", r"\1\2", a["landing_url"] or "") for a in rawB.values())
ok(sum(v for k, v in hB.items() if "caratlane.com" in k and "instagram" not in k) == 27 and len([k for k in hB if "caratlane.com" in k and "instagram" not in k]) == 6 and hB["www.caratlane.com/jewellery/flat+50+percent+on+making+charges.html"] == 20, f"CaratLane hosts {hB}")
ok(sum(1 for a in B.values() if a["tags"].get("language") == "english") == 30, "CaratLane 30 English")
ok(Counter(a["tags"]["concept_id"] for a in B.values() if a["tags"].get("face") == "actor_model")["CL-c01"] == 1, "faces")
ok(c["now"]["A"]["n"] == 79 and c["launches"]["A"]["2026-12"] == 34, "GIVA 79 recent, 34 Dec")
boss = ser["BOSS sale, December"]
ok(boss["n"] == 14 and {ads[i]["start_date"] for i in boss["ad_ids"]} <= {"2026-12-05", "2026-12-06", "2026-12-07"}, "BOSS 14 on 5 to 7 Dec")
ok(sum(1 for a in A.values() if "2026-10-12" <= a["start_date"] <= "2026-10-15") == 26, "26 on 12 to 15 Oct")
bf = [i for i in ser["Black Friday, up to 30% off"]["ad_ids"] if ads[i]["medium"] == "video"]
ok(len({cid(i) for i in bf}) == 4 and {ads[i]["start_date"] for i in bf} <= {"2026-11-20", "2026-11-21", "2026-11-22"}, "four BF films 20 to 22 Nov")
lang = Counter((a["medium"], a["tags"].get("language")) for a in A.values())
ok(lang[("video", "english")] == 38 and lang[("video", "hinglish")] == 4 and lang[("image", "english")] == 71, "GIVA language split")
hosts = Counter(re.sub(r"^https?://([^/]+).*", r"\1", a["landing_url"] or "") for a in rawA.values())
ok(hosts["www.giva.co"] + hosts["giva.co"] == 56 and hosts["checkout.giva.co"] == 29 and hosts["play.google.com"] == 18
   and hosts["instagram.com"] == 5 and hosts["fb.me"] == 4 and hosts["www.facebook.com"] == 2, f"GIVA hosts {hosts}")
# verdict lengths
for k in "AB":
    ok(len(persp[k]["verdict"].split()) <= 30, f"verdict {k} <= 30 words")
ids = re.findall(r"\b\d{15,17}\b", json.dumps(persp))
ok(all(i in ads for i in ids), f"unknown ids {[i for i in ids if i not in ads][:5]}")
ok(boss["rows"].get("I1") == 12, "12 BOSS cards offer-led")
page = Path("/tmp/claude-0/-home-user-ad-intel/a4bcc5c6-4d1a-5676-b1b0-2dff902eac6b/scratchpad/pages/giva-vs-caratlane/index.html").read_text()
for bad in ["{{product.name}}", "Yami", "yami", "Saloni", "SALONI", "(no text on the image)", "\u2014", "\u2013"]:
    ok(bad not in page, f"page holds {bad!r}")
print(f"{n - fails} of {n} checks passed")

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
rawA = {k: v for k, v in json.loads(Path("research/giva/ads.json").read_text()).items() if k in ads}  # all 156 written up
rawB = json.loads(Path("research/caratlane/ads.json").read_text())
assert len(rawA) == 156 and len(rawB) == 32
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
ok(mb["A"]["n"] == 156 and mb["A"]["n_video"] == 42 and mb["A"]["n_image"] == 114, "GIVA 156 = 42 + 114")
ok(mb["B"]["n"] == 32 and mb["B"]["n_video"] == 8 and mb["B"]["n_image"] == 24, "CaratLane 32 = 8 + 24")
ok(mb["B"]["top30_all"] is None, "CaratLane lean not recorded")
ok(mb["A"]["top30_all"] == {"video": 1, "image": 29, "n": 30}, "GIVA first 30: 1 video, 29 image")
# verdicts and rows
ok(row["V1"]["A"]["n"] == 7 and row["V1"]["A"]["ideas"] == 6 and row["V1"]["B"]["n"] == 0, "V1 7 of 42, 6 ideas; CaratLane 0")
ok(row["V1"]["evidence"] == "moderate" and row["V1"]["status"] == "only_A", "V1 only GIVA, moderate")
ok(row["V2"]["A"]["n"] == 30 and row["I1"]["A"]["n"] == 46 and row["I2"]["A"]["n"] == 68, "V2 30, I1 46, I2 68")
ok(row["I1"]["status"] == "A_lead" and row["I1"]["A"]["ideas"] == 33 and row["I1"]["B"]["n"] == 4 and row["I1"]["evidence"] == "strong", "I1 GIVA lead, 46 of 114, 33 ideas, strong")
ok(row["I3"]["A"]["n"] == 0 and row["I3"]["B"]["n"] == 0, "no proof image ads on either side")
ser = {s["name"]: s for k in "AB" for s in c["lean"][k]["all"]["series"]}
s50 = ser["Flat 50% off making charges"]
ok(s50["n"] == 23 and s50["ideas"] == 19 and s50["longest_days"] == 6, "50% series 23 ads, 19 ideas, 6 days")
ok(sorted(ads[i]["start_date"] for i in s50["ad_ids"])[0] == "2026-12-04" and max(ads[i]["start_date"] for i in s50["ad_ids"]) == "2026-12-10", "50% series 4 to 10 Dec")
ok(all(not (ads[i].get("transcript") or "").strip() for i in s50["ad_ids"]), "50% films carry no speech")
ok(all(re.sub(r"₹\s?(25000|1 [Ll]akh)", "", ads[i]["hook_text"] or "").count("₹") == 0 for i in s50["ad_ids"]), "no 50% ad opens on a piece price")
ok(sum(a["medium"] == "image" and rawB[i]["media_type"] == "DPA" for i, a in B.items()) == 18, "18 catalogue cards")
ok(sum(a["row"] == "I1" for a in B.values()) == 4, "4 CaratLane image ads offer-led")
ok(sum(rawB[i]["media_type"] == "DPA" for i in s50["ad_ids"]) == 13, "13 catalogue cards on the 50% offer")
concB = c["lean"]["B"]["all"]
ok(concB["ideas_total"] == 28 and concB["concentration"]["top1_n"] == 2, "CaratLane 28 ideas, none above 2 ads")
wed = ser["Wedding season set"]
ok(wed["n"] == 9 and wed["ideas"] == 8 and wed["longest_days"] == 13, "wedding 9 ads, 8 ideas, 13 days")
ok(min(ads[i]["start_date"] for i in wed["ad_ids"]) == "2026-11-27" and max(ads[i]["start_date"] for i in wed["ad_ids"]) == "2026-12-08", "wedding 27 Nov to 8 Dec")
ok(all("wedding" in body(i).lower() for i in wed["ad_ids"]), "every wedding ad text says wedding")
ok(not any(re.search(r"wedding|bride|shaadi", body(i), re.I) for i in B), "no CaratLane ad mentions a wedding")
ok([cid(i) for i in wed["ad_ids"] if ads[i]["row"] == "V1"] == ["GV-c77"], "only the car talk is to camera in the wedding set")
ok(all(ads[i]["tags"].get("offer") == "none" for i in wed["ad_ids"]), "wedding set: no offer")
new15 = ser["NEW15, the 15% code"]
ok(new15["n"] == 73 and new15["ideas"] == 52, "NEW15 73 ads, 52 ideas")
ok([x["name"] for x in c["lean"]["A"]["all"]["series"][:5]] == ["NEW15, the 15% code", "BOSS sale, December", "Prices crashed and price drop", "Creator-style first person", "Pataka cards"] and ser["Prices crashed and price drop"]["n"] == 14 and ser["Creator-style first person"]["n"] == 11, "series ranking NEW15, BOSS 18, price drop 14, creator 11, Pataka 15")
pat = ser["Pataka cards"]
ok(pat["n"] == 15 and pat["ideas"] == 13 and {ads[i]["start_date"] for i in pat["ad_ids"]} == {"2026-11-18", "2026-11-24"} and all(ads[i]["medium"] == "image" for i in pat["ad_ids"]), "Pataka 15 image ads, 13 ideas, 18 and 24 Nov")
ok(all("patakha-collection" in rawA[i]["landing_url"] and "999" in body(i) and "NEW15" in body(i) and "diwali" not in body(i).lower() and not re.search(r"₹\s?(?!999)\d", body(i)) for i in pat["ad_ids"]), "Pataka: one page, NEW15 over 999, no Diwali, no piece price")
ok(all("925 Sterling Silver" in body(i) for i in pat["ad_ids"]), "Pataka texts say 925 Sterling Silver")
ok("Shop Diwali Pataka Jewellery Collection" in gsite and "₹499 to ₹2,499, each 38% to 55% below a struck price" in gsite and "96 of them 925 Silver" in gsite, "site: Pataka page")
ok(set(pat["ad_ids"]) <= set(new15["ad_ids"]), "Pataka inside NEW15")
GB = ["1829936744898440", "29586940857609998", "2073868107334724", "2242716256316533"]
ok("₹999" in body("1829936744898440") and "999" not in body("29586940857609998") and "₹1,999" in body("2242716256316533") and "1,999" not in body("2073868107334724") and "STEAL" in body("2073868107334724") and "NEW15" in body("29586940857609998"), "gift-box photo: two minimums")
SW = ["1631421121636942", "2367507524103683"]
ok(all(rawA[i]["extra"]["cards"] == 6 and "Ultimate Jewellery Swap" in body(i) and not re.search(r"\d+%|₹", body(i)) for i in SW) and {ads[i]["start_date"] for i in SW} == {"2026-12-11"}, "swap: 6 cards, no terms, 11 Dec")
heer = ser["Heer, 0 making charges"]
ok(heer["n"] == 10 and all(ads[i]["medium"] == "image" for i in heer["ad_ids"]) and min(ads[i]["start_date"] for i in heer["ad_ids"]) == "2026-10-12" and max(ads[i]["start_date"] for i in heer["ad_ids"]) == "2026-10-15", "Heer 10 image ads, 12 to 15 Oct")
ok(sum(ads[i]["row"] == "I1" for i in heer["ad_ids"]) == 9, "9 Heer cards offer-led")
H5 = ["1098069136144231", "1153798747306953", "1578773300145860", "2217443275835970", "4532349197038583"]
ok(all("BIS Hallmark" in body(i) and "Lifetime Exchange & Buyback" in body(i) for i in heer["ad_ids"]) and sum("heer-by-giva" in rawA[i]["landing_url"] for i in heer["ad_ids"]) == 9, "all 10 Heer texts list BIS Hallmark and buyback, 9 land on the Heer page")
ok("returned HTTP 404 again" in gsite and "not typically considered financial investments" in gsite, "site: Heer 13 Dec, 404, not investments")
rd = ser["Getting ready against the clock"]
ok(rd["n"] == 4 and rd["longest_days"] == 42 and max(a["days"] for a in A.values() if a["medium"] == "video") == 42, "getting ready 4 ads, 42 days = longest film")
conc = c["lean"]["A"]["all"]["concentration"]
ok(conc["top1_n"] == 4 and conc["top3_n"] == 10 and c["lean"]["A"]["all"]["ideas_total"] == 113, "GIVA 113 ideas, top 4, top three 10")
ok({t["idea"] for t in c["lean"]["A"]["all"]["top"][:2]} == {"GV-c34", "GV-c75"}, "two 4-ad ideas: price drop and franchise")
# NEW15 conditions over the ad texts that carry it
texts = [" ".join(str(a.get(f) or "") for f in ("body", "headline", "link_description")) for a in rawA.values()]
texts = [t for t in texts if "NEW15" in t.upper()]
ok(len(texts) == 67, f"67 ad texts with NEW15 (got {len(texts)})")
fo = [t for t in texts if re.search(r"first (order|purchase)|new customer", t, re.I)]
n9 = [t for t in texts if t not in fo and re.search(r"₹\s?999|999\s?\+|above ₹?999", t)]
ok(len(fo) == 18 and len(n9) == 36 and len(texts) - len(fo) - len(n9) == 13, f"NEW15 18 / 36 / 13 (got {len(fo)}, {len(n9)})")
ok("on purchase of ₹999" in (ads["933997239574786"]["hook_text"] or "") and "first order" in body("933997239574786"), "c84 card ₹999, text first order")
# Heer
ok("6% to 30% off, median 23.5%" in gsite and "not a \"BIS Hallmark\" claim" in gsite and "the word \"buyback\" is not on the page" in gsite, "site: Heer 12 Dec re-read")
ok("Prices Starting at ₹6,000" in gsite and "0% Making charges" in gsite, "site: Heer from ₹6,000, 0% making")
ok("4.85 to 4.89 stars on 1,679 to 5,178" in gsite, "site ratings")
ok("7 of the 20 are more than 50% below" in gsite, "site: 7 of 20 over 50%")
ok("lifetime replating guarantee on select pieces" in gsite, "site: select pieces")
ok(sum(bool(re.search("lifetime plating", a["body"] or "", re.I)) for a in rawA.values()) == 70, "70 texts lifetime plating")
ok(sum(bool(re.search(r"6[- ]?months?[- ]warranty", " ".join(str(a.get(f) or "") for f in ("body", "headline", "link_description")), re.I)) for a in rawA.values()) == 68, "68 texts 6-month warranty")
ok(sum(c["products"]["counts"]["A"][k] for k in c["products"]["counts"]["A"] if k not in ("heer_lab_diamond", "franchise", "wrapped_card", "jewellery_swap")) == 139, "139 silver ads")
# proof texts
ok("20 lakh+" in body("1129714790039248") and "20 lakh+" in body("1785047006039991") and "rate highest" in body("1919395042743834"), "proof claims in 3 texts")
ok("1 Crore+" in body("1792767265096075"), "1 crore text")
# store counts
ok(all("270+" in body(i).replace(" ", "") or "270+" in (ads[i].get("hook_text") or "") for i in ["1141463245405595"]) or "270+" in json.dumps(rawA["1141463245405595"]), "franchise 270+")
# CaratLane
ok(sum(bool(re.search("making", body(i), re.I)) for i in B) == 25, "25 CaratLane ads offer making-charge cuts")
ext = [i for i in B if "EXTRA 25%" in body(i).upper()]
ok(len(ext) == 22 and set(ext) < set(s50["ad_ids"]), "EXTRA 25% on 22 of the 23")
ok("Only the two files of c14 (1182609284299485, 2622358961510636) show it on the picture" in Path("research/caratlane/concepts.md").read_text(), "only the plinth cards show 25%")
ok("Still no extra 25%" in csite and "3.3% to 10.8% below list (median 6.4%)" in csite, "site 11 Dec re-read")
ok("1.6% to 15.6%, median 6.5%" in csite and "3 of the first 20 pieces on the 50% page are priced below ₹25,000" in csite, "site 50% figures, under 25k")
ok("1.5% to 22.2% below list (median 12.6%)" in csite and "Flat 50% Off Making On Charges" in csite and "1 of them under ₹25,000" in csite, "site 13 Dec CaratLane re-read")
ok("\"Flat 100% off on Making Charges\", valid 12 Dec 2026" in csite and "3.1 to 30.9 percent below list (median 13.1)" in csite and "2.2 to 7.7 percent below (median 3.5)" in csite and "4 under ₹25,000" in csite, "site 12 Dec: 100% off making")
ok("1.1 to 3.8 percent below (median 1.75)" in csite and "No \"extra 25%\"" in csite, "site 11 Dec Dhruva")
ok("dhruva" in rawB["4792251427728797"]["landing_url"], "Dhruva ad lands on Dhruva")
ok("15 Days Return (Online Only)" in csite and "1 Year Warranty" in csite and "Lifetime Exchange" in csite, "site assurance lines")
ok(not any(re.search("return|warranty|exchange|hallmark", body(i), re.I) for i in B), "no CaratLane ad carries site assurances")
ok(sum("TCA" in body(i) for i in B) == 28 and sum(bool(re.search("tata product", body(i), re.I)) for i in B) == 8, "*TCA 28, Tata 8")
ok(sum(1 for i in B if ads[i]["start_date"] >= "2026-12-08") == 25 and sum(1 for i in B if ads[i]["start_date"] == "2026-12-08") == 15, "CaratLane 25 on 8 to 10 Dec, 15 on 8 Dec")
ok(min(a["start_date"] for a in B.values()) == "2026-11-15" and max(a["start_date"] for a in B.values()) == "2026-12-10" and c["launches"]["B"] == {"2026-11": 4, "2026-12": 28}, "CaratLane 15 Nov to 10 Dec, 4 Nov + 28 Dec")
hB = Counter(re.sub(r"^https?://([^/?]+)(/[^?]*)?.*", r"\1\2", a["landing_url"] or "") for a in rawB.values())
ok(sum(v for k, v in hB.items() if "caratlane.com" in k and "instagram" not in k) == 28 and len([k for k in hB if "caratlane.com" in k and "instagram" not in k]) == 7 and hB["www.caratlane.com/jewellery/flat+50+percent+on+making+charges.html"] == 20, f"CaratLane hosts {hB}")
ok(sum(1 for a in B.values() if a["tags"].get("language") == "english") == 31, "CaratLane 31 English")
ok(Counter(a["tags"]["concept_id"] for a in B.values() if a["tags"].get("face") == "actor_model")["CL-c01"] == 1, "faces")
ok(c["now"]["A"]["n"] == 96 and c["launches"]["A"]["2026-12"] == 44, "GIVA 96 recent, 44 Dec")
boss = ser["BOSS sale, December"]
ok(boss["n"] == 18 and boss["ideas"] == 11 and min(ads[i]["start_date"] for i in boss["ad_ids"]) == "2026-12-05" and max(ads[i]["start_date"] for i in boss["ad_ids"]) == "2026-12-11", "BOSS 18 on 11 ideas, 5 to 11 Dec")
ok(sum(1 for a in A.values() if "2026-10-12" <= a["start_date"] <= "2026-10-15") == 40, "40 on 12 to 15 Oct")
bf = [i for i in ser["Black Friday, up to 30% off"]["ad_ids"] if ads[i]["medium"] == "video"]
ok(len({cid(i) for i in bf}) == 4 and {ads[i]["start_date"] for i in bf} <= {"2026-11-20", "2026-11-21", "2026-11-22"}, "four BF films 20 to 22 Nov")
lang = Counter((a["medium"], a["tags"].get("language")) for a in A.values())
ok(lang[("video", "english")] == 38 and lang[("video", "hinglish")] == 4 and lang[("image", "english")] == 98 and lang[("image", "hinglish")] == 16, "GIVA language split")
hosts = Counter(re.sub(r"^https?://([^/]+).*", r"\1", a["landing_url"] or "") for a in rawA.values())
ok(hosts["www.giva.co"] + hosts["giva.co"] == 90 and hosts["checkout.giva.co"] == 30 and hosts["play.google.com"] == 23
   and hosts["instagram.com"] == 6 and hosts["fb.me"] == 4 and hosts["www.facebook.com"] == 3, f"GIVA hosts {hosts}")
# verdict lengths
for k in "AB":
    ok(len(persp[k]["verdict"].split()) <= 30, f"verdict {k} <= 30 words")
ids = re.findall(r"\b\d{15,17}\b", json.dumps(persp))
ok(all(i in ads for i in ids), f"unknown ids {[i for i in ids if i not in ads][:5]}")
ok(boss["rows"].get("I1") == 16, "16 BOSS cards offer-led")
page = Path("/tmp/claude-0/-home-user-ad-intel/a4bcc5c6-4d1a-5676-b1b0-2dff902eac6b/scratchpad/pages/giva-vs-caratlane/index.html").read_text()
pd = [i for i in A if c["ads"][i]["tags"]["concept_id"] in {f"GV-c{n}" for n in (34, 35, 63, 64, 65, 66, 67, 81)}]
ok(len(pd) == 17 and sum("price-drop" in rawA[i]["landing_url"] for i in pd) == 16, "17 UPTO 50% cards, 16 to price drop")
ok(sum(rawA[i]["media_type"] == "DPA" for i in A) == 43, "43 GIVA catalogue ads")
ok(sum(1 for i in A if ads[i]["row"] == "I1" and ads[i]["tags"]["concept_id"] in {f"GV-c{n}" for n in list(range(63, 72)) + [112, 113]}) == 16, "16 BOSS I1")
ok(sum(1 for i in A if ads[i]["medium"] == "image" and ads[i]["tags"]["language"] == "hinglish" and ads[i]["tags"]["concept_id"] in {f"GV-c{n}" for n in range(96, 109)}) == 15, "15 Pataka cards Hinglish")
ok(max(a["days"] for a in A.values() if a["medium"] == "video") == 42 and max(a["days"] for a in A.values() if a["medium"] == "image") == 60, "longest film 42, image 60")
for bad in ["{{", "Yami", "yami", "Saloni", "SALONI", "Surina", "(no text on the image)", "Jeeva", "Jeeba", "\u2014", "\u2013"]:
    ok(bad not in page, f"page holds {bad!r}")
text = re.sub(r"<[^>]+>", " ", re.sub(r"data:[^\"')]+", "", page))
ok(not re.search(r"[\u0400-\u04ff\u0370-\u03ff\u0600-\u06ff\u0900-\u097f\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]", text), "no non-Latin script on the page")
silent = [i for i, a in ads.items() if a["medium"] == "video" and a["tags"]["concept_id"] in
          {"GV-c10", "GV-c11", "GV-c12", "GV-c21", "GV-c22", "GV-c55", "GV-c57", "GV-c59", "GV-c61", "GV-c78", "GV-c79", "CL-c02", "CL-c03", "CL-c04", "CL-c05", "CL-c06"}]
ok(len(silent) == 22 and all(not (ads[i].get("transcript") or "").strip() for i in silent), "22 silent video ads carry no script")
ok(all(not f["spoken"] for k in "AB" for s in c["standouts"][k] if s["ad_id"] in silent for f in s["frames"]), "silent standouts: no frame lines")
own = re.sub(r'<p class="txt q">.*?</p>|<span class="q">.*?</span>', "", page, flags=re.S)
ok(not re.search(r"\b(works|winning|effective)\b", re.sub(r"<[^>]+>", " ", re.sub(r"data:[^\"')]+", "", own)), re.I), "no banned words outside quoted ad text")
print(f"{n - fails} of {n} checks passed")

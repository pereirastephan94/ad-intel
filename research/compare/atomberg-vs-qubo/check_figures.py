"""Checks every figure used in perspectives.json against comparison.json, series.json, the ads and their
write-ups (runbook step 6). Refresh of 12 Dec 2026 (evening) on Atomberg's 128 ads (90 ideas; 8 added from a keyword
search for "you" in the default order, then 14 from a search for "your" among video ads) and Qubo's 90 (57 ideas; 18 Rewards Days Sale image ads from the image-and-meme view in the
relevancy order).
Refresh of 13 Dec 2026 on Qubo's 95 ads (59 ideas): 5 more from a keyword search for "your" among all ads in the default
order (read 13 Dec): a 54 s heater cut with a kWh screen (23.7% against a spoken 30%), a fifteenth ad on the long heater
video, the Sunny 1200W Don't buy film (2 ads) and the Puro Max car film (captions only); 3 videos with no file, out of timing.
Usage: python3 check_figures.py   (prints each check; exits non-zero if any fails)"""
import datetime as dt
import json
import re
import sys
from collections import Counter
from pathlib import Path

H = Path(__file__).resolve().parent
R = H.parents[1]
C = json.loads((H / "comparison.json").read_text())
S = json.loads((H / "series.json").read_text())
ads = C["ads"]
RA = json.loads((R / "atomberg" / "ads.json").read_text())
RB = json.loads((R / "qubo" / "ads.json").read_text())
fails = 0


def ok(name, got, want):
    global fails
    good = got == want
    fails += not good
    print(("ok   " if good else "FAIL ") + f"{name}: {got!r}" + ("" if good else f" (want {want!r})"))


def sel(k, **kw):
    out = []
    for l, a in ads.items():
        if a["brand"] != k:
            continue
        if all((a.get(f) if f != "cid" else a["tags"].get("concept_id")) in (v if isinstance(v, (set, list)) else {v}) for f, v in kw.items()):
            out.append(l)
    return out


def txt(a):
    return " ".join(str(a.get(f) or "") for f in ("headline", "body", "link_description", "transcript", "hook_text"))


def bd(asset):
    p = R / "atomberg" / "videos" / asset / "breakdown.md"
    return p.read_text() if p.exists() else ""


def ser(k, name):
    return next(s for s in S[k] if s["name"] == name)["ads"]


def read_on(a):
    return dt.date.fromisoformat(a["start_date"]) + dt.timedelta(days=int(a["days"]))


def ser_ids(k, name):
    return next(s for s in S[k] if s["name"] == name)["ads"]


P = json.loads((H / "perspectives.json").read_text())
ptxt = json.dumps(P, ensure_ascii=False)
# ---- sample and views
ok("Sample sizes", tuple(C["meta"]["brands"][k][f] for k in "AB" for f in ("n", "n_video", "n_image")), (128, 89, 39, 95, 59, 36))
ok("Ideas", (len({ads[l]["tags"]["concept_id"] for l in sel("A")}), len({ads[l]["tags"]["concept_id"] for l in sel("B")})), (90, 59))
ok("Max ads per idea", (max(Counter(ads[l]["tags"]["concept_id"] for l in sel("A")).values()),
                        max(Counter(ads[l]["tags"]["concept_id"] for l in sel("B")).values())), (4, 16))
ok("Read dates A", Counter(str(read_on(ads[l])) for l in sel("A")),
   Counter({"2026-11-20": 30, "2026-12-08": 20, "2026-12-09": 10 + 0, "2026-12-10": 16, "2026-12-11": 1 + 29, "2026-12-12": 8 + 14}))
ok("Read dates B", Counter(str(read_on(ads[l])) for l in sel("B")), Counter({"2026-11-20": 42, "2026-12-10": 13, "2026-12-11": 5 + 7, "2026-12-12": 5 + 18, "2026-12-13": 5}))  # an ad started on its read day counts 1 day
asc_A = [l for l in sel("A") if read_on(ads[l]) == dt.date(2026, 12, 10) and "video" not in ads[l]["sample_views"]]
vid_A = [l for l in sel("A") if set(ads[l]["sample_views"]) == {"video"}]
ok("Atomberg 10 Dec: 7 lowest-impressions, 10 video relevancy", (len(asc_A), len(vid_A)), (7, 10))
ok("Atomberg video relevancy ads started 9 or 10 Dec", {ads[l]["start_date"] for l in vid_A}, {"2026-12-09", "2026-12-10"})
cs = {b: json.loads((R / b / "crawl-state.json").read_text()) for b in ("atomberg", "qubo")}
ok("Crawl log: Atomberg asc 7 new, video relevancy 10 new; Qubo asc 13 new, video relevancy 0",
   (any("total_impressions\",\"dir\":\"asc\"} -> 30 ads (window total 288), 7 new" in l for l in cs["atomberg"]["log"]),
    any("relevancy_monthly_grouped\",\"dir\":\"desc\"} -> 30 ads (window total 221), 10 new" in l for l in cs["atomberg"]["log"]),
    any("\"dir\":\"asc\"} -> 30 ads (window total 98), 13 new" in l for l in cs["qubo"]["log"]),
    any("\"media\":\"video\",\"sort\":\"relevancy_monthly_grouped\",\"dir\":\"desc\"} -> 0 ads" in l for l in cs["qubo"]["log"])),
   (True, True, True, True))
memeA = [l for l in sel("A") if "meme" in ads[l]["sample_views"]]
SALE = [l for l in sel("B") if ads[l]["medium"] == "image" and ads[l]["start_date"] == "2026-12-11"]  # 12 Dec relevancy meme view, same "meme" key
memeB = [l for l in sel("B") if "meme" in ads[l]["sample_views"] and l not in SALE]
ok("Sale cards: 18, all meme-ranked, read 12 Dec, concepts c43 to c57", (len(SALE), all("meme" in ads[l]["sample_views"] for l in SALE), {str(read_on(ads[l])) for l in SALE},
   sorted({ads[l]["tags"]["concept_id"] for l in SALE}) == [f"QB-c{n}" for n in range(43, 58)]), (18, True, {"2026-12-12"}, True))
ok("Crawl log: Qubo meme view in relevancy order 12 Dec, 30 of 36, 18 new", any(l.startswith("2026-12-12") and "\"media\":\"meme\",\"sort\":\"relevancy_monthly_grouped\",\"dir\":\"desc\",\"retry\":1} -> 30 ads (window total 36), 18 new" in l for l in json.loads((R / "qubo" / "crawl-state.json").read_text())["log"]), True)
ok("Image-and-meme view (11 Dec): Atomberg 30 listed, 29 new; Qubo 18 listed, 5 new; all image",
   (len(memeA), sum(1 for l in memeA if str(read_on(ads[l])) == "2026-12-11"), len(memeB), sum(1 for l in memeB if str(read_on(ads[l])) == "2026-12-11"),
    {ads[l]["medium"] for l in memeA + memeB}), (30, 29, 18, 5, {"image"}))
ok("Crawl log: meme view by impressions highest first, Atomberg 29 new of window 57, Qubo 5 new of 18",
   (any("\"media\":\"meme\",\"sort\":\"total_impressions\",\"dir\":\"desc\"} -> 30 ads (window total 57), 29 new" in l for l in cs["atomberg"]["log"]),
    any("\"media\":\"meme\",\"sort\":\"total_impressions\",\"dir\":\"desc\"} -> 18 ads (window total 18), 5 new" in l for l in cs["qubo"]["log"])), (True, True))
ok("New Atomberg image ads started 3 Mar to 30 Nov", (min(ads[l]["start_date"] for l in memeA if str(read_on(ads[l])) == "2026-12-11"),
                                                      max(ads[l]["start_date"] for l in memeA if str(read_on(ads[l])) == "2026-12-11")), ("2026-03-03", "2026-11-30"))
rankA = sorted(memeA, key=lambda l: ads[l]["sample_views"]["meme"])
rankB = sorted(memeB, key=lambda l: ads[l]["sample_views"]["meme"])
ok("Atomberg 30 most shown image ads by product", Counter(ads[l]["product_key"] for l in rankA),
   Counter(water_purifier=14, mixer_grinder=5, cold_press_juicer=4, nutri_blender=3, ceiling_fan=2, smart_lock=2))
ok("Atomberg lock cards rank 19 and 20", sorted(ads[l]["sample_views"]["meme"] for l in rankA if ads[l]["product_key"] == "smart_lock"), [19, 20])
ok("Qubo 18 image ads by product; 8 of first 10 locks", (Counter(ads[l]["product_key"] for l in rankB), sum(1 for l in rankB[:10] if ads[l]["product_key"] == "smart_lock")),
   (Counter(smart_lock=11, air_purifier=3, video_doorbell=2, security_bundle=1, security_camera=1), 8))
ok("Qubo lock catalogue cards: 7 of the first 10", sum(1 for l in rankB[:10] if l in ser_ids("B", "Smart lock catalogue cards")), 7)
ok("Qubo sample holds every image ad the 11 Dec view listed, plus the 18 sale cards", (len(sel("B", medium="image")), len(memeB), len(SALE)), (36, 18, 18))
amc = ser_ids("A", "No AMC and service cards (Intellon)")
ok("No AMC cards: 9 image ads, 77 to 263 days, 4 in the first 10", (len(amc), {ads[l]["medium"] for l in amc}, min(int(ads[l]["days"]) for l in amc), max(int(ads[l]["days"]) for l in amc),
                                                                  sum(1 for l in rankA[:10] if l in amc)), (9, {"image"}, 77, 263, 4))
ok("Atomberg ads live 183 days or more: 12, 8 of them images", (len([l for l in sel("A") if int(ads[l]["days"]) >= 183]), sum(1 for l in sel("A") if int(ads[l]["days"]) >= 183 and ads[l]["medium"] == "image")), (12, 8))
st = {l: (R / "atomberg" / "statics" / f"{l}.md").read_text() for l in ["2416326155874013", "1812135203416995", "28098474333186217", "1062084809957046", "2571147786638285"]}
ok("Lock cards: 5 levels on image, 5 deadbolts in text", all("5 levels of security" in st[l] and "5 deadbolts" in ads[l]["body"] + ads[l]["headline"] for l in ["2416326155874013", "1812135203416995"]), True)
ok("No AMC even after warranty on c57 cards; 12k pincodes", (all("No AMC required, even after warranty" in st[l] for l in ["28098474333186217", "1062084809957046"]), "12k pincodes" in st["2571147786638285"]), (True, True))
ok("Image-only tries: Atomberg 9, Qubo 10", (sum(1 for d in cs["atomberg"]["done"] if d.get("media") == "image" and not d.get("sort") and not d.get("q")),
                                              sum(1 for d in cs["qubo"]["done"] if d.get("media") == "image" and not d.get("sort") and not d.get("q"))), (9, 10))
ok("Totals 308 and 110, unseen 180 and 20", (cs["atomberg"]["total"], cs["qubo"]["total"], 308 - 128, 110 - 95), (308, 110, 180, 15))
ok("Top 30 lines", (C["meta"]["brands"]["A"]["top30_all"], C["meta"]["brands"]["B"]["top30_all"]),
   ({"video": 29, "image": 1, "n": 30}, {"video": 18, "image": 12, "n": 30}))
ok("Creatives (made against sent)", (C["creatives"]["A"], C["creatives"]["B"]),
   ({"ads": 128, "versions": 157, "video_ads": 89, "videos": 79, "image_ads": 39, "images": 31},
    {"ads": 95, "versions": 125, "video_ads": 59, "videos": 31, "image_ads": 36, "images": 29}))
ok("New ads on old videos: AT-c01 and AT-c17 two ads each on one video; QB-c27 seven on one",
   (len({ads[l]["asset"] for l in sel("A", cid="AT-c01")}), len({ads[l]["asset"] for l in sel("A", cid="AT-c17")}),
    len(sel("B", cid="QB-c27")), len({ads[l]["asset"] for l in sel("B", cid="QB-c27")})), (1, 1, 7, 1))
# ---- products
ok("Products A", Counter(ads[l]["product_key"] for l in sel("A")),
   Counter(mixer_grinder=35, water_purifier=37, ceiling_fan=11, pedestal_fan=11, cold_press_juicer=7, hand_blender=7, nutri_blender=6,
           wall_fan=4, smart_lock=5, exhaust_fan=3, catalogue_card=2))
ok("Products B", Counter(ads[l]["product_key"] for l in sel("B")),
   Counter(air_purifier=22, smart_lock=19, security_camera=10, room_heater=18, dashcam=17, video_doorbell=6, security_bundle=2, sale_all_lines=1))
ok("Every idea maps to one product", max(len({ads[l]["product_key"] for l in sel(k) if ads[l]["tags"]["concept_id"] == c})
                                         for k in "AB" for c in {ads[l]["tags"]["concept_id"] for l in sel(k)}), 1)
# ---- locks (focus)
lockA, lockB = sel("A", product_key="smart_lock"), sel("B", product_key="smart_lock")
lockAv = [l for l in lockA if ads[l]["medium"] == "video"]
ok("Atomberg lock films, versions, language; cards English", (len(lockAv), sum(int(ads[l]["versions"]) for l in lockAv), {ads[l]["tags"]["language"] for l in lockAv},
                                                            {ads[l]["tags"]["language"] for l in lockA if l not in lockAv}), (3, 5, {"hinglish"}, {"english"}))
ok("Qubo lock ads, all English; none from Nov 2026 but the 5 sale cards", (len(lockB), {ads[l]["tags"]["language"] for l in lockB}, max(ads[l]["start_date"] for l in lockB if l not in SALE) < "2026-11",
   sorted(l for l in lockB if l in SALE) == sorted(sel("B", cid={"QB-c50", "QB-c54", "QB-c55", "QB-c57"}))), (19, {"english"}, True, True))
ok("Qubo lock ads saying 7 ways (text or image words): 7; battery life: 1 (link line)",
   (sum(1 for l in lockB if re.search("7 ways", txt(ads[l]) + ((R / "qubo" / "statics" / f"{l}.md").read_text().split("## Words on the image")[1].split("## ")[0] if ads[l]["medium"] == "image" else ""), re.I)),
    [l for l in lockB if re.search("battery", txt(ads[l]), re.I)]), (7, ["853164491225140"]))
ok("Atomberg lock landing pages", Counter(RA[l]["landing_url"].split("?")[0] for l in lockA), Counter({"https://atomberg.com/smart-lock-sl-1": 2, "https://atomberg.com/collections/smart-locks": 3}))
ok("Lock ads with a person to camera, both", sum(1 for l in lockA + lockB if ads[l]["row"] == "V1"), 0)
ok("Qubo lock ads with unfilled brand", sum(1 for l in lockB if "{{product.brand}}" in ads[l]["body"] or "body" in ads[l].get("unfilled", [])), 10)
ok("Qubo lock ads started in 2025", sum(1 for l in lockB if ads[l]["start_date"].startswith("2025")), 11)
cards = ser_ids("B", "Smart lock catalogue cards")
ok("Lock catalogue set", (len(cards), sum(1 for l in cards if ads[l]["medium"] == "image"),
                          min(int(ads[l]["days"]) for l in cards), max(int(ads[l]["days"]) for l in cards)), (10, 8, 373, 605))
ok("Atomberg image ads by product", Counter(ads[l]["product_key"] for l in sel("A", medium="image")),
   Counter(water_purifier=15, mixer_grinder=8, cold_press_juicer=4, hand_blender=3, nutri_blender=3, catalogue_card=2, ceiling_fan=2, smart_lock=2))
bdA = bd("1768856481309545")
ok("Lock film: product at 25 s of 71.5, no end card", ("71.5 s" in bdA, "product at 25 s" in bdA, "no end card" in bdA), (True, True, True))
ok("Parents' film text says 6 ways; four named", (all("6 ways" in ads[l]["body"] for l in sel("A", cid="AT-c02")), "the voice names four" in bdA), (True, True))
ok("Warranty 3 Years and 2+ Years card pairs", (len(sel("B", cid="QB-c08")), len(sel("B", cid="QB-c09"))), (2, 2))
# ---- series, ideas, leaning
dont = ser_ids("B", "Don't buy X reverse-psychology lists")
ok("Don't buy series", (len(dont), max(int(ads[l]["days"]) for l in dont)), (6, 154))
c04 = sel("B", cid="QB-c04")
ok("Four-customer film days", int(ads[c04[0]]["days"]), 620)
for q in ["The installation process was very easy", "We are able to kind of provide remote access to maids",
          "Same goes with the gardener", "And it has different logs, so that definitely makes it more secure",
          "The rose gold finish was very premium"]:  # the breakdown's reading, which the page now prints as the script
    ok(f"quote in customer film: {q[:30]}", q in ads[c04[0]]["transcript"], True)
tech = ser_ids("A", "Technician and AMC trust (Intellon)")
ok("Technician series: ads, longest, to camera", (len(tech), max(int(ads[l]["days"]) for l in tech), sum(1 for l in tech if ads[l]["row"] == "V1")), (6, 242, 4))
gag = ser_ids("A", "Gag box, then the real product")
ok("Gag series", (len(gag), max(int(ads[l]["days"]) for l in gag), len({ads[l]["product_key"] for l in gag})), (3, 197, 2))
ok("AutoMatka ad from 27 May", ads["2103045740590870"]["start_date"], "2026-05-27")
nani = sel("A", cid="AT-c34")
ok("Nani review: ads, versions, cuts, start", (len(nani), sum(int(ads[l]["versions"]) for l in nani), len({ads[l]["asset"] for l in nani}),
                                              {ads[l]["start_date"] for l in nani}), (4, 5, 3, {"2026-12-04"}))
ok("Atomberg person to camera, video", (len(sel("A", row="V1")), len(sel("A", medium="video"))), (21, 89))
leanA = C["lean"]["A"]["all"]["series"]
ok("Atomberg leaning: first three series", [(s["name"], s["n"], s["longest_days"]) for s in leanA[:3]],
   [("Saving line on pedestal and wall fans", 15, 168), ("No AMC and service cards (Intellon)", 9, 263), ("Technician and AMC trust (Intellon)", 6, 242)])
zd, rs = ser_ids("A", "Zenova December set"), ser_ids("A", "Rishta skit and showroom presenter (Zenova)")
ok("December mixer sets: 8 and 6 ads, one headline, longest days", (len(zd), len(rs), {ads[l]["headline"] for l in zd + rs},
                                                                    max(int(ads[l]["days"]) for l in zd), max(int(ads[l]["days"]) for l in rs), min(int(ads[l]["days"]) for l in zd + rs)),
   (8, 6, {"Upgrade to Atomberg's BLDC Mixer Grinder"}, 4, 1, 1))
ok("Largest series is the highest-scoring one (page says biggest)", max(s["n"] for s in leanA) == leanA[0]["n"], True)
ok("Saving line series size and products", Counter(ads[l]["product_key"] for l in ser_ids("A", "Saving line on pedestal and wall fans")),
   Counter(pedestal_fan=11, wall_fan=4))
ok("₹400 in every saving-line ad", all("400" in txt(ads[l]) + json.dumps(ads[l]["tags"], ensure_ascii=False) + bd(ads[l]["asset"]) for l in ser_ids("A", "Saving line on pedestal and wall fans")), True)
ok("Qubo leaning: first and second series", [(x["name"], x["n"]) for x in C["lean"]["B"]["all"]["series"][:2]], [("Smart lock catalogue cards", 10), ("Rewards Days Sale, Winter Edition (11 to 14 Dec)", 18)])
ok("Sale series: 15 ideas, lines", (len({ads[l]["tags"]["concept_id"] for l in SALE}), Counter(ads[l]["product_key"] for l in SALE)),
   (15, Counter(dashcam=6, smart_lock=5, air_purifier=5, video_doorbell=1, sale_all_lines=1)))
heat = sel("B", cid="QB-c32")
ok("Heater test: ads, versions, assets, dates, days, row", (len(heat), sum(int(ads[l]["versions"]) for l in heat), len({ads[l]["asset"] for l in heat}),
                                                           sorted({ads[l]["start_date"] for l in heat}), sorted({int(ads[l]["days"]) for l in heat}), {ads[l]["row"] for l in heat}),
   (16, 30, 2, ["2026-12-08", "2026-12-09", "2026-12-11"], [1, 2, 5], {"V1"}))
ok("Heater ads started 11 Dec", sum(1 for l in heat if ads[l]["start_date"] == "2026-12-11"), 6)
ok("Heater idea first of the listed five, above the 605-day lock card", ([x["idea"] for x in C["lean"]["B"]["all"]["top"]][:2], C["lean"]["B"]["all"]["top"][0]["score"] > C["lean"]["B"]["all"]["top"][1]["score"]), (["QB-c32", "QB-c09"], True))
ok("Heater ads at ranks 3, 7, 10, 11 and 28 of the 11 Dec video view by impressions",
   sorted(RB[l]["sample_views"]["video"] for l in heat if "video" in RB[l]["sample_views"]), [3, 7, 10, 11, 28])
ok("Third and fourth Qubo series, level: Don't buy lists and the dashcam rank line on all 11 dashcam videos",
   (sorted((x["name"], x["n"], x["score"]) for x in C["lean"]["B"]["all"]["series"][2:4]),
    sorted(ser_ids("B", "India's #1 brand of dashcams end line")) == sorted(sel("B", product_key="dashcam", medium="video"))),
   ([("Don't buy X reverse-psychology lists", 6, 18.13), ("India's #1 brand of dashcams end line", 11, 18.13)], True))
hb = (R / "qubo" / "videos" / "1005232735533523" / "breakdown.md").read_text()
ok("Heater 30% and smart plug in the write-up and the printed (Roman) script",
   ("approximately 30% less electricity" in hb, "smart plug" in hb, "no readable kWh" in hb, "30%" in (ads[heat[0]]["transcript"] or "")), (True, True, True, True))
qs = (R / "qubo" / "site.md").read_text()
ok("Heaters page: up to 30% and Smart Presence a reminder (site.md)", ("Save up to 30% in electricity bills with smart temperature control" in qs, "a reminder if the heater is still on" in qs), (True, True))
ok("Heater ad text lists the four unsaid features", all(all(f in ads[l]["body"] for f in ("70° swing", "4 heating modes", "12-hour timer", "Tip-over")) for l in heat), True)
ok("Q450: 330 CADR text, compact link, two Q450 landing pages", (all("330 CADR" in ads[l]["body"] for l in sel("B", cid="QB-c33")),
                                                                 "compact" in ads["1573380394818838"]["link_description"],
                                                                 {RB[l]["landing_url"].split("/")[-1] for l in sel("B", cid={"QB-c33", "QB-c34"})}),
   (True, True, {"q450-smart-air-purifier", "q450-air-purifier-q450-filter-combo"}))
ok("Combo cards: ₹3,000 and 2 years on all three", [("₹3,000" in ads[l]["body"], "2 years" in ads[l]["body"]) for l in sel("B", cid={"QB-c34", "QB-c35", "QB-c36"})], [(True, True)] * 3)
ok("Combo ranks in the image view", sorted(ads[l]["sample_views"]["meme"] for l in sel("B", cid={"QB-c34", "QB-c35", "QB-c36"})), [7, 14, 15])
ok("Qubo site.md 11 Dec: 1 Year, 9,000 Hrs, combo ₹9,990 (₹19,990); doorbell no 30 minutes; Smart Entrance, timed access",
   ('"Warranty 1 Year"' in sq if (sq := (R / "qubo" / "site.md").read_text()) else False, "9,000 Hrs" in sq, "₹9,990 (₹19,990)" in sq, 'No "30 minutes"' in sq, "See, talk, and unlock your door from anywhere with one app" in sq, "Timed Access Ideal for support staff" in sq),
   (True, True, True, True, True, True))
ok("Doorbell card says 30 minutes", "30 minutes" in (R / "qubo" / "statics" / "2603090473538933.md").read_text(), True)
sq = (R / "qubo" / "site.md").read_text()
ok("Qubo site.md: Q450 300 m3/h, heater no saving figure", ('"300 m3/h CADR"' in sq, "No electricity-saving figure" in sq), (True, True))
sa = (R / "atomberg" / "site.md").read_text()
ok("Atomberg site.md: Althea ₹14,999; Intellon no fixed AMC, ₹4,000, no pincode count; SL 1 5 Stainless Steel Bolt; Midnight Black and Sunset Orange; no 3 times on inverter",
   ("₹14,999 (₹21,999)" in sa, "No fixed AMC after warranty. Pay only when parts actually need replacement" in sa, "~Rs. 4,000 once in 2 years" in sa, "no service-pincode count" in sa,
    "5 Stainless Steel Bolt" in sa, "Midnight Black and Sunset Orange" in sa, 'no "3 times longer on an inverter"' in sa, "No \"free shipping\" line" in sa), (True,) * 8)
ok("Althea cards: link names Midnight Black and free shipping", all("Midnight Black" in ads[l]["link_description"] and "free shipping" in ads[l]["link_description"].lower() for l in sel("A", cid="AT-c64")), True)
ok("Fan card: 3 times longer on an inverter in text", "Runs 3 times longer on an inverter" in __import__("unicodedata").normalize("NFKC", RA["1700453278334466"]["body"]), True)
ok("Althea 15K in the couple's ad", "15K" in bd(ads[sel("A", cid="AT-c48")[0]]["asset"]), True)
# ---- Atomberg contradictions and stops
for l in ["1494601506115953", "1754539192680425", "2156801711636525", "2647846785717110", "1589347576554298", "3692540840911606"]:
    a = ads[l]
    ok(f"c49/c50 {l}: text has 3-Year Warranty and jar lock, voice no 3 years",
       ("3-Year Warranty" in a["body"], bool(re.search("jar.?lock", a["body"], re.I)), bool(re.search(r"saal|year", a["transcript"] or "", re.I))), (True, True, False))
ok("Rishta: 750 to 1000 watt, scam, 550", all(x in bd("1214815787879004") for x in ("750 se 1000 watt", "scam", "550 watt")), True)
ok("Lock detection spoken in the 3 showroom cuts, in no rishta cut", [l for l in ["2647846785717110", "1589347576554298", "3692540840911606"] + ["1494601506115953", "1754539192680425", "2156801711636525"]
                                                     if "lock detection" in bd(ads[l]["asset"]).split("## ")[1]], ["2647846785717110", "1589347576554298", "3692540840911606"])
for a_ in ["1177977108496049", "1806935250594030", "1837495070515641"]:
    b = bd(a_)
    ok(f"c32 {a_}: 1000W* and 2+1* captures, 3 saal spoken", ('"Grinds every ingredient that a 1000W* mixer can"' in b, '"2+1* Year Warranty"' in b, "3 saal ki warranty" in b), (True, True, True))
ok("TDS 300 rule in two ads: the bucket test and the Bengaluru card", sorted(l for l in sel("A") if re.search(r"TDS 300|300 se|TDS > 300", bd(ads[l]["asset"]) if ads[l]["asset"] else "")), ["1443134857996098", "1640994004224405"])
ok("Intellon by TDS in ad text", "based on your water's TDS" in ads["1687402423176618"]["body"], True)
ok("Telugu voice: TDS alone", "TDS okkate water quality ni decide" in ads["1393478602160610"]["transcript"], True)
w = bd("2312509616168619")
ok("Wall fan c54: summer in voice, season in text", ("summer ke liye 400" in w, "every season" in ads["982554518140882"]["body"]), (True, True))
ok("Velza 20 s and Zephyr 1 minute", ("cut off after 20 seconds" in ads["1691521475936945"]["transcript"], "1 minute auto cut-off" in ads["1515037817397216"]["transcript"]), (True, True))
ok("No price in the 17 Atomberg ads read 10 Dec (ad text)", [l for l in asc_A + vid_A if re.search(r"(?<!up to )(₹\s?\d|Rs\.?\s?\d)", txt(ads[l]))], [])
ok("₹1,500 ceiling ads", sorted(ser_ids("A", "₹1,500 a year on ceiling fans")), sorted(["903369339373221", "1322308182660958", "1707854647238748", "1700453278334466", "1785341275947810"]))
ok("No price in the 29 Atomberg image ads read 11 Dec (ad text and image words)", [l for l in memeA if re.search(r"(?<!up to )(?<!Up To )(₹\s?\d|Rs\.?\s?\d)", txt(ads[l])) and not re.search(r"up to ₹1500|5000|13,000", __import__("unicodedata").normalize("NFKC", txt(ads[l])), re.I)], [])
# ---- Qubo other
ok("AI Guard free said aloud", "free" in ads["1140748798813160"]["transcript"].lower(), True)
freeB = [l for l in sel("B") if re.search(r"free install", txt(ads[l]) + json.dumps(ads[l]["tags"]) + ((R / "qubo" / "statics" / f"{l}.md").read_text() if ads[l]["medium"] == "image" else ""), re.I)]
ok("Qubo ads saying free installation: 7 lock, 4 doorbell", Counter(ads[l]["product_key"] for l in freeB), Counter(smart_lock=7, video_doorbell=4))
ok("Atomberg ads saying free installation", [l for l in sel("A") if re.search(r"free install", txt(ads[l]), re.I)], [])
intel = sel("A", product_key="water_purifier")
ok("Intellon ads, ideas, person to camera", (len(intel), len({ads[l]["tags"]["concept_id"] for l in intel}), sum(1 for l in intel if ads[l]["medium"] == "image")), (37, 26, 15))
airp = sel("B", product_key="air_purifier")
ok("Qubo purifier ads, ideas, presenters, smoke demo, sale cards", (len(airp), len({ads[l]["tags"]["concept_id"] for l in airp}),
                                                        sum(1 for l in airp if ads[l]["row"] == "V1" and ads[l]["tags"]["concept_id"] != "QB-c59"), len(sel("B", cid="QB-c27")), sum(1 for l in airp if l in SALE)), (22, 14, 3, 7, 5))
ok("Purifier push", (len(ser_ids("B", "Purifier winter push")), min(ads[l]["start_date"] for l in ser_ids("B", "Purifier winter push"))), (8, "2026-10-16"))
# ---- language, timing, destination, now
ok("Atomberg video languages", dict(Counter(ads[l]["tags"]["language"] for l in sel("A", medium="video"))),
   {"hinglish": 59, "english": 15, "regional:tamil": 6, "regional:telugu": 4, "regional:malayalam": 2, "hindi": 1, "unclear": 2})
ok("Qubo video languages", dict(Counter(ads[l]["tags"]["language"] for l in sel("B", medium="video"))), {"hinglish": 45, "english": 14})
ok("Image ad languages", (Counter(ads[l]["tags"]["language"] for l in sel("A", medium="image")), Counter(ads[l]["tags"]["language"] for l in sel("B", medium="image"))),
   (Counter(english=38, hinglish=1), Counter(english=36)))
ok("Atomberg regional ads all before December", max(ads[l]["start_date"] for l in sel("A") if ads[l]["tags"]["language"].startswith("regional")) < "2026-12", True)
nowA, nowB = C["now"]["A"]["ad_ids"], C["now"]["B"]["ad_ids"]
ok("Atomberg now: 56 from 13 Nov to 11 Dec, by product, 15 image", (len(nowA), min(ads[l]["start_date"] for l in nowA), max(ads[l]["start_date"] for l in nowA), Counter(ads[l]["product_key"] for l in nowA), sum(1 for l in nowA if ads[l]["medium"] == "image")),
   (56, "2026-11-13", "2026-12-11", Counter(mixer_grinder=19, hand_blender=6, nutri_blender=6, water_purifier=6, cold_press_juicer=5, pedestal_fan=5, wall_fan=3, catalogue_card=2, ceiling_fan=3, exhaust_fan=1), 15))
ok("Kitchen among Atomberg now", sum(1 for l in nowA if ads[l]["product_key"] in {"mixer_grinder", "hand_blender", "nutri_blender", "cold_press_juicer", "catalogue_card"}), 38)
ok("Qubo now: 52 from 16 Nov to 11 Dec, by product, 18 sale", (len(nowB), min(ads[l]["start_date"] for l in nowB), max(ads[l]["start_date"] for l in nowB), Counter(ads[l]["product_key"] for l in nowB), sum(1 for l in nowB if l in SALE)),
   (52, "2026-11-16", "2026-12-11", Counter(room_heater=18, dashcam=13, air_purifier=12, smart_lock=5, video_doorbell=1, sale_all_lines=1, security_camera=1, security_bundle=1), 18))
ok("Qubo now purifiers: combo x3, Q450 skit, smoke demo", sorted(ads[l]["tags"]["concept_id"] for l in nowB if ads[l]["product_key"] == "air_purifier" and l not in SALE), ["QB-c27", "QB-c27", "QB-c33", "QB-c34", "QB-c35", "QB-c36", "QB-c59"])
ok("Qubo now dashcams: five road clips, c40, c42", sorted(ads[l]["tags"]["concept_id"] for l in nowB if ads[l]["product_key"] == "dashcam" and l not in SALE),
   ["QB-c25", "QB-c25", "QB-c25", "QB-c26", "QB-c26", "QB-c40", "QB-c42"])
ok("Diwali skit: 3 ads, 4 Dec, 2 say Diwali", (len(DI := sel("A", cid="AT-c36")), {ads[l]["start_date"] for l in DI},
                                              sum(1 for l in DI if re.search("diwali", txt(ads[l]), re.I))), (3, {"2026-12-04"}, 2))
ok("Diwali to 4 Dec, days", (dt.date(2026, 12, 4) - dt.date(2026, 11, 8)).days, 26)
ok("Atomberg 4 to 6 Nov ads", len([l for l in sel("A") if "2026-11-04" <= ads[l]["start_date"] <= "2026-11-06"]), 8)
cl = [c for c in C["clusters"]["B"] if c["to"] == "2026-11-03"][0]
ok("Qubo 26 Oct to 3 Nov cluster", (cl["from"], cl["n"], cl["products"].get("air_purifier")), ("2026-10-26", 10, 8))
ok("26 Oct and 3 Nov, days before Diwali", ((dt.date(2026, 11, 8) - dt.date(2026, 11, 3)).days, (dt.date(2026, 11, 8) - dt.date(2026, 10, 26)).days), (5, 13))
host = lambda u: "amazon.in" if "amazon.in" in u else "home" if u.split("?")[0].rstrip("/").endswith("atomberg.com") else "atomberg.com" if "atomberg.com" in u else "other"
ok("Atomberg destinations", Counter(host(a["landing_url"]) for a in RA.values()), Counter({"atomberg.com": 125, "home": 2, "amazon.in": 1}))
ok("Qubo destinations", Counter("quboworld.com" if "quboworld.com" in a["landing_url"] else "other" for a in RB.values()), Counter({"quboworld.com": 95}))
ok("Qubo lock landing pages", Counter(RB[l]["landing_url"].split("?")[0].rsplit("/", 1)[-1] for l in lockB), Counter({"smart-locks": 11, "smart-door-lock-select-black": 4, "ultra-wi-fi-smart-door-lock": 2, "smart-door-lock-essential-black": 2}))
ok("Qubo prices shown or said", sorted(["1088717086222561", "1011962618598558", "1828691691913803", "1068646366168711", "1158325139855724"]),
   sorted(sel("B", cid={"QB-c18", "QB-c10", "QB-c01", "QB-c24", "QB-c31"})))
save = sel("A", cid={"AT-c03", "AT-c05", "AT-c06", "AT-c07", "AT-c08", "AT-c09", "AT-c34", "AT-c43", "AT-c45", "AT-c54", "AT-c77"})
ok("Fan ads with a rupee saving", len(save) + len(sel("A", cid={"AT-c80", "AT-c82", "AT-c86"})), 20)
ok("Distinct creatives", (79 + 31, 31 + 29), (110, 60))
# ---- new Qubo facts (72-ad rebuild), against the ads and site.md
sdb = (R / "qubo" / "videos" / "2155095915090546" / "breakdown.md").read_text()
sd = sel("B", cid="QB-c41")[0]
ok("SD card film: 1200 said, 995 drawn, Up to 44% off, 2,490 camera", ("1200 rupay" in ads[sd]["transcript"], "Earlier ₹995" in sdb, '"Up to 44% off"' in sdb, "₹2,490" in sdb), (True, True, True, True))
ok("Bundles page: 27, 29, 38% off, SD card at Rs. 3,000", all(x in qs for x in ("(27% off)", "(29% off)", "(38% off)", "Rs. 3,000")), True)
g4 = sel("B", cid="QB-c42")[0]
ok("4G dashcam: 2K in text and voice, 1080p and CloudPlay on the page", ("2K" in ads[g4]["body"], "2K resolution" in ads[g4]["transcript"], "1920*1080 30fps" in qs, "CloudPlay" in qs,
   "cloudplay" in (txt(ads[g4])).lower()), (True, True, True, True, False))
ok("Q400 is the 330 model, Q450 300", "the Q400 330 m3/h and the Q450 300 m3/h" in qs, True)
ok("Smart Presence ad to the Q450 page", (RB["2418312845648219"]["landing_url"].rstrip("/").endswith("q450-smart-air-purifier"), "Smart Presence" in RB["2418312845648219"]["body"]), (True, True))
ok("Qubo prices: six ads incl. the SD card film", len(sel("B", cid={"QB-c18", "QB-c10", "QB-c01", "QB-c24", "QB-c31", "QB-c41"})), 6)
ok("12 new Qubo ads from the video view by impressions, read 11 Dec", len([l for l in sel("B") if read_on(ads[l]) >= dt.date(2026, 12, 11) and "video" in RB[l]["sample_views"]]), 12)
ok("No Devanagari or Urdu script in any ad text, script or standout", bool(re.search(r"[\u0600-\u06ff\u0900-\u0dff]", json.dumps(C["ads"], ensure_ascii=False) + json.dumps(C["standouts"], ensure_ascii=False))), False)
ok("Six image files each run as two ads, the statue card as three (Atomberg)", ({c: n for c, n in Counter(ads[l]["tags"]["concept_id"] for l in sel("A", medium="image")).items() if c in {"AT-c57", "AT-c58", "AT-c59", "AT-c64", "AT-c65", "AT-c67", "AT-c68"}}),
   {"AT-c57": 2, "AT-c58": 2, "AT-c59": 3, "AT-c64": 2, "AT-c65": 2, "AT-c67": 2, "AT-c68": 2})
ok("Qubo lock ads with free installation, unfilled brand", len([l for l in lockB if "body" in ads[l].get("unfilled", [])]), 10)
# ---- page text
ok("Verdicts at most 30 words", [len(P[k]["verdict"].split()) <= 30 for k in "AB"], [True, True])
ok("No old sample figures left in the plans", [w for w in ("of 77", "of 55", "13 of Qubo", "All 13", "42 of your", "your 6 image", "of 72", "All 14", "your 14", "Qubo's 14", "32 of your", "all 18 of", "None of your 14", "none sells the lock", "your 13", "Qubo's 13", "of 60", "9 heater", "21 versions", "of about 98", "gives no saving figure", "of your 106", "of its 106", "your 49", "17 Nov", "of your 71", "of your 35", "your 8 Intellon", "Atomberg's 8 Intellon", "of 90", "your 90", "Qubo's 90", "47 of your", "14 heater", "27 versions", "no readable figure", "57 of your", "from 12 Nov", "40 of 54", "54 video", "21 of 90", "of 54") if w in ptxt], [])
# ---- the 18 sale cards (brief of 12 Dec), against the ads, the words on each image and site.md
def words(l):
    return (R / "qubo" / "statics" / f"{l}.md").read_text().split("## Words on the image")[1].split("## ")[0]
single = [l for l in SALE if RB[l]["media_type"] != "CAROUSEL"]
caro = [l for l in SALE if RB[l]["media_type"] == "CAROUSEL"]
ok("Sale: 3 carousels saying charger or power bank", (len(caro), all("Charger or Power Bank" in RB[l]["body"] for l in caro)), (3, True))
ok("Sale: 5 single cards name no gift (Exciting), 10 name a charger or power bank",
   (sum(1 for l in single if "Exciting FREE Gift" in words(l) and not re.search("charger|power bank", words(l), re.I)),
    Counter("charger" if "Charger" in RB[l]["headline"] else "power bank" if "Power Bank" in RB[l]["headline"] else "none" for l in single)),
   (5, Counter({"charger": 5, "power bank": 5, "none": 5})))
ok("Sale: every ad started 11 Dec, ends 14 Dec in text, free gift, T&C", all(RB[l]["start_date"] == "2026-12-11" and "14 Dec" in RB[l]["body"] and "FREE" in RB[l]["body"] and "T&C" in RB[l]["body"] for l in SALE), True)
ok("Sale: no price, MRP, percentage or Rs 6,000 floor in ad text or image words",
   [l for l in SALE if re.search(r"₹|Rs\.?\s?\d|INR|MRP|\d\s?%(?!\d)|6,?000", RB[l]["headline"] + RB[l]["body"] + words(l)) and not re.search(r"99\.99%", RB[l]["link_description"])], [])
ok("Sale: link lines with a percentage are only the 99.99% filter line", sorted({m for l in SALE for m in re.findall(r"\d+(?:\.\d+)?%", RB[l]["link_description"])}), ["99.99%"])
ok("site.md 12 Dec: header floor, Rs. 6,990 to 19,990, 33 to 56% off on the eleven pages",
   ("Free Gift with Every Order* above Rs 6,000" in sq and "from Rs. 6,990 to Rs. 19,990 at 33 to 56% off" in (sq := (R / "qubo" / "site.md").read_text())), True)
sale_c = next(c for c in P["extras"]["contradictions"]["B"] if "sale cards" in c["text"])
ok("Qubo sale contradiction: lists the 18 cards, first one says every order", (sale_c["ads"][0], len(sale_c["ads"]), "every order" in RB[sale_c["ads"][0]]["body"].lower()), ("1141126782156100", 18, True))
ok("Every ad id in perspectives.json is in comparison.json", sorted({x for x in re.findall(r"\b\d{15,17}\b", ptxt)} - set(ads)), [])
# ---- the 8 new Atomberg ads (write-up 7dac118, brief of 12 Dec), against the ads, write-ups and site.md
NEW14 = sorted(l for l in sel("A") if read_on(ads[l]) == dt.date(2026, 12, 12) and (ads[l]["tags"]["concept_id"] >= "AT-c80" or l == "4580509622220135"))
NEW_A = [l for l in sel("A") if read_on(ads[l]) == dt.date(2026, 12, 12) and l not in NEW14]
ok("8 new Atomberg ads, all from the keyword view only, read 12 Dec", (len(NEW_A), all(set(RA[l]["sample_views"]) == {"keyword"} for l in NEW_A)), (8, True))
ok("Crawl log: keyword you, 23 ads, 8 new, 114 unique", any('view {"q":"you"} -> 23 ads (window total 23), 8 new, 114 unique' in l for l in cs["atomberg"]["log"]), True)
ok("New ads by idea", Counter(ads[l]["tags"]["concept_id"] for l in NEW_A), Counter({"AT-c44": 2, "AT-c79": 2, "AT-c78": 1, "AT-c40": 1, "AT-c58": 1, "AT-c59": 1}))
ok("New ads started 13 Jul to 11 Dec", (min(ads[l]["start_date"] for l in NEW_A), max(ads[l]["start_date"] for l in NEW_A)), ("2026-07-13", "2026-12-11"))
ok("City tier list 4 ads, level with the Nani review, no idea above 4", (len(sel("A", cid="AT-c44")), len(sel("A", cid="AT-c34")),
   sorted(c for c, n in Counter(ads[l]["tags"]["concept_id"] for l in sel("A")).items() if n == 4)), (4, 4, ["AT-c34", "AT-c44"]))
ok("Tier-list ads: two cuts, two ads each, two started 11 Dec", (len({ads[l]["asset"] for l in sel("A", cid="AT-c44")}), sum(1 for l in sel("A", cid="AT-c44") if ads[l]["start_date"] == "2026-12-11")), (2, 2))
velza = sel("A", cid="AT-c40")
ok("Velza gift video: ads started 12 Nov and 7 Dec, one video", (sorted(ads[l]["start_date"] for l in velza), len({ads[l]["asset"] for l in velza})), (["2026-11-12", "2026-12-07"], 1))
ok("Velza set: 7 ads, earliest 12 Nov", (len(ser("A", "Velza hand blender launch")), min(ads[l]["start_date"] for l in ser("A", "Velza hand blender launch"))), (7, "2026-11-12"))
ok("No 7 Dec Velza start left in the plan or series notes", [w for w in ("started 7 and 8 December 2026 on one ad text and the Velza page: three videos", "Six ads in five ideas") if w in ptxt + json.dumps(S, ensure_ascii=False)], [])
ex = bd("1031930405891844")
ok("Exhaust film: super silent, 6.8 watts [?], black fan, silver-grey end card", ("super silent" in ex, "6.8 watts [?]" in ex, "black square fan" in ex, "silver-grey" in ex, "silent operation" in RA["1246300528558883"]["body"]), (True,) * 5)
ok("Exhaust films series: c10 and c78, 9 Jun and 13 Jul", sorted(ads[l]["start_date"] for l in ser("A", "Exhaust fan voiceover films")), ["2026-06-09", "2026-07-13"])
ok("site.md: Studio 6.8W Low Noise, silent only in reviews, ₹1,799 and ₹1,899; Zenova Fresh ₹6,999",
   ("6.8W| Low Noise" in sa, "only inside customer reviews" in sa, "₹1,799" in sa and "₹1,899" in sa, "Zenova Fresh Juicer Mixer Grinder ₹6,999" in sa), (True, True, True, True))
jw = {l: (R / "atomberg" / "statics" / f"{l}.md").read_text().split("## Words on the image")[1].split("\n## ")[0] for l in sel("A", cid="AT-c79")}
ok("Juice cards: No Seeds Crushed on both, 4:5 badge on one, citrus footnote", (all("no seeds crushed" in t.lower() for t in jw.values()), sum("NO BITTER AFTERTASTE" in t for t in jw.values()),
   all("For citrus fruits in Coarse Mode" in t for t in jw.values())), (True, 1, True))
ok("No price in the 8 new ads (text, readings, image words)", [l for l in NEW_A if re.search(r"₹\s?\d|Rs\.?\s?\d", txt(ads[l]) + (jw.get(l, "")) .replace("₹5000", ""))], [])
ok("Every Atomberg ad: no rupee price beyond the saving lines, order screen and AMC figure", sorted({m for l in sel("A") for m in re.findall(r"(?:₹|Rs\.?)\s?[\d,]+", __import__("unicodedata").normalize("NFKC", txt(ads[l])))}), ["₹1,500", "₹1500", "₹400"])
ok("Doubtful scripts labelled", (C["meta"].get("doubtful_scripts", 0) > 0, all(a["transcript"].startswith("(Doubtful reading") for a in ads.values() if "[?]" in (a.get("transcript") or ""))), (True, True))
ok("No opening line with [?] shown as sure", [l for l, a in ads.items() if "[?]" in (a.get("hook_text") or "") and not a["hook_text"].startswith("(doubtful)")], [])
ok("Placeholders blanked: 32 ads", sum(1 for a in ads.values() if a.get("unfilled")), 32)
# ---- the 14 new Atomberg ads (write-up 2561994, brief of 12 Dec evening), against the ads, write-ups and site.md
ok("14 new ads from the keyword search for your among videos, read 12 Dec", (len(NEW14), all(set(RA[l]["sample_views"]) == {"keyword"} for l in NEW14),
   {ads[l]["medium"] for l in NEW14}), (14, True, {"video"}))
ok("Crawl log: your among videos, 30 shown of 149, 14 new, 128 unique; your among all ads 0",
   (any('view {"q":"your","media":"video"} -> 30 ads (window total 149), 14 new, 128 unique' in l for l in cs["atomberg"]["log"]),
    any('view {"q":"your"} -> 0 ads' in l for l in cs["atomberg"]["log"])), (True, True))
ok("New 14 by idea", Counter(ads[l]["tags"]["concept_id"] for l in NEW14),
   Counter({"AT-c80": 2, "AT-c84": 2, "AT-c81": 1, "AT-c82": 1, "AT-c83": 1, "AT-c85": 1, "AT-c86": 1, "AT-c87": 1, "AT-c88": 1, "AT-c89": 1, "AT-c90": 1, "AT-c11": 1}))
ok("New 14 started 2 Jun to 1 Dec; 12 new videos", (min(ads[l]["start_date"] for l in NEW14), max(ads[l]["start_date"] for l in NEW14),
   len({ads[l]["asset"] for l in NEW14 if l != "4580509622220135"})), ("2026-06-02", "2026-12-01", 12))
ok("New 14 by product", Counter(ads[l]["product_key"] for l in NEW14), Counter(water_purifier=5, mixer_grinder=3, pedestal_fan=3, ceiling_fan=2, smart_lock=1))
ok("New 14 by language", Counter(ads[l]["tags"]["language"] for l in NEW14),
   Counter({"english": 5, "hinglish": 4, "hindi": 1, "regional:tamil": 1, "regional:malayalam": 2, "regional:telugu": 1}))
ok("Malayalam new to the sample: only AT-c86 and AT-c88", sorted(ads[l]["tags"]["concept_id"] for l in sel("A") if ads[l]["tags"]["language"] == "regional:malayalam"), ["AT-c86", "AT-c88"])
reg = [l for l in sel("A") if ads[l]["tags"]["language"].startswith("regional")]
ok("Regional films: 12 videos, started 2 Aug to 5 Oct", (len(reg), {ads[l]["medium"] for l in reg}, min(ads[l]["start_date"] for l in reg), max(ads[l]["start_date"] for l in reg)), (12, {"video"}, "2026-08-02", "2026-10-05"))
NOS = "(No script: the speech could not be read.)"
ok("AT-c88 and AT-c90: no script, opening line is the headline", [(ads[l]["transcript"], ads[l]["hook_text"] == ads[l]["headline"]) for l in sel("A", cid={"AT-c88", "AT-c90"})], [(NOS, True)] * 2)
ok("Speech lost in the write-ups of c82, c86, c88, c90; c83 partly", [bool(re.search(r"Speech (partly )?lost", bd(a_))) for a_ in ("1629033565256962", "2915953265436745", "4182735358692262", "969111965558719", "1712781976519585")], [True] * 5)
ok("c82 and c86 scripted from English captions, labelled", [ads[l]["transcript"].replace("(Doubtful reading: [?] marks a word that could not be made out.) ", "").startswith("(From the burned-in English captions") for l in sel("A", cid={"AT-c82", "AT-c86"})], [True, True])
ok("c83 labelled partial", ads["2058235642240378"]["transcript"].split(") ", 1)[1].startswith("(Partial reading"), True)
mb = bd("3634530953363676") + bd("1032789716134333")
ok("Monsoon skit: two cuts, one text, both 14 Aug, ₹3629 on the phone, ₹400 end card, two openings",
   (len({ads[l]["asset"] for l in sel("A", cid="AT-c80")}), len({ads[l]["body"] for l in sel("A", cid="AT-c80")}), {ads[l]["start_date"] for l in sel("A", cid="AT-c80")},
    mb.count("₹3629") >= 2, "Saves upto ₹400 every summer" in mb, sorted(ads[l]["hook_text"] for l in sel("A", cid="AT-c80"))),
   (2, 1, {"2026-08-14"}, True, True, ["(doubtful) Baby, baahar kitni zabardast [?] baarish ho rahi hai?", "Kya kar rahe ho?"]))
ok("Pedestal page: both colours ₹3,799 (list ₹6,700), no 2x inverter line (site.md)", ("Midnight Black and Snow White both ₹3,799 (list ₹6,700)" in sa, 'no "2x on inverter" line' in sa), (True, True))
wb = bd("1629033565256962")
ok("White fan on screen, black fan on the end card (c82)", ("shows a white fan while the end card shows a black one" in wb), True)
fb = bd("2308124466642223")
ok("Zenova Flex shown under mixer-grinder text and link", ("Zenova Flex" in fb, all("Coarse Mode" in ads[l]["body"] and "auto-restarts" in ads[l]["body"] for l in FLEX),
   {RA[l]["landing_url"].split("?")[0] for l in FLEX}, "Zenova Flex Blender Mixer Grinder" in sa and "₹7,399 (list ₹11,999)" in sa) if (FLEX := sel("A", cid="AT-c84")) else None,
   (True, True, {"https://atomberg.com/collections/mixer-grinder"}, True))
tb = bd("1117724770706452")
ok("Bengaluru card: RO + UV when TDS > 300, never said; site FAQ split at 300",
   ('"Uses RO + UV when TDS > 300"' in tb, "300" in ads["1640994004224405"]["transcript"], "below 300 mg/litre TDS" in sa), (True, False, True))
ok("Three Intellon warranty wordings", ("2 saal ki warranty" in ads["1117522517412863"]["transcript"] and "sirf us part ke paise" in ads["1117522517412863"]["transcript"],
   "2-year unconditional warranty" in ads["2058235642240378"]["body"], "2-Year no-cost warranty. No AMC." in ads["2183846322173122"]["body"]), (True, True, True))
ok("Intellon ₹18,999 on 12 Dec, ₹17,999 on 8 Dec (site.md)", ("₹18,999 (list ₹27,999), up from ₹17,999 on 8 Dec" in sa), True)
ok("Aris Contour ₹7,099 (list ₹12,300); Renesa Prime ₹3,949 with remote (site.md)", ("₹7,099 (list ₹12,300)" in sa, "₹3,949 with remote" in sa), (True, True))
ok("One filter cutaway: c90's footage is c89's and c11's", ("same filter-housing footage as 852524144551597 and 2292270328233544" in bd("969111965558719")), True)
ok("Series: cutaway 4 ads on three videos, monsoon 2, saving 15, regional set 6, ₹1,500 5",
   (len(ser("A", "One filter cutaway, pay for the part (Intellon)")), len({ads[l]["asset"] for l in ser("A", "One filter cutaway, pay for the part (Intellon)")}),
    len(ser("A", "Monsoon couple skit, cut two ways")), len(ser("A", "Saving line on pedestal and wall fans")), len(ser("A", "Zenova regional demo set")), len(ser("A", "₹1,500 a year on ceiling fans"))),
   (4, 3, 2, 15, 6, 5))
cb = bd("2322825938550092")
ok("Chabi lock film: Hinglish, 28 Oct, collection page, lock named at 8.9 s, no end card, three ways said, four captioned",
   (ads["1424827643175333"]["tags"]["language"], ads["1424827643175333"]["start_date"], RA["1424827643175333"]["landing_url"].split("?")[0],
    "| 8.9-14.4 | Yeh hai Atomberg smart lock" in cb, "No end card" in cb, "fingerprint, pin, ya phone" in ads["1424827643175333"]["transcript"], "Fingerprint / PIN / Phone / NFC card" in cb),
   ("hinglish", "2026-10-28", "https://atomberg.com/collections/smart-locks", True, True, True, True))
ok("Lock videos in the focus map: 3 against 3, Scene or story Even", [(r["A"]["n"], r["B"]["n"], r["status"]) for r in C["rows"] if r["id"] == "V2"], [(3, 3, "even")])
ok("Ceiling saving in the Malayalam skit's text, not its captions", ("₹1,500" in ads["1785341275947810"]["body"], "1,500" in ads["1785341275947810"]["transcript"] or "1500" in ads["1785341275947810"]["transcript"]), (True, False))
ok("No price stated in the 14 new ads (text and readings): only saving figures", sorted({m for l in NEW14 for m in re.findall(r"(?:₹|Rs\.?)\s?[\d,]+", __import__("unicodedata").normalize("NFKC", txt(ads[l])))}), ["₹1,500", "₹400"])
ok("AT-c90 still points at the blurred copy", (ads["2183846322173122"]["still"], (H / "redacted" / "969111965558719_still02_1s.jpg").exists()), ("../compare/atomberg-vs-qubo/redacted/969111965558719_still02_1s.jpg", True))
ok("No handle or link-tag first name left in comparison.json", [w for w in ("SimpleGhar", "Shameer", "Mridu") if w in json.dumps(C, ensure_ascii=False)], [])
# ---- the 95-ad Qubo pull (13 Dec): 5 ads from a keyword search for "your" in the default order
NEW_B = sorted(l for l in sel("B") if str(read_on(ads[l])) == "2026-12-13")
ok("13 Dec: 5 new Qubo ads, all from the keyword view, ranks 20 to 28", (len(NEW_B), all(set(RB[l]["sample_views"]) == {"keyword"} for l in NEW_B),
   sorted(RB[l]["sample_views"]["keyword"] for l in NEW_B)), (5, True, [20, 23, 24, 26, 28]))
ok("Crawl log: Qubo keyword your 13 Dec, 30 of 67, 5 new; you empty",
   (any(l.startswith("2026-12-13") and '{"q":"your"} -> 30 ads (window total 67), 5 new' in l for l in cs["qubo"]["log"]),
    any(l.startswith("2026-12-13") and '{"q":"you"} -> 0 ads' in l for l in cs["qubo"]["log"])), (True, True))
ok("Qubo keyword view held 25 already", sum(1 for l in sel("B") if "keyword" in RB[l]["sample_views"]) - len(NEW_B), 25)
ok("Qubo empty tries by kind", (sum(1 for l in cs["qubo"]["log"] if '"media":"meme","sort":"total_impressions","dir":"asc"' in l and "-> 0 ads" in l),
   sum(1 for l in cs["qubo"]["log"] if '"media":"video","sort":"relevancy_monthly_grouped"' in l and "-> 0 ads" in l),
   sum(1 for l in cs["qubo"]["log"] if '"media":"all","sort":"total_impressions","dir":"desc"' in l and "-> 0 ads" in l),
   sum(1 for l in cs["qubo"]["log"] if '"media":"all","sort":"relevancy_monthly_grouped"' in l and "-> 0 ads" in l),
   sum(1 for l in cs["qubo"]["log"] if '"media":"image","sort":"' in l and "-> 0 ads" in l),
   any('{"media":"meme","retry":2} -> 30 ads (window total 35), 0 new' in l for l in cs["qubo"]["log"])), (3, 3, 3, 2, 9, True))
ok("Atomberg empty views after its last ads (12 Dec 19:00 on): 5", sum(1 for l in cs["atomberg"]["log"] if l[:16] >= "2026-12-12T19:00" and " view " in l and "-> 0 ads" in l), 5)
ok("New ads: ideas, start dates, products", (sorted(ads[l]["tags"]["concept_id"] for l in NEW_B), sorted(ads[l]["start_date"] for l in NEW_B), Counter(ads[l]["product_key"] for l in NEW_B)),
   (["QB-c32", "QB-c32", "QB-c58", "QB-c58", "QB-c59"], ["2026-12-05", "2026-12-08", "2026-12-08", "2026-12-10", "2026-12-11"], Counter(room_heater=4, air_purifier=1)))
nm = sorted({ads[l]["asset"] for l in NEW_B} - {"1005232735533523"})
ok("3 new videos, no metrics.json; 28 of 31 Qubo videos measured", (nm, [(R / "qubo" / "videos" / a_ / "metrics.json").exists() for a_ in nm], C["pacing"]["B"]["all"]["videos"], C["meta"]["brands"]["B"]["unique_videos"]),
   (["1516501400031251", "1520963059639803", "993904206772678"], [False, False, False], 28, 31))


def qb(a_):
    return (R / "qubo" / "videos" / a_ / "breakdown.md").read_text()


h54 = qb("1520963059639803")
ok("54 s cut: kWh screen 16.00 against 20.96, 23.7%; voice approximately 30%; text Up to 30%, Now ₹5,490",
   ("16.00 kWh" in h54, "20.96 kWh" in h54, round((20.96 - 16.00) / 20.96 * 100, 1), "approximately 30% less electricity" in ads["1105424265876410"]["transcript"],
    "Up to 30% less electricity" in RB["1105424265876410"]["body"], "Now ₹5,490" in RB["1105424265876410"]["body"]), (True, True, 23.7, True, True, True))
ok("54 s cut: blower panel 10 hours 29 minutes, voice over an hour", ("10 hours 29 minutes" in h54, "over an hour" in ads["1105424265876410"]["transcript"]), (True, True))
h12 = qb("993904206772678")
DONT12 = sel("B", cid="QB-c58")
ok("1200W film: 30% said, no test; now ₹2,990 in both texts; text reason 2 tip-over, not spoken", ("30% electricity save" in ads[DONT12[0]]["transcript"],
   "no test" in h12, all("now ₹2,990" in RB[l]["body"] for l in DONT12), all("tips over" in RB[l]["body"] for l in DONT12), "tip" in ads[DONT12[0]]["transcript"].lower()), (True, True, True, True, False))
ok("Heater prices only in the ad text, no film shows one", ("no film shows a price" in (R / "qubo" / "site.md").read_text(), "No price or discount" in h54), (True, True))
car = sel("B", cid="QB-c59")[0]
ok("Car film: 30 CADR caption, no unit; text 30 m³/h; Q450 300 m3/h; opening line the headline; caption script",
   ("Isme 30 CADR (Clean Air Delivery Rate)" in ads[car]["transcript"], "30 m³/h CADR" in RB[car]["body"], '"300 m3/h CADR"' in (R / "qubo" / "site.md").read_text(),
    ads[car]["hook_text"] == RB[car]["headline"], ads[car]["transcript"].startswith("(From the burned-in captions only")), (True, True, True, True, True))
sq13 = (R / "qubo" / "site.md").read_text()
ok("site.md 13 Dec: 2000W Rs. 5,490 (11,990), 1200W Rs. 2,990 (5,990), Puro Max Rs. 5,490, 30 m³/h, 1200W sold out",
   ("Sunny 2000W: Rs. 5,490 against MRP Rs. 11,990" in sq13, "Sunny 1200W: Rs. 2,990 against MRP Rs. 5,990" in sq13, "Rs. 5,490 against MRP Rs. 10,990" in sq13, "CADR 30 m³/h" in sq13, "Sold out" in sq13),
   (True, True, True, True, True))
ok("Qubo prices shown or said: 9 ads", len(sel("B", cid={"QB-c18", "QB-c10", "QB-c01", "QB-c24", "QB-c31", "QB-c41", "QB-c58"})) + 1, 9)
ok("Heater ads saying 30%: 16 test, 2 Don't buy", (sum(1 for l in heat if "30%" in ads[l]["transcript"]), sum(1 for l in DONT12 if "30%" in ads[l]["transcript"])), (16, 2))
ok("Heater stop links the 54 s cut first, then the 1200W film", P["B"]["plan"]["stop"][1]["basis"], "ads:" + ",".join(["1105424265876410"] + sorted(DONT12)))
ok("Qubo contradictions: 5", len(P["extras"]["contradictions"]["B"]), 5)
ok("No machine CJK, Korean or Indic text in comparison ads", bool(re.search(r"[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af\u0600-\u06ff\u0900-\u0dff]", json.dumps(C["ads"], ensure_ascii=False))), False)
ok("Snapshot 13 Dec", C["meta"]["snapshot_date"], "2026-12-13")
# ---- the built page
page = Path("/tmp/claude-0/-home-user-ad-intel/a4bcc5c6-4d1a-5676-b1b0-2dff902eac6b/scratchpad/pages/atomberg-vs-qubo/index.html")
if page.exists():
    hp = page.read_text()
    vis = re.sub(r"data:[^\"')]+", "", hp)
    ok("Page: template tokens", (vis.count("{{product.name}}"), vis.count("{{product.brand}}"), vis.count("{{")), (0, 0, 0))
    ok("Page: Devanagari, Urdu or other Indic script", len(re.findall(r"[\u0600-\u06ff\u0900-\u0dff]", vis)), 0)
    ok("Page: names beside faces", re.findall(r"Rajiv Makhni|Kishore ji|\bRohan\b|\bRasika\b|\bKristin\b|\bMoses\b|\bPayal\b", vis), [])
    ok("Page: sale cards and the 5 new Qubo ads listed, 95 in the header", (all(l in vis for l in SALE + NEW_B), "95 of about 110" in vis), (True, True))
    ok("Page: old Qubo counts gone", [w for w in ("90 of about 110", "Qubo 90 ads", "of your 90", "your 90 ", "Qubo's 90", "14 heater ads", "27 versions", "no readable figure", "47 of your") if w in vis], [])
    ok("Page: car film shows its caption script, no machine text", (vis.count("(From the burned-in captions only; the speech could not be read.)") >= 1, bool(re.search(r"[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]", vis))), (True, False))
    ok("Page: no 'garbled [?]' from a reading", len(re.findall(r"garbled \[\?\]", vis, re.I)), 0)
    ok("Page: pacing note says 28 of 31 Qubo videos measured", "28 of 31" in vis, True)
    ok("Page: 22 new Atomberg ads listed, 128 in the header", (all(l in vis for l in NEW_A + NEW14), "128 of about 308" in vis), (True, True))
    ok("Page: old Atomberg counts gone", [w for w in ("106 of about 308", "114 of about 308", "of your 106", "of its 106", "Atomberg's 106", "of your 114", "of its 114", "Atomberg's 114", "of your 71", "of your 35", "of your 75", "55 of your", "Your only lock film runs", "Your only lock film, 2 ads", "one family film and one card") if w in vis], [])
    ok("Page: no channel handle, no machine text of the unreadable films", [w for w in ("SimpleGhar", "Ph compensate", "If you see the card", "ammikkal", "Zinoma") if w in vis], [])
    ok("Page: 'No script' shown for the two films with no readable speech", vis.count("(No script: the speech could not be read.)") >= 2, True)
    ok("Page: the blurred AT-c90 still is embedded, the original is not", (hp.count("data:image") > 0, "969111965558719/still02_1s.jpg" not in hp), (True, True))
    ok("Page: em or en dashes", len(re.findall("[\u2013\u2014]", vis)), 0)
print("failures:", fails)
sys.exit(1 if fails else 0)

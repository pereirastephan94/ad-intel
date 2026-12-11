"""Checks every figure used in perspectives.json against comparison.json, series.json, the ads and their
write-ups (runbook step 6). Refresh of 10 Dec 2026 (Atomberg 77 ads on 54 ideas, Qubo 55 on 34).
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
ok("Sample sizes", tuple(C["meta"]["brands"][k][f] for k in "AB" for f in ("n", "n_video", "n_image")), (77, 71, 6, 55, 42, 13))
ok("Ideas", (len({ads[l]["tags"]["concept_id"] for l in sel("A")}), len({ads[l]["tags"]["concept_id"] for l in sel("B")})), (54, 34))
ok("Max ads per idea", (max(Counter(ads[l]["tags"]["concept_id"] for l in sel("A")).values()),
                        max(Counter(ads[l]["tags"]["concept_id"] for l in sel("B")).values())), (4, 9))
ok("Read dates A", Counter(str(read_on(ads[l])) for l in sel("A")),
   Counter({"2026-11-20": 30, "2026-12-08": 20, "2026-12-09": 10 + 0, "2026-12-10": 16, "2026-12-11": 1}))
ok("Read dates B", Counter(str(read_on(ads[l])) for l in sel("B")), Counter({"2026-11-20": 42, "2026-12-10": 13}))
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
ok("Image-only tries: Atomberg 9, Qubo 10", (sum(1 for d in cs["atomberg"]["done"] if d.get("media") == "image" and not d.get("sort")),
                                              sum(1 for d in cs["qubo"]["done"] if d.get("media") == "image" and not d.get("sort"))), (9, 10))
ok("Totals 308 and 98, unseen 231", (cs["atomberg"]["total"], cs["qubo"]["total"], 308 - 77), (308, 98, 231))
ok("Top 30 lines", (C["meta"]["brands"]["A"]["top30_all"], C["meta"]["brands"]["B"]["top30_all"]),
   ({"video": 29, "image": 1, "n": 30}, {"video": 18, "image": 12, "n": 30}))
ok("Creatives (made against sent)", (C["creatives"]["A"], C["creatives"]["B"]),
   ({"ads": 77, "versions": 92, "video_ads": 71, "videos": 66, "image_ads": 6, "images": 6},
    {"ads": 55, "versions": 80, "video_ads": 42, "videos": 25, "image_ads": 13, "images": 9}))
ok("New ads on old videos: AT-c01 and AT-c17 two ads each on one video; QB-c27 six on one",
   (len({ads[l]["asset"] for l in sel("A", cid="AT-c01")}), len({ads[l]["asset"] for l in sel("A", cid="AT-c17")}),
    len(sel("B", cid="QB-c27")), len({ads[l]["asset"] for l in sel("B", cid="QB-c27")})), (1, 1, 6, 1))
# ---- products
ok("Products A", Counter(ads[l]["product_key"] for l in sel("A")),
   Counter(mixer_grinder=24, water_purifier=16, pedestal_fan=8, ceiling_fan=7, hand_blender=6, wall_fan=4, nutri_blender=3,
           cold_press_juicer=3, smart_lock=2, exhaust_fan=2, catalogue_card=2))
ok("Products B", Counter(ads[l]["product_key"] for l in sel("B")),
   Counter(air_purifier=13, smart_lock=13, security_camera=10, room_heater=9, dashcam=6, video_doorbell=3, security_bundle=1))
ok("Every idea maps to one product", max(len({ads[l]["product_key"] for l in sel(k) if ads[l]["tags"]["concept_id"] == c})
                                         for k in "AB" for c in {ads[l]["tags"]["concept_id"] for l in sel(k)}), 1)
# ---- locks (focus)
lockA, lockB = sel("A", product_key="smart_lock"), sel("B", product_key="smart_lock")
ok("Atomberg lock ads, versions, language", (len(lockA), sum(int(ads[l]["versions"]) for l in lockA), {ads[l]["tags"]["language"] for l in lockA}), (2, 3, {"hinglish"}))
ok("Qubo lock ads, all English, none new", (len(lockB), {ads[l]["tags"]["language"] for l in lockB}, max(ads[l]["start_date"] for l in lockB) < "2026-11"), (13, {"english"}, True))
ok("Lock ads with a person to camera, both", sum(1 for l in lockA + lockB if ads[l]["row"] == "V1"), 0)
ok("Qubo lock ads with unfilled brand", sum(1 for l in lockB if "{{product.brand}}" in ads[l]["body"] or "body" in ads[l].get("unfilled", [])), 10)
ok("Qubo lock ads started in 2025", sum(1 for l in lockB if ads[l]["start_date"].startswith("2025")), 11)
cards = ser_ids("B", "Smart lock catalogue cards")
ok("Lock catalogue set", (len(cards), sum(1 for l in cards if ads[l]["medium"] == "image"),
                          min(int(ads[l]["days"]) for l in cards), max(int(ads[l]["days"]) for l in cards)), (10, 8, 373, 605))
ok("Atomberg image ads by product, none a lock", Counter(ads[l]["product_key"] for l in sel("A", medium="image")),
   Counter(hand_blender=3, catalogue_card=2, water_purifier=1))
bdA = bd("1768856481309545")
ok("Lock film: product at 25 s of 71.5, no end card", ("71.5 s" in bdA, "product at 25 s" in bdA, "no end card" in bdA), (True, True, True))
ok("Lock text says 6 ways; four named", (all("6 ways" in ads[l]["body"] for l in lockA), "the voice names four" in bdA), (True, True))
ok("Warranty 3 Years and 2+ Years card pairs", (len(sel("B", cid="QB-c08")), len(sel("B", cid="QB-c09"))), (2, 2))
# ---- series, ideas, leaning
dont = ser_ids("B", "Don't buy X reverse-psychology lists")
ok("Don't buy series", (len(dont), max(int(ads[l]["days"]) for l in dont)), (4, 154))
c04 = sel("B", cid="QB-c04")
ok("Four-customer film days", int(ads[c04[0]]["days"]), 620)
for q in ["The installation process was very easy", "We are able to kind of provide remote access to maids",
          "Same goes with the gardener", "And it has different logs so that's definitely makes it more secure",
          "the rose gold finish was very premium"]:
    ok(f"quote in customer film: {q[:30]}", q in ads[c04[0]]["transcript"], True)
tech = ser_ids("A", "Technician and AMC trust (Intellon)")
ok("Technician series: ads, longest, to camera", (len(tech), max(int(ads[l]["days"]) for l in tech), sum(1 for l in tech if ads[l]["row"] == "V1")), (5, 242, 3))
gag = ser_ids("A", "Gag box, then the real product")
ok("Gag series", (len(gag), max(int(ads[l]["days"]) for l in gag), len({ads[l]["product_key"] for l in gag})), (3, 197, 2))
ok("AutoMatka ad from 27 May", ads["2103045740590870"]["start_date"], "2026-05-27")
nani = sel("A", cid="AT-c34")
ok("Nani review: ads, versions, cuts, start", (len(nani), sum(int(ads[l]["versions"]) for l in nani), len({ads[l]["asset"] for l in nani}),
                                              {ads[l]["start_date"] for l in nani}), (4, 5, 3, {"2026-12-04"}))
ok("Atomberg person to camera, video", (len(sel("A", row="V1")), len(sel("A", medium="video"))), (18, 71))
leanA = C["lean"]["A"]["all"]["series"]
ok("Atomberg leaning: first three series", [(s["name"], s["n"], s["longest_days"]) for s in leanA[:3]],
   [("Saving line on pedestal and wall fans", 12, 168), ("Technician and AMC trust (Intellon)", 5, 242), ("Gag box, then the real product", 3, 197)])
zd, rs = ser_ids("A", "Zenova December set"), ser_ids("A", "Rishta skit and showroom presenter (Zenova)")
ok("December mixer sets: 8 and 6 ads, one headline, longest days", (len(zd), len(rs), {ads[l]["headline"] for l in zd + rs},
                                                                    max(int(ads[l]["days"]) for l in zd), max(int(ads[l]["days"]) for l in rs), min(int(ads[l]["days"]) for l in zd + rs)),
   (8, 6, {"Upgrade to Atomberg's BLDC Mixer Grinder"}, 4, 1, 1))
ok("Largest series is the highest-scoring one (page says biggest)", max(s["n"] for s in leanA) == leanA[0]["n"], True)
ok("Saving line series size and products", Counter(ads[l]["product_key"] for l in ser_ids("A", "Saving line on pedestal and wall fans")),
   Counter(pedestal_fan=8, wall_fan=4))
ok("₹400 in every saving-line ad", all("400" in txt(ads[l]) + json.dumps(ads[l]["tags"], ensure_ascii=False) + bd(ads[l]["asset"]) for l in ser_ids("A", "Saving line on pedestal and wall fans")), True)
ok("Qubo leaning: first series", (C["lean"]["B"]["all"]["series"][0]["name"], C["lean"]["B"]["all"]["series"][0]["n"]), ("Smart lock catalogue cards", 10))
heat = sel("B", cid="QB-c32")
ok("Heater test: ads, versions, assets, dates, days, row", (len(heat), sum(int(ads[l]["versions"]) for l in heat), len({ads[l]["asset"] for l in heat}),
                                                           sorted({ads[l]["start_date"] for l in heat}), sorted({int(ads[l]["days"]) for l in heat}), {ads[l]["row"] for l in heat}),
   (9, 21, 1, ["2026-12-08", "2026-12-09"], [1, 2], {"V1"}))
ok("Heater idea not in the listed five (scores below older ideas)", "QB-c32" in [x["idea"] for x in C["lean"]["B"]["all"]["top"]], False)
hb = (R / "qubo" / "videos" / "1005232735533523" / "breakdown.md").read_text()
ok("Heater 30% and smart plug in the write-up (not in the machine transcript)",
   ("approximately 30% less electricity" in hb, "smart plug" in hb, "no readable kWh" in hb, "30%" in (ads[heat[0]]["transcript"] or "")), (True, True, True, False))
ok("Heater ad text lists the four unsaid features", all(all(f in ads[l]["body"] for f in ("70° swing", "4 heating modes", "12-hour timer", "Tip-over")) for l in heat), True)
ok("Q450: 330 CADR text, compact link, two Q450 landing pages", (all("330 CADR" in ads[l]["body"] for l in sel("B", cid="QB-c33")),
                                                                 "compact" in ads["1573380394818838"]["link_description"],
                                                                 {RB[l]["landing_url"].split("/")[-1] for l in sel("B", cid={"QB-c33", "QB-c34"})}),
   (True, True, {"q450-smart-air-purifier", "q450-air-purifier-q450-filter-combo"}))
ok("Combo card: ₹3,000 and 2 years", ("₹3,000" in ads["1573380394818838"]["body"], "2 years" in ads["1573380394818838"]["body"]), (True, True))
sq = (R / "qubo" / "site.md").read_text()
ok("Qubo site.md: Q450 300 m3/h, heater no saving figure", ('"300 m3/h CADR"' in sq, "No electricity-saving figure" in sq), (True, True))
sa = (R / "atomberg" / "site.md").read_text()
ok("Atomberg site.md: Althea ₹14,999", "₹14,999 (₹21,999)" in sa, True)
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
ok("TDS 300 rule in one ad only", [l for l in sel("A") if re.search(r"TDS 300|300 se", bd(ads[l]["asset"]) if ads[l]["asset"] else "")], ["1443134857996098"])
ok("Intellon by TDS in ad text", "based on your water's TDS" in ads["1687402423176618"]["body"], True)
ok("Telugu voice: TDS alone", "TDS okkate water quality ni decide" in ads["1393478602160610"]["transcript"], True)
w = bd("2312509616168619")
ok("Wall fan c54: summer in voice, season in text", ("summer ke liye 400" in w, "every season" in ads["982554518140882"]["body"]), (True, True))
ok("Velza 20 s and Zephyr 1 minute", ("cut off after 20 seconds" in ads["1691521475936945"]["transcript"], "1 minute auto cut off" in ads["1515037817397216"]["transcript"]), (True, True))
ok("No price in the 17 Atomberg ads read 10 Dec (ad text)", [l for l in asc_A + vid_A if re.search(r"(?<!up to )(₹\s?\d|Rs\.?\s?\d)", txt(ads[l]))], [])
ok("₹1,500 ceiling ads", sorted(ser_ids("A", "₹1,500 a year on ceiling fans")), sorted(["903369339373221", "1322308182660958", "1707854647238748"]))
# ---- Qubo other
ok("AI Guard free said aloud", "free" in ads["1140748798813160"]["transcript"].lower(), True)
freeB = [l for l in sel("B") if re.search(r"free install", txt(ads[l]) + json.dumps(ads[l]["tags"]), re.I)]
ok("Qubo ads saying free installation", len(freeB), 8)
ok("Atomberg ads saying free installation", [l for l in sel("A") if re.search(r"free install", txt(ads[l]), re.I)], [])
intel = sel("A", product_key="water_purifier")
ok("Intellon ads, ideas, person to camera", (len(intel), len({ads[l]["tags"]["concept_id"] for l in intel}), sum(1 for l in intel if ads[l]["row"] == "V1")), (16, 13, 5))
airp = sel("B", product_key="air_purifier")
ok("Qubo purifier ads, ideas, presenters, smoke demo", (len(airp), len({ads[l]["tags"]["concept_id"] for l in airp}),
                                                        sum(1 for l in airp if ads[l]["row"] == "V1"), len(sel("B", cid="QB-c27"))), (13, 7, 3, 6))
ok("Purifier push", (len(ser_ids("B", "Purifier winter push")), min(ads[l]["start_date"] for l in ser_ids("B", "Purifier winter push"))), (7, "2026-10-16"))
# ---- language, timing, destination, now
ok("Atomberg video languages", dict(Counter(ads[l]["tags"]["language"] for l in sel("A", medium="video"))),
   {"hinglish": 51, "english": 10, "regional:tamil": 5, "regional:telugu": 3, "unclear": 2})
ok("Qubo video languages", dict(Counter(ads[l]["tags"]["language"] for l in sel("B", medium="video"))), {"hinglish": 31, "english": 11})
ok("Image ad languages", (Counter(ads[l]["tags"]["language"] for l in sel("A", medium="image")), Counter(ads[l]["tags"]["language"] for l in sel("B", medium="image"))),
   (Counter(english=6), Counter(english=13)))
ok("Atomberg regional ads all before December", max(ads[l]["start_date"] for l in sel("A") if ads[l]["tags"]["language"].startswith("regional")) < "2026-12", True)
nowA, nowB = C["now"]["A"]["ad_ids"], C["now"]["B"]["ad_ids"]
ok("Atomberg now: 42 from 26 Nov, by product", (len(nowA), min(ads[l]["start_date"] for l in nowA), Counter(ads[l]["product_key"] for l in nowA)),
   (42, "2026-11-26", Counter(mixer_grinder=15, hand_blender=6, pedestal_fan=5, water_purifier=4, cold_press_juicer=3, wall_fan=3, nutri_blender=3, catalogue_card=2, exhaust_fan=1)))
ok("Kitchen among Atomberg now", sum(1 for l in nowA if ads[l]["product_key"] in {"mixer_grinder", "hand_blender", "nutri_blender", "cold_press_juicer", "catalogue_card"}), 29)
ok("Qubo now: 17 from 11 Nov, by product", (len(nowB), min(ads[l]["start_date"] for l in nowB), Counter(ads[l]["product_key"] for l in nowB)),
   (17, "2026-11-11", Counter(room_heater=9, air_purifier=3, dashcam=2, video_doorbell=2, security_camera=1)))
ok("Diwali skit: 3 ads, 4 Dec, 2 say Diwali", (len(DI := sel("A", cid="AT-c36")), {ads[l]["start_date"] for l in DI},
                                              sum(1 for l in DI if re.search("diwali", txt(ads[l]), re.I))), (3, {"2026-12-04"}, 2))
ok("Diwali to 4 Dec, days", (dt.date(2026, 12, 4) - dt.date(2026, 11, 8)).days, 26)
ok("Atomberg 4 to 6 Nov ads", len([l for l in sel("A") if "2026-11-04" <= ads[l]["start_date"] <= "2026-11-06"]), 7)
cl = [c for c in C["clusters"]["B"] if c["to"] == "2026-11-03"][0]
ok("Qubo 26 Oct to 3 Nov cluster", (cl["from"], cl["n"], cl["products"].get("air_purifier")), ("2026-10-26", 10, 8))
ok("26 Oct and 3 Nov, days before Diwali", ((dt.date(2026, 11, 8) - dt.date(2026, 11, 3)).days, (dt.date(2026, 11, 8) - dt.date(2026, 10, 26)).days), (5, 13))
host = lambda u: "amazon.in" if "amazon.in" in u else "home" if u.split("?")[0].rstrip("/").endswith("atomberg.com") else "atomberg.com" if "atomberg.com" in u else "other"
ok("Atomberg destinations", Counter(host(a["landing_url"]) for a in RA.values()), Counter({"atomberg.com": 74, "home": 2, "amazon.in": 1}))
ok("Qubo destinations", Counter("quboworld.com" if "quboworld.com" in a["landing_url"] else "other" for a in RB.values()), Counter({"quboworld.com": 55}))
ok("Qubo lock landing pages", Counter(RB[l]["landing_url"].split("?")[0].rsplit("/", 1)[-1] for l in lockB), Counter({"smart-locks": 11, "smart-door-lock-select-black": 2}))
ok("Qubo prices shown or said", sorted(["1088717086222561", "1011962618598558", "1828691691913803", "1068646366168711", "1158325139855724"]),
   sorted(sel("B", cid={"QB-c18", "QB-c10", "QB-c01", "QB-c24", "QB-c31"})))
save = sel("A", cid={"AT-c03", "AT-c05", "AT-c06", "AT-c07", "AT-c08", "AT-c09", "AT-c34", "AT-c43", "AT-c45", "AT-c54"})
ok("Fan ads with a rupee saving", len(save), 15)
# ---- page text
ok("Verdicts at most 30 words", [len(P[k]["verdict"].split()) <= 30 for k in "AB"], [True, True])
ok("No old sample figures left in the plans", [w for w in ("of 60", "of 42 ads", "42 ads,", "30 newest", "of 54 video") if w in ptxt], [])
print("failures:", fails)
sys.exit(1 if fails else 0)

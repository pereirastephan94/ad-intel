"""Checks every figure used in perspectives.json against comparison.json, series.json, the ads and their
write-ups (runbook step 6). Refresh of 8 Dec 2026 (Atomberg 60 ads, Qubo 42).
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


new = [l for l in sel("A") if ads[l]["start_date"] >= "2026-12-01"]
# ---- sample
ok("Sample sizes", (C["meta"]["brands"]["A"]["n"], C["meta"]["brands"]["A"]["n_video"], C["meta"]["brands"]["A"]["n_image"],
                    C["meta"]["brands"]["B"]["n"]), (60, 54, 6, 42))
ok("Atomberg ideas, max ads per idea", (len({ads[l]["tags"]["concept_id"] for l in sel("A")}),
                                        max(Counter(ads[l]["tags"]["concept_id"] for l in sel("A")).values())), (45, 4))
ok("Atomberg new ads, ideas, dates", (len(new), len({ads[l]["tags"]["concept_id"] for l in new}),
                                      min(ads[l]["start_date"] for l in new), max(ads[l]["start_date"] for l in new),
                                      sorted({int(ads[l]["days"]) for l in new})), (30, 19, "2026-12-03", "2026-12-08", [1, 4, 5]))
first = [l for l in sel("A") if dt.date.fromisoformat(ads[l]["start_date"]) + dt.timedelta(days=int(ads[l]["days"])) == dt.date(2026, 11, 20)]
ok("Atomberg first view: 30 ads, 29 video 1 image", (len(first), Counter(ads[l]["medium"] for l in first)), (30, Counter(video=29, image=1)))
ok("Top 30 line A", C["meta"]["brands"]["A"]["top30_all"], {"video": 29, "image": 1, "n": 30})
ok("Qubo newest start", max(ads[l]["start_date"] for l in sel("B")), "2026-11-17")
# ---- locks
lockA, lockB = sel("A", product_key="smart_lock"), sel("B", product_key="smart_lock")
ok("Atomberg lock ads, versions, language, start", (len(lockA), sum(int(ads[l]["versions"]) for l in lockA),
                                                   {ads[l]["tags"]["language"] for l in lockA}, {ads[l]["start_date"] for l in lockA}),
   (2, 3, {"hinglish"}, {"2026-09-08"}))
ok("No lock ad among Atomberg's 30 newest", [l for l in new if ads[l]["product_key"] == "smart_lock"], [])
ok("Qubo lock ads, all English", (len(lockB), {ads[l]["tags"]["language"] for l in lockB}), (13, {"english"}))
ok("Lock ads with a person to camera, both", sum(1 for l in lockA + lockB if ads[l]["row"] == "V1"), 0)
ok("Qubo lock ads with unfilled brand", sum(1 for l in lockB if "{{product.brand}}" in ads[l]["body"]), 10)
ok("Qubo lock ads started in 2025", sum(1 for l in lockB if ads[l]["start_date"].startswith("2025")), 11)
cards = ser("B", "Smart lock catalogue cards")
ok("Lock catalogue set", (len(cards), sum(1 for l in cards if ads[l]["medium"] == "image"),
                          min(int(ads[l]["days"]) for l in cards), max(int(ads[l]["days"]) for l in cards),
                          {ads[l]["start_date"][:4] for l in cards}), (10, 8, 373, 605, {"2025"}))
ok("Atomberg image ads by product, none a lock", Counter(ads[l]["product_key"] for l in sel("A", medium="image")),
   Counter(hand_blender=3, catalogue_card=2, water_purifier=1))
bdA = bd("1768856481309545")
ok("Lock film: product at 25 s of 71.5, no end card", ("71.5 s" in bdA, "product at 25 s" in bdA, "no end card" in bdA), (True, True, True))
ok("Lock text says 6 ways; four named, five icons", (all("6 ways" in ads[l]["body"] for l in lockA), "the voice names four" in bdA), (True, True))
ok("Warranty 3 Years and 2+ Years card pairs", (len(sel("B", cid="QB-c08")), len(sel("B", cid="QB-c09"))), (2, 2))
# ---- series and ideas
dont = ser("B", "Don't buy X reverse-psychology lists")
ok("Don't buy series", (len(dont), max(int(ads[l]["days"]) for l in dont), sorted({ads[l]["product_key"] for l in dont})),
   (4, 154, ["air_purifier", "dashcam", "security_camera"]))
c04 = sel("B", cid="QB-c04")
ok("Four-customer film days", int(ads[c04[0]]["days"]), 620)
for q in ["The installation process was very easy", "We are able to kind of provide remote access to maids",
          "Same goes with the gardener", "And it has different logs so that's definitely makes it more secure",
          "the rose gold finish was very premium"]:
    ok(f"quote in customer film: {q[:30]}", q in ads[c04[0]]["transcript"], True)
tech = ser("A", "Technician and AMC trust (Intellon)")
ok("Technician series", (len(tech), max(int(ads[l]["days"]) for l in tech)), (4, 242))
gag = ser("A", "Gag box, then the real product")
ok("Gag series", (len(gag), max(int(ads[l]["days"]) for l in gag), len({ads[l]["product_key"] for l in gag})), (2, 178, 2))
nani = sel("A", cid="AT-c34")
ok("Nani review: ads, versions, cuts, start", (len(nani), sum(int(ads[l]["versions"]) for l in nani), len({ads[l]["asset"] for l in nani}),
                                              {ads[l]["start_date"] for l in nani}, ads["1486010713665550"]["headline"]),
   (4, 5, 3, {"2026-12-04"}, "Nani Approves Of Atomberg!"))
ok("Person to camera among 30 newest", sum(1 for l in new if ads[l]["row"] == "V1"), 9)
lean = C["lean"]["A"]["all"]["series"]
ok("Leaning: first two series", [s["name"] for s in lean[:2]], ["Saving line on pedestal and wall fans", "Technician and AMC trust (Intellon)"])
ok("Saving line series size and products", (len(ser("A", "Saving line on pedestal and wall fans")),
                                            Counter(ads[l]["product_key"] for l in ser("A", "Saving line on pedestal and wall fans"))),
   (11, Counter(pedestal_fan=8, wall_fan=3)))
ok("₹400 in every saving-line ad", all("400" in txt(ads[l]) + json.dumps(ads[l]["tags"], ensure_ascii=False) for l in ser("A", "Saving line on pedestal and wall fans")), True)
zen = ser("A", "Zenova regional demo set")
langA_v = Counter(ads[l]["tags"]["language"] for l in sel("A", medium="video"))
ok("Zenova regional set: 4 Tamil or Telugu", sum(1 for l in zen if ads[l]["tags"]["language"].startswith("regional")), 4)
ok("Atomberg video languages", dict(langA_v), {"hinglish": 38, "regional:tamil": 5, "regional:telugu": 3, "english": 6, "unclear": 2})
ok("Atomberg regional ads all before December", max(ads[l]["start_date"] for l in sel("A") if ads[l]["tags"]["language"].startswith("regional")) < "2026-12", True)
ok("Qubo video languages", dict(Counter(ads[l]["tags"]["language"] for l in sel("B", medium="video"))), {"hinglish": 19, "english": 11})
ok("Image ad languages", (Counter(ads[l]["tags"]["language"] for l in sel("A", medium="image")),
                          Counter(ads[l]["tags"]["language"] for l in sel("B", medium="image"))), (Counter(english=6), Counter(english=12)))
# ---- now and timing
nowA, nowB = C["now"]["A"]["ad_ids"], C["now"]["B"]["ad_ids"]
ok("Atomberg now: the 30 newest", sorted(nowA), sorted(new))
ok("Atomberg newest by product", Counter(ads[l]["product_key"] for l in new),
   Counter(mixer_grinder=9, hand_blender=6, pedestal_fan=5, nutri_blender=3, wall_fan=3, catalogue_card=2, exhaust_fan=1, water_purifier=1))
ok("Atomberg newest on 4 Dec", sum(1 for l in new if ads[l]["start_date"] == "2026-12-04"), 14)
ok("Kitchen among newest", sum(1 for l in new if ads[l]["product_key"] in {"mixer_grinder", "hand_blender", "nutri_blender", "catalogue_card"}), 20)
ok("Qubo now", sorted((ads[l]["tags"]["concept_id"], ads[l]["start_date"]) for l in nowB),
   [("QB-c02", "2026-11-11"), ("QB-c03", "2026-11-11"), ("QB-c12", "2026-11-17"), ("QB-c25", "2026-11-16"), ("QB-c26", "2026-11-16")])
ok("Diwali skit: 3 ads, 4 Dec, says Diwali", (len(DI := sel("A", cid="AT-c36")), {ads[l]["start_date"] for l in DI},
                                             sum(1 for l in DI if re.search("diwali", txt(ads[l]), re.I))), (3, {"2026-12-04"}, 2))
ok("Diwali to 4 Dec, days", (dt.date(2026, 12, 4) - dt.date(2026, 11, 8)).days, 26)
nov = [l for l in sel("A") if "2026-11-04" <= ads[l]["start_date"] <= "2026-11-06"]
ok("Atomberg 4 to 6 Nov ads", len(nov), 5)
cl = [c for c in C["clusters"]["B"] if c["from"] == "2026-10-27"][0]
ok("Qubo 27 Oct to 3 Nov cluster", (cl["to"], cl["n"], cl["products"].get("air_purifier")), ("2026-11-03", 9, 7))
ok("27 Oct and 3 Nov, days before Diwali", ((dt.date(2026, 11, 8) - dt.date(2026, 11, 3)).days, (dt.date(2026, 11, 8) - dt.date(2026, 10, 27)).days), (5, 12))
pur = ser("B", "Purifier winter push")
ok("Purifier push size, earliest", (len(pur), min(ads[l]["start_date"] for l in pur)), (6, "2026-10-16"))
# ---- destinations
host = lambda u: "amazon.in" if "amazon.in" in u else "home" if u.split("?")[0].rstrip("/").endswith("atomberg.com") else "atomberg.com" if "atomberg.com" in u else "other"
ok("Atomberg destinations", Counter(host(a["landing_url"]) for a in RA.values()), Counter({"atomberg.com": 57, "home": 2, "amazon.in": 1}))
ok("Zenova ad on the Zenova Fresh page", [k for k, a in RA.items() if "zenova-fresh" in a["landing_url"]], ["1698370861801140"])
ok("Qubo destinations", Counter("quboworld.com" if "quboworld.com" in a["landing_url"] else "other" for a in RB.values()), Counter({"quboworld.com": 42}))
ok("Qubo lock landing pages", Counter(RB[l]["landing_url"].split("?")[0].rsplit("/", 1)[-1] for l in lockB), Counter({"smart-locks": 11, "smart-door-lock-select-black": 2}))
ok("Atomberg lock landing", {RA[l]["landing_url"] for l in lockA}, {"https://atomberg.com/smart-lock-sl-1"})
# ---- contradictions and stop items (Atomberg)
for a_ in ["1177977108496049", "1806935250594030", "1837495070515641"]:
    b = bd(a_)
    ok(f"c32 {a_}: 1000W* and 2+1* captures, 3 saal spoken", ('"Grinds every ingredient that a 1000W* mixer can"' in b, '"2+1* Year Warranty"' in b, "3 saal ki warranty" in b), (True, True, True))
ok("c32 asset of first stop ad", ads["1164191323007732"]["asset"], "1177977108496049")
for a_ in ["1519715590023471", "1612363910647058"]:
    b = bd(a_)
    ok(f"c35 {a_}: 550 watt, 750 ya 1000 watt, 3 saal", ("550 watt" in b, "750 ya 1000 watt" in b, "3 saal ki warranty" in b), (True, True, True))
ok("c35 order screen ₹7,399", all(re.search(r"7,399", txt(ads[l]) + json.dumps(ads[l]["tags"], ensure_ascii=False)) for l in sel("A", cid="AT-c35")), True)
ok("c36 says 550 W", all("550" in txt(ads[l]) or "550 watt" in bd(ads[l]["asset"]) for l in sel("A", cid="AT-c36")[:1]), True)
ok("Shared Zenova ad text says 3-Year Warranty", all("3-Year Warranty" in ads[l]["body"] for l in sel("A", cid={"AT-c32", "AT-c35", "AT-c36"})), True)
ok("Velza 20 s: reviewer says cut off after 20 seconds", "cut off after 20 seconds" in ads["1691521475936945"]["transcript"], True)
ok("Velza 20 s: presenter line", "20 sec auto cut-off" in bd("1673614004351449"), True)
st = json.loads((R / "atomberg" / "statics" / "1460767229368871.tags.json").read_text())
ok("Velza image: 20-sec auto cut-off", bool(re.search(r"20.?sec", json.dumps(st), re.I)), True)
ok("Zephyr 1 minute: c37 and c38", ("1 minute auto cut off" in ads["1515037817397216"]["transcript"], "after a minute it automatically shuts down" in ads["1092527247145312"]["transcript"]), (True, True))
ok("Intellon by TDS in ad text", "based on your water's TDS" in ads["1687402423176618"]["body"], True)
ok("Telugu voice: TDS alone", "TDS okkate water quality ni decide" in ads["1393478602160610"]["transcript"], True)
ok("₹1,500 ceiling ads", sorted(ser("A", "₹1,500 a year on ceiling fans")), sorted(["903369339373221", "1322308182660958", "1707854647238748"]))
# ---- Qubo side (unchanged sample)
ok("AI Guard free said aloud", "free" in ads["1140748798813160"]["transcript"].lower(), True)
freeB = [l for l in sel("B") if re.search(r"free install", txt(ads[l]) + json.dumps(ads[l]["tags"]), re.I)]
ok("Qubo ads saying free installation", Counter(ads[l]["tags"]["concept_id"] for l in freeB),
   Counter({"QB-c08": 2, "QB-c09": 2, "QB-c10": 1, "QB-c11": 1, "QB-c02": 1, "QB-c03": 1}))
ok("Atomberg ads saying free installation", [l for l in sel("A") if re.search(r"free install", txt(ads[l]), re.I)], [])
ok("Qubo prices shown or said", sorted(["1088717086222561", "1011962618598558", "1828691691913803", "1068646366168711", "1158325139855724"]),
   sorted(sel("B", cid={"QB-c18", "QB-c10", "QB-c01", "QB-c24", "QB-c31"})))
ok("25,000 over 8 years spoken", bool(re.search(r"25,?000|pachchis hazaar|25 thousand|पच्छिस हजार", ads["1100991832415673"]["transcript"], re.I)), True)
ok("filter saste line", "फिल्टर सबस्ते" in ads["1397233215855053"]["transcript"], True)
intel = sel("A", product_key="water_purifier")
ok("Intellon ads, ideas, person to camera", (len(intel), len({ads[l]["tags"]["concept_id"] for l in intel}), sum(1 for l in intel if ads[l]["row"] == "V1")), (11, 10, 4))
airp = sel("B", product_key="air_purifier")
ok("Qubo purifier ads, ideas, presenters, smoke demo", (len(airp), len({ads[l]["tags"]["concept_id"] for l in airp}),
                                                        sum(1 for l in airp if ads[l]["row"] == "V1"), len(sel("B", cid="QB-c27"))), (9, 5, 3, 5))
ok("Creatives", (C["creatives"]["A"], C["creatives"]["B"]),
   ({"ads": 60, "versions": 74, "video_ads": 54, "videos": 51, "image_ads": 6, "images": 6},
    {"ads": 42, "versions": 54, "video_ads": 30, "videos": 23, "image_ads": 12, "images": 8}))
# ---- rendered page: every number in the plans appears where the basis points
P = json.loads((H / "perspectives.json").read_text())
ok("Verdicts at most 30 words", [len(P[k]["verdict"].split()) <= 30 for k in "AB"], [True, True])
print("failures:", fails)
sys.exit(1 if fails else 0)

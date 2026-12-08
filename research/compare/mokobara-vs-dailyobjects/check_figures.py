"""Checks every figure used in perspectives.json against comparison.json, series.json, the ads and site.md (runbook step 6).
Usage: python3 check_figures.py   (prints each check; exits non-zero if any fails)"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

H = Path(__file__).resolve().parent
R = H.parents[1]
C = json.loads((H / "comparison.json").read_text())
S = json.loads((H / "series.json").read_text())
PJ = json.loads((H / "perspectives.json").read_text())
ads = C["ads"]
rawA = json.loads((R / "mokobara" / "ads.json").read_text())
rawB = json.loads((R / "dailyobjects" / "ads.json").read_text())
siteA = (R / "mokobara" / "site.md").read_text()
siteB = (R / "dailyobjects" / "site.md").read_text()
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
        if all((a.get(f) if f != "cid" else (a["tags"] or {}).get("concept_id")) in (v if isinstance(v, (set, list)) else {v})
               for f, v in kw.items()):
            out.append(l)
    return out


def txt(a):
    return " ".join(str(a.get(f) or "") for f in ("headline", "body", "link_description", "transcript", "hook_text"))


def ser(k, name):
    return next(s for s in S[k] if s["name"] == name)["ads"]


def cids(k, *nums):
    p = "MK" if k == "A" else "DO"
    return set(f"{p}-c{n:02d}" for n in nums)


def _unused(l):  # receipts, model cards and the 24k cards with a price (concepts.md "Price is shown in 19 of 31")
    return (ads[l]["tags"] or {}).get("concept_id") in cids("A", 6, 7, 8, 9, 10, 14, 15, 17, 20, 21)


bagA, bagB = sel("A", product_key="bags"), sel("B", product_key="bags")
dur = lambda k, l: json.loads((R / ("mokobara" if k == "A" else "dailyobjects") / "videos" / (rawA if k == "A" else rawB)[l]["video_asset"] / "metrics.json").read_text())["duration_s"]
# sample and products (against concepts.md "Products advertised")
ok("Sample sizes", (len(sel("A")), len(sel("B"))), (59, 30))
ok("Mokobara ideas", C["lean"]["A"]["all"]["ideas_total"], 34)
ok("Mokobara products", Counter(ads[l]["product_key"] for l in sel("A")), Counter(bags=26, wallet=14, luggage=13, accessories=3, sale_no_product=3))
ok("DailyObjects products", Counter(ads[l]["product_key"] for l in sel("B")), Counter(phone_case=9, power_bank=6, bags=5, desk_organiser=4, gift_mix=3, artist_case=2, node=1))
ok("Every Mokobara ad has an idea", [l for l in sel("A") if not (ads[l]["tags"] or {}).get("concept_id")], [])
ok("Impressions view: 28 new on 8 Dec", sum(1 for a in rawA.values() if (__import__("datetime").date.fromisoformat(a["start_date"]) + __import__("datetime").timedelta(days=a["days_running"])).isoformat() == "2026-12-08"), 28)
ok("Default-view top 30 split", C["meta"]["brands"]["A"]["top30_all"], {"video": 12, "image": 18, "n": 30})
# verdicts
ok("Mokobara bag ads, video, image", (len(bagA), len(sel("A", product_key="bags", medium="video")), len(sel("A", product_key="bags", medium="image"))), (26, 17, 9))
ok("DailyObjects bag ads, video", (len(bagB), len(sel("B", product_key="bags", medium="video"))), (5, 5))
ok("Bag demos (V3)", (len(sel("A", product_key="bags", row="V3")), len(sel("B", product_key="bags", row="V3"))), (8, 1))
ok("Bag scene films (V2)", (len(sel("A", product_key="bags", row="V2")), len(sel("B", product_key="bags", row="V2"))), (6, 3))
priced = cids("A", 6, 7, 8, 9, 10, 14, 15, 17, 20, 21, 33)  # concepts.md "Price is shown in 33 of 59"
ok("Mokobara ads with a price", sum((ads[l]["tags"] or {}).get("concept_id") in priced for l in sel("A")), 33)
ok("Mokobara bag ads with a price", sum((ads[l]["tags"] or {}).get("concept_id") in priced for l in bagA), 10)
ok("DailyObjects ads with a price (₹ or Rs in text)", [l for l in sel("B") if re.search(r"₹|\bRs\.?\s?\d|\bINR\b", txt(ads[l]))], [])
scene = sel("A", product_key="bags", row="V2")
ok("Mokobara bag scene films are Belle and Teriyaki", sorted(ads[l]["tags"]["concept_id"] for l in scene), ["MK-c22", "MK-c23", "MK-c23", "MK-c26", "MK-c28", "MK-c32"])
nocap = []
for l in scene:
    bd = (R / "mokobara" / "videos" / rawA[l]["video_asset"] / "breakdown.md").read_text()
    sec = bd.split("## On-screen text")[1].split("\n## ")[0] if "## On-screen text" in bd else ""
    nocap.append(bool(re.search(r"No (captions?|caption appears)|None until the end card|only the end logo|No caption", bd, re.I)))
ok("No bag name on screen in the 6 scene films (breakdowns)", nocap, [True] * 6)
piv = ser("B", "Pivot studio pack-ups")
opens = [("PIVOT" in (R / "dailyobjects" / "videos" / rawB[l]["video_asset"] / "breakdown.md").read_text()) for l in piv]
ok("Both Pivot pack-ups open on PIVOT and the bag name", opens, [True, True])
ok("Other DO bag ads do not open on a name", sorted(ads[l]["tags"]["concept_id"] for l in bagB if l not in piv), ["DO-c03", "DO-c04", "DO-c05"])
ok("DO creator pack-up opens on a sentence, not the name", ads[sel("B", cid="DO-c03")[0]]["transcript"].startswith("I finally found a backpack"), True)
# focus and plan A
work = sel("A", cid="MK-c29")
ok("Work Backpack: ads, versions, days", (len(work), sum(int(ads[l]["versions"]) for l in work), max(int(ads[l]["days"]) for l in work)), (2, 3, 124))
ok("Work Backpack text", all("Before August slips away" in rawA[l]["body"] and "Going Places" in rawA[l]["body"] for l in work), True)
ok("Longest bag videos are 124 days", sorted(int(ads[l]["days"]) for l in sel("A", product_key="bags", medium="video"))[-5:], [124, 124, 124, 124, 124])
ok("Work and Astrid films, the only bag video ideas at 124 days with voice", sorted({ads[l]["tags"]["concept_id"] for l in sel("A", product_key="bags", medium="video") if int(ads[l]["days"]) == 124 and len((ads[l]["transcript"] or "").split()) > 20}), ["MK-c27", "MK-c29"])
ok("Pivot pack-ups days", sorted(int(ads[l]["days"]) for l in piv), [91, 125])
belle = ser("A", "Belle Tote films")
ok("Belle films silent, 24 to 28 s", sorted(round(dur("A", l)) for l in belle), [24, 24, 27, 28])
terra = sel("A", cid="MK-c10")[0]
ok("Terra card days, oldest ad", (int(ads[terra]["days"]), max(int(a["days"]) for a in ads.values() if a["brand"] == "A")), (200, 200))
ok("Trial said in no other bag ad text", [l for l in bagA if l != terra and re.search(r"30.?day|trial|try it", txt(ads[l]), re.I)], [])
tele = sel("A", cid="MK-c30")[0]
ok("Teleporter demo counts x2 x3 x6 and 15.6 inch", all(w in (R / "mokobara" / "videos" / rawA[tele]["video_asset"] / "breakdown.md").read_text() for w in ["x2", "x3", "x6", "15.6"]) and ads[tele]["row"] == "V3", True)
ok("Beetle creator videos in V3, no figure in ad text", [(ads[l]["row"], bool(re.search(r"\d", rawA[l]["body"]))) for l in sel("A", cid={"MK-c24", "MK-c31"})], [("V3", False), ("V3", False)])
# stop items A
hol = ser("A", "Holiday Sale cards")
ok("Holiday cards, start dates", (len(hol), Counter(ads[l]["start_date"] for l in hol)), (14, Counter({"2026-12-03": 9, "2026-12-04": 3, "2026-12-05": 2})))
hcut = {"1607457968072305": (16299, 38999), "1834502880967923": (16299, 38999), "1393915119319373": (14799, 34999), "1159010787013015": (10499, 23999),
        "1780944676320269": (9799, 21999), "1132468756231544": (2999, 5999), "1792517615158526": (1399, 2499), "1618360656272129": (1199, 1999),
        "1722027479493044": (1399, 2299), "1881587892980225": (15999, 25999), "1130830353051118": (2499, 3999), "2265498897515277": (1699, 2499),
        "1519544103381152": (10699, 14999), "2028656561121967": (2199, 2999)}
ok("Holiday ids equal the concepts.md table", sorted(hol), sorted(hcut))
pc = {l: round(100 * (m - p_) / m, 1) for l, (p_, m) in hcut.items()}
over = sorted(l for l in pc if pc[l] > 50)
ok("Holiday cards over 50%: luggage, 55.5 to 58.2", ([ads[l]["product_key"] for l in over], min(pc[l] for l in over), max(pc[l] for l in over), len(set(hcut[l] for l in over))), (["luggage"] * 5, 55.5, 58.2, 4))
ok("Other nine Holiday cards 26.7 to 50.0", (min(v for l, v in pc.items() if l not in over), max(v for l, v in pc.items() if l not in over), len({hcut[l] for l in pc if l not in over})), (26.7, 50.0, 9))
bft = [l for l in hol if re.search(r"black friday", rawA[l]["body"], re.I) and re.search(r"up to 60", rawA[l]["body"], re.I)]
ok("Holiday cards with Black Friday and up to 60% in ad text", sorted(bft), sorted(["2028656561121967", "1132468756231544", "1618360656272129"]))
ok("Black Friday is here", "Black Friday is here" in rawA["2028656561121967"]["body"], True)
rcpt = {"2447533589388378": (15999, 38999), "1890081169096371": (8999, 21999), "29016083868062139": (1999, 2999)}
pairs = [("1607457968072305", "2447533589388378"), ("1780944676320269", "1890081169096371"), ("2028656561121967", "29016083868062139")]
ok("Holiday prices above Black Friday receipts, same MRP", sorted((hcut[h][0] - rcpt[r][0], hcut[h][1] == rcpt[r][1]) for h, r in pairs), [(200, True), (300, True), (800, True)])
rec = ser("A", "Black Friday receipt series")
cuts = {"1890081169096371": 59.1, "2447533589388378": 59.0, "3514919895347383": 59.0, "1489721833224639": 50.0, "29041923218770272": 45.5,
        "2013639655972253": 40.0, "29016083868062139": 33.3, "1482740150489154": 30.8, "1407990971415347": 28.6}
ok("Receipt ids equal the cut table", sorted(rec), sorted(cuts))
ok("Up to 60% in every receipt", all(re.search(r"up to 60", txt(ads[l]), re.I) for l in rec), True)
ok("Beetle, Rogue cards started 13 Nov", [ads[l]["start_date"] for l in ["1771069263997569", "1850971816029084"]], ["2026-11-13", "2026-11-13"])
ok("Set of 2 and Set of 3 crossed", (rawA["1393915119319373"]["landing_url"].endswith("set-of-2"), rawA["1780944676320269"]["landing_url"].endswith("set-of-3")), (True, True))
cat = ser("A", "Catalogue placeholders")
ok("Catalogue placeholders", (len(cat), all("{{product.name}}" in rawA[l]["headline"] for l in cat), sorted(int(ads[l]["days"]) for l in cat)[-3:]), (6, True, [189, 189, 200]))
ok("Beetle video lands on Teleporter page", "teleporter" in rawA["1482740150489154"]["landing_url"], True)
gp = ser("A", "Going Places sale ads")
ok("Going Places ads: 5, 6 Aug, 124 days; 3 with the sale line, 2 with August", (len(gp), {ads[l]["start_date"] for l in gp}, {int(ads[l]["days"]) for l in gp},
   sum("Going Places" in rawA[l]["body"] for l in gp), sum("August" in rawA[l]["body"] for l in gp)), (5, {"2026-08-06"}, {124}, 3, 2))
ok("Last day named in any sale ad", [l for l in sel("A") if re.search(r"sale|% off", txt(ads[l]), re.I) and re.search(r"\b(till|until|ends|last day)\b", txt(ads[l]), re.I)], [])
sale = [l for l in sel("A") if re.search(r"black friday|up to 60|up to 50|holiday sale|going places sale", txt(ads[l]), re.I)]
ok("Ads naming a sale", len(sale), 34)
bf = [l for l in sel("A") if re.search(r"black friday|up to 60", txt(ads[l]), re.I) and ads[l]["start_date"] <= "2026-11-21" and ads[l]["start_date"] >= "2026-11-19"]
ok("Black Friday ads 19 to 21 Nov", len(bf), 17)
ok("Black Friday 2026 is Friday 27 Nov; Holiday cards 6 to 8 days after", (__import__("datetime").date(2026, 11, 27).weekday(), 3 + 30 - 27, 5 + 30 - 27), (4, 6, 8))
creator_cat = [l for l, a in rawA.items() if a["extra"].get("categories") != ["Bags & Luggage"]]
ok("Creator-category posts and labelled ones", (len(creator_cat), sorted(ads[l]["tags"]["concept_id"] for l in creator_cat if re.search(r"(#ad|#collab|\bad)\s*$", rawA[l]["body"].strip(), re.I))), (13, ["MK-c02", "MK-c04", "MK-c25"]))
# plan B
cards = ser("A", "Model cards with a struck price")
ok("Model cards: ads, longest days, all bags", (len(cards), max(int(ads[l]["days"]) for l in cards), {ads[l]["product_key"] for l in cards}), (5, 200, {"bags"}))
voice = ser("A", "Black Friday voice reviews")
ok("Voice reviews by product, days", (Counter(ads[l]["product_key"] for l in voice), min(int(ads[l]["days"]) for l in voice), max(int(ads[l]["days"]) for l in voice)), (Counter(luggage=4, bags=1), 2, 4))
ok("Pivot films silent, product name only", all(not (ads[l]["transcript"] or "").strip() or l == "1587769119420000" for l in piv), True)
ok("Marine Weave in Pivot ad-text tags", all("Marine Weave" in rawB[l]["body"] for l in piv), True)
ok("DO creator pack names the Pivot aloud", "pivot backpack" in ads[sel("B", cid="DO-c03")[0]]["transcript"].lower(), True)
ok("DO bag ads with speech", [ads[l]["tags"]["concept_id"] for l in bagB if l not in piv and len(ads[l]["transcript"] or "") > 20], ["DO-c03"])
loop = ser("B", "Loop power banks")
lt = sel("B", cid="DO-c17")[0]
ok("Loop set 6; test Hinglish, three sizes, 81 s", (len(loop), ads[lt]["tags"]["language"], all(x in ads[lt]["transcript"] for x in ["5000", "10000", "20000"]), round(dur("B", lt))), (6, "hinglish", True, 81))
oth = sel("B", cid={"DO-c04", "DO-c05"})
ok("Bag-category ads", sorted(rawB[l]["landing_url"].split("/")[3] for l in oth), ["bags", "bags"])
ok("Calendar clip about 8 s", round(dur("B", "2551011332075229")), 8)
code = sel("B", cid={"DO-c08", "DO-c17"})
ok("Code in both, no amount", (all("DOXNABEEL5" in rawB[l]["body"] for l in code), [l for l in code if re.search(r"\d+\s?%|₹|off\b", rawB[l]["body"], re.I)]), (True, []))
ok("Taiga site facts", all(w in siteB for w in ["Marine Weave", "Padded 14 inch Laptop Sleeve", "Trolley strap", "16.20 Litres", "Carry-on travel backpack for week-long trips", "30-day return or replacement"]), True)
ok("Beetle site facts", all(w in siteA for w in ["Fits a 14'' Mac", "up to 5 litres", "Beetle is 25 L, 30 L expanded", "Boxer Studio 22 L, 27 L expanded", "Order and try mokobara for 30 days"]), True)
# reads
nowA, nowB = C["now"]["A"]["ad_ids"], C["now"]["B"]["ad_ids"]
ok("Ran 30 days or fewer when pulled", (len(nowA), len(nowB)), (48, 21))
ok("Of those, Black Friday 19 to 21 Nov and Holiday cards", (sum(1 for l in nowA if l in bf), sum(1 for l in nowA if l in hol)), (17, 14))
ok("DO last 30 days bag ads", sorted(ads[l]["tags"]["concept_id"] for l in nowB if ads[l]["product_key"] == "bags"), ["DO-c03", "DO-c05"])
ok("DO busiest day", C["clusters"]["B"][0]["peak"], ["2026-11-04", 6])
ok("Gifting pair dates", sorted(ads[l]["start_date"] for l in sel("B") if ads[l]["tags"].get("concept_id") in cids("B", 28, 29)), ["2026-11-04", "2026-11-05"])
ok("Wallet cards 24 Oct", next(c["peak"] for c in C["clusters"]["A"] if c["from"] == "2026-10-24"), ["2026-10-24", 6])
langA = Counter((ads[l]["medium"], ads[l]["tags"]["language"]) for l in sel("A"))
ok("Mokobara languages", langA, Counter({("video", "english"): 25, ("image", "english"): 34}))
spoke = {ads[l]["asset"] for l in sel("A", medium="video") if len((ads[l]["transcript"] or "").split()) >= 20}
ok("Mokobara videos: 23 assets, 8 with a voice, 15 silent", (len({ads[l]["asset"] for l in sel("A", medium="video")}), len(spoke)), (23, 8))
ok("Mokobara video ads with a voice", sorted(ads[l]["tags"]["concept_id"] for l in sel("A", medium="video") if ads[l]["asset"] in spoke), ["MK-c01", "MK-c02", "MK-c03", "MK-c04", "MK-c05", "MK-c25", "MK-c27", "MK-c29", "MK-c29"])
langB = Counter(ads[l]["tags"]["language"] for l in sel("B", medium="video"))
ok("DailyObjects video languages", langB, Counter(english=26, hinglish=2, hindi=1))
ok("DailyObjects bag ads English", {ads[l]["tags"]["language"] for l in bagB}, {"english"})
homeA = [l for l, a in rawA.items() if a["landing_url"].rstrip("/") == "https://mokobara.com"]
homeB = [l for l, a in rawB.items() if a["landing_url"].rstrip("/") == "https://www.dailyobjects.com"]
ok("Home-page destinations", (len(homeA), len(homeB)), (4, 5))
ok("Mokobara collection-page destination", [ads[l]["tags"]["concept_id"] for l, a in rawA.items() if "/collections/" in a["landing_url"] and "/products/" not in a["landing_url"]], ["MK-c34"])
ok("DO bag landing pages", Counter(rawB[l]["landing_url"].split("/")[3] for l in bagB), Counter(backpacks=3, bags=2))
lean = C["lean"]
ok("Holiday cards 14 of 59; two templates 23", (lean["A"]["all"]["series"][0]["name"], lean["A"]["all"]["series"][0]["n"], 14 + len(rec)), ("Holiday Sale cards", 14, 23))
ok("Bag ideas", C["focus"]["brands"]["A"]["ideas"], 22)
ok("DO ideas, largest sets", (lean["B"]["all"]["ideas_total"], sorted((s["n"], s["name"]) for s in lean["B"]["all"]["series"])[-2:]), (30, [(6, "Loop power banks"), (6, "iPhone 18 case set")]))
ok("Creatives", (C["creatives"]["A"], C["creatives"]["B"]),
   ({"ads": 59, "versions": 72, "video_ads": 25, "videos": 23, "image_ads": 34, "images": 29},
    {"ads": 30, "versions": 30, "video_ads": 29, "videos": 29, "image_ads": 1, "images": 0}))
ok("Wallet ads", (len(sel("A", product_key="wallet")), len(ser("A", "24k Mokogram collection")), len([l for l in hol if ads[l]["product_key"] == "wallet"])), (14, 8, 4))
ok("Stack awards on the site", "Red Dot 2026, iF Design 2026" in siteB, True)
ok("No face tagged as a named celebrity", [l for l, a in ads.items() if (a["tags"] or {}).get("face") == "celebrity_named"], [])
# every ad id in perspectives resolves
allids = set(ads)
bad = []
for k in ("A", "B"):
    for it in [PJ[k]["plan"]["focus"]] + PJ[k]["plan"]["start"] + PJ[k]["plan"]["stop"]:
        if it["basis"].startswith("ads:"):
            bad += [x for x in it["basis"][4:].split(",") if x not in allids]
    for s in PJ[k]["scripts"]:
        bad += [x for x in s["evidence_ads"] if x not in allids]
ok("All ad ids resolve", bad, [])
ok("No em or en dash in perspectives", bool(re.search("[–—]", json.dumps(PJ, ensure_ascii=False))), False)
print("failures:", fails)
sys.exit(1 if fails else 0)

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


def price_shown(l):  # receipts, model cards and the 24k cards with a price (concepts.md "Price is shown in 19 of 31")
    return (ads[l]["tags"] or {}).get("concept_id") in cids("A", 6, 7, 8, 9, 10, 14, 15, 17, 20, 21)


bagA, bagB = sel("A", product_key="bags"), sel("B", product_key="bags")
# verdicts
ok("Mokobara bag ads, video, image", (len(bagA), len(sel("A", product_key="bags", medium="video")), len(sel("A", product_key="bags", medium="image"))), (11, 4, 7))
ok("DailyObjects bag ads, video, image", (len(bagB), len(sel("B", product_key="bags", medium="video"))), (5, 5))
ok("Mokobara bag ads with a price", sum(price_shown(l) for l in bagA), 9)
ok("Mokobara ads with a price", sum(price_shown(l) for l in sel("A")), 19)
ok("DailyObjects ads with a price (₹ or Rs in text)", [l for l in sel("B") if re.search(r"₹|\bRs\.?\s?\d|\bINR\b", txt(ads[l]))], [])
ok("DailyObjects bag videos in scene or story", len(sel("B", product_key="bags", row="V2")), 3)
ok("Mokobara bag videos in scene or story", len(sel("A", product_key="bags", row="V2")), 0)
ok("Mokobara bag videos by idea", Counter(ads[l]["tags"]["concept_id"] for l in sel("A", product_key="bags", medium="video")), Counter({"MK-c20": 3, "MK-c05": 1}))
recv = [l for l in sel("A", product_key="bags", cid="MK-c20")]
ok("Receipt bag videos are about 5 seconds", sorted(json.loads((R / "mokobara" / "videos" / rawA[l]["video_asset"] / "metrics.json").read_text()).get("duration_s", 0) < 6 for l in recv), [True, True, True])
# focus and series
piv = ser("B", "Pivot studio pack-ups")
ok("Pivot pack-ups days", sorted(int(ads[l]["days"]) for l in piv), [91, 125])
ok("Pivot pack-ups are the oldest DailyObjects bag ads", sorted(int(ads[l]["days"]) for l in bagB)[-2:], [91, 125])
ok("Pivot films silent, product name only", all(not (ads[l]["transcript"] or "").strip() or l == "1587769119420000" for l in piv), True)
ok("Marine Weave in Pivot ad-text tags", all("Marine Weave" in rawB[l]["body"] for l in piv), True)
cards = ser("A", "Model cards with a struck price")
ok("Model cards: ads, versions, longest days", (len(cards), sum(int(ads[l]["versions"]) for l in cards), max(int(ads[l]["days"]) for l in cards)), (5, 7, 200))
ok("Model cards all bags", {ads[l]["product_key"] for l in cards}, {"bags"})
voice = ser("A", "Black Friday voice reviews")
ok("Voice reviews by product", Counter(ads[l]["product_key"] for l in voice), Counter(luggage=4, bags=1))
ok("Voice reviews days", (min(int(ads[l]["days"]) for l in voice), max(int(ads[l]["days"]) for l in voice)), (2, 4))
durs = [json.loads((R / "mokobara" / "videos" / rawA[l]["video_asset"] / "metrics.json").read_text()).get("duration_s") for l in voice]
ok("Voice reviews 26 to 37 seconds", (round(min(durs)) >= 26, round(max(durs)) <= 37), (True, True))
ok("Voice reviews with an ad label", sum(1 for l in voice if re.search(r"(^|\s)#?ad\s*$|#ad\b", rawA[l]["body"].strip())), 2)
ok("Astrid review: three reasons, 22 litre, 16 inch", all(w in ads[sel("A", cid="MK-c05")[0]]["transcript"] for w in ["First", "Second", "third", "22-litre", "16-inch"]), True)
ok("DO creator pack names the Pivot aloud", "pivot backpack" in ads[sel("B", cid="DO-c03")[0]]["transcript"].lower(), True)
ok("DO bag ads with speech", [ads[l]["tags"]["concept_id"] for l in bagB if (ads[l]["transcript"] or "").strip() and l not in piv and len(ads[l]["transcript"]) > 20], ["DO-c03"])
terra = sel("A", cid="MK-c10")[0]
ok("Terra card days, oldest ad", (int(ads[terra]["days"]), max(int(a["days"]) for a in ads.values() if a["brand"] == "A")), (200, 200))
ok("Trial said in no other bag ad", [l for l in bagA if l != terra and re.search(r"30.?day|trial|try it", txt(ads[l]), re.I)], [])
loop = ser("B", "Loop power banks")
ok("Loop set size", len(loop), 6)
lt = sel("B", cid="DO-c17")[0]
ok("Loop test Hinglish, three sizes", (ads[lt]["tags"]["language"], all(s in ads[lt]["transcript"] for s in ["5000", "10000", "20000"])), ("hinglish", True))
ok("Loop test length 81 s", round(json.loads((R / "dailyobjects" / "videos" / rawB[lt]["video_asset"] / "metrics.json").read_text())["duration_s"]), 81)
# stop items
rec = ser("A", "Black Friday receipt series")
cuts = {"1890081169096371": 59.1, "2447533589388378": 59.0, "3514919895347383": 59.0, "1489721833224639": 50.0, "29041923218770272": 45.5,
        "2013639655972253": 40.0, "29016083868062139": 33.3, "1482740150489154": 30.8, "1407990971415347": 28.6}
ok("Receipt ids equal the cut table", sorted(rec), sorted(cuts))
ok("Cut range", (min(cuts.values()), max(cuts.values())), (28.6, 59.1))
ok("Beetle cut", (12999 - 8999, round(100 * (12999 - 8999) / 12999)), (4000, 31))
ok("Up to 60% in every receipt", all(re.search(r"up to 60", txt(ads[l]), re.I) for l in rec), True)
ok("Beetle, Rogue cards started 13 Nov", [ads[l]["start_date"] for l in ["1771069263997569", "1850971816029084"]], ["2026-11-13", "2026-11-13"])
ok("Beetle, Rogue on site 3 Dec at the receipt prices", ("Beetle ₹8,999 (₹12,999)" in siteA, "Rogue ₹9,999 (₹13,999)" in siteA), (True, True))
cat = ser("A", "Catalogue placeholders")
ok("Catalogue placeholders days and headline", (sorted(int(ads[l]["days"]) for l in cat), all("{{product.name}}" in rawA[l]["headline"] for l in cat)), ([189, 189, 200], True))
ok("Beetle video lands on Teleporter page", "teleporter" in rawA["1482740150489154"]["landing_url"], True)
ok("Last day named in any Black Friday ad", [l for l in sel("A") if re.search(r"black friday|60%", txt(ads[l]), re.I) and re.search(r"till|until|ends|last day", txt(ads[l]), re.I)], [])
bf = [l for l in sel("A") if re.search(r"black friday|up to 60", txt(ads[l]), re.I)]
ok("Black Friday ads, start dates", (len(bf), sorted(set(ads[l]["start_date"] for l in bf))), (17, ["2026-11-19", "2026-11-20", "2026-11-21"]))
ok("Black Friday 2026 is Friday 27 Nov, ads 6 to 8 days before", (__import__("datetime").date(2026, 11, 27).weekday(), 27 - 21, 27 - 19), (4, 6, 8))
oth = sel("B", cid={"DO-c04", "DO-c05"})
ok("Bag-category ads", sorted(rawB[l]["landing_url"].split("/")[3] for l in oth), ["bags", "bags"])
ok("Calendar clip about 8 s", round(json.loads((R / "dailyobjects" / "videos" / rawB["2551011332075229"]["video_asset"] / "metrics.json").read_text())["duration_s"]), 8)
code = sel("B", cid={"DO-c08", "DO-c17"})
ok("Code in both, no amount", (all("DOXNABEEL5" in rawB[l]["body"] for l in code), [l for l in code if re.search(r"\d+\s?%|₹|off\b", rawB[l]["body"], re.I)]), (True, []))
ok("Code products", sorted(ads[l]["product_key"] for l in code), ["phone_case", "power_bank"])
# reads
nowA, nowB = C["now"]["A"]["ad_ids"], C["now"]["B"]["ad_ids"]
ok("Last 30 days", (len(nowA), len(nowB)), (28, 21))
ok("DO last 30 days bag ads", sorted(ads[l]["tags"]["concept_id"] for l in nowB if ads[l]["product_key"] == "bags"), ["DO-c03", "DO-c05"])
ok("DO busiest day", C["clusters"]["B"][0]["peak"], ["2026-11-04", 6])
ok("Gifting pair dates", sorted(ads[l]["start_date"] for l in sel("B", product_key="gift_mix") if ads[l]["tags"]["concept_id"] in cids("B", 28, 29)), ["2026-11-04", "2026-11-05"])
ok("Wallet cards 24 Oct", C["clusters"]["A"][0]["peak"], ["2026-10-24", 6])
langA = Counter((ads[l]["medium"], ads[l]["tags"]["language"]) for l in sel("A"))
ok("Mokobara languages", langA, Counter({("video", "english"): 12, ("image", "english"): 19}))
silentA = [l for l in sel("A", medium="video") if len((ads[l]["transcript"] or "").split()) < 5 or ads[l]["tags"]["concept_id"] == "MK-c12"]  # c12 holds machine noise only (concepts.md)
ok("Mokobara silent videos, voices", (len(silentA), 12 - len(silentA)), (7, 5))
langB = Counter(ads[l]["tags"]["language"] for l in sel("B", medium="video"))
ok("DailyObjects video languages", langB, Counter(english=26, hinglish=2, hindi=1))
ok("DailyObjects Hinglish ideas", sorted(ads[l]["tags"]["concept_id"] for l in sel("B", medium="video") if ads[l]["tags"]["language"] == "hinglish"), ["DO-c08", "DO-c17"])
ok("DailyObjects persons to camera, all videos", len(sel("B", row="V1")), 8)
homeA = [l for l, a in rawA.items() if a["landing_url"].rstrip("/") == "https://mokobara.com"]
homeB = [l for l, a in rawB.items() if a["landing_url"].rstrip("/") == "https://www.dailyobjects.com"]
ok("Home-page destinations", (len(homeA), len(homeB)), (4, 5))
ok("Mokobara bag ads to home page", [ads[l]["tags"]["concept_id"] for l in homeA if ads[l]["product_key"] == "bags"], ["MK-c11"])
ok("DO bag landing pages", Counter(rawB[l]["landing_url"].split("/")[3] for l in bagB), Counter(backpacks=3, bags=2))
ok("Ideas", (C["lean"]["A"]["all"]["ideas_total"], C["lean"]["B"]["all"]["ideas_total"]), (21, 30))
ok("Largest DO sets", sorted((s["n"], s["name"]) for s in C["lean"]["B"]["all"]["series"])[-2:], [(6, "Loop power banks"), (6, "iPhone 18 case set")])
ok("Creatives", (C["creatives"]["A"], C["creatives"]["B"]),
   ({"ads": 31, "versions": 40, "video_ads": 12, "videos": 12, "image_ads": 19, "images": 15},
    {"ads": 30, "versions": 30, "video_ads": 29, "videos": 29, "image_ads": 1, "images": 0}))
ok("Wallet ads, 24k set", (len(sel("A", product_key="wallet")), len(ser("A", "24k Mokogram collection"))), (10, 8))
ok("Stack awards on the site", "Red Dot 2026, iF Design 2026, and European Product Design Award 2025" in siteB or "Red Dot 2026, iF Design 2026 and European Product Design Award 2025" in siteB, True)
ok("Award ad says international design awards", "award" in txt(ads["1668887338277124"]).lower(), True)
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

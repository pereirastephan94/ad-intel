"""Seventh version, 12 Dec 2026 (Mokobara 79 ads in 44 ideas, DailyObjects 83 in 79). Checks every figure used in perspectives.json against comparison.json, series.json, the ads and site.md (runbook step 6).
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
ok("Sample sizes", (len(sel("A")), len(sel("B"))), (79, 83))
ok("Mokobara ideas", C["lean"]["A"]["all"]["ideas_total"], 44)
ok("Mokobara products", Counter(ads[l]["product_key"] for l in sel("A")), Counter(bags=40, wallet=16, luggage=16, accessories=4, sale_no_product=3))
ok("DailyObjects products", Counter(ads[l]["product_key"] for l in sel("B")), Counter(phone_case=20, artist_case=13, bags=17, power_bank=10, node=7, desk_organiser=5, gift_mix=4, watch_strap=3, charging_station=3, tech_organiser=1))
want_b = {"phone_case": [6, 7, 8, 9, 10, 11, 12, 13, 14, 34, 36, 46, 48, 50, 55, 60, 61, 69, 74, 75], "charging_station": [62, 77], "artist_case": [15, 16, 31, 32, 33, 35, 37, 39, 40, 43, 45, 52, 56],
          "bags": [1, 2, 3, 4, 5, 41, 42, 53, 54, 59, 63, 64, 66, 68, 78], "power_bank": [17, 18, 19, 20, 21, 44, 47, 76], "desk_organiser": [24, 25, 26, 27, 38],
          "gift_mix": [28, 29, 30, 58], "node": [23, 49, 57, 70, 71, 73, 79], "watch_strap": [51, 65, 67], "tech_organiser": [72]}
inv_b = {f"DO-c{n:02d}": k for k, v in want_b.items() for n in v}
ok("Every DailyObjects idea maps to its concepts.md product", [l for l in sel("B") if l != "3068383610032307" and inv_b.get(ads[l]["tags"].get("concept_id")) != ads[l]["product_key"]], [])
ok("DailyObjects ideas and the unwritten DCO ad", (C["lean"]["B"]["all"]["ideas_total"], ads["3068383610032307"]["product_key"]), (79, "power_bank"))
ok("DCO ad c22 has no creative to read (no video asset, no still)", (rawB["3068383610032307"].get("video_asset"), ads["3068383610032307"]["tags"].get("concept_id")), (None, None))
cm = (R / "dailyobjects" / "concepts.md").read_text()
sil_line = next(x for x in cm.splitlines() if x.startswith("- **Silent films**"))
silent_c = set(re.findall(r"c\d\d", sil_line.split("c43 has")[0]))
new_line = next(x for x in cm.splitlines() if x.startswith("- **Silent or music-only**"))
silent_c |= set(re.findall(r"c\d\d", new_line.split("have no speech")[1].split(";")[0]))
silentB = [l for l in sel("B") if (ads[l]["tags"] or {}).get("concept_id", "x")[3:] in silent_c]
ok("DailyObjects silent ads (concepts.md, 32 + 8 new)", len(silentB), 40)
ok("Silent ads print no script", [l for l in silentB if (ads[l].get("transcript") or "").strip()], [])
ok("Speech languages of the other 34 videos", Counter(ads[l]["tags"]["language"] for l in sel("B", medium="video") if l not in silentB), Counter(english=28, hinglish=4, hindi=1, **{"regional:japanese": 1}))
want_a = {"bags": [6, 7, 8, 9, 10, 11, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 34, 35, 36, 37, 38, 40, 41, 42], "luggage": [1, 2, 3, 4],
          "wallet": [12, 13, 14, 15, 16, 17, 39], "sale_no_product": [18, 19]}
inv_a = {f"MK-c{n:02d}": k for k, v in want_a.items() for n in v}
ok("Every single-product Mokobara idea maps to its concepts.md product", [l for l in sel("A") if (ads[l]["tags"] or {}).get("concept_id") in inv_a and inv_a[ads[l]["tags"]["concept_id"]] != ads[l]["product_key"]], [])
ok("c05 tote voice review is a bag ad", ads["1945273759767684"]["product_key"], "bags")
ok("Every Mokobara ad has an idea", [l for l in sel("A") if not (ads[l]["tags"] or {}).get("concept_id")], [])
ok("Impressions view: 28 new on 8 Dec", sum(1 for a in rawA.values() if (__import__("datetime").date.fromisoformat(a["start_date"]) + __import__("datetime").timedelta(days=a["days_running"])).isoformat() == "2026-12-08"), 28)
ok("11 Dec: 16 new (8 video view, 8 meme view); 22 in the video view, 15 in the meme view", (sum(1 for a in rawA.values() if (__import__("datetime").date.fromisoformat(a["start_date"]) + __import__("datetime").timedelta(days=a["days_running"])).isoformat() == "2026-12-11"), sum(1 for a in rawA.values() if "video" in (a.get("sample_views") or {})), sum(1 for a in rawA.values() if "meme" in (a.get("sample_views") or {}))), (16, 22, 15))
ok("DailyObjects meme views: 7 image ads started 20 Jul to 9 Dec, plus the Loft re-run of 11 Dec", (len([l for l, a in rawB.items() if "meme" in (a.get("sample_views") or {})]), min(a["start_date"] for a in rawB.values() if "meme" in (a.get("sample_views") or {})), sorted(a["start_date"] for a in rawB.values() if "meme" in (a.get("sample_views") or {}))[-2:]), (8, "2026-07-20", ["2026-12-09", "2026-12-11"]))
ok("Default-view top 30 split", C["meta"]["brands"]["A"]["top30_all"], {"video": 12, "image": 18, "n": 30})
impB = sorted((a["sample_views"]["all"], l) for l, a in rawB.items() if "all" in (a.get("sample_views") or {}))
ok("DailyObjects impressions view: 29 ranked, 1 to 29, 15 new videos", ([r for r, _ in impB], sum(1 for _, l in impB if "video" not in rawB[l]["sample_views"] and "meme" not in rawB[l]["sample_views"])), (list(range(1, 30)), 15))
ok("Impressions view split and first ads", (C["meta"]["brands"]["B"]["top30_all"], [ads[l]["tags"].get("concept_id") for _, l in impB[:2]], impB[6][1]), ({"video": 24, "image": 5, "n": 29}, ["DO-c64", "DO-c63"], "1121538427365932"))
new16 = [l for l, a in rawB.items() if (__import__("datetime").date.fromisoformat(a["start_date"]) + __import__("datetime").timedelta(days=a["days_running"])).isoformat() == "2026-12-12"]
nv16 = [l for l in new16 if rawB[l].get("video_asset")]
ok("16 added late 11 Dec: 15 videos started 21 Aug to 7 Dec, plus the Loft re-run", (len(new16), len(nv16), min(rawB[l]["start_date"] for l in nv16), max(rawB[l]["start_date"] for l in nv16), sorted(set(new16) - set(nv16))), (16, 15, "2026-08-21", "2026-12-07", ["1138848682392949"]))
CREATOR_NEW = cids("B", 66, 68, 70, 71, 72, 73, 74, 75, 76, 77, 78)
ok("Brief: 11 of 15 new videos creator-style (concepts.md list)", (len(CREATOR_NEW), all(ads[l]["tags"]["concept_id"] in cids("B", *range(65, 80)) for l in nv16)), (11, True))
ok("Brief: 8 of 15 new videos have no speech", sum(l in silentB for l in nv16), 8)
node = sel("B", product_key="node")
ok("Brief: Node 7 ads, 4 new, four lines", (len(node), sorted(ads[l]["start_date"] for l in node if l in nv16)), (7, ["2026-11-19", "2026-11-30", "2026-12-04", "2026-12-05"]))
lines4 = {"2384128955749962": "Lego", "1162483513309310": "built around your life", "2224674031788838": "the smartest charger", "2675989416182885": "Power No Longer Has A Fixed Address"}
ok("Node lines in the ads", all(w in (ads[l]["transcript"] or "") + (ads[l]["hook_text"] or "") for l, w in lines4.items() if l != "2224674031788838") and "smartest charger" in ads["2224674031788838"]["hook_text"], True)
UNN = ["30407627875504575", "2224674031788838", "1122942750577487", "1134908429504092", "2675989416182885"]
ok("Brief: 5 new videos never name the product on screen (DO-c68, c73, c76, c78, c79)", sorted(ads[l]["tags"]["concept_id"] for l in UNN), ["DO-c68", "DO-c73", "DO-c76", "DO-c78", "DO-c79"])
ok("c79 has no ad text; c78 names no bag", (rawB["2675989416182885"]["body"], bool(re.search(r"idyll", rawB["1134908429504092"]["body"] + (ads["1134908429504092"]["transcript"] or ""), re.I))), ("", False))
ok("c71 shows a reviewer's ₹8,05,000 tech spend, not a product price", ("TOTAL SPENT ON TECH ₹8,05,000" in (R / "dailyobjects" / "videos" / "1463022599319351" / "breakdown.md").read_text(), "8,05,000" in json.dumps(PJ, ensure_ascii=False)), (True, True))
ok("Pivot note says oldest bag videos, not oldest bag ads", "oldest bag ads" in json.dumps(S, ensure_ascii=False), False)
# verdicts
ok("Mokobara bag ads, video, image", (len(bagA), len(sel("A", product_key="bags", medium="video")), len(sel("A", product_key="bags", medium="image"))), (40, 24, 16))
ok("DailyObjects bag ads, video, silent", (len(bagB), len(sel("B", product_key="bags", medium="video")), sum(l in silentB for l in bagB)), (17, 14, 12))
ok("Bag demos (V3)", (len(sel("A", product_key="bags", row="V3")), len(sel("B", product_key="bags", row="V3"))), (11, 4))
ok("Bag scene films (V2)", (len(sel("A", product_key="bags", row="V2")), len(sel("B", product_key="bags", row="V2"))), (10, 8))
priced = cids("A", 6, 7, 8, 9, 10, 14, 15, 17, 20, 21, 33, 43, 44)  # concepts.md "Price is shown in 44 of 79"
ok("Mokobara ads with a price", sum((ads[l]["tags"] or {}).get("concept_id") in priced for l in sel("A")), 44)
ok("Mokobara bag ads with a price", sum((ads[l]["tags"] or {}).get("concept_id") in priced for l in bagA), 16)
ok("DailyObjects ads with a price (₹ or Rs in text)", [l for l in sel("B") if re.search(r"₹|\bRs\.?\s?\d|\bINR\b", txt(ads[l]))], [])
scene = sel("A", product_key="bags", row="V2")
ok("Mokobara bag scene films", sorted(ads[l]["tags"]["concept_id"] for l in scene), ["MK-c22", "MK-c23", "MK-c23", "MK-c26", "MK-c28", "MK-c32", "MK-c35", "MK-c36", "MK-c38", "MK-c41"])
nocap = []
for l in scene:
    bd = (R / "mokobara" / "videos" / rawA[l]["video_asset"] / "breakdown.md").read_text()
    sec = bd.split("## On-screen text")[1].split("\n## ")[0] if "## On-screen text" in bd else ""
    nocap.append(bool(re.search(r"No (captions?|caption appears)|None until the end card|only the end logo|No caption|No price, product name|None in the sampled frames", bd, re.I)))
ok("No bag name on screen in the 10 scene films (breakdowns)", nocap, [True] * 10)
piv = ser("B", "Pivot studio pack-ups")
def onscreen(l):
    if not rawB[l].get("video_asset"):
        md = (R / "dailyobjects" / "statics" / f"{l}.md").read_text()
        return md.split("## Words on the image")[1].split("\n## ")[0]
    bd = (R / "dailyobjects" / "videos" / rawB[l]["video_asset"] / "breakdown.md").read_text()
    return bd.split("On-screen text")[1][:600]
named = [l for l in bagB if (not rawB[l].get("video_asset") and re.search(r"IDYLL TOTE", onscreen(l))) or re.search(r"\|\s*0(\.5)?-[0-3](\.\d)?\s*\|[^\n]*(TAIGA|Taiga Backpack)", onscreen(l)) or re.search(r"\"PIVOT\" and \"(TAIGA BACKPACK|LUNAR DAYPACK)\"[^.]*0\.5 to (3|about 2) s", onscreen(l))]
named += [l for l in bagB if re.search(r"\| 0-3 \| Morning walk with DailyObjects\. Ft\. Sand Pivot Orbit Fanny", (R / "dailyobjects" / "videos" / (rawB[l].get("video_asset") or "x") / "breakdown.md").read_text() if rawB[l].get("video_asset") else "")]
ok("DO bag ads with the bag name on screen in 3 s", sorted(ads[l]["tags"]["concept_id"] for l in named), ["DO-c01", "DO-c01", "DO-c02", "DO-c41", "DO-c42", "DO-c63", "DO-c66"])
ok("Other DO bag ads (c03 names it aloud only)", sorted(ads[l]["tags"]["concept_id"] for l in bagB if l not in named), ["DO-c03", "DO-c04", "DO-c04", "DO-c05", "DO-c53", "DO-c54", "DO-c59", "DO-c64", "DO-c68", "DO-c78"])
ok("Plan B stop 1 lists the 9 unnamed bag ads", sorted(PJ["B"]["plan"]["stop"][0]["basis"][4:].split(",")), sorted(l for l in bagB if l not in named and ads[l]["tags"]["concept_id"] != "DO-c03"))
ok("Briefcase cards: no words on the image, placeholder headline, home page", [(onscreen(l).strip(), rawB[l]["headline"], rawB[l]["landing_url"].rstrip("/").split("//")[1]) for l in ["1121538427365932", "2186526818902668"]], [("None.", "{{product.name}}", "www.dailyobjects.com")] * 2)
ok("Idyll image: 144 days, oldest DO ad, no body, a day before the Taiga", (int(ads["2043223553225748"]["days"]), max(int(a["days"] or 0) for a in ads.values() if a["brand"] == "B"), rawB["2043223553225748"]["body"], rawB["2043223553225748"]["start_date"], rawB["1587769119420000"]["start_date"]), (144, 144, "", "2026-07-20", "2026-07-21"))
ok("Idyll site price (11 Dec)", "Space Blue, Carbon Black and Slate Gray Idyll Tote ₹3,499 (₹4,499)" in siteB, True)
ok("Brown backpack film names no bag; Puft only in the link", (not re.search(r"taiga|pivot|puft|lunar", rawB["2432682180834425"]["body"] + onscreen("2432682180834425"), re.I),
   not re.search(r"puft", rawB["1203842235922311"]["body"] + onscreen("1203842235922311"), re.I), "puft" in rawB["1203842235922311"]["landing_url"]), (True, True, True))
ok("No figure on screen in DO bag demos", [l for l in sel("B", product_key="bags", row="V3") if re.search(r"\d+ ?(inch|litre|l\b|mah|%)", onscreen(l), re.I)], [])
ok("No trolley strap or suitcase in any DO bag ad", [l for l in bagB if re.search(r"trolley|suitcase", ((R / "dailyobjects" / "videos" / rawB[l]["video_asset"] / "breakdown.md") if rawB[l].get("video_asset") else (R / "dailyobjects" / "statics" / f"{l}.md")).read_text(), re.I)], [])
ok("Snow clip line", "Pack light. Go far." in onscreen("2877016102682128"), True)
ok("DO creator pack-up opens on a sentence, not the name", ads[sel("B", cid="DO-c03")[0]]["transcript"].startswith("I finally found a backpack"), True)
# focus and plan A
work = sel("A", cid="MK-c29")
ok("Work Backpack: ads, versions, days", (len(work), sum(int(ads[l]["versions"]) for l in work), max(int(ads[l]["days"]) for l in work)), (2, 3, 124))
ok("Work Backpack text", all("Before August slips away" in rawA[l]["body"] and "Going Places" in rawA[l]["body"] for l in work), True)
ok("Longest bag videos are 124 days, then the Sunflower film 119", sorted(int(ads[l]["days"]) for l in sel("A", product_key="bags", medium="video"))[-6:], [119, 124, 124, 124, 124, 124])
astr = sel("A", cid="MK-c27")
ok("Astrid film: 2 ads, 3 versions, 124 days, re-sent 5 Dec, same text", (len(astr), sum(int(ads[l]["versions"]) for l in astr), sorted(ads[l]["start_date"] for l in astr), max(int(ads[l]["days"]) for l in astr), len({rawA[l]["body"] for l in astr}), "Up to 50% off at the Going Places sale" in rawA["1461974075608543"]["body"]), (2, 3, ["2026-08-06", "2026-12-05"], 124, 1, True))
ok("Astrid on the site: 22 to 28 on 3 Dec, 22 or 33 on 11 Dec, Holiday banner", ([round(100 * (8999 - x) / 8999, 1) for x in (6999, 6499, 5999)], "Oatmilk and Morning Affirmations ₹5,999, Grape Expectations ₹6,999" in siteA, "HOLIDAY SALE - UPTO 50% OFF" in siteA, "Astrid ₹6,499 or ₹6,999 by colour (₹8,999)" in siteA), ([22.2, 27.8, 33.3], True, True, True))
ok("Sunflower film placeholder text, 119 days", (rawA["2297062427717211"]["headline"], int(ads["2297062427717211"]["days"])), ("{{product.name}}", 119))
ok("Belle page facts (11 Dec)", all(w in siteA for w in ["Crafted with premium vegan leather", "Fits a 16” MacBook", "Capacity: 18 litres", "Croquette Brown and Croquette Green", "Luggage sleeve secures to any Mokobara luggage"]), True)
ok("Rogue demo: V3, no litres or inch in text", (ads["1766064371710890"]["row"], bool(re.search(r"litre|inch|\d+ ?l\b", txt(ads["1766064371710890"]), re.I))), ("V3", False))
ok("Work and Astrid films, the only bag video ideas at 124 days with voice", sorted({ads[l]["tags"]["concept_id"] for l in sel("A", product_key="bags", medium="video") if int(ads[l]["days"]) == 124 and len((ads[l]["transcript"] or "").split()) > 20}), ["MK-c27", "MK-c29"])
ok("Pivot pack-ups days; Taiga re-list 7 Dec", (sorted(int(ads[l]["days"]) for l in piv), ads["2054484165508748"]["start_date"]), ([3, 91, 125], "2026-12-07"))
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
ok("Holiday cards, start dates", (len(hol), Counter(ads[l]["start_date"] for l in hol)), (21, Counter({"2026-12-03": 13, "2026-12-04": 4, "2026-12-05": 3, "2026-12-08": 1})))
hcut = {"1607457968072305": (16299, 38999), "1834502880967923": (16299, 38999), "1393915119319373": (14799, 34999), "1159010787013015": (10499, 23999),
        "1780944676320269": (9799, 21999), "1132468756231544": (2999, 5999), "1792517615158526": (1399, 2499), "1618360656272129": (1199, 1999),
        "1722027479493044": (1399, 2299), "1881587892980225": (15999, 25999), "1130830353051118": (2499, 3999), "2265498897515277": (1699, 2499),
        "1519544103381152": (10699, 14999), "2028656561121967": (2199, 2999),
        # added 11 Dec (concepts.md "Holiday Sale prices"; site.md "Re-read on 11 Dec")
        "1142979201693225": (6399, 14999), "1760153528862242": (5699, 12999), "2424166721744661": (5299, 10999), "2227700437817055": (12699, 15999),
        "1604519528026788": (2799, 4999), "29313180181671387": (2499, 4999), "1622639582486620": (1799, 2999)}
NEW_HOL = ["1142979201693225", "1760153528862242", "2424166721744661", "2227700437817055", "1604519528026788", "29313180181671387", "1622639582486620"]
ok("Holiday ids equal the concepts.md table", sorted(hol), sorted(hcut))
pc = {l: round(100 * (m - p_) / m, 1) for l, (p_, m) in hcut.items()}
over = sorted(l for l in pc if pc[l] > 50)
ok("Holiday cards over 50%: 8 ads, 7 cards, all luggage, 51.8 to 58.2", ([ads[l]["product_key"] for l in over], min(pc[l] for l in over), max(pc[l] for l in over), len(set(hcut[l] for l in over))), (["luggage"] * 8, 51.8, 58.2, 7))
ok("Of the 7 cards over 50%, 3 are new on 11 Dec; the 7 new cards cut 20.6 to 57.3", (sum(l in NEW_HOL for l in over), min(pc[l] for l in NEW_HOL), max(pc[l] for l in NEW_HOL)), (3, 20.6, 57.3))
ok("Perspectives list exactly the over-50 ads", sorted(PJ["A"]["plan"]["stop"][1]["basis"][4:].split(",")[:8]), over)
ok("The 7 new card prices match site.md on 11 Dec", all(f"| ₹{hcut[l][0]:,}, struck ₹{hcut[l][1]:,} | ₹{hcut[l][0]:,} (₹{hcut[l][1]:,})" in siteA for l in NEW_HOL), True)
ok("Other thirteen Holiday cards 20.6 to 50.0", (min(v for l, v in pc.items() if l not in over), max(v for l, v in pc.items() if l not in over), len({hcut[l] for l in pc if l not in over})), (20.6, 50.0, 13))
bft = [l for l in hol if re.search(r"black friday", rawA[l]["body"], re.I) and re.search(r"up to 60", rawA[l]["body"], re.I)]
ok("Holiday cards with Black Friday and up to 60% in ad text", sorted(bft), sorted(["2028656561121967", "1132468756231544", "1618360656272129", "29313180181671387", "1604519528026788"]))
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
ok("Catalogue placeholders", (len(cat), all("{{product.name}}" in rawA[l]["headline"] for l in cat), sorted(int(ads[l]["days"]) for l in cat)[-3:]), (8, True, [189, 189, 200]))
ok("Beetle video lands on Teleporter page", "teleporter" in rawA["1482740150489154"]["landing_url"], True)
gp = ser("A", "Going Places sale ads")
ok("Going Places ads: 7, six from 6 Aug at 124 to 127 days and one 5 Dec; 5 with the sale line, 2 with August", (len(gp), Counter(ads[l]["start_date"] for l in gp), sorted(int(ads[l]["days"]) for l in gp),
   sum("Going Places" in rawA[l]["body"] for l in gp), sum("August" in rawA[l]["body"] for l in gp)), (7, Counter({"2026-08-06": 6, "2026-12-05": 1}), [6, 124, 124, 124, 124, 124, 127], 5, 2))
ok("Last day named in any sale ad", [l for l in sel("A") if re.search(r"sale|% off", txt(ads[l]), re.I) and re.search(r"\b(till|until|ends|last day)\b", txt(ads[l]), re.I)], [])
sale = [l for l in sel("A") if re.search(r"black friday|up to 60|up to 50|holiday sale|going places sale", txt(ads[l]), re.I)]
ok("Ads naming a sale", len(sale), 43)
bf = [l for l in sel("A") if re.search(r"black friday|up to 60", txt(ads[l]), re.I) and ads[l]["start_date"] <= "2026-11-21" and ads[l]["start_date"] >= "2026-11-19"]
ok("Black Friday ads 19 to 21 Nov", len(bf), 17)
ok("Black Friday 2026 is Friday 27 Nov; Holiday cards 6 to 11 days after", (__import__("datetime").date(2026, 11, 27).weekday(), 3 + 30 - 27, 8 + 30 - 27), (4, 6, 11))
creator_cat = [l for l, a in rawA.items() if a["extra"].get("categories") != ["Bags & Luggage"]]
ok("Creator-category posts and labelled ones", (len(creator_cat), sorted(ads[l]["tags"]["concept_id"] for l in creator_cat if re.search(r"(#ad|#collab|\bad)\s*$", rawA[l]["body"].strip(), re.I))), (18, ["MK-c02", "MK-c04", "MK-c25"]))
# plan B
cards = ser("A", "Model cards with a struck price")
ok("Model cards: ads, longest days, all bags", (len(cards), max(int(ads[l]["days"]) for l in cards), {ads[l]["product_key"] for l in cards}), (5, 200, {"bags"}))
voice = ser("A", "Black Friday voice reviews")
ok("Voice reviews by product, days", (Counter(ads[l]["product_key"] for l in voice), min(int(ads[l]["days"]) for l in voice), max(int(ads[l]["days"]) for l in voice)), (Counter(luggage=4, bags=1), 2, 4))
ok("Pivot films silent (concepts.md)", all(l in silentB for l in piv), True)
ok("Marine Weave in Pivot ad-text tags", all("Marine Weave" in rawB[l]["body"] for l in piv), True)
ok("DO creator pack names the Pivot aloud", "pivot backpack" in ads[sel("B", cid="DO-c03")[0]]["transcript"].lower(), True)
ok("DO bag videos with speech", sorted(ads[l]["tags"]["concept_id"] for l in bagB if ads[l]["medium"] == "video" and l not in silentB), ["DO-c03", "DO-c78"])
ok("c78 says what fits: laptop and bottles", all(w in ads["1134908429504092"]["transcript"] for w in ["laptop", "water bottles"]), True)
loop = ser("B", "Loop power banks")
lt = sel("B", cid="DO-c17")[0]
ok("Loop set 9; test Hinglish, three sizes, 81 s, re-listed 8 Dec", (len(loop), ads[lt]["tags"]["language"], all(x in ads[lt]["transcript"] for x in ["5000", "10000", "20000"]), round(dur("B", lt)), ads["2324256495020351"]["start_date"]), (9, "hinglish", True, 81, "2026-12-08"))
oth = sel("B", cid={"DO-c04", "DO-c05"})
ok("Bag-category ads; montage re-list 9 Dec", (sorted(rawB[l]["landing_url"].split("/")[3] for l in oth), ads["29359608183690799"]["start_date"]), (["bags", "bags", "bags"], "2026-12-09"))
ok("Calendar clip about 8 s", round(dur("B", "2551011332075229")), 8)
code = sel("B", cid={"DO-c08", "DO-c17"})
ok("Code in 3 ads, 2 products", (len(code), {ads[l]["product_key"] for l in code}, [l for l in sel("B") if "DOXNABEEL5" in rawB[l]["body"] and l not in code]), (3, {"power_bank", "phone_case"}, []))
terms = [l for l in sel("B") if re.search(r"warrant|return|free delivery|free shipping", txt(ads[l]) + rawB[l]["link_description"], re.I)]
ok("Only one ad states delivery, returns, warranty", (terms, rawB["1482953206505228"]["link_description"].split(". ")[-1], ads["1482953206505228"]["start_date"], "Stack Clear" in rawB["1482953206505228"]["body"]),
   (["1482953206505228"], "Free delivery · 30-day returns · 1-year warranty.", "2026-12-09", True))
PJS = json.loads((H / "products.json").read_text())["site"]["B"]
pc = next(x["claim"] for x in PJS if x["key"] == "phone_case")
ok("Stack Clear page on 10 Dec (products.json)", all(w in pc for w in ["6-month replacement", "Free shipping on orders above ₹1199", "upto six months"]), True)
ok("Loop page: Qi2-Certified, 1-year replacement, no India's 1st", all(w in next(x["claim"] for x in PJS if x["key"] == "power_bank") for w in ["Qi2-Certified", "1-year replacement", "no \"India's 1st\""]), True)
ok("India's 1st Qi2 film has no ad text; sister ad says Qi2-certified", (rawB["29598784016449694"]["body"], "India's 1st Qi2" in (R / "dailyobjects" / "concepts.md").read_text(), "Qi2-certified" in rawB["2219639381939147"]["body"]), ("", True, True))
ok("Just in time for October, started 8 Dec", (rawB["4890818714471120"]["body"].startswith("Just in time for October"), ads["4890818714471120"]["start_date"]), (True, "2026-12-08"))
tagged = [l for l in sel("B") if "@dailyobjects_official" in rawB[l]["body"]]
part = [l for l in sel("B") if re.search(r"#ad\b|#collaboration|#pr\b", rawB[l]["body"], re.I)]
ok("Creator-style ad texts and partnership tags", (len(tagged), len(part)), (43, 9))
relist = {"1587769119420000": "2054484165508748", "1436336131960853": "29359608183690799", "28858961853760943": "2324256495020351"}
ok("Three re-lists share asset and link", all(rawB[a]["video_asset"] == rawB[b]["video_asset"] and rawB[a]["landing_url"] == rawB[b]["landing_url"] for a, b in relist.items()), True)
ok("Code in all, no amount", (all("DOXNABEEL5" in rawB[l]["body"] for l in code), [l for l in code if re.search(r"\d+\s?%|₹|off\b", rawB[l]["body"], re.I)]), (True, []))
ok("Taiga site facts", all(w in siteB for w in ["Marine Weave", "Padded 14 inch Laptop Sleeve", "Trolley strap", "16.20 Litres", "Carry-on travel backpack for week-long trips", "30-day return or replacement"]), True)
ok("Beetle site facts", all(w in siteA for w in ["Fits a 14'' Mac", "up to 5 litres", "Beetle is 25 L, 30 L expanded", "Boxer Studio 22 L, 27 L expanded", "Order and try mokobara for 30 days"]), True)
# reads
nowA, nowB = C["now"]["A"]["ad_ids"], C["now"]["B"]["ad_ids"]
ok("Ran 30 days or fewer when pulled", (len(nowA), len(nowB)), (65, 68))
decB = [l for l in sel("B") if ads[l]["start_date"] >= "2026-11-30"]
ok("DO ads started 30 Nov to 11 Dec, bag ads among them", (len(decB), max(ads[l]["start_date"] for l in decB), sum(ads[l]["product_key"] == "bags" for l in decB)), (45, "2026-12-11", 10))
newA = [l for l, a in rawA.items() if (__import__("datetime").date.fromisoformat(a["start_date"]) + __import__("datetime").timedelta(days=a["days_running"])).isoformat() == "2026-12-11"]
newV = [l for l in newA if ads[l]["medium"] == "video"]
newI = [l for l in newA if ads[l]["medium"] == "image"]
ok("11 Dec Mokobara: 8 videos (7 bags, none priced), 8 images (7 priced Holiday cards)", (len(newV), sum(ads[l]["product_key"] == "bags" for l in newV), sum((ads[l]["tags"] or {}).get("concept_id") in priced for l in newV), len(newI), sorted(l for l in newI if (ads[l]["tags"] or {}).get("concept_id") == "MK-c33") == sorted(NEW_HOL)), (8, 7, 0, 8, True))
ok("Of those, Black Friday 19 to 21 Nov and Holiday cards", (sum(1 for l in nowA if l in bf), sum(1 for l in nowA if l in hol)), (17, 21))
ok("DO busiest day", max((c["peak"] for c in C["clusters"]["B"]), key=lambda x: x[1]), ["2026-12-07", 13])
ok("Gifting pair dates", sorted(ads[l]["start_date"] for l in sel("B") if ads[l]["tags"].get("concept_id") in cids("B", 28, 29)), ["2026-11-04", "2026-11-05"])
ok("Wallet cards 24 Oct", next(c["peak"] for c in C["clusters"]["A"] if c["from"] == "2026-10-24"), ["2026-10-24", 6])
langA = Counter((ads[l]["medium"], ads[l]["tags"]["language"]) for l in sel("A"))
ok("Mokobara languages", langA, Counter({("video", "english"): 32, ("video", "hinglish"): 1, ("image", "english"): 46}))
spoke = {ads[l]["asset"] for l in sel("A", medium="video") if len((ads[l]["transcript"] or "").split()) >= 20}
ok("Mokobara videos: 30 assets, 9 with a voice (1 Hinglish), 21 silent", (len({ads[l]["asset"] for l in sel("A", medium="video")}), len(spoke)), (30, 9))
ok("Mokobara video ads with a voice", sorted(ads[l]["tags"]["concept_id"] for l in sel("A", medium="video") if ads[l]["asset"] in spoke), ["MK-c01", "MK-c02", "MK-c03", "MK-c04", "MK-c05", "MK-c25", "MK-c27", "MK-c27", "MK-c29", "MK-c29", "MK-c39"])
ok("Wallet clip: Diwali gift line, started 13 Nov (Diwali 8 Nov)", ("Diwali" in (R / "mokobara" / "videos" / "1112298828467690" / "breakdown.md").read_text(), ads["1440812274696524"]["start_date"]), (True, "2026-11-13"))
imgB = sel("B", medium="image")
wordsB = {l: onscreen(l).strip() for l in imgB if l != "3068383610032307"}
ok("DO image ads written up: 8, English words on 3, none on 5", (len(wordsB), sum(v != "None." for v in wordsB.values()), sum(v == "None." for v in wordsB.values())), (8, 3, 5))

homeA = [l for l, a in rawA.items() if a["landing_url"].rstrip("/") == "https://mokobara.com"]
homeB = [l for l, a in rawB.items() if a["landing_url"].rstrip("/").split("//")[1] == "www.dailyobjects.com"]
ok("Home-page destinations", (len(homeA), len(homeB)), (4, 7))
ok("Mokobara collection-page destination", [ads[l]["tags"]["concept_id"] for l, a in rawA.items() if "/collections/" in a["landing_url"] and "/products/" not in a["landing_url"]], ["MK-c34", "MK-c42"])
ok("DO bag landing pages", Counter(rawB[l]["landing_url"].split("/")[3] for l in bagB), Counter(backpacks=8, bags=3, puft=1, **{"": 2, "tote-bags": 2, "crossbody-bags": 1}))
ok("DO destinations all dailyobjects.com, 2 via Instagram", (sum("dailyobjects.com" in a["landing_url"] for a in rawB.values()), sum("instagram" in a["landing_url"] for a in rawB.values())), (83, 2))
lean = C["lean"]
ok("Holiday cards 21 of 79; two templates 30", (lean["A"]["all"]["series"][0]["name"], lean["A"]["all"]["series"][0]["n"], len(hol) + len(rec)), ("Holiday Sale cards", 21, 30))
ok("Bag ideas", (C["focus"]["brands"]["A"]["ideas"], C["focus"]["brands"]["B"]["ideas"]), (31, 15))
ok("DO ideas, largest sets, ideas run twice", (lean["B"]["all"]["ideas_total"], sorted((s["n"], s["name"]) for s in lean["B"]["all"]["series"])[-5:],
   sorted(c for c, n in Counter(ads[l]["tags"].get("concept_id") for l in sel("B")).items() if n > 1 and c)),
   (79, [(7, "Node ecosystem"), (9, "Loop power banks"), (10, "Stack ecosystem"), (10, "iPhone 18 case set"), (13, "Artist collections")], ["DO-c01", "DO-c04", "DO-c17", "DO-c62"]))
ok("DO person to camera, video ads; video ads with speech", (C["rows_all"][0]["B"]["n"] if C["rows_all"][0]["id"] == "V1" else None, len(sel("B", medium="video")) - len(silentB)), (16, 34))
ok("Creatives", (C["creatives"]["A"], C["creatives"]["B"]),
   ({"ads": 79, "versions": 94, "video_ads": 33, "videos": 30, "image_ads": 46, "images": 39},
    {"ads": 83, "versions": 83, "video_ads": 74, "videos": 71, "image_ads": 9, "images": 7}))
ok("Wallet ads", (len(sel("A", product_key="wallet")), len(ser("A", "24k Mokogram collection")), len([l for l in hol if ads[l]["product_key"] == "wallet"])), (16, 8, 5))
ok("Stack awards on the site", "Red Dot 2026, iF Design 2026" in siteB, True)
ok("No face tagged as a named celebrity", [l for l, a in ads.items() if (a["tags"] or {}).get("face") == "celebrity_named"], [])
# 12 Dec: the four Jeanius cards (brief of the 79-ad rebuild, every handed-down fact checked)
import datetime as _dt
JEA = {"1200485455880553": "transit-z-jeanius", "1716421936804832": "transit-z-jeanius", "1574504888020246": "easy-going-tote-jeanius", "4715405065356664": "easy-going-tote-jeanius"}
ok("Jeanius: 4 ads, started 11 Dec, pulled 12 Dec, keyword view ranks 4 to 7", (sorted(rawA[l]["start_date"] for l in JEA), sorted((_dt.date.fromisoformat(rawA[l]["start_date"]) + _dt.timedelta(days=rawA[l]["days_running"])).isoformat() for l in JEA), sorted(rawA[l]["sample_views"]["keyword"] for l in JEA)), (["2026-12-11"] * 4, ["2026-12-12"] * 4, [4, 5, 6, 7]))
ok("Jeanius: ideas c43 (Transit Z) and c44 (tote), two ads each, two files", (Counter(ads[l]["tags"]["concept_id"] for l in JEA), Counter(ads[l]["product_key"] for l in JEA), C["creatives"]["A"]["images"] - 37), (Counter({"MK-c43": 2, "MK-c44": 2}), Counter(bags=4), 2))
ok("Jeanius: series of 4 in series.json", sorted(ser("A", "Jeanius denim launch cards")), sorted(JEA))
words = {l: (R / "mokobara" / "statics" / f"{l}.md").read_text() for l in ("1200485455880553", "1574504888020246")}
ok("Jeanius: image prices ₹6999 from ₹10999 (backpack) and ₹11999 (tote)", ("₹6999 ₹10999" in words["1200485455880553"], "₹6999" in words["1574504888020246"] and "₹11999" in words["1574504888020246"]), (True, True))
ok("Jeanius: cuts about 36 and 42 percent", (round(100 * (10999 - 6999) / 10999, 1), round(100 * (11999 - 6999) / 11999, 1)), (36.4, 41.7))
ok("Jeanius: site.md prices match (12 Dec)", ("Transit Z - Jeanius: ₹6,999 (₹10,999)" in siteA, "Easy Going Tote - Jeanius: ₹6,999 (₹11,999)" in siteA), (True, True))
ok("Jeanius: one headline naming the Transit Z on all four, two of them linking to the tote", (len({rawA[l]["headline"] for l in JEA}), all("Transit Z" in rawA[l]["headline"] for l in JEA), sorted(l for l in JEA if "easy-going-tote-jeanius" in rawA[l]["landing_url"])), (1, True, ["1574504888020246", "4715405065356664"]))
ok("Jeanius: ad text says denim; pages say nylon or vegan leather", (all("denim" in rawA[l]["body"] for l in JEA), "reverse-coated nylon" in siteA and "water-resistant vegan leather on the exterior" in siteA, any("denim" in rawA[l]["link_description"].lower() for l in JEA)), (True, True, False))
ok("Jeanius: no sale named in text", [l for l in JEA if re.search(r"sale|black friday|holiday|going places", txt(rawA[l]), re.I)], [])
ok("Jeanius: tote 12 Dec re-read (Jeanius ₹6,999; other colours ₹5,999 or ₹6,499)", "₹5,999 or ₹6,499" in siteA, True)
ok("Astrid 12 Dec re-read, still 22% or 33% off", "Astrid Tote: ₹5,999 or ₹6,999 (MRP ₹8,999)" in siteA, True)
ok("Jeanius contradiction in the page plan data", any(set(c["ads"]) == set(JEA) for c in PJ["extras"]["contradictions"]["A"]), True)
ok("Mokobara sale-naming ads 43 of 79", sum(bool(re.search(r"black friday|holiday|going places|sale", txt(ads[l]), re.I)) for l in sel("A")), 43)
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
ok("No template token in perspectives", "{{" in json.dumps(PJ, ensure_ascii=False), False)
ok("Stop items with ads: the first ad holds the figure", [PJ["A"]["plan"]["stop"][0]["basis"].split(":")[1].split(",")[0], PJ["B"]["plan"]["stop"][0]["basis"].split(":")[1].split(",")[0], PJ["B"]["plan"]["stop"][1]["basis"]], ["1461974075608543", "1134908429504092", "ads:1482953206505228"])
ok("Loft: power strip, 4 devices caption, site 65W, re-run 11 Dec", ("4 devices at once" in (R / "dailyobjects" / "videos" / "1610407751101218" / "breakdown.md").read_text(), "Loft Charging Station 65W" in siteB, ads["1138848682392949"]["start_date"], rawB["1138848682392949"]["body"] == rawB["1564852298753483"]["body"]), (True, True, "2026-12-11", True))
ok("c67 Hinglish reading shown as doubtful", (ads["1616192873303098"]["transcript"].startswith("(Doubtful reading"), ads["1616192873303098"]["hook_text"].endswith("[?]")), (True, True))
ok("c70 still blurred, name never printed", (ads["2384128955749962"]["still"].startswith("../compare/mokobara-vs-dailyobjects/redacted/"), bool(re.search(r"Manvi|Madly", json.dumps(C, ensure_ascii=False)))), (True, False))
ok("New site prices (11 Dec)", all(w in siteB for w in ["Ellipse Leather Apple Watch Band, ₹2,999 (MRP ₹3,799)", "Link Steel Apple Watch Band, ₹7,999 (MRP ₹9,999)", "Sand Pivot Orbit Fanny ₹1,999 (MRP ₹2,599)", "Carbon Black Idyll Tote ₹3,499 (MRP ₹4,499)", "₹4,999 (MRP ₹5,999)"]), True)
ok("No em or en dash in perspectives", bool(re.search("[–—]", json.dumps(PJ, ensure_ascii=False))), False)
ok("Green catalogue card: 6 Aug, 127 days, Going Places line, bags collection", (ads["1033935466087608"]["start_date"], int(ads["1033935466087608"]["days"]), "Going Places sale" in rawA["1033935466087608"]["body"], "bags-backpacks" in rawA["1033935466087608"]["landing_url"]), ("2026-08-06", 127, True, True))
# the built page (rubric line 17 and the runbook's known defects)
page = Path("/tmp/claude-0/-home-user-ad-intel/a4bcc5c6-4d1a-5676-b1b0-2dff902eac6b/scratchpad/pages/mokobara-vs-dailyobjects/index.html")
if page.exists():
    import html as _h
    vis = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", page.read_text(), flags=re.S)
    vis = _h.unescape(re.sub(r"<[^>]+>", " ", vis))
    ok("Page: template tokens", [t for t in ("{{", "product.name", "product.brand") if t in page.read_text()], [])
    ok("Page: em or en dashes", len(re.findall("[–—]", vis)), 0)
    ok("Page: names beside faces", re.findall(r"Kafeel|Amrit|Balsing|Yash Pradhan|NABEEL|Hey Mady|Manvi|Madly|\[celebrity|\[named person", vis, re.I), [])
    import base64, io
    from PIL import Image

    def rendered(path, w):  # as build.py's image store encodes a still at width w
        im = Image.open(path).convert("RGB")
        if im.width > w:
            im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=70, optimize=True, progressive=True)
        return base64.b64encode(buf.getvalue()).decode()
    raw_html = page.read_text()
    W = (120, 160, 200, 240, 320, 480)
    orig = R / "dailyobjects" / "videos" / "1402671905273567" / "still02_1s.jpg"
    blur = H / "redacted" / "videos_1402671905273567_still02_1s.jpg"
    ok("Page: c70 original still not embedded at any builder width, blurred copy embedded", (sum(rendered(orig, w) in raw_html for w in W), sum(rendered(blur, w) in raw_html for w in W) > 0), (0, True))
    ok("Page: no machine lyrics of silent films", [w for w in ["I'm not a fan of you", "walking in a soil", "Im啥", "open that", "juice."] if w in vis], [])
    ok("Page: no reading notes printed as script", [w for w in ["No speech detected", "[unclear", "not recovered"] if w in vis], [])
    ok("Page: non-Latin script", re.findall(r"[\u0900-\u097F\u0600-\u06FF\u3040-\u30FF\u4E00-\u9FFF]+", vis), [])
    BANW = r"\b(works|winning|winner|effective|best-performing|top-performing|converts|successful|profitable|scaling)\b"
    ok("Our text (perspectives): banned words", sorted(set(m.lower() for m in re.findall(BANW, json.dumps(PJ, ensure_ascii=False), re.I))), [])
    ok("Page: banned words only inside the brands' own ad text or speech", sorted(set(m.lower() for m in re.findall(BANW, vis, re.I))), ["winning", "works"])
    ok("Page: 'Award-winning' and 'works' come from DailyObjects ad text and transcripts", (sum("award-winning" in (a.get("body") or "").lower() for a in ads.values()) > 0, sum(bool(re.search(r"\bworks\b", a.get("transcript") or "")) for a in ads.values()) > 0), (True, True))
print("failures:", fails)
sys.exit(1 if fails else 0)

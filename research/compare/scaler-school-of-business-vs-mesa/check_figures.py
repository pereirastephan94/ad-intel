"""Checks every figure the SSB vs Mesa page states against the data (12 Dec 2026, SSB 60 ads, Mesa 249).
Run by build.sh after the page is built. Prints the number of checks; any failure stops with its reason.
Usage: python3 check_figures.py <index.html>"""
import html as H
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
R = HERE.parents[1]
page = Path(sys.argv[1]).read_text()
C = json.loads((HERE / "comparison.json").read_text())
P = json.loads((HERE / "perspectives.json").read_text())
PR = json.loads((HERE / "products.json").read_text())
S = json.loads((HERE / "series.json").read_text())
A = json.loads((R / "scaler-school-of-business" / "ads.json").read_text())
B = json.loads((R / "mesa" / "ads.json").read_text())
ads = C["ads"]
n = 0


def ok(cond, msg):
    global n
    n += 1
    assert cond, msg


def cid(l):
    return ads[l]["tags"].get("concept_id")


def of(k, *ideas):
    return [l for l, a in ads.items() if a["brand"] == k and a["tags"].get("concept_id") in ideas]


def reading(asset):
    s = (R / "scaler-school-of-business" / "videos" / asset / "breakdown.md").read_text()
    m = re.search(r"^## Script[^\n]*\n(.*?)(?=^## )", s, re.S | re.M)
    return m.group(1) if m else ""


def text_of(l):
    a = A[l]
    return " ".join([reading(a["video_asset"]), a.get("headline") or "", a.get("body") or "", a.get("link_description") or ""])


# sample
ok(len(A) == 60 and len(B) == 249, "sample sizes")
ok(all(a["media_type"] == "VIDEO" for a in A.values()), "SSB all video")
ok(len({a["video_asset"] for a in A.values()}) == 28, "28 SSB videos")
ok(len({cid(l) for l in A}) == 22, "22 SSB ideas")
ok(Counter(a["start_date"][:7] for a in A.values()) == {"2026-11": 30, "2026-12": 30}, "30 + 30 by month")
ok(sum(a["start_date"] == "2026-12-09" for a in A.values()) == 11, "11 on 9 Dec")
ok(sum("2026-11-17" <= a["start_date"] <= "2026-11-19" for a in A.values()) == 25, "25 on 17 to 19 Nov")
ok(all("2026-12-05" <= a["start_date"] <= "2026-12-10" for a in A.values() if a["start_date"] > "2026-12"), "Dec 5 to 10")
ok(sum("2026-11-16" <= a["start_date"] <= "2026-11-19" for a in B.values()) == 191, "Mesa 191 on 16 to 19 Nov")
ok(sum(a["start_date"] == "2026-11-17" and PR["ads"][l] == "ascend" for l, a in B.items()) == 93, "93 Ascend on 17 Nov")
# products
ok(Counter(PR["ads"][l] for l in A) == {"pgp_fulltime": 56, "info_session": 4}, "SSB products")
ok(Counter(PR["ads"][l] for l in B) == {"ascend": 127, "pgp_fulltime": 93, "undergraduate": 29}, "Mesa products")
ok(sum(PR["ads"][l] == "pgp_fulltime" and B[l]["media_type"] == "VIDEO" for l in B) == 67, "Mesa 67 PGP videos")
rows = {r["id"]: r for r in C["rows"]}
ok(rows["I2"]["B"]["n"] == 15 and rows["I2"]["B"]["ideas"] == 11 and rows["I2"]["A"]["n"] == 0, "I2")
ok(rows["I2"]["B"]["n"] + rows["I3"]["B"]["n"] + 3 == 26, "26 Mesa PGP image ads (3 untagged)")
ok(sum(PR["ads"][l] == "pgp_fulltime" and B[l]["media_type"] != "VIDEO" for l in B) == 26, "26 PGP image")
ok(rows["V1"]["status"] == "even" and rows["V2"]["status"] == "even", "video rows even")
ok(sum(r["A"]["n"] for r in C["rows"]) == 56 and sum(r["B"]["n"] for r in C["rows"]) + 3 == 93, "rows add up")
# languages
lang = Counter(ads[l]["tags"].get("language") for l in A)
ok(lang == {"english": 51, "hinglish": 9}, lang)
ok({cid(l) for l in A if ads[l]["tags"].get("language") == "hinglish"} == {"SSB-c09", "SSB-c11", "SSB-c16"}, "Hinglish ideas")
ok(all(ads[l]["tags"].get("language") == "english" for l in B if B[l]["media_type"] == "VIDEO"), "Mesa videos English")
# series
sa = {s["name"]: s for s in S["A"]}
for name, k in [("Openings that run down the MBA", 17), ("Same footage in several shapes", 20), ("Recruitment calls built on 100", 8),
                ("Named companies in the story", 18), ("50 lakh in four meanings", 15), ("One interview closing line, three scripts", 11),
                ("Hinglish films", 9), ("Early bird date after the date", 8), ("Info-session promotions", 4)]:
    ok(len(sa[name]["ads"]) == k, name)
ok(sum(int(A[l]["copies"]) for l in sa["Hinglish films"]["ads"]) == 17, "Hinglish 17 versions")
ok(all("50 lakh" in reading(A[l]["video_asset"]).lower() for l in sa["50 lakh in four meanings"]["ads"]), "50 lakh in every reading")
ok(sum("50 lakh" in reading(a["video_asset"]).lower() for a in A.values()) == 15, "50 lakh 15")
c10 = of("A", "SSB-c10")
ok(len(c10) == 6 and sum(int(A[l]["copies"]) for l in c10) == 8 and len({A[l]["video_asset"] for l in c10}) == 3, "c10 6 ads 8 versions 3 cuts")
lean = C["lean"]["A"]["all"]
ok(lean["top"][0]["idea"] == "SSB-c10" and lean["top"][0]["score"] == lean["top"][1]["score"], "c10 tied first")
ok(lean["concentration"]["top1_n"] == 6 and lean["concentration"]["top3_n"] == 16 and lean["ideas_total"] == 22, "concentration")
ok(C["lean"]["B"]["focus"]["top"][0]["idea"] == "MS-c23" and C["lean"]["B"]["focus"]["top"][0]["n"] == 9
   and C["lean"]["B"]["focus"]["top"][0]["versions"] == 16, "Mesa cohort call")
sb = {s["name"]: s for s in S["B"]}
ok(len(sb["Graduate outcomes, in figures or named alumni"]["ads"]) == 30, "Mesa outcomes 30")
ok(all(PR["ads"][l] == "pgp_fulltime" for l in sb["Graduate outcomes, in figures or named alumni"]["ads"]), "outcomes PGP")
ok(len(sb["One investor recording, two edits"]["ads"]) == 11, "investor 11")
# brief facts
hike32 = [l for l in A if re.search(r"3\.2\s*x", text_of(l), re.I)]
ok(len(hike32) == 8 and Counter(cid(l) for l in hike32) == {"SSB-c12": 3, "SSB-c16": 2, "SSB-c17": 2, "SSB-c18": 1}, "3.2x in 8")
hike320 = [l for l in A if "320" in text_of(l)]
ok([cid(l) for l in hike320] == ["SSB-c14"], "320 aloud only in c14")
ok(sum(A[l]["video_asset"] == "1016938044266092" for l in A) == 2, "c12 9:16 cut 2 ads (caption 320%)")
ok("320%" in (R / "scaler-school-of-business/videos/1016938044266092/breakdown.md").read_text(), "320% caption")
ok(Counter(cid(l) for l in A if re.search(r"\b4\s*%", text_of(l))) == {"SSB-c13": 3, "SSB-c14": 1, "SSB-c17": 2}, "4% in 6 ads (c17 in its summarised middle)")
ok(sum(cid(l) in ("SSB-c13", "SSB-c14", "SSB-c17") for l in A) == 6, "only 4% in 6 ads")
seats = [l for l in A if cid(l) in ("SSB-c12", "SSB-c13", "SSB-c14", "SSB-c15")]
ok(len(seats) == 8 and all(re.search(r"\b100\b", text_of(l)) for l in seats), "100 in 8")
early = [l for l in A if "1st November" in (A[l].get("headline") or "")]
ok(len(early) == 4 and all(cid(l) == "SSB-c05" for l in early), "4 early headlines")
ok("1st November" in (R / "scaler-school-of-business/videos/1741226976970985/breakdown.md").read_text() and len(of("A", "SSB-c07")) == 4, "c07 end card 4")
thu = [l for l in A if re.search(r"this thursday", text_of(l), re.I)]
ok(sorted(cid(l) for l in thu) == ["SSB-c18", "SSB-c20", "SSB-c21"], "3 say this Thursday, not 4")
ok(re.search(r"this tuesday", text_of(of("A", "SSB-c19")[0]), re.I), "c19 Tuesday")
ok([cid(l) for l in A if "entrance test" in text_of(l).lower()] == ["SSB-c13"] * 3, "entrance test c13")
ok(not any("scholarship" in text_of(l).lower() for l in A), "no SSB ad names a scholarship")
ok(sum(cid(l) in ("SSB-c01", "SSB-c04", "SSB-c05", "SSB-c17") for l in A) + 1 == 17, "MBA openers 17")
ok(sum(cid(l) in ("SSB-c12", "SSB-c14", "SSB-c16", "SSB-c17") for l in A) == 8, "8 PGP ads say a hike")
dest = Counter(A[l]["landing_url"].split("?")[0] for l in A)
ok(dest["https://www.scaler.com/school-of-business/minimal-landing/"] == 54 and dest["https://www.scaler.com/school-of-business/minimal-landing/v1/"] == 2, dest)
# site
site = (R / "scaler-school-of-business" / "site.md").read_text()
for frag in ["150 Seats", "14th Dec 2026", "20th Dec 2026", "3.2x average salary hike", "Not found on any page read", "not mandatory"]:
    ok(frag.lower() in site.lower(), frag)
msite = (R / "mesa" / "site.md").read_text()
for frag in ["Round 1 closes 20 Dec", "audited by B2K Analytics", "no seat count"]:
    ok(frag.lower() in msite.lower(), frag)
# silent and hand-built
c22 = of("A", "SSB-c22")[0]
ok(ads[c22]["transcript"] == "", "silent c22 blank")
c16 = of("A", "SSB-c16")
ok(all(ads[l]["transcript"].startswith("(Script rebuilt by hand") and "[?]" in ads[l]["transcript"] for l in c16), "c16 labelled")
ok(not any("copies" in f["spoken"] for s in C["standouts"]["A"] for f in s["frames"]), "no machine '50 lakh copies'")
# perspectives ids
ids = set()
for k in "AB":
    pl = P[k]["plan"]
    for it in [pl["focus"]] + pl["start"] + pl["stop"]:
        if it["basis"].startswith("ads:"):
            ids |= set(it["basis"][4:].split(","))
    for s in P[k]["scripts"]:
        ids |= set(s["evidence_ads"])
    for c in P["extras"]["contradictions"][k]:
        ids |= set(c["ads"])
ok(ids <= set(ads), ids - set(ads))
ok(P["A"]["plan"]["stop"][1]["basis"].split(":")[1].split(",")[0] in early, "fix item links an early-bird ad first")
# page scans
vis = re.sub(r"<script.*?</script>|<style.*?</style>", "", page, flags=re.S)
vis = H.unescape(re.sub(r"<[^>]+>", " ", re.sub(r'src="data:[^"]+"', "", vis)))
ok("{{" not in page, "template tokens")
ok("{{product.name}}" not in page and "{{product.brand}}" not in page, "placeholders")
ok(not re.search(r"[–—]", vis), "dashes")
ok(not re.search(r"[؀-ۿऀ-ॿ]", vis), "non-Latin script")
ok(not re.search(r"Stephan|Pereira|Varun|Limaye|Ankit|Anupam|Nikhil|Kamath|Kamar|Sadhvi|Nidhish|Harshal|Dhriti|Apoorva|Amisha|\bOm built", vis), "names")
ok("named celebrity" not in vis.lower(), "celebrity face tag")
ok("And probably will be for life" not in vis, "c22 machine line")
for old in ["30 of its 36", "of your 30 ads", "11 of your 30", "175 seats.", "None of your 30"]:
    ok(old not in vis, "stale: " + old)
red = list((HERE / "redacted").glob("*.jpg"))
ok(len(red) == 29, len(red))
used = json.dumps(C)
ok(not any(f'"{p}"' in used for p in ["videos/2029111111083645/still02_1s.jpg", "videos/1187102100214955/still02_1s.jpg",
                                     "images/1155816333551292.jpg", "videos/1846255523166302/still02_1s.jpg",
                                     "videos/2146264469300756/still12_42.6s.jpg", "videos/4862807954005664/still02_1s.jpg"]), "unblurred still")
print("check_figures:", n, "checks passed")

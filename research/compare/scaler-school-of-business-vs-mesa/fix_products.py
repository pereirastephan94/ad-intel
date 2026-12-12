"""Pair-local fixes to products.json after products.py redrafts it (run by build.sh).
12 Dec 2026, SSB on 60 ads:
- The four info-session and masterclass ads (SSB-c18 to c21) sell a live session, not the programme, and point to
  registration pages; concepts.md's products table counts them apart (56 programme, 4 sessions). products.py drafts two
  of them as pgp_fulltime (their tags name the PGP) and two as unclear, so all four are set to `info_session` here.
- Mesa's untagged image ad 1970342450594518 is placed by its landing page (pgp_fulltime), as in the 22 Nov build.
- Labels, the site block (re-read 12 Dec for SSB) and the note are set here so a redraft cannot drop them.
Usage: python3 fix_products.py <products.json>"""
import json
import sys
from collections import Counter
from pathlib import Path

p = Path(sys.argv[1])
P = json.loads(p.read_text())
R = Path(__file__).resolve().parents[2]
A = json.loads((R / "scaler-school-of-business" / "ads.json").read_text())
B = json.loads((R / "mesa" / "ads.json").read_text())


def cid(a):
    return json.loads((R / "scaler-school-of-business" / "videos" / a["video_asset"] / "tags.json").read_text())["tags"]["concept_id"]


INFO = {"SSB-c18", "SSB-c19", "SSB-c20", "SSB-c21"}
for k, a in A.items():
    P["ads"][k] = "info_session" if cid(a) in INFO else "pgp_fulltime"
P["ads"]["1970342450594518"] = "pgp_fulltime"
P["labels"]["info_session"] = "Info session or masterclass"
ca = Counter(P["ads"][k] for k in A)
cb = Counter(P["ads"][k] for k in B)
assert ca == {"pgp_fulltime": 56, "info_session": 4}, ca
assert cb == {"ascend": 127, "pgp_fulltime": 93, "undergraduate": 29}, cb
assert "unclear" not in P["ads"].values()
P["site"]["fetched"] = "2026-12-12"  # SSB re-read on the build day; Mesa read 19 and 20 Nov, its PGP, Ascend and home pages re-read 12 Dec
P["site"]["A"] = [
    {"key": "pgp_fulltime",
     "claim": "The PGP in Management & Tech: \"India's only B-school built by industry leaders for India's future leaders\"; 18 months, Bengaluru, ₹23,00,000; \"3.2× Average Salary Hike\"; early bird closes 14 Dec 2026 (home, admission) or 20 Dec (the /v1/ page, which also says \"150 Seats\"); no entrance test",
     "url": "https://www.scaler.com/school-of-business/"},
    {"key": "info_session",
     "claim": "The event page for the 15 December masterclass (\"Tue, 15 December, 7:00 to 8:00 PM\", live, online); no page found for the Thursday info sessions",
     "url": "https://www.scaler.com/event/how-to-get-into-a-founders-office-role-after-mba---c4is6/"},
    {"key": "online_pgp",
     "claim": "The Scaler Online PGP in Business + AI: 12 months, \"Weekends only\", \"Upskill without having to quit your job\"; sold under Scaler, not SSB",
     "url": "https://www.scaler.com/online-pgp-in-business-and-ai/"},
]
for e in P["site"]["B"]:
    if e["key"] == "pgp_fulltime":
        e["claim"] = ("The PGP in Startup Leadership & Entrepreneurship: \"The business school where you build real businesses\"; "
                      "12 months, ₹25,35,000 early bird plus GST; \"26L Average CTC\" (\"audited by B2K Analytics across "
                      "Cohorts 1 and 2\"), \"2.8X\"; \"Round 1 closes 20 Dec\"; 175 seats on 19 Nov, no seat count on 12 Dec")
    if e["key"] == "ascend":
        e["claim"] = ("The Ascend hybrid PGP: \"Keep your job\"; 12 months of weekends, about 10 hours a week, ₹22,00,000; "
                      "early bird closed 29 Nov 2026, Round 1 closes 22 Dec 2026 (read 12 Dec)")
P["_note"] = ("One key per ad. SSB (60 ads, 12 Dec): 56 sell the full-time PGP, 4 promote a live info session or masterclass "
              "(c18 to c21, set by fix_products.py). Mesa: keyword rules (product_rules.json) agree with the landing page for "
              "248 of 249; 1970342450594518 (untagged image) placed by its landing page. Eight Mesa image ads have no tags "
              "file (1869528954041204, 1732065028482602, 2128138734496082, 906608125797374, 1696700812173178, "
              "1970342450594518, 1191387163223292, 1886211892822968) and are placed by headline and landing page.")
p.write_text(json.dumps(P, indent=1, ensure_ascii=False))
print("products", dict(ca), dict(cb))

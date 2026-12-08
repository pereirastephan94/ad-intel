"""Writes series.json for Atomberg (A) vs Qubo (B) from concept ids and ad text.
Every series follows research/<brand>/concepts.md "Series and recurring devices"; ids are listed in full here,
and each count is checked against the figure concepts.md gives (the script stops if one differs).
Usage: python3 make_series.py <out series.json>"""
import json
import re
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[2]


def load(b):
    ads = json.loads((R / b / "ads.json").read_text())
    cid = {}
    for k, a in ads.items():
        f = (R / b / "videos" / a["video_asset"] / "tags.json") if a.get("video_asset") else (R / b / "statics" / f"{k}.tags.json")
        cid[k] = json.loads(f.read_text())["tags"].get("concept_id")
    return ads, cid


A, ca = load("atomberg")
B, cb = load("qubo")


def by_c(c, prefix, nums):
    want = {f"{prefix}-c{n:02d}" for n in nums}
    return [k for k in sorted(c) if c[k] in want]


def text(a):
    return " ".join(str(a.get(f) or "") for f in ("headline", "link_description", "body"))


upgrade = [k for k in sorted(A) if re.search(r"upgrade", text(A[k]), re.I)]
print("upgrade ads", len(upgrade), "of which first batch", sum(1 for k in upgrade if A[k]["start_date"] < "2026-12"))  # a shared word, not an idea: kept out of the leaning score

series = {
    "_note": "Series and recurring devices per brand, from research/<brand>/concepts.md and extras.json, every ad id listed. Read by compute.py --series.",
    "A": [
        {"name": "Zenova December set", "ads": by_c(ca, "AT", [32, 35, 36]),
         "note": "Eight mixer ads on one ad text and one headline, started 4 and 8 December 2026: a chutney film in three cuts, a man and his old 1000 W mixer in two, a Diwali clean-up skit in three."},
        {"name": "Velza hand blender launch", "ads": by_c(ca, "AT", [29, 30, 40, 41, 42]),
         "note": "Six ads in five ideas, started 7 and 8 December 2026 on one ad text and the Velza page: three videos and three image ads on safety, the chopper and gifting."},
        {"name": "Saving line on pedestal and wall fans", "ads": by_c(ca, "AT", [7, 8, 9, 34, 43, 45]),
         "note": "Eleven fan ads (eight pedestal, three wall) give a saving of up to ₹400, worded every season, every summer, per season or almost 400."},
        {"name": "Technician and AMC trust (Intellon)", "ads": by_c(ca, "AT", [11, 12, 18]),
         "note": "Four Intellon ads built on distrust of RO service visits and bills, all showing the filter-health app; live 14 to 242 days on 20 November."},
        {"name": "Zenova regional demo set", "ads": by_c(ca, "AT", [21, 22, 23, 24]),
         "note": "Five mixer ads with one headline and one long ad text, started 2 to 10 August 2026; four in Tamil or Telugu, none with a price."},
        {"name": "Zephyr nutri blender set", "ads": by_c(ca, "AT", [37, 38, 39]),
         "note": "Three presenter and couple videos in English or Hinglish, all started 8 December 2026 on the Zephyr page."},
        {"name": "₹1,500 a year on ceiling fans", "ads": by_c(ca, "AT", [3, 5, 6]),
         "note": "Three ceiling fan ads give up to ₹1,500, as a year, a season or with no period, across voice, box and headline."},
        {"name": "Gag box, then the real product", "ads": by_c(ca, "AT", [17, 25]),
         "note": "A fake product box is pitched as a joke (AutoMatka for the purifier, AutoSilbatta for the mixer) before the real Atomberg product appears."},
    ],
    "B": [
        {"name": "Doesn't just record. It protects.", "ads": by_c(cb, "QB", [12, 13, 14, 15, 17]),
         "note": "Six camera ads use the line in an end card, headline or ad text; two reuse one night parking clip under different hooks."},
        {"name": "Smart lock catalogue cards", "ads": by_c(cb, "QB", [5, 6, 7, 8, 9]),
         "note": "Ten lock ads from the product catalogue with an unfilled brand field and a Hero Group headline, live 373 to 605 days."},
        {"name": "Don't buy X reverse-psychology lists", "ads": by_c(cb, "QB", [16, 21, 29]),
         "note": "A man sarcastically lists three reasons not to buy a camera, a dashcam or a purifier, in Hinglish; live 59 to 154 days."},
        {"name": "India's #1 brand of dashcams end line", "ads": by_c(cb, "QB", [21, 22, 23, 24, 25, 26]),
         "note": "All six dashcam ads end on the same rank line, with no source or year; four are presenters, two silent road clips."},
        {"name": "Purifier winter push", "ads": by_c(cb, "QB", [27, 28]),
         "note": "Six purifier ads with the See details button and one collection page, started 16 October to 3 November 2026; five run the smoke demo."},
        {"name": "October 2026 lock and camera images", "ads": by_c(cb, "QB", [10, 11, 19, 20]),
         "note": "Four plain image ads started 16 to 21 October 2026, the only image ads outside the catalogue: two lock cards and two camera cards."},
        {"name": "November doorbell pair", "ads": by_c(cb, "QB", [2, 3]),
         "note": "Two doorbell ads started 11 November 2026 share a rating and free installation line that neither video shows."},
        {"name": "Q1000 living-room pair", "ads": by_c(cb, "QB", [30, 31]),
         "note": "Two Q1000 presenter ads started 27 October 2026 share one headline and ad text over two different scripts."},
    ],
}

expect = {"Zenova December set": 8, "Velza hand blender launch": 6, "Saving line on pedestal and wall fans": 11,
          "Technician and AMC trust (Intellon)": 4, "Zenova regional demo set": 5, "Zephyr nutri blender set": 3,
          "₹1,500 a year on ceiling fans": 3, "Gag box, then the real product": 2,
          "Doesn't just record. It protects.": 6, "Smart lock catalogue cards": 10, "Don't buy X reverse-psychology lists": 4,
          "India's #1 brand of dashcams end line": 6, "Purifier winter push": 6, "October 2026 lock and camera images": 4,
          "November doorbell pair": 2, "Q1000 living-room pair": 2}
for side in ("A", "B"):
    for s in series[side]:
        n = len(s["ads"])
        assert n == expect[s["name"]], (s["name"], n)
        print(side, s["name"], n)
Path(sys.argv[1]).write_text(json.dumps(series, indent=1, ensure_ascii=False))
print("wrote", sys.argv[1])

"""Writes series.json for Atomberg (A) vs Qubo (B) from concept ids and ad text.
Every series follows research/<brand>/concepts.md "Series and recurring devices"; ids are listed in full here,
and each count is checked against the figure concepts.md gives (the script stops if one differs).
95-ad Qubo pull (13 Dec 2026): the Sunny 1200W "3 reasons not to buy" film (QB-c58, 2 ads) joins the Don't buy lists.
concepts.md's "Sunny heater ads" (c32 and c58, 18 ads) is a product grouping over two devices, not one creative, so it is
not a series here; the per-product ranking shows it.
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
        {"name": "Rishta skit and showroom presenter (Zenova)", "ads": by_c(ca, "AT", [49, 50]),
         "note": "Six mixer ads started 9 December 2026 under the same headline and collection page: a rishta skit and a showroom presenter, three cuts each, both saying 550 W and that watts are not what matters."},
        {"name": "Velza hand blender launch", "ads": by_c(ca, "AT", [29, 30, 40, 41, 42]),
         "note": "Seven ads in five ideas on the Velza page: six started 7 and 8 December 2026 on one ad text (three videos and three image ads on safety, the chopper and gifting), and a second ad on the gift video started 12 November 2026, almost a month earlier."},
        {"name": "Saving line on pedestal and wall fans", "ads": by_c(ca, "AT", [7, 8, 9, 34, 43, 45, 54, 80, 82]),
         "note": "Fifteen fan ads (eleven pedestal, four wall) give a saving of up to ₹400, worded every season, every summer, per season or almost 400; the oldest started 11 August 2026, and the three monsoon pedestal films of 14 August and 8 September give it on the end card, never aloud."},
        {"name": "Technician and AMC trust (Intellon)", "ads": by_c(ca, "AT", [11, 12, 18, 52]),
         "note": "Six Intellon ads built on distrust of RO service visits and bills, all showing the filter-health app; the newest (2 December 2026) plays the technician as a comic ex."},
        {"name": "Zenova regional demo set", "ads": by_c(ca, "AT", [21, 22, 23, 24, 88]),
         "note": "Six mixer ads with one headline and one long ad text: five started 2 to 10 August 2026, four of them in Tamil or Telugu, and a Malayalam sadya film on 17 September; none with a price."},
        {"name": "Zephyr nutri blender set", "ads": by_c(ca, "AT", [37, 38, 39]),
         "note": "Three presenter and couple videos in English or Hinglish, all started 8 December 2026 on the Zephyr page."},
        {"name": "₹1,500 a year on ceiling fans", "ads": by_c(ca, "AT", [3, 5, 6, 77, 86]),
         "note": "Five ceiling fan ads give up to ₹1,500, as a year, a season or with no period, across voice, box, headline and ad text: on a fan catalogue card of 30 November 2026 under a picture of an exhaust fan, and in the text of the Malayalam Renesa Prime skit, whose captions give no figure."},
        {"name": "No AMC and service cards (Intellon)", "ads": by_c(ca, "AT", [57, 59, 66, 73, 74, 76]),
         "note": "Nine Intellon image ads started 23 March to 25 September 2026 lean on no AMC, the cost after the warranty or service reviews; one card, run as three ads, quotes a post about paying 5000 rupees a year, and one prints 12k pincodes, a figure not on the Intellon page."},
        {"name": "Live demo invitations", "ads": by_c(ca, "AT", [55, 56, 60, 73]),
         "note": "Four catalogue cards invite viewers to a live online demo, two for the mixer grinder and two for the Intellon; no card gives a time."},
        {"name": "Gag box, then the real product", "ads": by_c(ca, "AT", [17, 25]),
         "note": "A fake product box is pitched as a joke (AutoMatka for the purifier, AutoSilbatta for the mixer) before the real Atomberg product appears; the AutoMatka video runs as two ads."},
        {"name": "Exhaust fan voiceover films", "ads": by_c(ca, "AT", [10, 78]),
         "note": "Two exhaust fan films, started 9 June and 13 July 2026, each a woman in a different bathroom with a first-person voiceover, a back-flap line and 6.8 W said aloud (as the readings hear it); neither gives a price."},
        {"name": "Zenova Fresh juice cards", "ads": by_c(ca, "AT", [79]),
         "note": "One card in two shapes, started 13 and 14 November 2026: \"No Seeds Crushed\" over a black Zenova Fresh jar, 4:5 with a badge and 9:16 with plain text; one ad has filled text, one placeholders."},
        {"name": "Monsoon couple skit, cut two ways", "ads": by_c(ca, "AT", [80]),
         "note": "One pedestal fan skit in two cuts, both started 14 August 2026 on one text: one opens on the sofa, one on the balcony, and the rundown after the skit repeats word for word. A phone screen in both lists the fan at ₹3629; the site says ₹3,799."},
        {"name": "One filter cutaway, pay for the part (Intellon)", "ads": sorted(l for l in A if A[l].get("video_asset") in ("852524144551597", "969111965558719", "2292270328233544")),
         "note": "Three Intellon videos, run as four ads, reuse one filter-housing cutaway: the technician film, a man unboxing it as \"not a normal RO\" (2 years, then pay only for the failed part) and a Telugu clip that ends on \"Pay for only what needs replacing\"."},
        {"name": "Althea cold-press juicer launch", "ads": by_c(ca, "AT", [47, 48]),
         "note": "Three English voiceover ads started 9 December 2026 on one ad text and the Althea page: two cuts of a clean-up film and a couple debating 15K for a juicer."},
    ],
    "B": [
        {"name": "Doesn't just record. It protects.", "ads": by_c(cb, "QB", [12, 13, 14, 15, 17]),
         "note": "Six camera ads use the line in an end card, headline or ad text; two reuse one night parking clip under different hooks."},
        {"name": "Smart lock catalogue cards", "ads": by_c(cb, "QB", [5, 6, 7, 8, 9]),
         "note": "Ten lock ads from the product catalogue with an unfilled brand field and a Hero Group headline, live 373 to 605 days."},
        {"name": "Don't buy X reverse-psychology lists", "ads": by_c(cb, "QB", [16, 21, 29, 58]),
         "note": "A man sarcastically lists three reasons not to buy a camera, a dashcam, a purifier or, since 8 December 2026, the Sunny 1200W heater, in Hinglish; six ads live 3 to 154 days."},
        {"name": "India's #1 brand of dashcams end line", "ads": by_c(cb, "QB", [21, 22, 23, 24, 25, 26, 40, 42]),
         "note": "All eleven dashcam videos end on the same rank line, with no source or year: four presenters, five silent road clips (three started 16 to 25 November 2026), a voiceover install film and a service-centre film. None of the six dashcam sale cards of 11 December carries it."},
        {"name": "Purifier winter push", "ads": by_c(cb, "QB", [27, 28]),
         "note": "Eight purifier ads started 16 October to 3 December 2026, seven of them the smoke demo; seven use the See details button and one collection page, and the eighth (27 November) sends a Smart Presence text to the Q450 page."},
        {"name": "Q450 pair", "ads": by_c(cb, "QB", [33, 34]),
         "note": "Three ads link to Q450 pages and promise more for the money: a banter skit in two ads (330 CADR for 10,000) and a combo card (save up to ₹3,000)."},
        {"name": "Q450 combo triplet", "ads": by_c(cb, "QB", [34, 35, 36]),
         "note": "Three image ads started 20 November 2026 on one ad text and one combo page, over three pictures and three 2 years lines; all three say save up to ₹3,000 with no base price."},
        {"name": "October 2026 lock and camera images", "ads": by_c(cb, "QB", [10, 11, 19, 20, 37]),
         "note": "Five plain image ads started 16 to 21 October 2026: three lock cards (one for the Ultra Wi-Fi lock) and two camera cards."},
        {"name": "November doorbell pair", "ads": by_c(cb, "QB", [2, 3]),
         "note": "Two doorbell ads started 11 November 2026 share a rating and free installation line that neither video shows."},
        {"name": "Rewards Days Sale, Winter Edition (11 to 14 Dec)", "ads": by_c(cb, "QB", range(43, 58)),
         "note": "Eighteen image ads in one dark template, all started 11 December 2026 for a sale that ends 14 December: five cards promise an unnamed free gift with every order, ten name a wireless charger or power bank with one product, three carousels say charger or power bank. No price or saving on any of them."},
        {"name": "Q1000 living-room pair", "ads": by_c(cb, "QB", [30, 31]),
         "note": "Two Q1000 presenter ads started 27 October 2026 share one headline and ad text over two different scripts."},
    ],
}

expect = {"Zenova December set": 8, "Rishta skit and showroom presenter (Zenova)": 6, "Velza hand blender launch": 7, "Saving line on pedestal and wall fans": 15,
          "Technician and AMC trust (Intellon)": 6, "Althea cold-press juicer launch": 3, "Zenova regional demo set": 6, "Zephyr nutri blender set": 3,
          "₹1,500 a year on ceiling fans": 5, "Monsoon couple skit, cut two ways": 2, "One filter cutaway, pay for the part (Intellon)": 4, "No AMC and service cards (Intellon)": 9, "Exhaust fan voiceover films": 2, "Zenova Fresh juice cards": 2, "Live demo invitations": 4, "Gag box, then the real product": 3,
          "Doesn't just record. It protects.": 6, "Smart lock catalogue cards": 10, "Don't buy X reverse-psychology lists": 6,
          "India's #1 brand of dashcams end line": 11, "Purifier winter push": 8, "Q450 pair": 3, "Q450 combo triplet": 3, "October 2026 lock and camera images": 5,
          "November doorbell pair": 2, "Q1000 living-room pair": 2, "Rewards Days Sale, Winter Edition (11 to 14 Dec)": 18}
for side in ("A", "B"):
    for s in series[side]:
        n = len(s["ads"])
        assert n == expect[s["name"]], (s["name"], n)
        print(side, s["name"], n)
Path(sys.argv[1]).write_text(json.dumps(series, indent=1, ensure_ascii=False))
print("wrote", sys.argv[1])

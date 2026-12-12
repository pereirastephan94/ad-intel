"""Writes series.json for Mokobara (A) vs DailyObjects (B) from concept ids.
Every series follows research/<brand>/concepts.md "Series and recurring devices"; ids are listed in full here
(extras.json lists only three examples each), and each count is checked against the figure concepts.md gives
(the script stops if one differs). DailyObjects' c22 has no write-up, so its one ad is added by library id.
Shared devices that cut across ideas are read in lines on the page and kept out of the leaning score:
Mokobara's "Fridayest of Fridays" ad text (12 ads), DailyObjects' silent films, creator-style ad text
and re-listed ads (3 pairs). Seventh version, 12 Dec 2026: Mokobara 79 ads in 44 ideas (4 Jeanius image cards added from a keyword search on 12 Dec; 8 image ads from a meme view sorted by impressions on 11 Dec), DailyObjects 83 ads
in 79 ideas (15 new videos from an all-ads view sorted by impressions late on 11 Dec, and a re-run of the Loft carousel). The
new DailyObjects sets follow concepts.md 'Added on 11 Dec' and extras.json: Node 7, watch bands 3, Loft 3; c69 joins the
iPhone 18 set and c74 and c75 the Stack set by their landing pages. 'Product not named on screen' (5 new videos) cuts
across products and is read in a line, not scored.
Usage: python3 make_series.py <out series.json>"""
import json
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[2]


def load(b):
    ads = json.loads((R / b / "ads.json").read_text())
    cid = {}
    for k, a in ads.items():
        f = (R / b / "videos" / a["video_asset"] / "tags.json") if a.get("video_asset") else (R / b / "statics" / f"{k}.tags.json")
        cid[k] = json.loads(f.read_text())["tags"].get("concept_id") if f.exists() else None
    return ads, cid


A, ca = load("mokobara")
B, cb = load("dailyobjects")


def by_c(c, prefix, nums):
    want = {f"{prefix}-c{n:02d}" for n in nums}
    return [k for k in sorted(c) if c[k] in want]


fridayest = [k for k in sorted(A) if "Fridayest of Fridays" in (A[k].get("body") or "")]
assert len(fridayest) == 12  # shared ad text across three ideas: read in a line, not scored
C22 = "3068383610032307"  # DailyObjects DCO ad with no video asset and no write-up (concepts.md c22)
assert C22 in B and cb[C22] is None

series = {
    "_note": "Series and recurring devices per brand, from research/<brand>/concepts.md and extras.json, every ad id listed. Read by compute.py --series.",
    "A": [
        {"name": "Holiday Sale cards", "ads": by_c(ca, "MK", [33]),
         "note": "21 ads (20 cards) on one green argyle template, a HOLIDAY SALE UP TO 50% OFF sticker on each, twenty products, started 3 to 8 Dec 2026; cuts run 20.6 to 58.2 percent, seven luggage cards (eight ads) cut more than 50, and five carry Black Friday ad text saying up to 60%."},
        {"name": "Black Friday receipt series", "ads": by_c(ca, "MK", [20, 21]),
         "note": "Nine ads on one yellow receipt template with the product swapped: four animated, five still, eight products, started 19 and 20 Nov 2026; every one under an up to 60% OFF tag, cuts 28.6 to 59.1 percent."},
        {"name": "24k Mokogram collection", "ads": by_c(ca, "MK", [12, 13, 14, 15, 16, 17]),
         "note": "Eight ads for the gold-monogram wallets: six Be caught in 24k cards started together on 24 Oct 2026, two silent films after; five cards show a price."},
        {"name": "Going Places sale ads", "ads": by_c(ca, "MK", [23, 27, 29, 42]),
         "note": "Six ads started 6 Aug 2026 and still live 124 to 127 days later, and a seventh re-sends the Astrid Tote film unchanged from 5 Dec; five say Up to 50% off at the Going Places sale, two of them Before August slips away; two carry placeholder text."},
        {"name": "Black Friday voice reviews", "ads": by_c(ca, "MK", [1, 2, 3, 4, 5]),
         "note": "Five vertical videos of 26 to 37 seconds with a woman's voice, started 19 to 21 Nov 2026; four sell luggage and one a tote; none shows a price."},
        {"name": "Belle Tote films", "ads": by_c(ca, "MK", [22, 26, 28, 32]),
         "note": "Four silent films of 24 to 28 seconds, four different women with the Croquette edition tote in olive or brown, started 10 Nov to 29 Nov 2026; no price, no sale, no caption."},
        {"name": "Catalogue placeholders", "ads": by_c(ca, "MK", [9, 10, 11, 23, 34, 37, 42]),
         "note": "Eight catalogue ads with unfilled product-name text: three May cards live 189 to 200 days, two Teriyaki films, a totes card, a green backpack card and a Sunflower Tote film from August."},
        {"name": "Model cards with a struck price", "ads": by_c(ca, "MK", [6, 7, 8, 9, 10]),
         "note": "Five backpack image ads: a model and a small struck-through price, cuts of 29 to 44 percent; three launch cards from 13 and 18 Nov and two catalogue cards from May."},
        {"name": "Beetle Toggle creator videos", "ads": by_c(ca, "MK", [24, 31]),
         "note": "Two creator-style Beetle videos on 1 and 2 Dec 2026, an unboxing with sound and a hands-only film with bullet captions; no price."},
        {"name": "Jeanius denim launch cards", "ads": by_c(ca, "MK", [43, 44]),
         "note": "Four image ads started 11 Dec 2026 on two files, a western sunset shoot: the Transit Z backpack (two ads) and the Easy Going Tote (two ads), each at ₹6999 struck from ₹10999 or ₹11999, about 36 and 42 percent off, with no sale name; all four share one headline that names the Transit Z, and the ad text says denim where both pages say nylon or vegan leather."},
        {"name": "Whole-store sale, no product", "ads": by_c(ca, "MK", [18, 19]),
         "note": "A warehouse animation and two fake content-warning cards that name no product and no price, only up to 60% off."},
    ],
    "B": [
        {"name": "Artist collections", "ads": by_c(cb, "DO", [15, 16, 31, 32, 33, 35, 37, 39, 40, 43, 45, 52, 56]),
         "note": "Thirteen ads to five artists' case pages under The Art. The Artist. The Object.; eleven started 7 to 9 Dec 2026. Two artists speak on screen, one film is in Hindi, the rest are creator-style or silent."},
        {"name": "Loop power banks", "ads": by_c(cb, "DO", [17, 18, 19, 20, 21, 44, 47]) + [C22],
         "note": "Nine ads for one power bank, started 30 Sep to 9 Dec 2026: an 81-second creator test (re-listed on 8 Dec), a silent launch film that says India's 1st Qi2 Power Bank, monologues and silent demos; one has no write-up."},
        {"name": "Stack ecosystem", "ads": by_c(cb, "DO", [12, 13, 14, 34, 36, 46, 48, 50, 74, 75]),
         "note": "Ten ads to the Stack pages, started 4 Nov to 9 Dec 2026: unboxings, a presenter, creator days, silent films, a silent day recap and a creator who broke her charging port; one 2-card ad is the only ad in the sample that states delivery, returns and a warranty."},
        {"name": "iPhone 18 case set", "ads": by_c(cb, "DO", [6, 7, 8, 9, 10, 11, 55, 60, 61, 69]),
         "note": "Ten ads to the iPhone 18 collection, started 14 Sep to 9 Dec 2026: four brand films with no speech (one a wordless 3D case film), four creator-style ads and two Stack Leatherette image carousels from 9 Dec."},
        {"name": "Array desk organiser", "ads": by_c(cb, "DO", [24, 25, 26, 27, 38]),
         "note": "Four films for one organiser in red, slate grey, Sand and charcoal, plus a desk build that uses it, started 16 Oct to 9 Dec 2026."},
        {"name": "Pivot studio pack-ups", "ads": by_c(cb, "DO", [1, 2]),
         "note": "Two silent studio films of a person packing a named Pivot backpack, live 125 and 91 days, the two oldest bag videos (an Idyll Tote image, 144 days, is older); the Taiga film was re-listed as a new ad on 7 Dec."},
        {"name": "Backpack creator films", "ads": by_c(cb, "DO", [41, 42, 53]),
         "note": "Three silent creator-style backpack clips for the backpacks page, a red Taiga, a black Taiga and an unnamed brown bag, started 7 and 8 Dec 2026."},
        {"name": "Node ecosystem", "ads": by_c(cb, "DO", [23, 49, 57, 70, 71, 73, 79]),
         "note": "Seven ads to the Node pages: a silent launch film live 94 days, a presenter explainer and a creator review, then four new films started 19 Nov to 5 Dec, each on a different line (a tech Lego set, built around your life, the smartest charger, power with no fixed address); none states a price, a wattage or a battery size."},
        {"name": "Apple Watch bands", "ads": by_c(cb, "DO", [51, 65, 67]),
         "note": "Three ads to the watch-band pages: the earlier strap ad, a silent Ellipse leather unboxing live 113 days and a Hinglish Link Steel presenter live 45 days; none shows a price."},
        {"name": "Loft charging station", "ads": by_c(cb, "DO", [62, 77]),
         "note": "The Loft image carousel (107 days) re-run unchanged as a new ad on 11 Dec, and a creator video that calls it a power strip and captions 4 devices at once; the site names it a Loft Charging Station 65W."},
        {"name": "Split-screen case clips", "ads": by_c(cb, "DO", [10, 36, 52]),
         "note": "Three silent clips that set a case flat-lay beside outfit or travel footage, 2.5 to 15.8 seconds."},
        {"name": "Discount code", "ads": by_c(cb, "DO", [8, 17]),
         "note": "One creator code in the ad text of three ads for two products (a Loop test, its re-list and a Stack case video), with no amount and no end date."},
        {"name": "What's in my bag", "ads": by_c(cb, "DO", [21, 30]),
         "note": "Two bag-reveal talking heads that link to the home page and name the brand little or never."},
        {"name": "Briefcase catalogue cards", "ads": by_c(cb, "DO", [59, 64]),
         "note": "Two catalogue image ads on one packshot template, an olive and a navy briefcase, started 3 Dec 2026 with a placeholder headline and a home-page link; no price."},
        {"name": "Gifting pair", "ads": by_c(cb, "DO", [28, 29]),
         "note": "Two gifting ads started 4 and 5 Nov 2026, days before Diwali (8 Nov); only one says Diwali."},
    ],
}

expect = {"Holiday Sale cards": 21, "Going Places sale ads": 7, "Belle Tote films": 4, "Beetle Toggle creator videos": 2,
          "Black Friday receipt series": 9, "24k Mokogram collection": 8, "Black Friday voice reviews": 5,
          "Model cards with a struck price": 5, "Catalogue placeholders": 8, "Whole-store sale, no product": 3, "Jeanius denim launch cards": 4,
          "Artist collections": 13, "Loop power banks": 9, "Stack ecosystem": 10, "iPhone 18 case set": 10,
          "Array desk organiser": 5, "Pivot studio pack-ups": 3, "Backpack creator films": 3, "Node ecosystem": 7,
          "Apple Watch bands": 3, "Loft charging station": 3,
          "Split-screen case clips": 3, "Discount code": 3, "What's in my bag": 2, "Gifting pair": 2, "Briefcase catalogue cards": 2}
for side in ("A", "B"):
    for s in series[side]:
        n = len(s["ads"])
        assert n == expect[s["name"]], (s["name"], n)
        print(side, s["name"], n)
Path(sys.argv[1]).write_text(json.dumps(series, indent=1, ensure_ascii=False))
print("wrote", sys.argv[1])

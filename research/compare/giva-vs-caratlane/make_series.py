"""Writes series.json for GIVA (A) vs CaratLane (B) from concept ids and ad text.
Every series follows research/<brand>/concepts.md "Series and recurring devices"; ids are listed in full here and each
count is checked against the figure concepts.md gives (the script stops if one differs).
Kept out of the leaning score and read in lines instead: GIVA's #AD text (18 ads), store-count end cards (13),
four-platform catalogue set (10) and unfilled placeholders (29), which are production devices across ideas, not
creative series; CaratLane's wordless catalogue cards (17 ads across 5 products: as a series the score would count the feed's
products as re-cuts and rank a production device above the offer it carries), its five text families and audience-split
campaign tags (both inside the 50% set), "same file, two shapes" (4 pairs) and silent films (7 of 8).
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
        if f.exists():  # written-up ads only (GIVA's 115th ad has no write-up)
            cid[k] = json.loads(f.read_text())["tags"]["concept_id"]
    return ads, cid


A, ca = load("giva")
B, cb = load("caratlane")


def by_c(c, prefix, nums):
    want = {f"{prefix}-c{n:02d}" for n in nums}
    return [k for k in sorted(c) if c[k] in want]


NEW15 = ("1118339297245197 1581706486594228 28639760969013348 1675768864338221 1044702731949010 1792767265096075 "
         "1122352380239464 4257822174509499 1604527324285873 1493495769311124 1136782745781660 2355454198624112 "
         "1787765645751100 1500820461952633 1474387269085606 1722129616005913 2372106740210752 1001314102450378 "
         "2184648058837460 1401649552159470 4478219495729119 1085821631122982 29384831454466431 39690423243905854 "
         "1247021461306981 1181938367564348 1131794193178758 1655569609248443 983502558166526 1856842939067918 "
         "1179572957954311 1826911091946733 1129714790039248 1785047006039991 1919395042743834 1145626634506584 "
         "1801625404293475 1956267245777911 1392592016276824 2218022492390541 2213905342844096 1177318801472404 "
         "40239187042395436 1610483950161269 933997239574786 2190944584828299 2230506757843046").split()
CREATOR = ("1131794193178758 39690423243905854 1125336073326009 2338917666965850 4582498505399694 1678983720332799 "
           "1177318801472404 1468476385471717 1799050587814614 2230506757843046 1200329775767002").split()
for lid in NEW15 + CREATOR:
    assert lid in A, lid
assert len(set(NEW15)) == 47 and len(set(CREATOR)) == 11

series = {
    "_note": "Series and recurring devices per brand, from research/<brand>/concepts.md and extras.json, every ad id listed. Read by compute.py --series.",
    "A": [
        {"name": "NEW15, the 15% code", "ads": NEW15,
         "note": "One code, 15% off, on 47 of 114 ads across 34 ideas, started 12 Oct to 6 Dec 2026; the ad texts tie it to a first order (17), to ₹999 and above (15) or to nothing (11), and four films print it on the card only."},
        {"name": "BOSS sale, December", "ads": by_c(ca, "GV", [63, 64, 65, 66, 67, 68, 69, 70, 71]),
         "note": "Fourteen image ads on 9 ideas, started 5 to 7 Dec 2026: ten pink cards with a maroon BOSS badge and UPTO 50% OFF, each idea in a tall and a square crop, and four Bling Out Season Sale ads with FLAT 20% (STEAL) or 15% (NEW15)."},
        {"name": "Wedding season set", "ads": by_c(ca, "GV", [56, 59, 72, 73, 74, 76, 77, 78]),
         "note": "Nine ads on 8 ideas, started 27 Nov to 8 Dec 2026, every ad text about weddings: a sangeet skit, a wedding-guest talk from a car, a chai-stall bride's side against groom's side, a haldi film and Instagram cards; none carries an offer."},
        {"name": "Black Friday, up to 30% off", "ads": by_c(ca, "GV", [17, 18, 19, 20, 53, 54]),
         "note": "Four films that end on one black-cat card, \"UPTO 30% OFF\", \"starting 25th November\", started 20 to 22 Nov 2026, and three catalogue ads, \"no code needed\", started 24 and 25 Nov."},
        {"name": "Prices crashed and price drop", "ads": by_c(ca, "GV", [24, 32, 34, 35, 81]),
         "note": "Eight ads, started 12 Oct to 23 Nov 2026, built on lower prices that are a code or an up-to figure, never a stated price: \"Our prices crashed!\", \"Less price, same silver sparkle\", \"Upto 50% OFF\"."},
        {"name": "Creator-style first person", "ads": CREATOR,
         "note": "Eleven ads, started 29 Oct to 9 Dec 2026, spoken in the first person or credited to a handle in the text (\"Shop through my Wishlink!\", \"my code NEW15\"); no name is given on screen."},
        {"name": "Getting ready against the clock", "ads": by_c(ca, "GV", [4, 5]),
         "note": "Four ads on two films: a woman late for the big day or with 30 minutes before girls' night grabs GIVA pieces; both end on \"Silver | Gold | Lab Grown Diamonds\"."},
        {"name": "Silent brand films", "ads": by_c(ca, "GV", [10, 11, 12]),
         "note": "Four ads on three films with no speech and a GIVA end card (a Kerala market, a travel diary, a yellow sports car), started 12 and 29 Oct 2026."},
        {"name": "Christmas gifting films", "ads": by_c(ca, "GV", [58, 60, 62]),
         "note": "Three films started 6 Dec 2026: a red-dress gift scene, a pickleball thank-you gift for him and a Secret Santa dinner with NEW15."},
        {"name": "Repeat-customer codes", "ads": by_c(ca, "GV", [44, 45]),
         "note": "Four catalogue ads started 16 Nov 2026 for people who have bought before: 20% off with ROYAL or 10% off with LOYAL."},
    ],
    "B": [
        {"name": "Flat 50% off making charges", "ads": by_c(cb, "CL", [2, 3, 4, 9, 10, 11, 12, 13, 14, 16, 17, 18, 19, 20, 21, 22, 23, 24]),
         "note": "22 of 31 ads on 18 ideas: 5 silent films (a phone carousel and a nine-tile grid, each in two shapes, and a door-knock teaser) and 17 image ads, 12 of them wordless catalogue cards; started 4 to 10 Dec 2026. 21 add \"EXTRA 25%\" on a ₹1 lakh+ bill, in the text; the same offer runs under five text families."},
        {"name": "Silver diamond, 20% off MRP", "ads": by_c(cb, "CL", [6, 25, 26]),
         "note": "Three ads, started 4 to 8 Dec 2026: the Shaya coffee-and-rings film and two wordless catalogue cards of silver studs; the 20% is in the text only."},
        {"name": "Brand and mood, no offer", "ads": by_c(cb, "CL", [1, 5, 15]),
         "note": "Three ads with no offer, started 30 Nov to 9 Dec 2026: a Hinglish film about 18 years of moments, a cat in jewellery \"approved by the feline council\" and a studio portrait carousel; none opens a shop page, and the page names no one."},
        {"name": "Catalogue cards on making charges", "ads": by_c(cb, "CL", [7, 8]),
         "note": "Two catalogue ads with a placeholder headline, started 25 and 26 Nov 2026: 15% off making on unstudded gold and 10% off making on 22 KT."},
    ],
}
want = {"NEW15, the 15% code": 47, "BOSS sale, December": 14, "Wedding season set": 9, "Black Friday, up to 30% off": 8,
        "Prices crashed and price drop": 8, "Creator-style first person": 11, "Getting ready against the clock": 4,
        "Silent brand films": 4, "Christmas gifting films": 3, "Repeat-customer codes": 4,
        "Flat 50% off making charges": 22, "Silver diamond, 20% off MRP": 3, "Brand and mood, no offer": 3,
        "Catalogue cards on making charges": 2}
for side in "AB":
    for s in series[side]:
        assert len(s["ads"]) == want[s["name"]], (s["name"], len(s["ads"]))
Path(sys.argv[1]).write_text(json.dumps(series, indent=1, ensure_ascii=False))
print("series:", {s["name"]: len(s["ads"]) for side in "AB" for s in series[side]})

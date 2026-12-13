"""Writes research/compare/giva-vs-caratlane/products.json (A = GIVA, B = CaratLane).

Keys follow each brand's concepts.md "Products advertised" table, idea by idea, so the counts equal that table
(GIVA 156: 84 + 8 + 17 + 2 + 10 + 4 + 1 + 8 + 4 + 1 + 15 + 2; CaratLane 32: 23 + 3 + 3 + 1 + 1 + 1). The script stops if a count
differs. All 156 GIVA and 32 CaratLane ads are written up (13 Dec 2026; GIVA c93 to c113 from write-up 1381d77). products.py's keyword rules are not used: tags.product is free text per ad and the tables are per idea,
so mapping the idea is exact. Site claims are from research/<brand>/site.md (both read 10 Dec 2026; CaratLane's offer, latest-designs and Dhruva pages re-read 11 Dec, GIVA's lab-grown diamond page 12 and 13 Dec, its Pataka and sale pages 13 Dec, CaratLane's six offer pages 13 Dec).
No key is shared: GIVA sells 925 silver (and, in 10 ads, gold with lab-grown diamonds); CaratLane's ads sell natural
diamonds in gold (23 on the 50% making offer, 1 gifting card), brand and mood ads with no product (3), Shaya, natural
diamonds set in 925 silver (3), and gold without stones (2).
Usage: python3 make_products.py <out products.json>"""
import json
import sys
from collections import Counter
from pathlib import Path

R = Path(__file__).resolve().parents[2]


def concept_ids(b):
    ads = json.loads((R / b / "ads.json").read_text())
    out = {}
    for k, a in ads.items():
        f = (R / b / "videos" / a["video_asset"] / "tags.json") if a.get("video_asset") else (R / b / "statics" / f"{k}.tags.json")
        if f.exists():  # only written-up ads are in the sample
            out[k] = json.loads(f.read_text())["tags"]["concept_id"]
    return out


def n(c):
    return int(c.split("-c")[1])


GIVA = {
    "black_friday": [17, 18, 19, 20, 53, 54],
    "price_drop": [34, 35, 63, 64, 65, 66, 67, 81],
    "giva_men": [15, 16],
    "heer_lab_diamond": [29, 30, 88, 89, 90, 91, 92, 93, 94, 95],
    "thalassa": [13, 55, 61],
    "gift_set": [23],
    "bling_out": [68, 69, 70, 71, 112, 113],
    "pataka": list(range(96, 109)),
    "jewellery_swap": [109],
    "franchise": [75],
    "wrapped_card": [57],
}
CARAT = {
    "diamond_50_making": [2, 3, 4, 9, 10, 11, 12, 13, 14, 16, 17, 18, 19, 20, 21, 22, 23, 24, 28],
    "brand_film": [1, 5, 15],
    "shaya_silver_diamond": [6, 25, 26],
    "unstudded_gold": [7],
    "gold_22kt": [8],
    "gifting_gold_gem": [27],
}
ga, cb = concept_ids("giva"), concept_ids("caratlane")
ads = {}
for k, c in ga.items():
    ads[k] = next((key for key, nums in GIVA.items() if n(c) in nums), "silver_everyday")
for k, c in cb.items():
    ads[k] = next(key for key, nums in CARAT.items() if n(c) in nums)
want_a = {"silver_everyday": 84, "black_friday": 8, "price_drop": 17, "giva_men": 2, "heer_lab_diamond": 10,
          "thalassa": 4, "gift_set": 1, "bling_out": 8, "franchise": 4, "wrapped_card": 1, "pataka": 15, "jewellery_swap": 2}
want_b = {"diamond_50_making": 23, "brand_film": 3, "shaya_silver_diamond": 3, "unstudded_gold": 1, "gold_22kt": 1,
          "gifting_gold_gem": 1}
got_a = Counter(ads[k] for k in ga)
got_b = Counter(ads[k] for k in cb)
assert got_a == want_a, got_a
assert got_b == want_b, got_b

out = {
    "labels": {
        "silver_everyday": "Everyday 925 silver",
        "price_drop": "Silver price drop, up to 50% off",
        "black_friday": "Black Friday silver, up to 30% off",
        "bling_out": "Bling Out Season Sale, 20% or 15%",
        "thalassa": "Thalassa summer collection",
        "giva_men": "GIVA Men",
        "heer_lab_diamond": "Heer: gold with lab-grown diamonds",
        "gift_set": "Boxed gift set, buy 2",
        "franchise": "Franchise (store ownership)",
        "wrapped_card": "GIVA Wrapped card, no product",
        "pataka": "Pataka collection, festive silver, 15% over ₹999",
        "jewellery_swap": "Jewellery swap teaser, no terms",
        "diamond_50_making": "Diamond jewellery, 50% off making",
        "brand_film": "Brand and mood ads, no offer",
        "gifting_gold_gem": "Gold gemstone studs, gifting line, no offer",
        "shaya_silver_diamond": "Shaya: diamonds in silver, 20% off",
        "unstudded_gold": "Unstudded 14 and 18 KT gold, 15% off making",
        "gold_22kt": "22 KT gold, 10% off making",
        "gold_9kt": "9 KT gold without diamonds",
        "kids": "Kids' silver jewellery",
        "gift_cards": "Gift cards and the Smart Purchase Plan",
        "egold_chest": "eGold and the Treasure Chest savings plan",
        "try_at_home": "Try at Home",
    },
    "site": {
        "fetched": "2026-12-10",
        "A": [
            {"key": "silver_everyday", "claim": "\"Certified 925 sterling silver, genuine silver, across every piece.\" First 20 pieces on 10 Dec: ₹999 to ₹4,499, each 27% to 72% below a struck price; banner \"New here? Flat 15% off with code NEW15\"",
             "url": "https://www.giva.co/collections/all-1"},
            {"key": "price_drop", "claim": "\"Price Drop: Bestsellers\", 322 pieces; the first 20 run 36% to 72% below their struck price, 7 of them more than 50%",
             "url": "https://www.giva.co/collections/price-drop-bestsellers"},
            {"key": "black_friday", "claim": "The page title on 10 Dec reads \"Black Friday Jewellery Sale 2026 | Buy 2 Get 1 Free\", not up to 30% off",
             "url": "https://www.giva.co/collections/black-friday-sale-silver-jewellery-2026"},
            {"key": "bling_out", "claim": "\"Bling Out Season Sale\", 3,573 pieces on 13 Dec, the first 20 at ₹999 to ₹4,499, each 27% to 72% below a struck price; the banner shows NEW15, and the 20% STEAL code is not on the page",
             "url": "https://www.giva.co/collections/bling-out-season-sale"},
            {"key": "thalassa", "claim": "\"Thalassa Collection: Elegant Ocean Jewellery\", 65 pieces, ₹1,499 to ₹4,499, all of the first 20 more than 50% below a struck price",
             "url": "https://www.giva.co/collections/thalassa-collection"},
            {"key": "giva_men", "claim": "\"Gifts for Him\", 273 pieces, ₹999 to ₹11,999 on the first 20",
             "url": "https://www.giva.co/collections/gifts-for-him"},
            {"key": "heer_lab_diamond", "claim": "\"Prices Starting at ₹6,000\"; on 13 Dec all 20 first pieces print \"0% Making charges\" beside a struck price 6% to 30% higher (median 23.5%), ₹5,117 to ₹20,970; \"hallmarked 9K, 14K, and 18K gold\", not \"BIS Hallmark\"; \"Lifetime exchange\", no buyback line; lab-grown diamonds \"not typically considered financial investments\"; 15-day returns. The Heer page the ads link to returned 404",
             "url": "https://www.giva.co/collections/lab-grown-diamonds"},
            {"key": "pataka", "claim": "Titled \"Shop Diwali Pataka Jewellery Collection\" on 13 Dec, 97 pieces, 96 of them 925 silver (colour filter: Gold 64, Silver 27, Rose Gold 5); the first 20 run ₹499 to ₹2,499, each 38% to 55% below a struck price (median 40%); banner \"New here? Flat 15% off with code NEW15\"",
             "url": "https://www.giva.co/collections/patakha-collection"},
            {"key": "jewellery_swap", "claim": "\"Ultimate Jewellery Swap\" and \"GIVAExchangeFest\" are on none of the silver or sale pages read on 13 Dec; the carousel links to Instagram and the Facebook page",
             "url": "https://www.giva.co/collections/bling-out-season-sale", "status": "unclear"},
            {"key": "gift_set", "claim": "Buy 2 Get 15% off with COMBO15 is on none of the pages read",
             "url": "https://www.giva.co/collections/giva-silver-hustle", "status": "unclear"},
            {"key": "franchise", "claim": "\"Franchise\" sits in the menu; its page is on a host the session could not reach, so no terms were read",
             "url": "https://web.giva.co/pages/franchise", "status": "not_read"},
            {"key": "gold_9kt", "claim": "9 KT gold pieces, first 20 from ₹4,716 to ₹23,625",
             "url": "https://www.giva.co/collections/9kt-gold"},
            {"key": "kids", "claim": "177 pieces from ₹499", "url": "https://www.giva.co/collections/kids-collection"},
            {"key": "gift_cards", "claim": "GIVA Gift Cards, a gift store and a \"Smart Purchase Plan\" in the menu; the app gives \"5% cashback on every order\"",
             "url": "https://www.giva.co/collections/all-1"},
        ],
        "B": [
            {"key": "diamond_50_making", "claim": "The offer page the ads open still heads itself \"Flat 50% Off Making On Charges\", but on 12 and 13 Dec every listed piece says \"Flat 100% off on Making Charges\", 12 to 27 Dec: on 13 Dec the first 20 are 1.5% to 22.2% below list (median 12.6%), against 1.6% to 15.6% (median 6.5%) under 50% on 10 and 11 Dec. The Dhruva page: 100% too, 2.2% to 7.7% below list. No extra 25% on any page read",
             "url": "https://www.caratlane.com/jewellery/flat+50+percent+on+making+charges.html"},
            {"key": "brand_film", "claim": "The film and the portrait land on a Facebook canvas page and the Instagram profile, not read; the home page says \"CaratLane.com began in 2008\"",
             "url": "https://www.caratlane.com/", "status": "unclear"},
            {"key": "gifting_gold_gem", "claim": "The latest designs page it opens showed \"Flat 50% off on Making Charges\" on all of its first 20 pieces on 11 Dec (3.3% to 10.8% below list) and \"Flat 100% off on Making Charges\" on 13 Dec (6.5% to 18.4%); the ad names no offer",
             "url": "https://www.caratlane.com/jewellery/latest+designs.html"},
            {"key": "shaya_silver_diamond", "claim": "\"Shaya Diamonds | Natural Diamonds set in 925 Silver\"; \"Flat 20% on MRP\" to 16 Dec, exactly 20% off on all first 20 pieces",
             "url": "https://www.caratlane.com/jewellery/silver+diamond.html"},
            {"key": "silver_everyday", "claim": "No plain silver line was read; CaratLane's silver is Shaya, natural diamonds set in 925 silver (685 designs)",
             "url": "https://www.caratlane.com/jewellery/silver+diamond.html", "status": "unclear"},
            {"key": "unstudded_gold", "claim": "\"Flat 15% off on Making Charges\" to 27 Dec; the first 20 pieces are 5.0% to 7.9% below list",
             "url": "https://www.caratlane.com/jewellery/plain+gold-14kt+yellow-18kt+yellow.html"},
            {"key": "gold_22kt", "claim": "\"Flat 10% off on Making Charges\" to 27 Dec; the first 20 pieces are 1.6% to 1.9% below list",
             "url": "https://www.caratlane.com/jewellery/22kt+gold.html"},
            {"key": "egold_chest", "claim": "eGold and the Treasure Chest \"9+1\" gold savings plan in the header", "url": "https://www.caratlane.com/"},
            {"key": "try_at_home", "claim": "\"Try Best Jewellery @ Home\", \"15 Days Return (Online Only)\", \"Lifetime Exchange\", \"1 Year Warranty\"", "url": "https://www.caratlane.com/"},
        ],
    },
    "ads": ads,
}
Path(sys.argv[1]).write_text(json.dumps(out, indent=1, ensure_ascii=False))
print("products:", dict(got_a), dict(got_b))

"""Pair-local fix to products.json after products.py (run by build.sh; no shared tool is changed).

Usage: python3 fix_products.py <products.json>

Two 11 Dec Fitelo customer videos tag their product as "Weight-loss coaching; cashback; plans from ₹1800 a month"
(FT-c90, 1766138788026622) and "...; ₹16,000 cashback cheque; plans from ₹1800 a month" (FT-c93, 1469878795317774).
The rules match "1800 a month" before "cashback" (that order keeps c45, c46 and c50, which say a prize and a plan price,
under plans per month, as concepts.md has them), so these two would land under plans per month. Fitelo's concepts.md
puts both under coaching with a cashback offer (30 ads), since the story is told around the cashback and the card only
gives a starting price. The 149-ad pull (11 Dec, a search for "and") adds a third: FT-c103 (1513844857309096) tags
"Weight-loss plan from 1800 rupees a month, 10X cashback"; concepts.md puts it under cashback (34 ads), since the customer's
story is the money that came back and the 10X cheque, and the card only gives a starting price.
The 166-ad pull (12 Dec, searches for "and" among video ads) adds three more customer videos whose tags name a ₹60 a day card
and a "win up to 5 lakh" line: FT-c104 (2691180654658830), FT-c105 (2327304661176046) and FT-c110 (1681827516731559).
concepts.md puts all three under coaching with a cashback offer or prize (44 ads), since the prize line is spoken in each and the
card only gives a starting price (c106, the same Mumbai shoot as c105 with no prize spoken, stays under plans per month).
The 175-ad pull (13 Dec) adds FT-c115 (1393589586024839): a customer says his fee came back as "100% cashback", a voice says
"win up to 5 lakh", the ad text sells 10X cashback and the card gives ₹60 a day; concepts.md puts it under cashback (49 ads).
This sets the seven ads to coaching_cashback and checks Fitelo's counts against that table. It also checks Cult.fit's 150-ad
counts (13 Dec, 174 ads: centre_card, brand_video and sports_membership keys first in product_rules.json; after bde57fb rewrote
the 12 late videos' tags, centre_card also matches "cult centre card" and the no-pass key "cult group classes" (the Sweat Squad card); 12 Dec: franchise, renewal and Power Up static keys added in product_rules.json, before the pass keys; 13 Dec: the 30
Year End cards fall under the PLAY, ELITE and PRO keys, 13, 8 and 9 ads).
"""
import json
import sys
from collections import Counter
from pathlib import Path

p = Path(sys.argv[1])
d = json.loads(p.read_text())
for lid in ("1766138788026622", "1469878795317774", "1513844857309096", "2691180654658830", "2327304661176046", "1681827516731559",
            "1393589586024839"):
    assert d["ads"][lid] == "plans_per_month", (lid, d["ads"][lid])
    d["ads"][lid] = "coaching_cashback"
R = Path(__file__).resolve().parents[2]
fit = json.loads((R / "fitelo" / "ads.json").read_text())
got = Counter(d["ads"][k] for k in fit)
want = {"coaching_cashback": 49, "body_map_review": 30, "smart_scale": 37, "plans_30_off": 7,
        "plans_per_month": 27, "plans_money_back": 7, "coaching_no_offer": 18}  # concepts.md, Products advertised (175)
assert dict(got) == want, got
# Cult.fit, 150 ads (12 Dec, 29 image ads and one video from its images-and-memes view; 13 Dec, 30 Year End cards from its
# all-ads view): concepts.md, Products advertised. 174 ads (13 Dec, later puller pass, 24 ads, videos not downloadable): 11 ads on
# four old videos (ELITE +10 on c03, c06, c10; no pass +1 on c12), 8 Delhi-region centre cards (centre_card), the small-wins brand
# pair (brand_video), the free-swim ad (sports_membership) and the Sweat Squad and yoga ads (no pass named); concepts.md sums to 174.
# The franchise cards sell to investors, not members, so they get their own key and are never compared with Fitelo.
cf = json.loads((R / "cult-fit" / "ads.json").read_text())
got_a = Counter(d["ads"][k] for k in cf)
want_a = {"cultpass_elite": 74, "cult_membership": 17, "cultpass_play": 34, "cultpass_pro": 11, "power_up_static": 8,
          "renewal": 2, "franchise": 11, "centre_launch": 5, "centre_card": 8, "brand_video": 2, "sports_membership": 1, "unclear": 1}
assert dict(got_a) == want_a, got_a
p.write_text(json.dumps(d, indent=1, ensure_ascii=False))
print("fix_products: Fitelo", dict(got), "Cult.fit", dict(got_a))

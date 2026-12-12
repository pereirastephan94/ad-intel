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
This sets the six ads to coaching_cashback and checks Fitelo's counts against that table.
"""
import json
import sys
from collections import Counter
from pathlib import Path

p = Path(sys.argv[1])
d = json.loads(p.read_text())
for lid in ("1766138788026622", "1469878795317774", "1513844857309096", "2691180654658830", "2327304661176046", "1681827516731559"):
    assert d["ads"][lid] == "plans_per_month", (lid, d["ads"][lid])
    d["ads"][lid] = "coaching_cashback"
R = Path(__file__).resolve().parents[2]
fit = json.loads((R / "fitelo" / "ads.json").read_text())
got = Counter(d["ads"][k] for k in fit)
want = {"coaching_cashback": 44, "body_map_review": 30, "smart_scale": 37, "plans_30_off": 7,
        "plans_per_month": 27, "plans_money_back": 7, "coaching_no_offer": 14}  # concepts.md, Products advertised (166)
assert dict(got) == want, got
p.write_text(json.dumps(d, indent=1, ensure_ascii=False))
print("fix_products: Fitelo", dict(got))

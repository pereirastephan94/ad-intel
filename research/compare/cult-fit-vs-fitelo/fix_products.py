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
This sets the three ads to coaching_cashback and checks Fitelo's counts against that table.
"""
import json
import sys
from collections import Counter
from pathlib import Path

p = Path(sys.argv[1])
d = json.loads(p.read_text())
for lid in ("1766138788026622", "1469878795317774", "1513844857309096"):
    assert d["ads"][lid] == "plans_per_month", (lid, d["ads"][lid])
    d["ads"][lid] = "coaching_cashback"
R = Path(__file__).resolve().parents[2]
fit = json.loads((R / "fitelo" / "ads.json").read_text())
got = Counter(d["ads"][k] for k in fit)
want = {"coaching_cashback": 34, "body_map_review": 30, "smart_scale": 36, "plans_30_off": 7,
        "plans_per_month": 24, "plans_money_back": 5, "coaching_no_offer": 13}  # concepts.md, Products advertised (149)
assert dict(got) == want, got
p.write_text(json.dumps(d, indent=1, ensure_ascii=False))
print("fix_products: Fitelo", dict(got))

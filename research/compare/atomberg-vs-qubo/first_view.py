"""Pair-local fix, run after compute.py: Atomberg's top 30 line.
The crawler recorded both Atomberg views of all ads (default order, read 20 Nov 2026; relevancy order, read
8 Dec 2026) as sample_views {"all": rank}, so compute.py's "first 30 in the all-ads view" took 30 of 60 ads mixed
from both. The first view's ads are the ones whose days live run to 20 Nov (start date + days = 2026-11-20).
This sets meta.brands.A.top30_all from those 30 only. Usage: python3 first_view.py <comparison.json>"""
import datetime as dt
import json
import sys
from pathlib import Path

p = Path(sys.argv[1])
C = json.loads(p.read_text())
first = [a for a in C["ads"].values() if a["brand"] == "A" and a["start_date"] and a["days"] is not None
         and dt.date.fromisoformat(a["start_date"]) + dt.timedelta(days=int(a["days"])) == dt.date(2026, 11, 20)]
assert len(first) == 30, len(first)
C["meta"]["brands"]["A"]["top30_all"] = {"video": sum(a["medium"] == "video" for a in first),
                                         "image": sum(a["medium"] == "image" for a in first), "n": 30}
p.write_text(json.dumps(C, indent=1, ensure_ascii=False))
print("Atomberg first view:", C["meta"]["brands"]["A"]["top30_all"])

"""Pair-local fix, run after compute.py: Atomberg's top 30 line.
The crawler recorded both Atomberg views of all ads (default order, read 20 Nov 2026; relevancy order, read
8 Dec 2026) as sample_views {"all": rank}, so compute.py's "first 30 in the all-ads view" took 30 of 60 ads mixed
from both. The first view's ads are the ones whose days live run to 20 Nov (start date + days = 2026-11-20).
This sets meta.brands.A.top30_all from those 30 only. It also sets three method lines build.py reads
(snapshot_note, days_note, order_note, order_method), since days run to two read dates and half of Atomberg's sample came from
the relevancy order, not the default order. Usage: python3 first_view.py <comparison.json>"""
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
C["meta"]["days_note"] = ("counted to the day each ad was read: 20 Nov 2026 for Qubo and for Atomberg's first 30, "
                          "8 Dec 2026 for Atomberg's newest 30.")
C["meta"]["snapshot_note"] = ("Atomberg's newest 30 ads were read live on 8 Dec 2026; Qubo's 42 and Atomberg's first 30 "
                              "were read live on 20 Nov 2026 and not checked again.")
C["meta"]["order_note"] = ("The sample follows the Library's default order and, for half of Atomberg's ads, its relevancy "
                           "order, not impressions; Atomberg's December bar is the relevancy view.")
C["meta"]["order_method"] = ("The default and relevancy orders are the Library's own and are not documented, so neither is "
                             "a ranking by impressions or spend.")
p.write_text(json.dumps(C, indent=1, ensure_ascii=False))
print("Atomberg first view:", C["meta"]["brands"]["A"]["top30_all"])

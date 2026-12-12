"""Pair-local fixes to comparison.json meta for Cult.fit vs Fitelo (run after compute.py, before build.py).

Usage: python3 fix_meta.py <comparison.json>

1. First 30 of the all-ads view. Fitelo's ads.json records the rank of the 3 Dec relevance-ordered all-ads view under
   sample_views "all", the same key as the 19 Nov default-order all-ads view, so compute.py's top30_all mixes ranks 1
   to 30 of two different views. (The two 11 Dec keyword searches are recorded as sample_views "keyword" and do not mix in.) The 19 Nov view is the ads whose sample_views hold "all" together with "video" or
   "meme" (30 ads); the 3 Dec view's ads hold "all" alone (30 ads, all started 1 to 3 Dec). This sets
   meta.brands.B.top30_all from the 19 Nov view only, which is what the page's "first 30" line means.
2. Pull dates. The two brands were pulled on different days (Cult.fit 19 and 20 Nov; Fitelo 19 Nov, 23 Nov, 3 Dec, 11 Dec three times and 12 Dec twice),
   so "Ads live on that day only" and "counted to the snapshot date" are not true for every ad. build.py prints
   meta.snapshot_note and meta.days_note in their place when present.
3. Two Library orders. Fitelo's 30 ads of 3 Dec come from a relevance-ordered view, 30 of 11 Dec from a keyword search in
   the relevance order and 16 of its newest 17 (12 Dec) from a search for "and" among video ads in the relevance order, so meta.order_note and meta.order_method
   (build.py, added on Atomberg vs Qubo) say so in place of the default-order lines.
research/fitelo is not changed.
"""
import json
import sys
from pathlib import Path

p = Path(sys.argv[1])
c = json.loads(p.read_text())
ads = json.loads((Path(c["meta"]["brands"]["B"]["dir"]) / "ads.json").read_text())
first = [lid for lid, a in ads.items()
         if (a.get("sample_views") or {}).get("all") and ({"video", "meme"} & set(a["sample_views"]))]
assert len(first) == 30, len(first)
med = {lid: c["ads"][lid]["medium"] for lid in first}
c["meta"]["brands"]["B"]["top30_all"] = {"video": sum(1 for m in med.values() if m == "video"),
                                        "image": sum(1 for m in med.values() if m == "image"), "n": 30}
c["meta"]["snapshot_note"] = ("The page date is Fitelo's last pull; Cult.fit was last pulled on 20 November, "
                              "so ads it started after that are not in the sample, and its 60 are about 4% of the "
                              "1,356 or so live ads the Library listed for it on 12 December (three tries since came back empty).")
c["meta"]["days_note"] = ("each ad is counted to its own pull date (Cult.fit and Fitelo's first 34 to 20 November, "
                          "24 Fitelo image ads to 23 November, 30 to 3 December, 61 to 11 December and Fitelo's newest 17 to 12 December).")
c["meta"]["order_note"] = ("The sample follows the Library's default order, and for 76 of Fitelo's newer ads its relevance order "
                           "(30 from the all-ads view on 3 December, 30 from a search for the word \"your\" and 16 from a search for \"and\" among video ads); "
                           "20 more came from a search for \"the\" and 12 from searches for \"and\", in the default order. None is ranked by impressions.")
c["meta"]["order_method"] = ("The default and relevance orders are the Library's own and are not documented, so neither is a "
                             "ranking by impressions or spend.")
p.write_text(json.dumps(c, indent=1, ensure_ascii=False))
print("fix_meta: Fitelo first 30 of the 19 Nov all-ads view:", c["meta"]["brands"]["B"]["top30_all"])

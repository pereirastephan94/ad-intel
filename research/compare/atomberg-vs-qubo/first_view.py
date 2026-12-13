"""Pair-local fix, run after compute.py: both brands' top 30 lines and the method lines.
The crawler records every all-ads view as sample_views {"all": rank}, whatever its sort: Atomberg's default view
(20 Nov 2026), its relevancy view (8 Dec) and its impressions-ascending view (10 Dec); Qubo's default view (20 Nov)
and its impressions-ascending view (10 Dec). So compute.py's "first 30 in the all-ads view" mixes ads from several
orders. (Atomberg's two 12 Dec keyword searches and Qubo's 13 Dec search for "your" are recorded as "keyword", the 11 Dec image-and-meme view and Qubo's 12 Dec image-and-meme view in the relevancy order are both recorded under "meme", and Qubo's 11 Dec video view sorted by impressions under "video", not "all", so none mixes in.) The default view's ads are the ones read on 20 Nov (start date + days live = 2026-11-20) that carry an
"all" rank. This sets meta.brands.{A,B}.top30_all from those 30 only, and the method lines build.py reads
(snapshot_note, days_note, order_note, order_method), since days run to three read dates and the sample mixes
three Library orders. Usage: python3 first_view.py <comparison.json>"""
import datetime as dt
import json
import sys
from pathlib import Path

p = Path(sys.argv[1])
C = json.loads(p.read_text())


def read_on(a):
    return dt.date.fromisoformat(a["start_date"]) + dt.timedelta(days=int(a["days"]))


for k in "AB":
    first = [a for a in C["ads"].values() if a["brand"] == k and a["start_date"] and a["days"] is not None
             and (a.get("sample_views") or {}).get("all") and read_on(a) == dt.date(2026, 11, 20)]
    assert len(first) == 30, (k, len(first))
    C["meta"]["brands"][k]["top30_all"] = {"video": sum(a["medium"] == "video" for a in first),
                                           "image": sum(a["medium"] == "image" for a in first), "n": 30}
C["meta"]["days_note"] = ("counted to the day each ad was read: 20 Nov 2026 for Qubo's first 42 and Atomberg's first 30, "
                          "8 Dec 2026 for Atomberg's next 30, 10 Dec 2026 for the next 17 of Atomberg and 13 of Qubo, "
                          "and 11 Dec 2026 for the 29 Atomberg and 5 Qubo image ads from the image-and-meme view and the 12 Qubo videos from the "
                          "video view sorted by impressions, and 12 Dec 2026 for Qubo's 18 sale cards from the image-and-meme view in the relevancy order and Atomberg's 8 ads from a keyword search for \"you\" and 14 from a search for \"your\" among video ads, both in the default order, and 13 Dec 2026 for Qubo's 5 ads from a keyword search for \"your\" among all ads in the default order (an ad started the day before it was read counts as 1 day live).")
C["meta"]["snapshot_note"] = ("Ads were read live on 20 Nov, 8 Dec, 10 Dec, 11 Dec, 12 Dec (Qubo's 18 sale cards and Atomberg's 22 keyword-search ads) and 13 Dec 2026 (Qubo's 5 keyword-search ads); Atomberg was last read 12 Dec. An ad read on an earlier day was not "
                              "checked again, even when a later view showed it.")
C["meta"]["order_note"] = ("Atomberg's videos come from the Library's default and relevancy orders (18 of them, read 12 Dec, from keyword searches for \"you\" and \"your\" in the default order) and, for 7 Atomberg and 13 Qubo ads, "
                           "impressions lowest first; three views read 11 Dec are sorted by impressions, highest first: "
                           "Atomberg's 29 and Qubo's 5 new image ads, and Qubo's 12 video ads of that day; Qubo's 18 sale cards come from its image-and-meme view in the relevancy order, read 12 Dec, and its 5 newest ads from a keyword search for \"your\" in the default order, read 13 Dec.")
C["meta"]["order_method"] = ("The default and relevancy orders are the Library's own and are not documented, so neither is "
                             "a ranking by impressions or spend; the ads from the lowest-impressions view are among each "
                             "brand's least shown, and the 11 Dec image-and-meme views and Qubo's 11 Dec video view rank ads by Library "
                             "impressions, which is reach, not results.")
p.write_text(json.dumps(C, indent=1, ensure_ascii=False))
print("first views:", C["meta"]["brands"]["A"]["top30_all"], C["meta"]["brands"]["B"]["top30_all"])

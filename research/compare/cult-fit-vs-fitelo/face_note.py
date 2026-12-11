"""Pair-local fix to comparison.json: who is on screen in two Fitelo scale images.

Usage: python3 face_note.py <comparison.json>

The tags of 1159228533346956 and 2210709843657576 (FT-c31) say face "celebrity_named" because the image prints
a public figure's name ("<name>'s Smart Scale"). The 9 December pull adds four more: two c31 copies (2216206239012426,
4721916248044282), c65 (1491370569593067, the same line at ₹949) and the c74 video (1555135999833343), where a
presenter says the name over a cut-out of a man holding the scale. The 11 Dec search for "and" adds c96 (1815313633133387): its ad
text names a public figure as trusting Fitelo, while the video shows the unnamed grey-haired presenter and a customer. Nothing on the image says the man holding the scale is that person (concepts.md),
and the page must never identify anyone from a face, so the "On screen" line and the who-is-on-screen chart
would wrongly read "named celebrity". This sets both to "actor_model" (shown as "actor or model") in
comparison.json only; research/fitelo is not changed. Run after compute.py.
"""
import json
import sys
from collections import Counter
from pathlib import Path

IDS = ["1159228533346956", "2210709843657576", "2216206239012426", "4721916248044282", "1491370569593067"]
PRESENTER = ["1555135999833343", "1815313633133387"]  # c74, c96: a presenter speaks to camera; set to "presenter"
p = Path(sys.argv[1])
c = json.loads(p.read_text())
for i in IDS:
    t = c["ads"][i]["tags"]
    if t.get("face") == "celebrity_named":
        t["face"] = "actor_model"
for i in PRESENTER:
    t = c["ads"][i]["tags"]
    if t.get("face") == "celebrity_named":
        t["face"] = "presenter"
assert not any(a["tags"].get("face") == "celebrity_named" for a in c["ads"].values())
c["breakdowns"]["face"]["B"] = dict(Counter(a["tags"].get("face") for a in c["ads"].values()
                                            if a["brand"] == "B" and a["tags"].get("face")).most_common())
p.write_text(json.dumps(c, indent=1, ensure_ascii=False))
print("face_note:", c["breakdowns"]["face"]["B"])

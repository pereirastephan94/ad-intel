"""Pair-local fix to comparison.json: who is on screen in two Fitelo scale images.

Usage: python3 face_note.py <comparison.json>

The tags of 1159228533346956 and 2210709843657576 (FT-c31) say face "celebrity_named" because the image prints
"Milind Soman's Smart Scale". Nothing on the image says the man holding the scale is that person (concepts.md),
and the page must never identify anyone from a face, so the "On screen" line and the who-is-on-screen chart
would wrongly read "named celebrity". This sets both to "actor_model" (shown as "actor or model") in
comparison.json only; research/fitelo is not changed. Run after compute.py.
"""
import json
import sys
from collections import Counter
from pathlib import Path

IDS = ["1159228533346956", "2210709843657576"]
p = Path(sys.argv[1])
c = json.loads(p.read_text())
for i in IDS:
    t = c["ads"][i]["tags"]
    if t.get("face") == "celebrity_named":
        t["face"] = "actor_model"
c["breakdowns"]["face"]["B"] = dict(Counter(a["tags"].get("face") for a in c["ads"].values()
                                            if a["brand"] == "B" and a["tags"].get("face")).most_common())
p.write_text(json.dumps(c, indent=1, ensure_ascii=False))
print("face_note:", c["breakdowns"]["face"]["B"])

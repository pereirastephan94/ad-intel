"""Pair-local wording fix to the built page (run by build.sh after build.py; no shared tool is changed).
The 12 and 13 Dec 2026 Cult.fit pulls (90, 120, then 150 ads) added 28 videos (61 ads) whose files could not be fetched (the video
host is refused by this session's proxy), so they have no metrics.json and compute.py leaves them out of the timing medians; one
more video was never captured at all. Fitelo's 175-ad pull added 2 such videos (4 ads). The pacing note says so: Cult.fit's
figures cover 22 of its 51 videos, Fitelo's 89 of 91.
Each replacement must match exactly the stated number of times, else the script stops. A search of the page for template
tokens ("{{") must come back empty.
Usage: python3 fix_page.py <index.html>"""
import re
import sys
from pathlib import Path

p = Path(sys.argv[1])
s = p.read_text()
FIX = [
    ("Medians over distinct videos, not ads, so one video run in many versions counts once.",
     "Medians over distinct videos, not ads, so one video run in many versions counts once. Cult.fit&#x27;s 28 videos started "
     "8 to 12 December (61 ads: the Power Up, Price Drop, Goal Rush and Year End cards, among them a 4.1-second square Power Up card, the gag&#x27;s square cut and the empty-gym tour) "
     "could not be fetched, so their cuts, tempo and music are not measured, and one September video was never captured: its "
     "figures cover 22 of its 51 videos. Fitelo&#x27;s 2 newest videos (4 ads, started 7 to 11 December) could not be fetched either: "
     "its figures cover 89 of its 91.", 1),
]
BANNED = re.compile(r"[–—]|\b(works|winning|winner|effective|top|converts|successful|scaling)\b", re.I)
for old, new, n in FIX:
    got = s.count(old)
    if got != n:
        sys.exit(f"fix_page: {old[:60]!r} found {got} times, want {n}")
    if BANNED.search(new):
        sys.exit(f"fix_page: banned word or dash in {new[:60]!r}")
    s = s.replace(old, new)
if "{{" in s:
    sys.exit("fix_page: a template token is still on the page")
p.write_text(s)
print("fix_page: pacing note set")

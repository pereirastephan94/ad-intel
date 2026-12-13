"""Pair-local wording fixes to the built page (run by build.sh after build.py; no shared tool is changed).
build.py assumes one snapshot date and one Library order. GIVA's ads were read on 22 Nov to 13 Dec and CaratLane's on 3, 10 and 11 Dec, so the
header says "read 22 Nov to 13 Dec 2026" instead of "snapshot 13 Dec 2026"; the sites were read 10 to 13 Dec. Each replacement must match exactly the
stated number of times, else the script stops.
Usage: python3 fix_page.py <index.html>"""
import re
import sys
from pathlib import Path

p = Path(sys.argv[1])
s = p.read_text()
FIX = [
    ("snapshot 13 Dec 2026.", "read 22 Nov to 13 Dec 2026.", 1),
    ("This sample is the Library's default order, so a recent ad",
     "This sample mixes the Library's default and relevancy orders, two keyword searches and views sorted by impressions (20 GIVA ads lowest first, "
     "CaratLane's 8 videos highest first, its 21 image-and-meme ads by relevancy and by impressions alike), so a recent ad", 1),
    ("The views were taken in the Library's default order, so the video and image split",
     "The views were taken in several Library orders (see the sample rule), so the video and image split", 1),
    ("<b>Snapshot.</b> 13 December 2026.", "<b>Snapshots.</b> Last read 13 December 2026.", 1),
    ("Built from the public Meta Ad Library on 13 December 2026.", "Built from the public Meta Ad Library, 22 Nov to 13 Dec 2026.", 1),
    ("(read 10 December 2026)", "(read 10 to 13 December 2026)", 1),
]
BANNED = re.compile(r"[–—]|\b(works|winning|winner|effective|top|converts|successful|scaling)\b", re.I)
for old, new, n in FIX:
    got = s.count(old)
    if got != n:
        sys.exit(f"fix_page: {old[:60]!r} found {got} times, want {n}")
    if BANNED.search(new):
        sys.exit(f"fix_page: banned word or dash in {new[:60]!r}")
    s = s.replace(old, new)
p.write_text(s)
print(f"fix_page: {len(FIX)} wording fixes applied")

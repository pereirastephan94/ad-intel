"""Pair-local wording fixes to the built page (run by build.sh after build.py; no shared tool is changed).
build.py assumes one snapshot date and one sample order. Here the ads were pulled on several dates (Mokobara 22 to 23 Nov
and 8 Dec, DailyObjects 23 Nov and 10 Dec), half of Mokobara's sample comes from a view sorted by impressions and half of
DailyObjects' from a video view sorted by relevancy, so the lines that say otherwise are reworded. Each replacement must match exactly once (or the stated count), else the script stops.
Usage: python3 fix_page.py <index.html>"""
import re
import sys
from pathlib import Path

p = Path(sys.argv[1])
s = p.read_text()
FIX = [
    ("snapshot 10 Dec 2026.", "pulled 22 Nov to 10 Dec 2026.", 1),
    ("<b>Snapshot.</b> 10 December 2026. Ads live on that day only.",
     "<b>Snapshots.</b> Mokobara 22 to 23 Nov and 8 Dec 2026, DailyObjects 23 Nov and 10 Dec 2026. Each ad was live on the day it was pulled.", 1),
    ("ads still running are counted to the snapshot date.", "ads still running are counted to the day each ad was pulled.", 1),
    ("The views were taken in the Library's default order, so the video and image split",
     "The views were taken in the Library's default order (and, for half of Mokobara's sample, sorted by impressions; for half of DailyObjects', sorted by relevancy), so the video and image split", 1),
    ("so it is not a ranking by impressions or spend.",
     "so it is not a ranking by impressions or spend. Mokobara's 8 Dec view is sorted by impressions, a lifetime count, so it favours older ads. "
     "DailyObjects' 10 Dec video view is sorted by relevancy, which the Library does not explain; it returned only ads started 7 to 9 Dec.", 1),
    ("Ads launched in the last 30 days, and the months the rest started. This sample is the Library's default order,",
     "Ads that had run 30 days or fewer on the day they were pulled (23 Nov for the first 30 or 31 of each brand, 8 Dec for Mokobara's 28 new, "
     "10 Dec for DailyObjects' 30 new), and the months the rest started. Half of each sample follows the Library's default order,", 1),
    ("sampled ads launched in the last 30 days", "sampled ads had run 30 days or fewer when pulled", 2),
    ("The sample follows the Library's default order, not impressions.",
     "Each sample is half the Library's default order; the other half is Mokobara's impressions-sorted view and DailyObjects' relevancy-sorted view, which returned only December ads.", 1),
    ("Built from the public Meta Ad Library on 10 December 2026.", "Built from the public Meta Ad Library, 22 Nov to 10 Dec 2026.", 1),
    ("(read 3 December 2026)", "(read 3 December 2026; DailyObjects' Taiga, Stack Clear, Loop, Puft, watch-band and warranty pages again on 10 December)", 1),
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

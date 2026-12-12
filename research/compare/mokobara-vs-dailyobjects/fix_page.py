"""Pair-local wording fixes to the built page (run by build.sh after build.py; no shared tool is changed).
build.py assumes one snapshot date and one sample order. Here the ads were pulled on several dates (Mokobara 22 to 23 Nov,
8, 11 and 12 Dec; DailyObjects 23 Nov, 10 and 11 Dec), most of Mokobara's newer ads come from views sorted by impressions and
DailyObjects' from views sorted by relevancy and (its last 15, late on 11 Dec) by impressions, so the lines that say otherwise
are reworded. The 83-ad rebuild also rewrites the two "First 30" lines: compute.py reads both brands' all-ads ranks as one
order, but Mokobara's first 30 are its 22 Nov default view and DailyObjects' 29 come from its 11 Dec impressions view. Each replacement must match exactly once (or the stated count), else the script stops.
Usage: python3 fix_page.py <index.html>"""
import re
import sys
from pathlib import Path

p = Path(sys.argv[1])
s = p.read_text()
FIX = [
    ("snapshot 12 Dec 2026.", "pulled 22 Nov to 12 Dec 2026.", 1),
    ("<b>Snapshot.</b> 12 December 2026. Ads live on that day only.",
     "<b>Snapshots.</b> Mokobara 22 to 23 Nov, 8, 11 and 12 Dec 2026; DailyObjects 23 Nov, 10 and 11 Dec 2026. Each ad was live on the day it was pulled.", 1),
    ("ads still running are counted to the snapshot date.", "ads still running are counted to the day each ad was pulled.", 1),
    ("The views were taken in the Library's default order, so the video and image split",
     "The views were taken in the Library's default order (and, for 44 of Mokobara's ads, sorted by impressions, with 4 more from a keyword search; for 37 of DailyObjects', sorted by relevancy, and 15 more, sorted by impressions), so the video and image split", 1),
    ("so it is not a ranking by impressions or spend.",
     "so it is not a ranking by impressions or spend. Mokobara's 8 and 11 Dec views are sorted by impressions, a lifetime count, so they favour older ads. "
     "DailyObjects' 10 and 11 Dec relevancy views are sorted in a way the Library does not explain; the video view returned only ads started 7 to 9 Dec, the meme view 7 image ads started 20 Jul to 9 Dec. "
     "Its all-ads view sorted by impressions, read late on 11 Dec, gave 29 ads, 15 of them new videos started 21 Aug to 7 Dec; its first two are bag image ads with no price.", 1),
    ("Ads launched in the last 30 days, and the months the rest started. This sample is the Library's default order,",
     "Ads that had run 30 days or fewer on the day they were pulled (23 Nov for the first 30 or 31 of each brand, 8 Dec for Mokobara's next 28, "
     "10 Dec for DailyObjects' next 30, 11 Dec for Mokobara's 8 new videos and 8 image ads and DailyObjects' 7 image ads, 12 Dec for Mokobara's 4 Jeanius cards and, India time, DailyObjects' last 16), and the months the rest started. Under half of each sample follows the Library's default order (Mokobara 35 of 79 with its keyword search, DailyObjects 31 of 83),", 1),
    ("sampled ads launched in the last 30 days", "sampled ads had run 30 days or fewer when pulled", 2),
    ("The sample follows the Library's default order, not impressions.",
     "Under half of each sample is the Library's default order (Mokobara 35 of 79, 4 of them from a 12 Dec keyword search; DailyObjects 31 of 83); the rest is Mokobara's impressions-sorted views and DailyObjects' relevancy-sorted views, which returned mostly December ads, and its impressions-sorted view of 11 Dec, which added 15 videos started 21 Aug to 7 Dec.", 1),
    ("Built from the public Meta Ad Library on 12 December 2026.", "Built from the public Meta Ad Library, 22 Nov to 12 Dec 2026.", 1),
    ("(read 3 December 2026)", "(read 3 December 2026; DailyObjects' Taiga, Stack Clear, Loop, Puft, watch-band and warranty pages again on 10 December; Mokobara's tote, crossbody, wallet, backpack, Aisle Trunk and lunch bag pages and DailyObjects' Idyll, Loft, gifting, watch-band, charging-station, tech-organiser and crossbody pages on 11 December; Mokobara's two Jeanius pages, the Astrid and Belle Tote pages and its home-page banner on 12 December)", 1),
    ("First 30 in the Library's default order: you 12 video, 18 image; DailyObjects 24 video, 5 image.",
     "Mokobara's first 30 in its all-ads view, in the Library's default order (22 Nov): you 12 video, 18 image. DailyObjects' 29 in its all-ads view sorted by impressions (11 Dec): 24 video, 5 image, among them a dynamic-creative ad.", 1),
    ("First 30 in the Library's default order: you 24 video, 5 image; Mokobara 12 video, 18 image.",
     "Your 29 in your all-ads view sorted by impressions (11 Dec): 24 video, 5 image, among them a dynamic-creative ad. Mokobara's first 30 in its all-ads view, in the Library's default order (22 Nov): 12 video, 18 image.", 1),
]
BANNED = re.compile(r"[–—]|\b(works|winning|winner|effective|top|converts|successful|scaling)\b", re.I)
for old, new, n in FIX:
    got = s.count(old)
    if got != n:
        sys.exit(f"fix_page: {old[:60]!r} found {got} times, want {n}")
    if BANNED.search(new):
        sys.exit(f"fix_page: banned word or dash in {new[:60]!r}")
    s = s.replace(old, new)
# Template tokens: the collapsed Ad text panels of the catalogue ads print the unfilled fields literally. Rubric line 17
# (GIVA vs CaratLane rebuild) asks that a search of the page for "{{" comes back empty, so each token is shown as a
# bracketed note that says what the ad carries there.
TOKENS = {"{{product.name}}": "[unfilled product-name field]", "{{product.brand}}": "[unfilled brand field]"}
for old, new in TOKENS.items():
    s = s.replace(old, new)
if "{{" in s:
    sys.exit("fix_page: a template token is still on the page")
p.write_text(s)
print(f"fix_page: {len(FIX)} wording fixes applied, template tokens replaced")

"""Pair-local wording fix to the built page (run by build.sh after build.py; no shared tool is changed).
The 12 and 13 Dec 2026 Cult.fit pulls (90, 120, then 150 ads) added 28 videos (61 ads) whose files could not be fetched (the video
host is refused by this session's proxy), so they have no metrics.json and compute.py leaves them out of the timing medians; one
more video was never captured at all. Fitelo's 175-ad pull added 2 such videos (4 ads). The pacing note says so: Cult.fit's
figures cover 22 of its 63 videos (the 13 Dec pass added 12 more with no video file: their stills and readings count, their timing
does not), Fitelo's 89 of 91.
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
     "figures cover 22 of its 63 videos, since 12 more videos first seen on 13 December (13 ads, eight of them Delhi centre cards) could not be downloaded either: their stills and scripts are on this page, their timing is not. Fitelo&#x27;s 2 newest videos (4 ads, started 7 to 11 December) could not be fetched either: "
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
# A still box left empty (img_tag with no still) belongs only to an ad whose video nobody saw (one September Cult.fit ad; the 13 ads
# of the 13 Dec pass now show their stills, bde57fb); say so inside the box rather than leave a blank tile.
EMPTY = 'aria-label="no still" style="aspect-ratio:4/5;background:var(--line-2)"></div>'
k = s.count(EMPTY)
if k < 1:
    sys.exit(f"fix_page: {k} empty still boxes, want 1 or more")
s = s.replace(EMPTY, 'aria-label="video not seen" style="aspect-ratio:4/5;background:var(--line-2);display:flex;align-items:center;'
              'justify-content:center;text-align:center;font-size:11px;color:var(--muted);padding:4px">Video not seen</div>')
# The ad's own headline words (eight Delhi-region centre cards of 26 Nov) are marked as quoted ad content (class q), which the
# lint skips as it skips every other quoted ad line; make_persp.py writes a marker so build.py's lint never sees the bare word.
MARK, LAB = "QTOPSPOTQ", "&quot;Top Fitness Spot&quot;"
if MARK not in s:
    sys.exit("fix_page: marker QTOPSPOTQ missing")
s = s.replace(MARK, f'<span class="q">{LAB}</span>')
if "QTOPSPOT" in s:
    sys.exit("fix_page: a label marker is left")
if "{{" in s:
    sys.exit("fix_page: a template token is still on the page")
p.write_text(s)
p.write_text(s)
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "teardown" / "compare"))
import json  # noqa: E402
import build  # noqa: E402
here = Path(__file__).resolve().parent
issues = build.lint(s, json.loads((here / "perspectives.json").read_text()), json.loads((here / "comparison.json").read_text()))
print(f"fix_page: pacing note and label marker set; lint on the final page: {len(issues)} issue(s)")
for i in issues:
    print("  -", i)

"""Pair-local wording fixes to the built page (run by build.sh after build.py; no shared tool is changed).
build.py assumes one snapshot date and one sample order. Here Stable Money's first 33 ads and all 30 Wint Wealth ads were
read on 19 Nov 2026 from views sorted by impressions, and Stable Money's other 30 on 11 Dec from a view sorted by
relevancy, so the lines that say otherwise are reworded. Each replacement must match exactly the stated number of times,
else the script stops. A search of the page for template tokens ("{{") must come back empty.
Usage: python3 fix_page.py <index.html>"""
import re
import sys
from pathlib import Path

p = Path(sys.argv[1])
s = p.read_text()
FIX = [
    ("snapshot 11 Dec 2026.", "read 19 Nov and 11 Dec 2026.", 1),
    ("Ads launched recently that already made a sample ranked by lifetime impressions are carrying real weight.",
     "Ads that had run 30 days or fewer on the day they were read. On 19 Nov the views were sorted by lifetime impressions, so a recent ad "
     "there had already reached many people; Stable Money's 30 December videos come from a view sorted by relevancy (11 Dec), so they show "
     "what it started in December, not what it shows most. Wint Wealth's views returned no ads on 11 Dec.", 1),
    ("Ads still in the sample, by start month. Impressions add up over time, so older months are favoured.",
     "Ads in the sample, by start month. Impressions add up over time, so older months are favoured in the 19 Nov views; "
     "Stable Money's December bar comes from the 11 Dec relevancy view.", 1),
    ("We use what is public: whether the Library ranks an ad highest by impressions, how long it has run, and how many versions run.",
     "We use what is public: whether the Library ranks an ad highest by impressions (19 Nov views), how long it has run, and how many "
     "versions run. The 11 Dec relevancy view is the Library's own undocumented order, not a ranking by impressions or spend.", 1),
    ("<b>Snapshot.</b> 11 December 2026.", "<b>Snapshots.</b> 19 November and 11 December 2026.", 1),
    ("Built from the public Meta Ad Library on 11 December 2026.", "Built from the public Meta Ad Library, read 19 November and 11 December 2026.", 1),
    ("sampled ads launched in the last 30 days", "sampled ads had run 30 days or fewer when read", 2),
]
BANNED = re.compile(r"[–—]|\b(works|winning|winner|effective|top|converts|successful|scaling)\b", re.I)
for old, new, n in FIX:
    got = s.count(old)
    if got != n:
        sys.exit(f"fix_page: {old[:60]!r} found {got} times, want {n}")
    if BANNED.search(new):
        sys.exit(f"fix_page: banned word or dash in {new[:60]!r}")
    s = s.replace(old, new)
# The end-card label is the ad's own words; it is marked as quoted ad content (class q), which the lint skips, as it
# skips every other quoted ad line. The generators write a marker so that build.py's lint never sees the bare word.
LABELS = {"QTOPFD1Q": "India&#x27;s Top FD Rates", "QTOPFD2Q": "India&#x27;s Top FD rates", "QTOPFD3Q": "India&#x27;s top FD rates"}
for mk, lab in LABELS.items():
    if mk not in s:
        sys.exit(f"fix_page: marker {mk} missing")
    s = s.replace(mk, f'<span class="q">&quot;{lab}&quot;</span>')
if "QTOPFD" in s:
    sys.exit("fix_page: a label marker is left")
if "{{" in s:
    sys.exit("fix_page: a template token is still on the page")
p.write_text(s)
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "teardown" / "compare"))
import json  # noqa: E402
import build  # noqa: E402
here = Path(__file__).resolve().parent
issues = build.lint(s, json.loads((here / "perspectives.json").read_text()), json.loads((here / "comparison.json").read_text()))
print(f"fix_page: {len(FIX)} wording fixes applied; lint on the final page: {len(issues)} issue(s)")
for i in issues:
    print("  -", i)

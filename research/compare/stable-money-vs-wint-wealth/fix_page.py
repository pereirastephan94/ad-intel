"""Pair-local wording fixes to the built page (run by build.sh after build.py; no shared tool is changed).
build.py assumes one snapshot date and one sample order. Here Stable Money's first 33 ads and Wint Wealth's first 30 were
read on 19 Nov 2026 from views sorted by impressions, Stable Money's next 30 on 11 Dec and Wint Wealth's other 30 on
12 Dec from views sorted by relevancy, Stable Money's 29 image ads on 12 Dec from its image-and-meme view in the default
order, and its 8 October and November films on 13 Dec from its all-ads view sorted by lowest impressions, and Wint Wealth's
23 image ads on 13 Dec from its image-and-meme view sorted by lowest impressions, and its 11 video ads started 12 Dec on 13 Dec from its
all-ads view sorted by relevancy, so the lines that say otherwise are reworded. The pacing note says how many Wint
Wealth videos are left out of the timing figures (no video file, so not measured). Each replacement must match exactly the stated number of times,
else the script stops. A search of the page for template tokens ("{{") must come back empty.
Usage: python3 fix_page.py <index.html>"""
import re
import sys
from pathlib import Path

p = Path(sys.argv[1])
s = p.read_text()
FIX = [
    ("snapshot 13 Dec 2026.", "read 19 Nov, 11, 12 and 13 Dec 2026.", 1),
    ("Ads launched recently that already made a sample ranked by lifetime impressions are carrying real weight.",
     "Ads that had run 30 days or fewer on the day they were read. On 19 Nov the views were sorted by lifetime impressions, so a recent ad "
     "there had already reached many people; Stable Money's 30 December videos come from a view sorted by relevancy (11 Dec), so they show "
     "what it started in December, not what it shows most; Wint Wealth's 30 December videos come from its video view sorted by relevancy "
     "(12 Dec), read the same way; Stable Money's 29 image ads read 12 Dec come from its image-and-meme view in the Library's default "
     "order, so the 3 of them that had run 30 days or fewer show what it was running, not what it shows most; the one of its 8 films "
     "read 13 Dec (from its all-ads view sorted by lowest impressions) that had run 30 days or fewer is among the ads it shows least. "
     "None of Wint Wealth's 23 image ads read 13 Dec had run 30 days or fewer (each had run 50 days or more); its 11 video ads read 13 Dec "
     "(all started 12 Dec) come from its all-ads view sorted by relevancy, so they show what it started that day, not what it shows most.", 1),
    ("Ads still in the sample, by start month. Impressions add up over time, so older months are favoured.",
     "Ads in the sample, by start month. Impressions add up over time, so older months are favoured in the 19 Nov views; "
     "each brand's December bar comes from a relevancy view (11 and 12 Dec), and 29 of Stable Money's July to November ads "
     "(all image ads) from its image-and-meme view in the default order (12 Dec); 8 of its October and November films from its "
     "all-ads view sorted by lowest impressions (13 Dec), which favours the ads it shows least; Wint Wealth's 23 May, September and "
     "October image ads from its image-and-meme view sorted the same way (13 Dec); Wint Wealth's 11 video ads started 12 Dec from its all-ads "
     "view sorted by relevancy (13 Dec).", 1),
    ("We use what is public: whether the Library ranks an ad highest by impressions, how long it has run, and how many versions run.",
     "We use what is public: whether the Library ranks an ad highest by impressions (19 Nov views), how long it has run, and how many "
     "versions run. The 11 and 12 Dec relevancy views and Stable Money's 12 Dec image-and-meme view in the default order are the "
     "Library's own undocumented orders, not a ranking by impressions or spend; its 13 Dec view sorted by lowest impressions lists the "
     "ads it shows least, so its 8 films from that view carry no sign of weight, and nor do Wint Wealth's 23 image ads from its "
     "image-and-meme view sorted the same way on 13 Dec (dynamic creative, first card saved only); Wint Wealth's 13 Dec all-ads view sorted "
     "by relevancy, which added 11 video ads started 12 Dec, is another undocumented order.", 1),
    ("<b>Snapshot.</b> 13 December 2026.", "<b>Snapshots.</b> 19 November, 11, 12 and 13 December 2026.", 1),
    ("Built from the public Meta Ad Library on 13 December 2026.", "Built from the public Meta Ad Library, read 19 November, 11, 12 and 13 December 2026.", 1),
    ("Medians over distinct videos, not ads, so one video run in many versions counts once.",
     "Medians over distinct videos, not ads, so one video run in many versions counts once. Wint Wealth&#x27;s 11 videos first started 9 to 11 Dec "
     "and its split-screen re-edit started 12 Dec could not be downloaded, so they are not measured and are left out: its figures cover 13 of "
     "its 25 distinct videos.", 1),
    ("sampled ads launched in the last 30 days", "sampled ads had run 30 days or fewer when read", 2),
    # 13 Dec, 83 Wint Wealth ads: the first-card caveat wherever the builder counts or shows Wint Wealth image ads
    ("Stable Money has no image ads here. </p>", "Stable Money has no image ads here. FCNOTE</p>", 2),
    ('<span class="num">you 32, them 34 sampled</span></div>', '<span class="num">you 32, them 34 sampled</span></div><p class="smallbase">FCNOTE</p>', 1),
    ('<span class="num">you 34, them 32 sampled</span></div>', '<span class="num">you 34, them 32 sampled</span></div><p class="smallbase">FCNOTE</p>', 1),
    (" bonds image ads (", " bonds image ads, first cards only (", 3),
    ("27 distinct images behind 94 ads (60 video ads, 34 image ads)",
     "27 distinct images behind 94 ads (60 video ads, 34 image ads; each image ad is dynamic creative and only its first card was saved, so these are first cards)", 1),
    ("Largest text, share of each brand&#x27;s sampled image ads.", "Largest text, share of each brand&#x27;s sampled image ads. FCNOTE", 1),
]
BANNED = re.compile(r"[–—]|\b(works|winning|winner|effective|top|converts|successful|scaling)\b", re.I)
for old, new, n in FIX:
    got = s.count(old)
    if got != n:
        sys.exit(f"fix_page: {old[:60]!r} found {got} times, want {n}")
    if BANNED.search(new):
        sys.exit(f"fix_page: banned word or dash in {new[:60]!r}")
    s = s.replace(old, new)
s = s.replace("FCNOTE", "Wint Wealth&#x27;s image ads are dynamic creative (3 or 4 cards each) and only the first card of each was saved, so its image rows count and show first cards.")
# Appendix: every Wint Wealth image ad card says it shows the first card only (34 cards).
APX = '<span class="sumlabel">Wint Wealth</span><span class="sumstat num">94 ads</span>'
if s.count(APX) != 1:
    sys.exit("fix_page: Wint Wealth appendix header not found once")
head, tail = s.split(APX)
if tail.count("Image ad, ") != 34:
    sys.exit(f"fix_page: {tail.count('Image ad, ')} Wint Wealth appendix image cards, want 34")
s = head + APX + tail.replace("Image ad, ", "Image ad, first of 3 or 4 cards (only that card was saved), ")
# The end-card label is the ad's own words; it is marked as quoted ad content (class q), which the lint skips, as it
# skips every other quoted ad line. The generators write a marker so that build.py's lint never sees the bare word.
LABELS = {"QTOPFD1Q": "India&#x27;s Top FD Rates", "QTOPFD2Q": "India&#x27;s Top FD rates", "QTOPFD3Q": "Top FD rates in India",
          "QTOPRD1Q": "India&#x27;s Top RD Rates"}  # 13 Dec: the Diwali-sale RD skit's end card
USED = {"QTOPFD3Q", "QTOPRD1Q"}  # 13 Dec: the Stop or fix title that used QTOPFD1Q was rewritten; the others stay optional
for mk, lab in LABELS.items():
    if mk in USED and mk not in s:
        sys.exit(f"fix_page: marker {mk} missing")
    s = s.replace(mk, f'<span class="q">&quot;{lab}&quot;</span>')
if "QTOPFD" in s or "QTOPRD" in s:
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

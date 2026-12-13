"""Pair-local fix, run after build.py: the Now vs always lede.
build.py prints "This sample is the Library's default order" under Now vs always whenever --sample-order is default.
This sample mixes the default order, the relevancy order, impressions lowest first (7 Atomberg and 13 Qubo ads)
and impressions highest first (11 Dec image ads of both, Qubo's 12 new videos), so the sentence is replaced in the built page (exactly once, or the script stops). A tool fix would be an
optional meta key for this lede, as order_note already is for the launch chart.
Also adds the measured-video counts to the Pacing lede (95-ad Qubo pull).
Usage: python3 now_lede.py <built index.html>"""
import sys
from pathlib import Path

p = Path(sys.argv[1])
h = p.read_text()
old = "This sample is the Library&#x27;s default order, so a recent ad"
if old not in h:
    old = "This sample is the Library's default order, so a recent ad"
new = ("This sample mixes the Library&#x27;s default and relevancy orders with views sorted by impressions, lowest first for "
       "some ads of both brands and highest first for the image ads of both and Qubo's video ads read 11 Dec, so a recent ad").replace("&#x27;", "&#x27;" if "&#x27;" in old else "'")
assert h.count(old) == 1, h.count(old)
p.write_text(h.replace(old, new))
print("now lede replaced")

# 95-ad Qubo pull (13 Dec 2026): the pacing lede says how many videos were measured (COMPARE_RUNBOOK.md step 6: say how
# many videos are out of timing). The 3 Qubo videos first read 13 Dec have no file and no metrics.json.
h = p.read_text()
old = "Medians over distinct videos, not ads, so one video run in many versions counts once."
assert h.count(old) == 1, h.count(old)
h = h.replace(old, old + " Atomberg: all 79 of its videos measured. Qubo: 28 of 31 measured; the 3 first read 13 Dec "
              "(4 ads: the 54-second heater cut, the Sunny 1200W film run as 2 ads and the car purifier film) could not be "
              "downloaded, so they are left out of every timing figure here. Words a minute also leave out films whose speech "
              "could not be read.")
p.write_text(h)
print("pacing lede replaced")

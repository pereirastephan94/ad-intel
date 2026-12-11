"""Pair-local fix, run after build.py: the Now vs always lede.
build.py prints "This sample is the Library's default order" under Now vs always whenever --sample-order is default.
This sample mixes the default order, the relevancy order, impressions lowest first (7 Atomberg and 13 Qubo ads)
and impressions highest first (11 Dec image ads of both, Qubo's 12 new videos), so the sentence is replaced in the built page (exactly once, or the script stops). A tool fix would be an
optional meta key for this lede, as order_note already is for the launch chart.
Usage: python3 now_lede.py <built index.html>"""
import sys
from pathlib import Path

p = Path(sys.argv[1])
h = p.read_text()
old = "This sample is the Library&#x27;s default order, so a recent ad"
if old not in h:
    old = "This sample is the Library's default order, so a recent ad"
new = ("This sample mixes the Library&#x27;s default and relevancy orders with views sorted by impressions, lowest first for "
       "some ads of both brands and highest first for the image ads of both and Qubo's new videos read 11 Dec, so a recent ad").replace("&#x27;", "&#x27;" if "&#x27;" in old else "'")
assert h.count(old) == 1, h.count(old)
p.write_text(h.replace(old, new))
print("now lede replaced")

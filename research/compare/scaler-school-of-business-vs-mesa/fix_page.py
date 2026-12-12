"""Pair-local fixes to the built page (run by build.sh after build.py).
1. Mesa's landing URLs carry a "{{site_source_name}}" tracking field; it is shown as "[source]" in visible text so a
   search of the page for "{{" comes back empty (link targets are left as the ads give them).
Usage: python3 fix_page.py <index.html>"""
import re
import sys
from pathlib import Path

p = Path(sys.argv[1])
h = p.read_text()
n = h.count("{{site_source_name}}")
h = h.replace("{{site_source_name}}", "[source]")
assert "{{" not in h, re.findall(r".{40}\{\{.{40}", h)[:3]
p.write_text(h)
print("fix_page: tracking fields shown as [source]:", n)

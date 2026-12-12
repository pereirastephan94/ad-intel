"""Blurred copies of stills that print a name or handle beside a face (COMPARE_RUNBOOK.md step 6, RUBRIC.md line 17).
128-ad pull (12 Dec 2026): the Telugu Intellon film AT-c90 (969111965558719, ad 2183846322173122) opens on a channel
clip whose watermark handle runs across the lower third beside the man's face in still02_1s.jpg, the still the page uses
for the ad; the band holding the handle is blurred. (redacted/1098587432759678.jpg, the AT-c70 card whose reviewer
header is blurred, was made by hand on 11 Dec and is kept as it is.) Usage: python3 make_redacted.py"""
from pathlib import Path
from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent
R = HERE.parents[1]
JOBS = [("atomberg/videos/969111965558719/still02_1s.jpg", "969111965558719_still02_1s.jpg", (230, 630, 480, 680))]
for src, out, box in JOBS:
    im = Image.open(R / src).convert("RGB")
    band = im.crop(box).filter(ImageFilter.GaussianBlur(14))
    im.paste(band, box[:2])
    im.save(HERE / "redacted" / out, quality=90)
    print("blurred", out, box)

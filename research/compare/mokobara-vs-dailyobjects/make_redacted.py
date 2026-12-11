"""Blurred copies of DailyObjects stills that print a person's name beside a face (run once; post_compute.py points the
page at them). research/dailyobjects is not changed.

Usage: python3 make_redacted.py   (from the repo root)

The page never identifies anyone from a face, and RUBRIC.md line 17 asks that no still shows a name beside a face.
The 11 Dec rebuild (83 ads) gridded the 16 new stills the page uses: one prints a name beside a face, the Node creator
film DO-c70, whose first-second caption grows "hii I'm" into her first name above her face. Its copy blurs that band.
Boxes are fractions of the image (x0, y0, x1, y1). Output: redacted/<still path with / as _> in this folder.
"""
from pathlib import Path

from PIL import Image, ImageFilter

R = Path("research/dailyobjects")
OUT = Path("research/compare/mokobara-vs-dailyobjects/redacted")
BOX = {
    "videos/1402671905273567/still02_1s.jpg": [(0.10, 0.17, 0.90, 0.36)],  # DO-c70 caption with her first name
}


def out_name(still):
    return still.replace("/", "_")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for still, boxes in BOX.items():
        im = Image.open(R / still).convert("RGB")
        w, h = im.size
        for x0, y0, x1, y1 in boxes:
            b = (int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h))
            im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(radius=max(12, (b[3] - b[1]) // 3))), b)
        im.save(OUT / out_name(still), quality=88)
        print("wrote", OUT / out_name(still))

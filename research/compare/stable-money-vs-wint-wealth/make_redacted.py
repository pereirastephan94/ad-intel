"""Blurred copies of Stable Money image ads that print a cardholder name on the card beside a face (92-ad build,
12 Dec 2026). The page never shows a name beside a face: three card pictures show a woman next to a card whose name line
is legible (a sample name). The band holding the name is blurred; the rest of the picture is unchanged. Card pictures
with a printed name and no face (hands or a wallet only) are left as they are. Writes redacted/<library_id>.jpg.
Usage: python3 make_redacted.py"""
from pathlib import Path

from PIL import Image, ImageFilter

H = Path(__file__).resolve().parent
SRC = H.parents[1] / "stable-money" / "images"
# library id: (left, top, right, bottom) of the name band, in the source image's pixels
BOXES = {
    "1111323598488251": (385, 462, 485, 495),     # 1080 x 566, card at the left beside the seated woman
    "1453015220310707": (1215, 430, 1335, 510),   # 2048 x 1071, card hanging from the walking woman's shoulder
    "1022650000551778": (995, 765, 1110, 855),    # 2048 x 1071, card in front of the woman on the sofa
}
# 13 Dec 2026 (100 ads): SM-c66's opening stills show a viewer's comment card printing a first name and town beside the
# presenter's face (0.5 to 3 s). The card's name line is blurred in each still the page may use; 480 x 480 stills.
VID = H.parents[1] / "stable-money" / "videos" / "1440232277965477"
VBOX = (10, 106, 165, 148)
VSTILLS = ["still01_0.5s.jpg", "still02_1s.jpg", "still03_2s.jpg", "still04_3s.jpg"]
out = H / "redacted"
out.mkdir(exist_ok=True)
for lid, box in BOXES.items():
    im = Image.open(SRC / f"{lid}.jpg").convert("RGB")
    band = im.crop(box).filter(ImageFilter.GaussianBlur(9))
    im.paste(band, box[:2])
    im.save(out / f"{lid}.jpg", quality=90)
    print("blurred", lid, box)
for f in VSTILLS:
    im = Image.open(VID / f).convert("RGB")
    band = im.crop(VBOX).filter(ImageFilter.GaussianBlur(7))
    im.paste(band, VBOX[:2])
    im.save(out / f"1440232277965477_{f}", quality=90)
    print("blurred", f, VBOX)
# 13 Dec 2026 (94 Wint Wealth ads): the director skit (WW-c29) is now a standout. At 9.1 s a one-word caption, "abhi",
# sits over the two men in the park; the breakdown reads it as the word "now" and names nobody, but it could read as a
# first name beside their faces, so the caption is blurred. 480 x 854 still.
W29 = H.parents[1] / "wint-wealth" / "videos" / "4499799726899001"
W29BOX = (180, 150, 300, 215)
im = Image.open(W29 / "still06_9.1s.jpg").convert("RGB")
band = im.crop(W29BOX).filter(ImageFilter.GaussianBlur(9))
im.paste(band, W29BOX[:2])
im.save(out / "4499799726899001_still06_9.1s.jpg", quality=90)
print("blurred WW-c29 still06_9.1s.jpg", W29BOX)

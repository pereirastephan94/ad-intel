"""Blurred copies of every still the page uses that prints a person's name beside a face (12 Dec 2026).
The page never puts a name beside a face: each box below is a caption, lower-third, name card or name label, blurred
in a copy written to redacted/ (originals untouched). post_compute.py points the ad stills and standout frames at the
copies. Boxes are fractions of the image (x0, y0, x1, y1), set by looking at every still the page uses (gridded).
SSB: the timeline film's name pill (c10, square and 16:9), the name card in c11, the caption naming the quoted man in
c04 and a desk card in c03's 4:5 cut. Mesa: lower-thirds in c08 and c27, the name labels in a c19 frame, and the image
ads that print a graduate's, speaker's or guest's name beside a photo (s06, s09, s11, s14, s22, s24, s26, s30, s31,
s32 and 1970342450594518), plus a first name printed in the line beside the face on s22 and s26.
Usage: python3 make_redacted.py"""
from pathlib import Path
from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent
R = HERE.parents[1]
OUT = HERE / "redacted"
OUT.mkdir(exist_ok=True)
A = R / "scaler-school-of-business"
B = R / "mesa"
FULL = (0.0, 0.0, 1.0, 1.0)
JOBS = {
    # SSB
    A / "videos/1187102100214955/still02_1s.jpg": [(0.0, 0.64, 1.0, 0.9)],
    A / "videos/29253950174255944/still02_1s.jpg": [(0.0, 0.34, 0.6, 0.64)],
    A / "videos/4862807954005664/still02_1s.jpg": [(0.08, 0.02, 0.92, 0.21)],
    A / "videos/1472544368190275/still02_1s.jpg": [(0.35, 0.84, 0.8, 1.0)],
    # Mesa video stills
    B / "videos/1846255523166302/still02_1s.jpg": [(0.0, 0.43, 1.0, 0.68)],
    B / "videos/3127280617475902/still02_1s.jpg": [(0.0, 0.43, 1.0, 0.68)],
    B / "videos/2146264469300756/still12_42.6s.jpg": [(0.0, 0.26, 1.0, 0.42)],
    # Mesa image ads
    B / "images/1142673288164979.jpg": [(0.18, 0.27, 0.55, 0.73)],
    B / "images/1807182770525323.jpg": [(0.18, 0.27, 0.55, 0.73)],
    B / "images/1156359373514198.jpg": [(0.18, 0.27, 0.55, 0.73)],
    B / "images/1155816333551292.jpg": [(0.0, 0.73, 1.0, 0.9)],
    B / "images/2328198717976318.jpg": [(0.58, 0.58, 1.0, 0.8), (0.05, 0.29, 0.21, 0.37)],
    B / "images/1590956169728112.jpg": [(0.58, 0.58, 1.0, 0.8), (0.05, 0.29, 0.21, 0.37)],
    B / "images/1678672987223513.jpg": [(0.58, 0.58, 1.0, 0.8), (0.05, 0.29, 0.21, 0.37)],
    B / "images/1713355977018738.jpg": [(0.58, 0.7, 1.0, 0.92), (0.08, 0.37, 0.23, 0.44)],
    B / "images/1675408854314317.jpg": [(0.58, 0.7, 1.0, 0.92), (0.08, 0.37, 0.23, 0.44)],
    B / "images/2224695381421496.jpg": [(0.03, 0.36, 0.52, 0.6)],
    B / "images/1110902988446909.jpg": [(0.12, 0.41, 0.88, 0.55)],
    B / "images/1852641609429245.jpg": [(0.0, 0.74, 0.72, 0.9)],
    B / "images/2123903501586465.jpg": [(0.0, 0.74, 0.72, 0.9)],
    B / "images/1133689316214942.jpg": [(0.0, 0.74, 0.72, 0.9)],
    B / "images/2041094996593471.jpg": [(0.52, 0.58, 1.0, 0.78)],
    B / "images/2218490036217900.jpg": [(0.3, 0.07, 0.97, 0.18)],
    B / "images/1657977816051453.jpg": [(0.25, 0.13, 0.92, 0.24)],
    B / "images/1970342450594518.jpg": [(0.0, 0.85, 1.0, 1.0)],
}
# The timeline film's name pill sits on the first seconds of the square cut (frames 0.5 to 3 s; the 1 s still is also
# every c10 ad's card still).
for f in ("still01_0.5s.jpg", "still02_1s.jpg", "still03_2s.jpg", "still04_3s.jpg"):
    JOBS[A / "videos/2029111111083645" / f] = [(0.0, 0.45, 0.68, 0.68)]


def out_name(p):
    rel = p.relative_to(p.parents[2] if p.parent.name != "images" else p.parents[1])
    return "_".join(rel.parts[-2:]) if p.parent.name != "images" else p.name


for p, boxes in JOBS.items():
    im = Image.open(p).convert("RGB")
    w, h = im.size
    for x0, y0, x1, y1 in boxes:
        box = (int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h))
        region = im.crop(box).filter(ImageFilter.GaussianBlur(max(8, w // 40)))
        im.paste(region, box)
    tgt = OUT / (("ssb_" if A in p.parents else "mesa_") + out_name(p))
    im.save(tgt, quality=88)
print("redacted", len(JOBS))

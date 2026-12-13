"""Blurred copies of Fitelo stills that print a person's name beside a face (run once; post_compute.py points the page at them).

Usage: python3 make_redacted.py   (from the repo root)

The page never identifies anyone from a face, and RUBRIC.md line 17 asks that no still shows a name beside a face.
These stills print a customer's, presenter's or public figure's name next to a person (a caption, a lower-third, a
review card, a possessive line over a man holding the scale, the payee line on prop cheques). Each copy blurs only
that band; boxes are fractions of the image (x0, y0, x1, y1), read from a gridded view of every Fitelo still the page
uses (11 Dec 2026; four new ones from the 138-ad pull the same day, two from the 149-ad pull, three from the 166-ad pull on 12 Dec, one from the 175-ad pull). Output: research/compare/cult-fit-vs-fitelo/redacted/<still path with / as _>. research/fitelo is not changed.
"""
from pathlib import Path

from PIL import Image, ImageFilter

R = Path("research/fitelo")
OUT = Path("research/compare/cult-fit-vs-fitelo/redacted")
BOX = {
    "images/1136777495913811.jpg": [(0.10, 0.165, 0.46, 0.24)],  # c29 caption name
    "images/1442141964187437.jpg": [(0.10, 0.165, 0.46, 0.24)],
    "images/1155803130663195.jpg": [(0.27, 0.08, 0.65, 0.19)],  # c40 headline name
    "images/2038486976817039.jpg": [(0.27, 0.08, 0.65, 0.19)],
    "images/1159228533346956.jpg": [(0.05, 0.215, 0.56, 0.262)],  # c31 possessive name line
    "images/2210709843657576.jpg": [(0.05, 0.215, 0.56, 0.262)],
    "images/2216206239012426.jpg": [(0.05, 0.215, 0.56, 0.262)],
    "images/4721916248044282.jpg": [(0.05, 0.215, 0.56, 0.262)],
    "images/1491370569593067.jpg": [(0.05, 0.195, 0.58, 0.245)],  # c65 name pill
    "images/1668096024775865.jpg": [(0.05, 0.335, 0.57, 0.38)],  # c43 name pill
    "images/1703976754452268.jpg": [(0.19, 0.39, 0.52, 0.435)],  # c32 name
    "images/1885107459323348.jpg": [(0.19, 0.39, 0.52, 0.435)],
    "images/2561524504335040.jpg": [(0.05, 0.165, 0.66, 0.36)],  # c39 review card with reviewer name and nickname
    "videos/1061307573599046/still02_1s.jpg": [(0.58, 0.18, 0.95, 0.275)],  # c02 caption
    "videos/1191597223831880/still02_1s.jpg": [(0.10, 0.62, 0.60, 0.685)],  # c74 spoken-name caption
    "videos/1418576316367055/still02_1s.jpg": [(0.07, 0.635, 0.44, 0.685)],  # c13 lower-third
    "videos/1631680115666414/still02_1s.jpg": [(0.07, 0.625, 0.32, 0.675)],  # c47 lower-third
    "videos/1711522106539363/still02_1s.jpg": [(0.14, 0.64, 0.44, 0.695)],  # c08 lower-third
    "videos/1805637266775957/still02_1s.jpg": [(0.04, 0.60, 0.32, 0.655)],  # c03 lower-third
    "videos/1811001903560005/still02_1s.jpg": [(0.06, 0.67, 0.70, 0.72)],  # c19 lower-third
    "videos/1855544622534781/still02_1s.jpg": [(0.04, 0.685, 0.54, 0.73)],  # c58 lower-third
    "videos/985413484287864/still02_1s.jpg": [(0.04, 0.685, 0.54, 0.73)],  # c57 lower-third
    "videos/1958013495578674/still02_1s.jpg": [(0.06, 0.56, 0.40, 0.62)],  # c45 lower-third
    "videos/2158128178114203/still05_6.3s.jpg": [(0.04, 0.605, 0.44, 0.65)],  # c05 lower-third
    "videos/2158128178114203/still06_8s.jpg": [(0.17, 0.51, 0.82, 0.57)],  # c05 "mera naam ... hai" caption
    "videos/2158128178114203/still14_35.6s.jpg": [(0.0, 0.16, 1.0, 0.33), (0.05, 0.50, 0.62, 0.66)],  # payee lines on cheques
    "videos/2209155616678455/still02_1s.jpg": [(0.07, 0.63, 0.47, 0.685)],  # c48 lower-third
    "videos/3379887592211321/still02_1s.jpg": [(0.09, 0.67, 0.72, 0.72)],  # c11 lower-third
    "videos/992641457088867/still02_1s.jpg": [(0.14, 0.64, 0.72, 0.695)],  # c09 lower-third
    # 11 Dec second pass (138 ads): four new stills print a name beside a face
    "videos/1811251950165482/still02_1s.jpg": [(0.03, 0.70, 0.55, 0.76)],  # c89 lower-third name
    "videos/2229149434646904/still02_1s.jpg": [(0.27, 0.38, 0.62, 0.435)],  # c93 payee on the cheque
    "videos/1821874905746760/still02_1s.jpg": [(0.35, 0.27, 0.62, 0.32), (0.03, 0.76, 0.45, 0.825)],  # c90 payee and lower-third
    "videos/2086251065372691/still02_1s.jpg": [(0.70, 0.65, 0.92, 0.70), (0.30, 0.865, 0.90, 0.945)],  # c91 name on the coat and on the desk plate
    # 11 Dec third pass (149 ads, a search for "and"): two new stills print text beside a face
    "videos/4768310853496064/still02_1s.jpg": [(0.29, 0.29, 0.62, 0.34)],  # c103 payee handwritten on the cheque the two women hold
    "videos/1595371225168699/still02_1s.jpg": [(0.09, 0.855, 0.34, 0.925)],  # c98 mirrored lettering on the white coat (may be a name)
    # 12 Dec fourth pass (166 ads, two searches for "and" among video ads): three new stills print a name beside a face
    "videos/3476598952522200/still02_1s.jpg": [(0.0, 0.655, 0.36, 0.745)],  # c105 lower-third name over "Mumbai"
    "videos/3132105973664383/still02_1s.jpg": [(0.02, 0.65, 0.46, 0.74)],  # c107 lower-third name over "CA, Guntur"
    "videos/2077440199635794/still02_1s.jpg": [(0.22, 0.60, 0.78, 0.675)],  # c112 caption naming a public figure beside the presenter and a composite image
    # 12 Dec fifth pass (175 ads, a search for "for" among video ads): one new still prints a name beside a face
    "videos/824497513269565/still02_1s.jpg": [(0.02, 0.695, 0.60, 0.775)],  # c116 lower-third name over "Businesswoman"
    # 13 Dec: FT-c86 is now a standout (frame by frame), so its frames were gridded: a spoken-name caption and cheque payees
    "videos/1124882623422909/still05_7.3s.jpg": [(0.12, 0.48, 0.88, 0.56)],  # c86 "Main [name]" caption beside the customer
    "videos/1124882623422909/still14_40.9s.jpg": [(0.08, 0.23, 0.48, 0.30), (0.75, 0.24, 1.0, 0.31), (0.42, 0.57, 0.62, 0.63)],  # payee lines on the cheque collage
}


def out_name(still):
    return still.replace("/", "_")


def main():
    OUT.mkdir(exist_ok=True)
    for still, boxes in BOX.items():
        src = R / still
        if not src.exists():  # frame names carry the second with its decimals; match by prefix
            cand = sorted(src.parent.glob(src.name.split("_")[0] + "_*"))
            assert len(cand) == 1, (still, cand)
            src = cand[0]
        im = Image.open(src).convert("RGB")
        w, h = im.size
        for x0, y0, x1, y1 in boxes:
            b = (int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h))
            region = im.crop(b).filter(ImageFilter.GaussianBlur(radius=max(8, (b[3] - b[1]) // 2)))
            im.paste(region, b)
        im.save(OUT / out_name(still), quality=88)
    print("make_redacted:", len(BOX), "stills")


if __name__ == "__main__":
    main()

"""Writes series.json for Stable Money (A) vs Wint Wealth (B) from concept ids.
Every series follows research/<brand>/concepts.md "Series and recurring devices"; ids are listed in full here,
and each count is checked against the figure concepts.md gives (the script stops if one differs).
Left out on purpose: the FD-backed card "largest run" (it is the whole card product, 33 ads, so it would only repeat
the product row) and "A trip as the saving goal" (five films across the card and the RD; as a series the score would
count the card film's six ads as a re-cut for a second product). Both are named in the text instead.
13 Dec 2026 (100 Stable Money ads): "Compare FD rates before you book" added from concepts.md (c20, c63, c64, c68); the
other Stable Money series are unchanged by the 8 new films (none joins Papa Explaining, the SIP set or the RD end cards).
13 Dec 2026 (83 Wint Wealth ads): the 23 new image ads (c30 to c40 and six more on c15, c16, c22) join one image family of
34 (concepts.md "Image family"), which replaces the nine-ad "Earn Monthly Interest image set"; "Earn Fixed Returns cards" (c31, 5)
from extras.json. c40's Sell Anytime table stays out of the sell series, as in concepts.md (with it, its 212 days would lift
the series from fourth to second on one card from a fewest-impressions view). Only the first card of each dynamic-creative image ad was saved.
13 Dec 2026 (94 Wint Wealth ads): 11 video ads started 12 Dec (an all-ads view in relevancy order) join old ideas: c11 four,
c23 (a split-screen re-edit), c24 to c29 one each. Counts: second income 20 to 26, the Rs 10,000 script 10 to 11, "only 10%" 18
to 24, sell any time 18 to 21, outdoor selfie 7 to 9; no new series.
Usage: python3 make_series.py <out series.json>"""
import json
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[2]


def load(b):
    ads = json.loads((R / b / "ads.json").read_text())
    cid = {}
    for k, a in ads.items():
        f = (R / b / "videos" / a["video_asset"] / "tags.json") if a.get("video_asset") else (R / b / "statics" / f"{k}.tags.json")
        cid[k] = json.loads(f.read_text())["tags"].get("concept_id")
    return ads, cid


A, ca = load("stable-money")
B, cb = load("wint-wealth")


def by_c(c, prefix, nums, n):
    want = {f"{prefix}-c{x:02d}" for x in nums}
    ids = sorted((k for k in c if c[k] in want), key=lambda k: (-(A.get(k) or B.get(k))["days_running"], k))
    assert len(ids) == n, (prefix, nums, len(ids), n)
    return ids


series = {
    "_note": "Series and recurring devices per brand, from research/<brand>/concepts.md and extras.json, every ad id listed. Read by compute.py --series.",
    "A": [
        {"name": "Papa Explaining", "ads": by_c(ca, "SM", [4, 13, 14, 16], 7),
         "note": "A son asks \"Papa, ...\" and Papa explains; same cast, product swapped between monthly payout FD, FDs at up to 8.3%, bonds and RD. The third ad of the monthly payout film started 5 Dec 2026."},
        {"name": "Idle-money bonds script, three performers", "ads": by_c(ca, "SM", [10, 12, 31], 8),
         "note": "One script (\"account mein idle paisa ... bonds on Stable Money\") told by a man after a couple's row, a man in a hoodie and, from 9 Dec 2026, a woman in three ads."},
        {"name": "RD as the SIP of fixed deposits", "ads": by_c(ca, "SM", [5, 16, 21, 28, 30, 33, 34, 37, 38, 40, 41, 43], 16),
         "note": "Twelve ideas explain the monthly RD as the fixed-deposit version of an SIP: eleven films (eight of their 13 ads started 1 to 10 Dec 2026) and one picture, \"RD. The SIP your FD wished for\", run as 3 image ads from 19 Aug and 16 Oct (the write-up lists the picture under the image campaign; it is added here because it draws the same idea)."},
        {"name": "Savings rate against FD rate", "ads": by_c(ca, "SM", [3, 7, 13, 17, 20], 5),
         "note": "2 to 3% on savings, or 5 to 6% at your own bank, set against up to 8.5% (8.3% in one)."},
        {"name": "RD end card with an FD label", "ads": by_c(ca, "SM", [30, 33, 34, 37, 41], 5),
         "note": "RD films that end on QTOPFD2Q with 8.30% or 8.50%; the small print on two of them says the rate is a Senior Citizen rate at one small finance bank."},
        {"name": "Gold and wallet look for FDs", "ads": by_c(ca, "SM", [42, 52, 55, 59], 5),
         "note": "Four FD pictures (5 image ads, started 29 Jul to 16 Oct) share a brown and gold palette and a coin or notes motif, each with \"up to 8.50%*\" and small print saying the rate is a Senior Citizen rate."},
        {"name": "Card set against other cards", "ads": by_c(ca, "SM", [46, 47, 56, 57], 6),
         "note": "Four card pictures (6 image ads) set the FD-backed card against other cards: \"Your Credit Limit Earns\", \"I have two moods\" (a happy figure with the card, a sad one with OTHER CARDS), \"Let your FD card pay you\" and \"Real Cash Rewards. No Useless Coins\"."},
        {"name": "Compare FD rates before you book", "ads": by_c(ca, "SM", [20, 63, 64, 68], 4),
         "note": "Four presenters, four scripts, no shared lines: comparing FD rates across banks is the step people skip. Three of the films (13 to 30 Oct, read 13 Dec) call the rate they book India's highest: 8.3% in two, 8.5% in the one set against flights and phones."},
        {"name": "Nani Tuitions", "ads": by_c(ca, "SM", [2], 2),
         "note": "A grandmother learns to book an FD in the app; both ads started 2 Nov 2026."},
    ],
    "B": [
        {"name": "Second source of income", "ads": by_c(cb, "WW", [1, 5, 9, 10, 11, 23, 27], 26),
         "note": "The promise in seven ideas: a creator's kitchen skit, three reasons, two men on split screen, the woman who draws it out from Rs 10,000, a couple on a sofa, and from 9 Dec the same Rs 10,000 script spoken by a man and a woman's selfie that opens on Rs 10,000. The sofa couple runs on 6 ads, four of them started 12 Dec on one ad text."},
        {"name": "Rs 10,000 second-income script, two presenters", "ads": by_c(cb, "WW", [10, 23], 11),
         "note": "One script (\"10,000 rupiye se second source of income kaise banate hain?\") told by a woman drawing in a notebook (6 ads) and, from 9 Dec 2026, line for line by a man at a desk (5 ads: 4 on two uploads of the same footage, and from 12 Dec one split-screen re-edit whose foot strip names a 22-month Navi Finserv bond)."},
        {"name": "\"Only 10% of Indians know bonds\"", "ads": by_c(cb, "WW", [4, 9, 10, 11, 23, 24], 24),
         "note": "A recurring early line, captioned \"As per the SEBI Investor Survey 2025\" in five ideas (not in the saved frames of the 12 Dec split-screen re-edit) and spoken with no source in the sofa-couple film, now 6 ads."},
        {"name": "Image card family, one template", "ads": by_c(cb, "WW", list(range(13, 23)) + list(range(30, 41)), 34),
         "note": "Every Wint Wealth image ad (34, 21 ideas): a Wint logo, a short English headline (Earn Monthly Interest, Earn Fixed Returns, Earn 11% Fixed Returns, Get Monthly Payouts), a card with a giant 11% (11.75% on two) and a foot line naming one bond. All are dynamic creative with 3 or 4 cards and only the first card of each was saved, so this counts first cards only. 23 of them came from the image-and-meme view sorted by fewest impressions (13 Dec), so their number carries no sign of weight."},
        {"name": "Earn Fixed Returns cards", "ads": by_c(cb, "WW", [31], 5),
         "note": "One headline and gradient card in five image ads (square, landscape and two 9:16 shapes, started 16 Sep to 24 Oct): the card carries the 11% and Maturity: 3 months, the headline no figure. First cards only (dynamic creative)."},
        {"name": "Sell any time or easy exit", "ads": by_c(cb, "WW", [3, 5, 6, 7, 9, 12, 25, 26, 27], 21),
         "note": "Nine ideas say the bond can be sold any time or traded before maturity (three of them from 9 Dec); one older film captions that a sale depends on a buyer. One image card, started 15 May, also puts Sell Anytime in a table; the write-up keeps that card out of this series, which holds films only."},
        {"name": "Outdoor selfie, two openers", "ads": by_c(cb, "WW", [25, 26], 9),
         "note": "One man, one outdoor set and one back half (a bond can be sold or traded on Wint Wealth), opened two ways from 10 Dec: a locked 12-month worry (5 ads) and a torn bond, 7 months before maturity (4 ads)."},
    ],
}
Path(sys.argv[1]).write_text(json.dumps(series, indent=1, ensure_ascii=False))
print({s: [(x["name"], len(x["ads"])) for x in series[s]] for s in "AB"})

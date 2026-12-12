"""Writes research/compare/mokobara-vs-dailyobjects/perspectives.json (v4 schema: plan + scripts, shared product).
Seventh version, 12 Dec 2026: Mokobara 79 ads in 44 ideas (4 Jeanius launch cards from a keyword search on 12 Dec: the
Transit Z backpack and the Easy Going Tote, ₹6999 struck from ₹10999 and ₹11999, matching the site; one headline naming the
Transit Z on all four; ad text saying denim where both pages say nylon or vegan leather), DailyObjects 83 ads in 79 ideas
(unchanged since the sixth version of 11 Dec):
15 new videos from its all-ads view sorted by impressions late on 11 Dec (UTC) and a re-run of the Loft carousel. 11 of the
15 are creator-style, 8 have no speech, 5 never name the product on screen, 4 are new Node films each on a different line,
3 are bag videos (a Sand Orbit Fanny vlog, an unnamed green backpack, an unnamed Idyll tote); none shows a DailyObjects
price (one Node review opens on a reviewer's own ₹8,05,000 tech spend). The dynamic-creative ad c22 still has no creative.

Usage: python3 make_persp.py <out perspectives.json>
A = Mokobara, B = DailyObjects. Focus product: bags (backpacks, totes, handbag, briefcase), the only product both
advertise and both sites sell: Mokobara 40 of 79 ads, DailyObjects 17 of 83. Mokobara's wallets are leather wallets
and card cases; DailyObjects' sampled "wallets" are Stack phone-case add-ons, so they go in "What is comparable".
Every figure was checked against comparison.json, research/<brand>/concepts.md, series.json or site.md
(COMPARE_RUNBOOK.md step 6; check_figures.py in this folder). Scripts use only facts from the brand's own ads or site
(site.md, read 3 Dec 2026; DailyObjects' Taiga, Stack Clear, Loop, Puft, watch-band and warranty pages
re-read on 10 Dec; Mokobara's tote, crossbody, wallet and backpack pages and DailyObjects' Idyll, Loft, gifting, watch-band,
charging-station, tech-organiser and crossbody pages on 11 Dec; Mokobara's Jeanius, Astrid and Belle pages on 12 Dec); anything that varies or is unknown is a [placeholder]. No founder appears in any ad of
either brand, and no person is named: people on screen are described by role only.
"""
import json
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
HERE = Path(__file__).resolve().parent
COMP = json.loads((HERE / "comparison.json").read_text())


def ids(k, idea):
    return sorted(l for l, a in COMP["ads"].items() if a["brand"] == k and a["tags"].get("concept_id") == idea)


def many(k, *ideas):
    return [l for i in ideas for l in ids(k, i)]


# ---------------------------------------------------------------- Mokobara (A) ad groups
HOLIDAY_A = many("A", "MK-c33")                            # 21 Holiday Sale ads (20 cards), UP TO 50% OFF sticker
HOLIDAY_OVER = ["1607457968072305", "1834502880967923", "1393915119319373", "1142979201693225", "1159010787013015",
                "1760153528862242", "1780944676320269", "2424166721744661"]  # 7 cards, 8 ads, 58.2 down to 51.8%
HOLIDAY_BF_TEXT = ["2028656561121967", "1132468756231544", "1618360656272129", "29313180181671387", "1604519528026788"]  # Black Friday, up to 60% in the ad text
HOLIDAY_NEW = ["1142979201693225", "1760153528862242", "2424166721744661", "2227700437817055", "1604519528026788",
               "29313180181671387", "1622639582486620"]  # added 11 Dec; prices match the product pages read that day
JEANIUS_A = ["1574504888020246", "4715405065356664", "1200485455880553", "1716421936804832"]  # tote first: Transit Z headline over the tote
assert sorted(JEANIUS_A) == sorted(many("A", "MK-c43", "MK-c44"))
GREEN_CARD = "1033935466087608"                            # catalogue card, 6 Aug, "Up to 50% off at the Going Places sale"
PRICE_PAIRS = ["1607457968072305", "2447533589388378", "1780944676320269", "1890081169096371", "2028656561121967", "29016083868062139"]
RECEIPTS_A = many("A", "MK-c20", "MK-c21")                 # 9 receipt ads, every one under "up to 60% OFF"
CARDS_A = many("A", "MK-c06", "MK-c07", "MK-c08", "MK-c09", "MK-c10")   # model cards with a struck price
VOICE_A = many("A", "MK-c01", "MK-c02", "MK-c03", "MK-c04", "MK-c05")   # Black Friday voice reviews
WORK_A = ids("A", "MK-c29")                                # Work Backpack film, 2 ads, 124 days
ASTRID_GP_A = ["1461974075608543", "1358325136280432"]      # Astrid tote film, Going Places: re-sent 5 Dec, and 124 days
assert sorted(ASTRID_GP_A) == ids("A", "MK-c27")
GOING_A = many("A", "MK-c29", "MK-c27", "MK-c23")          # Going Places sale ads, 6 Aug
BELLE_A = many("A", "MK-c32", "MK-c22", "MK-c26", "MK-c28")
SCENE_OTHER_A = many("A", "MK-c41", "MK-c35", "MK-c38")    # Bliss, Easy Going, Studio Crossbody films, no name on screen
ROGUE_DEMO = ids("A", "MK-c40")
TELEPORTER_DEMO = ids("A", "MK-c30")                       # counts pockets in captions
BEETLE_CREATOR = many("A", "MK-c24", "MK-c31")
TERRA_A = ids("A", "MK-c10")                               # "TRY IT FOR 30 DAYS", 200 days
CATALOGUE_A = many("A", "MK-c10", "MK-c09", "MK-c11", "MK-c23", "MK-c34", "MK-c37")
SET_CROSSED = ["1393915119319373", "1780944676320269"]
BEETLE_RECEIPT = "1482740150489154"
ROGUE_RECEIPT = "1407990971415347"
BEETLE_CARD = "1771069263997569"
ROGUE_CARD = "1850971816029084"
BOXER_CARD = "1163239279410812"
WALLET_A = many("A", "MK-c12", "MK-c13", "MK-c14", "MK-c15", "MK-c16", "MK-c17")
# ---------------------------------------------------------------- DailyObjects (B) ad groups
PIVOT_B = many("B", "DO-c01", "DO-c02")                    # 3 ads: silent studio pack-ups, 125 and 91 days, Taiga re-listed 7 Dec
FANNY_B = ids("B", "DO-c66")                               # Sand Pivot Orbit Fanny vlog, title card names it at 0 s, silent
GREEN_B = ids("B", "DO-c68")                               # stop-motion, unnamed green backpack, silent (a song)
TOTE_VO_B = ids("B", "DO-c78")                             # creator voiceover, Idyll tote never named
NODE_NEW_B = many("B", "DO-c70", "DO-c71", "DO-c73", "DO-c79")   # four new Node films, four lines
NODE_B = many("B", "DO-c23", "DO-c49", "DO-c57") + NODE_NEW_B
SPEND_B = ids("B", "DO-c71")                               # reviewer's own ₹8,05,000 tech spend, not a price
UNNAMED_NEW_B = many("B", "DO-c68", "DO-c73", "DO-c76", "DO-c78", "DO-c79")  # five new videos, product never named on screen
LOFT_B = many("B", "DO-c77", "DO-c62")                     # power strip video, Loft carousel and its 11 Dec re-run
IMPR_BAGS_B = ["2186526818902668", "2043223553225748", "1121538427365932"]   # ranks 1, 2 and 7 in the impressions view
IDYLL_B = ids("B", "DO-c63")                               # Idyll Tote image, 144 days, no price, no ad text
NAMED_B = PIVOT_B + many("B", "DO-c41", "DO-c42") + IDYLL_B + FANNY_B  # 7 bag ads with the bag's name on screen at once
BRIEFCASE_B = many("B", "DO-c59", "DO-c64")                # catalogue cards, placeholder headline, home page
CREATOR_BAG_B = ids("B", "DO-c03")                         # creator packs his shoot kit (the one bag ad with a voice)
UNNAMED_B = TOTE_VO_B + GREEN_B + many("B", "DO-c04", "DO-c05", "DO-c53", "DO-c54") + BRIEFCASE_B   # 9 bag ads that name no bag on screen
SNOW_B = ids("B", "DO-c42")                                # "Pack light. Go far." black Taiga in the snow
TERMS_B = "1482953206505228"                               # the only delivery, returns and warranty line in the 83
QI2_B = ["29598784016449694", "2219639381939147", "28858961853760943", "2006853093331617"]
OCT_B = "4890818714471120"                                 # "Just in time for October", started 8 Dec
LOOP_TEST_B = ids("B", "DO-c17")                           # creator tests three Loop sizes, Hinglish
CODE_B = many("B", "DO-c17", "DO-c08")                     # one discount code, three ads, two products
STACK_WALLET_B = many("B", "DO-c12", "DO-c13", "DO-c14")
RELIST_B = ["2054484165508748", "29359608183690799", "2324256495020351"]   # Stack page ads (wallet stand among the add-ons)

# ---------------------------------------------------------------- compliance and measures
COMPLIANCE_A = [
    "Price and MRP exactly as the product page shows them on the day the ad runs, with \"Incl. of all taxes\"; check a sale price against the last sale's before calling it a deal (three Holiday prices sit ₹200 to ₹800 above the Black Friday receipts).",
    "\"Up to X% off\" only when an item in the same ad reaches X and none goes past it; seven Holiday luggage cards (eight ads) cut 51.8% to 58.2% under a sticker that says 50%.",
    "One sale name per ad, with its last day: five Holiday cards say Black Friday in the ad text, and none of your ads gives an end date.",
    "Retire a sale's text when the sale ends: an August Going Places line ran up to 127 days and went out again on 5 Dec, over a tote the site sold at 22% to 33% off.",
    "Warranty and trial as the bag page words them: \"12 Months Warranty\", \"Order and try mokobara for 30 days\"; the trial page excludes wallets, personalised items and marketplace purchases.",
    "Every creator-style post carries a paid-partnership label; 3 of your 18 posts under a creator page category carry one (ad, #ad, #collab).",
    "Name, picture and link must match: the Aisle Trunk Set of 2 and Set of 3 cards open each other's pages, and two Easy Going Tote cards carry a headline that names the Transit Z.",
    "Material in the page's words: the Jeanius ad text says \"classic, well stitched denim\"; the pages say reverse-coated nylon (Transit Z) and water-resistant vegan leather (tote).",
]
COMPLIANCE_B = [
    "Price and MRP exactly as the product page shows them on the day the ad runs (\"MRP Inclusive of all taxes\"); a struck MRP only if the page shows it.",
    "\"Marine Weave\", \"recycled\" and \"ocean waste\" only in the page's own words, with the supplier's proof on file.",
    "Returns and warranty as each product page states them: \"30-day return or replacement\" for unused items; the Taiga and Stack Clear pages say \"6-month replacement\" for defects, the Loop page \"1-year replacement\". No blanket \"1-year warranty\" and no \"lifetime\" claim.",
    "Free delivery only with its condition: the pages say \"Free shipping on orders above ₹1199\".",
    "Laptop fit and capacity as the page lists them (Taiga: padded 14 inch sleeve, 16.20 litres).",
    "Every creator video carries #ad or a paid-partnership label: 9 of your 43 ad texts that tag your handle carry one, and none of the 11 creator-style videos added on 11 Dec does. A discount code states what it takes off and when it ends; a \"first in India\" line needs a source.",
    "People on screen give written consent; no names unless they agree in writing.",
]
MEASURE_A = [
    "Hold to 3 seconds and to 15 seconds, against the Work Backpack film (124 days live)",
    "Clicks to the named bag's product page, not the home page, and add-to-cart there",
    "Saves and comments asking about laptop fit or capacity",
    "Trial claims in the 30 days after, against the month before",
]
MEASURE_B = [
    "Hold to 3 seconds and to 15 seconds, against the Taiga pack-up (your oldest bag video, 125 days)",
    "Clicks to the Taiga or Lunar product page, and add-to-cart there",
    "Comments asking for the price, a sign the price line is missing",
    "Clicks from bag ads that name the bag on screen against the 9 that do not",
    "Saves, for a backpack bought ahead of a trip",
]


def beats(rows, names):
    return [{"t": r["t"], "beat": n, "note": r.get("note", "")} for n, r in zip(names, rows)]


# ---------------------------------------------------------------- scripts: Mokobara (A)
A_SCRIPTS = []

rows = [
    {"t": "0-3 s", "voice": "This is my entire work life, spread across a table.",
     "screen": "Overhead: laptop, charger, notebook, bottle and a jacket on a table, the Beetle beside them. Caption: \"Beetle Toggle Backpack\".",
     "note": "Your 124-day film's opening, with the bag named in second 1."},
    {"t": "3-10 s", "voice": "Laptop first. The Beetle fits my 14 inch Mac.",
     "screen": "Laptop slides into its sleeve. Caption: \"Fits a 14 inch Mac\".", "note": "The page's own fit line."},
    {"t": "10-17 s", "voice": "Charger, notebook, bottle. [pocket line from the Beetle page].",
     "screen": "Each item into its place, hands only. Caption: \"[pocket count from the page]\".", "note": "A count the viewer can follow."},
    {"t": "17-25 s", "voice": "Then the jacket. It expands by up to 5 litres.",
     "screen": "Zip opens the expansion; the jacket goes in. Caption: \"25 litres, 30 expanded\".", "note": "The one move a studio pack-up never shows."},
    {"t": "25-31 s", "voice": "Twelve months warranty, and thirty days to try it.",
     "screen": "Caption: \"12 Months Warranty / Try it for 30 days\".", "note": "Terms as the page words them; no sale line."},
    {"t": "31-36 s", "voice": "The Beetle, from Mokobara.",
     "screen": "End card.", "note": "Brand and product named aloud."},
]
A_SCRIPTS.append({
    "title": "My work life on a table, into the Beetle",
    "persona": "25 to 35, spends workdays in offices, cafes and on shoots, buys one good backpack for work and short trips.",
    "why": "Your Work Backpack film, 2 ads in 3 versions, has run 124 days, as long as any bag video of yours; its ad text still sells an August sale, and its Astrid twin went out again on 5 Dec. DailyObjects' two Pivot pack-ups, live 125 and 91 days, open on the bag's name.",
    "evidence_ads": WORK_A + ASTRID_GP_A + PIVOT_B,
    "format": "First-person table layout to pack-up, phone footage, overhead and hands, vertical 9:16, captions on",
    "length": "36 seconds", "language": "English",
    "openings": ["This is my entire work life, spread across a table.",
                 "Everything I carry on a work day, into one backpack.",
                 "Can a 25 litre backpack take a jacket too? Watch."],
    "beats": beats(rows, ["Hook", "Laptop", "Pockets", "Expansion", "Terms", "End card"]), "script": rows,
    "on_screen": "The bag's name in the first second; one caption per feature in the page's wording; no sale line unless the sale is running that day and its last day is shown.",
    "end_card": "Mokobara Beetle Toggle Backpack, \"Expandable capacity of up to 5 litres\", [price] (MRP [MRP]), mokobara.com.",
})

rows = [
    {"t": "0-2 s", "voice": "(no voice; music)",
     "screen": "A woman walks into frame with the olive tote. Lower third: \"The Belle Tote / Croquette edition\".", "note": "Named in the first 2 seconds, as DailyObjects' Taiga films do."},
    {"t": "2-9 s", "voice": "(music)",
     "screen": "Close-up of the embossed texture. Caption: \"Crafted with premium vegan leather\".", "note": "Your films' texture shots, with the page's words."},
    {"t": "9-17 s", "voice": "(music)",
     "screen": "She opens it at a cafe table: laptop, diary, bottle go in. Caption: \"Fits a 16 inch MacBook. 18 litres.\"", "note": "One practical frame, the page's figures."},
    {"t": "17-24 s", "voice": "(music)",
     "screen": "City walk; the brown tote on a second woman. Caption: \"Croquette Brown and Croquette Green\".", "note": "The two colours your four films show, named as the page names them."},
    {"t": "24-30 s", "voice": "(music)",
     "screen": "Caption: \"[price]\" and \"[warranty as the Belle page states it]\".", "note": "Terms only as the page has them."},
    {"t": "30-33 s", "voice": "(music)",
     "screen": "End card: mokobara logo and \"The Belle Tote\".", "note": "Logo and name together."},
]
A_SCRIPTS.append({
    "title": "The Belle Tote film, with its name on screen",
    "persona": "Working woman, 25 to 40, who buys a statement tote for office and evenings and wants to know what it is called.",
    "why": "Seven of DailyObjects' 17 bag ads show the bag's name at once, among them two Pivot pack-ups live 125 and 91 days and a new Orbit Fanny vlog. Your four Belle Tote films, like your Bliss, Easy Going and crossbody films, show no name on screen.",
    "evidence_ads": NAMED_B + BELLE_A + SCENE_OTHER_A,
    "format": "Silent fashion film from your existing Belle footage, plus one practical scene, captions, vertical",
    "length": "33 seconds", "language": "English (on-screen only)",
    "openings": ["The Belle Tote / Croquette edition.", "The Belle Tote, in olive and brown.", "Meet the Belle Tote."],
    "beats": beats(rows, ["Name", "Material", "What fits", "Colours", "Terms", "End card"]), "script": rows,
    "on_screen": "The name within 2 seconds and again on the end card; every claim in the Belle page's words (read 11 Dec); label the post if it runs as a creator's.",
    "end_card": "Mokobara, The Belle Tote, Croquette edition, \"Luggage sleeve secures to any Mokobara luggage\", [price] (MRP [MRP]), mokobara.com.",
})

rows = [
    {"t": "0-4 s", "voice": "Day one with the Boxer Studio. Thirty days to decide.",
     "screen": "A man unboxes the Boxer Studio at a desk. Caption: \"Day 1 of 30\".", "note": "The trial is the story."},
    {"t": "4-12 s", "voice": "22 litres for a normal day: laptop, charger, lunch.",
     "screen": "Items go in. Caption: \"22 litres\".", "note": "Page fact."},
    {"t": "12-20 s", "voice": "Day 9: a late night, so it expands to 27.",
     "screen": "Caption \"Day 9\"; expansion zip, a jumper goes in. Caption: \"27 litres expanded\".", "note": "Your card's \"expandable capacity for overtime\", shown."},
    {"t": "20-28 s", "voice": "Day 30. I'm keeping it.",
     "screen": "Caption \"Day 30\"; the bag on his back leaving the office.", "note": "The payoff."},
    {"t": "28-34 s", "voice": "Order it, try it for thirty days. No strings attached.",
     "screen": "Caption: \"Order and try mokobara for 30 days. No strings attached.\"", "note": "The page's own line."},
    {"t": "34-38 s", "voice": "Boxer Studio, by Mokobara.",
     "screen": "End card.", "note": "Ask."},
]
A_SCRIPTS.append({
    "title": "Thirty days with the Boxer Studio: the trial as the story",
    "persona": "First-time buyer of a ₹9,000-class backpack who is unsure it is worth it.",
    "why": "Your Terra card with \"TRY IT FOR 30 DAYS\" is your oldest ad, live 200 days, and every bag page offers the trial; none of your other 39 bag ads says so. None of DailyObjects' 17 bag ads gives a term.",
    "evidence_ads": TERRA_A + [BOXER_CARD],
    "format": "Diary across 30 days, three short scenes, one man, phone footage, vertical, day counter on screen",
    "length": "38 seconds", "language": "English",
    "openings": ["Day one with the Boxer Studio. Thirty days to decide.",
                 "I had thirty days to send this backpack back.",
                 "Would you pay for a backpack you can return in a month?"],
    "beats": beats(rows, ["Trial hook", "Capacity", "Expansion", "Decision", "Trial line", "End card"]), "script": rows,
    "on_screen": "Day counter; the trial line exactly as the page has it; say that personalised items are not covered if the bag shown is personalised.",
    "end_card": "Mokobara Boxer Studio Backpack, \"Try it for 30 days\", \"12 Months Warranty\", [price], mokobara.com.",
})

rows = [
    {"t": "0-4 s", "voice": "(no voice; music)",
     "screen": "Your green argyle card. Sticker: \"[Sale name]: [first day] to [last day]\".", "note": "One sale name, with its last day."},
    {"t": "4-12 s", "voice": "(no voice)",
     "screen": "Card 1: [product 1], [price 1] from [MRP 1], \"You save [rupees 1], [cut 1]%\".", "note": "The cut printed, not only the price."},
    {"t": "12-20 s", "voice": "(no voice)",
     "screen": "Card 2: [product 2], same layout.", "note": "A bag, so the bag cut is visible."},
    {"t": "20-28 s", "voice": "(no voice)",
     "screen": "Card 3: [product 3], same layout.", "note": "The item with the largest cut last."},
    {"t": "28-33 s", "voice": "(no voice)",
     "screen": "Line: \"Cuts from [lowest]% to [highest]%\".", "note": "The range, true to what is shown."},
    {"t": "33-36 s", "voice": "(no voice)",
     "screen": "End card: \"Ends [last day]\".", "note": "Deadline."},
]
A_SCRIPTS.append({
    "title": "One sale, one sticker, each card's own cut",
    "persona": "Sale shopper comparing a Mokobara bag or suitcase with others during a sale week.",
    "why": "Your Holiday Sale cards are your largest set, 21 of 79 ads on twenty products, under one UP TO 50% OFF sticker; their cuts run 20.6% to 58.2%, and five carry Black Friday text saying up to 60%. DailyObjects shows its own price in none of its 83 ads.",
    "evidence_ads": HOLIDAY_OVER[:1] + HOLIDAY_BF_TEXT[:1] + HOLIDAY_A[:2],
    "format": "Animated card sequence on your existing Holiday template, silent with music, vertical, three products",
    "length": "36 seconds", "language": "English (on-screen only)",
    "openings": ["[Sale name]: [first day] to [last day].",
                 "[product 1]: you save [rupees 1].",
                 "Three cards. Three real cuts."],
    "beats": beats(rows, ["Dates", "Card 1", "Card 2", "Card 3", "Range", "Deadline"]), "script": rows,
    "on_screen": "Each cut worked out from the MRP and sale price the page shows that day; the sticker's figure only if a card in the ad reaches it and none passes it; the same sale name in the card and the ad text; the last day on the first and last frame.",
    "end_card": "Mokobara [Sale name], \"Cuts from [lowest]% to [highest]%\", \"Ends [last day]\", mokobara.com.",
})

rows = [
    {"t": "0-3 s", "voice": "(no voice; zip sounds)",
     "screen": "White studio, square frame: the Beetle closed. Caption: \"BEETLE TOGGLE BACKPACK\".", "note": "The Teleporter demo's set, named at once."},
    {"t": "3-10 s", "voice": "(zip sounds)",
     "screen": "Laptop slides in. Caption: \"FITS A 14 INCH MAC\".", "note": "Page fact."},
    {"t": "10-18 s", "voice": "(zip sounds)",
     "screen": "Pockets opened one by one. Caption: \"[POCKET TYPE] x[count]\" for each, as the Teleporter film counts.", "note": "Counts from the Beetle page."},
    {"t": "18-25 s", "voice": "(zip sounds)",
     "screen": "Expansion zip opens. Caption: \"25 L, 30 L EXPANDED\".", "note": "Page fact."},
    {"t": "25-30 s", "voice": "(zip sounds)",
     "screen": "Back view on a shoulder outdoors. Caption: \"12 MONTHS WARRANTY\".", "note": "Your hands-only film's outdoor shot."},
    {"t": "30-32 s", "voice": "(no voice)",
     "screen": "End card: \"[price]\", mokobara.", "note": "Price as the page shows it that day."},
]
A_SCRIPTS.append({
    "title": "Count the Beetle on screen, as the Teleporter demo does",
    "persona": "Buyer comparing work backpacks on features, often with the sound off.",
    "why": "Demos are 11 of your 24 bag videos against DailyObjects' 4 of 14; your Teleporter film counts its pockets in captions (x2, x3, x6) and names a 15.6 inch sleeve. Your two Beetle creator videos and the new Rogue demo name no laptop size and no litres.",
    "evidence_ads": TELEPORTER_DEMO + BEETLE_CREATOR + ROGUE_DEMO,
    "format": "Silent white-studio demo, square or vertical, one caption per feature, zip and fabric sounds",
    "length": "32 seconds", "language": "English (on-screen only)",
    "openings": ["BEETLE TOGGLE BACKPACK.", "Fits a 14 inch Mac. Watch the rest.", "Every pocket on the Beetle, counted."],
    "beats": beats(rows, ["Name", "Laptop", "Pockets", "Expansion", "Warranty", "Price"]), "script": rows,
    "on_screen": "Every figure as the Beetle page states it; counts only from the page; the price only as the page shows it on the day.",
    "end_card": "Mokobara Beetle Toggle Backpack, [price], mokobara.com.",
})
for s in A_SCRIPTS:
    s.setdefault("compliance", COMPLIANCE_A)
    s.setdefault("measure", MEASURE_A)

# ---------------------------------------------------------------- scripts: DailyObjects (B)
B_SCRIPTS = []
rows = [
    {"t": "0-3 s", "voice": "This backpack's fabric is engineered from ocean waste.",
     "screen": "Your studio: the Taiga swung on. Caption: \"PIVOT / TAIGA BACKPACK\".", "note": "Your opening shot, with a line."},
    {"t": "3-10 s", "voice": "It's called Marine Weave: recycled nylon ripstop.",
     "screen": "Close-up of the weave. Caption in the page's words.", "note": "The page's lead claim, said."},
    {"t": "10-18 s", "voice": "A padded 14 inch laptop sleeve.",
     "screen": "Laptop goes in. Caption: \"Padded 14 inch laptop sleeve\".", "note": "Fit."},
    {"t": "18-25 s", "voice": "16 litres, for the whole working week.",
     "screen": "The rest of the pack-up from your film. Caption: \"16.20 litres\".", "note": "Capacity, which the film never says."},
    {"t": "25-31 s", "voice": "And a trolley strap that slides it over your suitcase.",
     "screen": "Trolley strap over a suitcase handle.", "note": "Travel."},
    {"t": "31-35 s", "voice": "Pivot Taiga. Always somewhere.",
     "screen": "End card.", "note": "Your ad-text line, said."},
]
B_SCRIPTS.append({
    "title": "The Pivot pack-up, with its claims said out loud",
    "persona": "28 to 40, city professional who prefers recycled materials and a quiet design.",
    "why": "Your two silent studio pack-ups run 125 and 91 days, your oldest bag videos, and the Taiga film went out again as a new ad on 7 Dec; their only words on screen are the product names, with \"Marine Weave\" in ad-text tags. The Taiga page leads on Marine Weave, a 14 inch sleeve and a trolley strap.",
    "evidence_ads": PIVOT_B,
    "format": "Re-cut of the existing studio footage plus three new close-ups, voiceover, captions, vertical",
    "length": "35 seconds", "language": "English",
    "openings": ["This backpack's fabric is engineered from ocean waste.",
                 "What the Pivot carries, and what it's made of.",
                 "Meetings to errands, in one backpack."],
    "beats": beats(rows, ["Material hook", "Material", "Fit", "Capacity", "Travel", "End card"]), "script": rows,
    "on_screen": "Every claim in the Taiga page's wording; the recycled claim only with proof on file; capacity as \"16.20 Litres\".",
    "end_card": "DailyObjects Pivot Taiga Backpack, \"Marine Weave\", [price], dailyobjects.com.",
})

rows = [
    {"t": "0-3 s", "voice": "(no voice; studio sound)",
     "screen": "Your studio, the Taiga closed on a plinth. Caption: \"PIVOT / TAIGA BACKPACK\".", "note": "Your opening, kept."},
    {"t": "3-9 s", "voice": "(studio sound)",
     "screen": "Close-up of the fabric. Caption: \"MARINE WEAVE: RECYCLED NYLON RIPSTOP\".", "note": "Material, in the page's words."},
    {"t": "9-16 s", "voice": "(studio sound)",
     "screen": "Laptop slides in. Caption: \"PADDED 14 INCH LAPTOP SLEEVE\".", "note": "Fit."},
    {"t": "16-23 s", "voice": "(studio sound)",
     "screen": "Pack-up from your film. Caption: \"16.20 LITRES\".", "note": "Capacity."},
    {"t": "23-29 s", "voice": "(studio sound)",
     "screen": "Strap over a suitcase handle. Caption: \"TROLLEY STRAP\".", "note": "Travel."},
    {"t": "29-32 s", "voice": "(no voice)",
     "screen": "Caption: \"30-DAY RETURN OR REPLACEMENT\", then the DO logo.", "note": "The page's return line."},
]
B_SCRIPTS.append({
    "title": "Caption every Taiga feature, as Mokobara's demos do",
    "persona": "Backpack buyer comparing features with the sound off.",
    "why": "Demos are 11 of Mokobara's 24 bag videos; its Teleporter film counts pockets in captions (x2, x3, x6) and names a 15.6 inch sleeve. Four of your 14 bag videos are demos, and none puts a figure on screen.",
    "evidence_ads": TELEPORTER_DEMO + CREATOR_BAG_B + many("B", "DO-c41", "DO-c53"),
    "format": "Silent studio demo from your Pivot set, one caption per feature, vertical",
    "length": "32 seconds", "language": "English (on-screen only)",
    "openings": ["PIVOT / TAIGA BACKPACK.", "Marine Weave: recycled nylon ripstop.", "Padded 14 inch laptop sleeve."],
    "beats": beats(rows, ["Name", "Material", "Fit", "Capacity", "Travel", "Returns"]), "script": rows,
    "on_screen": "Every caption in the Taiga page's words; no figure the page does not state.",
    "end_card": "DailyObjects Pivot Taiga Backpack, [price], dailyobjects.com.",
})

rows = [
    {"t": "0-3 s", "voice": "(no voice; music)",
     "screen": "The Taiga on the studio desk. Large text: \"[price]\" with \"[MRP]\" struck through.", "note": "Price as the hook, which Mokobara puts on 5 bag cards."},
    {"t": "3-10 s", "voice": "(music)",
     "screen": "The Taiga in [colours the page lists], one after another.", "note": "Colours only as the page lists them."},
    {"t": "10-18 s", "voice": "(music)",
     "screen": "Caption: \"Marine Weave: recycled nylon ripstop\" over the fabric.", "note": "Material."},
    {"t": "18-25 s", "voice": "(music)",
     "screen": "Caption: \"Padded 14 inch laptop sleeve\" as a laptop slides in.", "note": "Fit."},
    {"t": "25-30 s", "voice": "(music)",
     "screen": "Caption: \"30-day return or replacement\".", "note": "The page's return line."},
    {"t": "30-33 s", "voice": "(music)",
     "screen": "End card with the price again.", "note": "Price twice."},
]
B_SCRIPTS.append({
    "title": "Price first: the Taiga at [price] in 33 seconds",
    "persona": "Shopper comparing backpacks on price in a sale season who scrolls past films with no price.",
    "why": "Mokobara's model cards, 5 of its 40 bag ads, live up to 200 days, show a backpack and a struck price, as do its 4 Jeanius launch cards of 11 Dec. None of your 83 ads shows your price; your bag images rank 1, 2 and 7 in your all-ads view by impressions, and the Idyll Tote page shows ₹3,499 from ₹4,499 (11 Dec).",
    "evidence_ads": CARDS_A[:3] + JEANIUS_A[2:3] + IMPR_BAGS_B,
    "format": "Silent text-and-product film from studio footage, vertical, plus four image cards cut from its frames and an Idyll Tote card",
    "length": "33 seconds", "language": "English (on-screen only)",
    "openings": ["[price]. Pivot Taiga.", "The Taiga, now [price].", "Marine Weave, 14 inch sleeve, [price]."],
    "beats": beats(rows, ["Price hook", "Colours", "Material", "Fit", "Returns", "End card"]), "script": rows,
    "on_screen": "Price and struck MRP as the page shows them on the day; colour names as the page lists them; no \"sale\" without an end date.",
    "end_card": "DailyObjects Pivot Taiga Backpack, [price] (MRP [MRP]), \"30-day return or replacement\", dailyobjects.com.",
})

rows = [
    {"t": "0-4 s", "voice": "Guys, yeh Pivot backpack sach mein meri poori shoot kit utha sakta hai?",
     "screen": "A creator to camera, the Pivot on a table with a camera, iPad and lights around it.", "note": "Your Loop test's opening, on the bag."},
    {"t": "4-12 s", "voice": "Pehle laptop: 14 inch ki padded sleeve.",
     "screen": "Laptop in; caption with the page's fit line.", "note": "Test 1, fit."},
    {"t": "12-20 s", "voice": "Phir camera, charger, iPad aur bottle. Sab andar.",
     "screen": "Items in, one by one.", "note": "Test 2, load."},
    {"t": "20-28 s", "voice": "Capacity? 16 litre. Poore din ke liye kaafi.",
     "screen": "Caption: \"16.20 litres\".", "note": "Test 3, as the page states it."},
    {"t": "28-35 s", "voice": "Aur suitcase pe slide ho jaata hai. Verdict: haan, kit fit.",
     "screen": "Trolley strap on a suitcase.", "note": "Test 4, travel."},
    {"t": "35-40 s", "voice": "Pivot, DailyObjects pe. Link neeche.",
     "screen": "End card.", "note": "Ask."},
]
B_SCRIPTS.append({
    "title": "A creator tests the Pivot the way your creator tested the Loop",
    "persona": "18 to 30, creator or student who carries camera and tech kit, watches Hinglish gadget tests.",
    "why": "Your Loop set runs 9 ads; in one, re-listed on 8 Dec, a creator tests three sizes on camera in Hinglish for 81 seconds. Of your 17 bag ads, two have a voice, and both only say what fits: a shoot kit, a laptop and a bottle.",
    "evidence_ads": LOOP_TEST_B + CREATOR_BAG_B + TOTE_VO_B,
    "format": "Creator test to camera, four checks, phone footage, vertical, captions",
    "length": "40 seconds", "language": "Hinglish",
    "openings": ["Guys, yeh Pivot backpack sach mein meri poori shoot kit utha sakta hai?",
                 "Chaar test, ek backpack. Dekhte hain.",
                 "Shoot kit, laptop aur bottle: sab ek bag mein?"],
    "beats": beats(rows, ["Question hook", "Fit test", "Load test", "Capacity test", "Travel test", "Ask"]), "script": rows,
    "on_screen": "Each test's claim in the page's words; #ad on screen and in the ad text; if a code is given, its amount and last day.",
    "end_card": "DailyObjects Pivot [model], [price], dailyobjects.com.",
    "label": "A recommendation: the Hinglish lines are a non-native draft; have a native writer check them before the shoot.",
})

rows = [
    {"t": "0-4 s", "voice": "Desk at nine, airport at six. Same bag.",
     "screen": "A woman closes a laptop at a desk and zips the Taiga.", "note": "The day, in one line."},
    {"t": "4-12 s", "voice": "Laptop in its padded sleeve, charger, a book, the bottle.",
     "screen": "Fast pack, hands only.", "note": "What goes in."},
    {"t": "12-20 s", "voice": "Out of the cab, onto the suitcase.",
     "screen": "Trolley strap slides over a suitcase handle at a terminal kerb.", "note": "The trolley strap, which no ad of yours shows."},
    {"t": "20-28 s", "voice": "Made from Marine Weave, recycled from ocean waste.",
     "screen": "Close-up of the fabric. Caption: \"Marine Weave\".", "note": "The page's words."},
    {"t": "28-34 s", "voice": "A carry-on for week-long trips.",
     "screen": "Bag under an airline seat.", "note": "The backpacks page's own line."},
    {"t": "34-38 s", "voice": "Pivot, by DailyObjects.",
     "screen": "End card.", "note": "Ask."},
]
B_SCRIPTS.append({
    "title": "Desk to departures: the Taiga rides the suitcase",
    "persona": "Frequent work traveller, 28 to 45, who wants one backpack for office days and short flights.",
    "why": "Mokobara's 5 voice reviews, live 2 to 4 days, sell luggage and a tote on travel. Your backpacks page says \"Carry-on travel backpack for week-long trips\" and the Taiga has a trolley strap; your snow clip says \"Pack light. Go far.\", but none of your 17 bag ads shows the strap or a suitcase.",
    "evidence_ads": VOICE_A[:3] + SNOW_B,
    "format": "Persona story, office then airport, phone footage, vertical, voiceover",
    "length": "38 seconds", "language": "English",
    "openings": ["Desk at nine, airport at six. Same bag.",
                 "One backpack for the office and the flight.",
                 "The strap on the back is for your suitcase."],
    "beats": beats(rows, ["Day hook", "Pack", "Trolley strap", "Material", "Carry-on", "End card"]), "script": rows,
    "on_screen": "Claims in the page's words; airline size rules not claimed unless the page states them.",
    "end_card": "DailyObjects Pivot Taiga Backpack, [price], dailyobjects.com.",
})
for s in B_SCRIPTS:
    s.setdefault("compliance", COMPLIANCE_B)
    s.setdefault("measure", MEASURE_B)

SER_A_CARDS = "series:A:Model cards with a struck price"
SER_B_PIVOT = "series:B:Pivot studio pack-ups"
SER_B_LOOP = "series:B:Loop power banks"

persp = {
    "A": {
        "verdict": "Bags: 7 of DailyObjects' 17 bag ads name the bag at once; none of your 10 scene films does. Your edge: prices on 16 of 40; DailyObjects, none.",
        "plan": {
            "focus": {"title": "Re-cut the 124-day Work Backpack film for the Beetle.",
                      "why": "Your Work Backpack film, 2 ads in 3 versions, has run 124 days, as long as any bag video of yours, and its ad text still says \"Before August slips away\".",
                      "basis": "idea:A:MK-c29", "evidence": "strong", "effort": "Low",
                      "first_test": "Same table-to-backpack shape, 36 seconds, the Beetle named in second 1: 14 inch Mac, up to 5 litres more, no expired sale line.",
                      "script": 1},
            "start": [
                {"title": "Name the tote on screen, as the Pivot films do.",
                 "why": "DailyObjects' Pivot pack-ups, 3 of its 17 bag ads, live up to 125 days, print the bag's name in their first 3 seconds. None of your 10 scene films shows a name; most end on the logo.",
                 "basis": SER_B_PIVOT, "evidence": "strong", "effort": "Low",
                 "first_test": "Add \"The Belle Tote / Croquette edition\" at 1 second and on the end card of the olive and brown edits; then the Bliss film.",
                 "script": 2},
                {"title": "Put the 30-day trial back on a backpack.",
                 "why": "Your Terra card with \"TRY IT FOR 30 DAYS\", 1 of your 40 bag ads, is your oldest ad at 200 days. Every bag page offers the trial; no other bag ad says so.",
                 "basis": "idea:A:MK-c10", "evidence": "moderate", "effort": "Low",
                 "first_test": "A 38-second diary of 30 days with the Boxer Studio, ending on the page's line \"Order and try mokobara for 30 days\".",
                 "script": 3},
                {"title": "Caption the page's figures in every bag demo.",
                 "why": "Demos are 11 of your 24 bag videos against DailyObjects' 4 of 14. Your Teleporter film counts pockets on screen (x2, x3, x6); your Beetle and Rogue videos name no laptop size or litres.",
                 "basis": "row:V3", "evidence": "strong", "effort": "Low",
                 "first_test": "Add three captions to the Beetle unboxing: \"Fits a 14 inch Mac\", \"25 L, 30 L expanded\", \"12 Months Warranty\".",
                 "script": 5},
            ],
            "stop": [
                {"title": "Drop the Going Places line from the Astrid film.",
                 "why": "Your Astrid film went out again on 5 Dec still saying \"Up to 50% off at the Going Places sale\"; on 11 Dec the site sold the Astrid at 22% or 33% off, under a Holiday Sale banner.",
                 "basis": "ads:" + ",".join(ASTRID_GP_A + WORK_A + [GREEN_CARD]), "effort": "Low",
                 "first_test": "Today: drop the Going Places line from both Astrid ads, both Work Backpack ads and the green backpack card; give each its page's line."},
                {"title": "Make each Holiday sticker match its card's cut.",
                 "why": "Seven Holiday luggage cards cut 51.8% to 58.2% under UP TO 50% OFF; five Holiday cards' ad text says Black Friday and up to 60%; three prices sit ₹200 to ₹800 above the receipts.",
                 "basis": "ads:" + ",".join(HOLIDAY_OVER + HOLIDAY_BF_TEXT + ["2447533589388378", "1890081169096371", "29016083868062139"]), "effort": "Low",
                 "first_test": "Next card set: one sale name, each card's own cut, a last day, and each price checked against the last sale's.",
                 "script": 4},
            ],
        },
        "workhorse_read": "Your largest set is still the Holiday Sale cards, 21 of 79 ads on twenty products, started 3 to 8 Dec; with the receipts, two sale templates carry 30 of 79. In bags, 40 ads spread over 31 ideas; the longest runs are three catalogue cards (189 to 200 days), a green backpack catalogue card (127), the Work Backpack, Astrid and Teriyaki films (124 days) and a Sunflower Tote film with unfilled text (119); the newest are four Jeanius launch cards of 11 Dec, priced, on one headline. DailyObjects spreads 83 ads over 79 ideas, its largest set 13 artist-collection case ads, and its Node set grew from 3 to 7 with four films in two weeks, each on a different line; its longest-running ad is an Idyll Tote image (144 days), and in its all-ads view sorted by impressions its first two ads are bag images with no price.",
        "now_read": "65 of your 79 had run 30 days or fewer when pulled, among them 17 Black Friday ads from 19 to 21 Nov and 21 Holiday Sale ads from 3 to 8 Dec, every one naming a sale and none a last day; the 11 Dec pulls added 8 videos with no price and 8 image ads, 7 of them priced Holiday cards; on 12 Dec four Jeanius cards started 11 Dec, priced, naming no sale. DailyObjects' figure is 68 of 83: 45 started 30 Nov to 11 Dec, 10 of them bag ads, none with its price or a sale; of its 15 videos added late on 11 Dec, 11 are creator-style and 5 never name the product on screen.",
        "india_read": [
            "Language: video, your 33 sit on 30 videos, 21 silent with English text or none, 8 with an English voice and 1 in Hinglish (a 24k wallet shoot riff); DailyObjects' 74 are 40 silent, 28 English, 4 Hinglish, 1 Hindi and 1 Japanese and Hindi with English captions. Image: your 46 are English; DailyObjects' 8 written up carry English words on 3 and none on 5. Bags: 12 of its 14 bag videos are silent.",
            "Timing: your 17 Black Friday ads started 19 to 21 Nov, 6 to 8 days before Black Friday (27 Nov 2026); your 21 Holiday Sale ads started 3 to 8 Dec, 6 to 11 days after it, five still naming Black Friday in the ad text; your 6 wallet cards started 24 Oct, 15 days before Diwali (8 Nov 2026), and a wallet clip joking about a Diwali gift started 13 Nov, five days after it. DailyObjects' busiest day was 7 Dec (13 ads), naming no sale or festival; its gifting pair started 4 and 5 Nov, days before Diwali.",
            "Destination: all 79 of yours go to mokobara.com, 4 to the home page, 1 to the totes collection and 1 to the bags and backpacks collection; all 83 of DailyObjects' go to dailyobjects.com (two through an Instagram redirect), 7 to the home page, two of them briefcase catalogue cards. Two Holiday cards and the Beetle receipt video open another product's page; two Jeanius tote cards open the tote page under a Transit Z headline.",
        ],
        "scripts": A_SCRIPTS,
    },
    "B": {
        "verdict": "Bags: Mokobara prices 16 of 40 bag ads; you, 0 of 17. Your edge: 7 of your 17 name the bag at once; Mokobara's 10 scene films never do.",
        "plan": {
            "focus": {"title": "Put the price on your bag image cards.",
                      "why": "Mokobara's model cards, 5 of its 40 bag ads, live up to 200 days, show a backpack and its struck price. Your 3 bag images show none; the Idyll Tote's has run 144 days.",
                      "basis": SER_A_CARDS, "evidence": "strong", "effort": "Low",
                      "first_test": "Four cards, two Idyll Tote and two Taiga: [price] from [MRP] and one page line each (\"Carry with comfort\"; Marine Weave).",
                      "script": 3},
            "start": [
                {"title": "Say the Taiga's claims in your Pivot pack-up.",
                 "why": "Your silent Pivot pack-ups, 3 of your 17 bag ads, run up to 125 days, one re-listed 7 Dec, with only names on screen. The Taiga page leads on Marine Weave, a 14 inch sleeve and a trolley strap.",
                 "basis": SER_B_PIVOT, "evidence": "strong", "effort": "Low",
                 "first_test": "Re-cut the Taiga film to 35 seconds with a voiceover: Marine Weave from ocean waste, the 14 inch sleeve, 16 litres, the trolley strap.",
                 "script": 1},
                {"title": "Test the Pivot on camera, as you tested the Loop.",
                 "why": "Your Loop set runs 9 of your 83 ads; in one, re-listed on 8 Dec, a creator tests three sizes on camera in Hinglish. No bag ad of yours tests the bag; your two bag voices only say what fits.",
                 "basis": SER_B_LOOP, "evidence": "strong", "effort": "Low",
                 "first_test": "One creator, 40 seconds, Hinglish: four checks (laptop, load, capacity, suitcase strap), #ad on screen.",
                 "script": 4},
                {"title": "Caption every Taiga feature, as Mokobara's demos do.",
                 "why": "Demos are 11 of Mokobara's 24 bag videos and 4 of your 14, none of yours with a figure on screen. Its Teleporter film counts pockets on screen (x2, x3, x6) and names a 15.6 inch sleeve.",
                 "basis": "row:V3", "evidence": "strong", "effort": "Low",
                 "first_test": "A silent 32-second studio cut of the Taiga: Marine Weave, padded 14 inch sleeve, 16.20 litres, trolley strap, one caption each.",
                 "script": 2},
            ],
            "stop": [
                {"title": "Name the bag in the nine bag ads that do not.",
                 "why": "Your new tote voiceover and green backpack stop-motion, office montage (two ads), calendar clip and brown backpack film name no bag on screen, the Puft vlog only in its link; two briefcase cards open the home page.",
                 "basis": "ads:" + ",".join(UNNAMED_B), "effort": "Low",
                 "first_test": "Today: add the bag's name on screen in all nine and point each at that bag's own page; fill the catalogue headline."},
                {"title": "Make the one terms line match the product page.",
                 "why": "Your only delivery, returns and warranty line in 83 ads, in one 9 Dec Stack Clear ad, says \"Free delivery\" and \"1-year warranty\". On 10 Dec the Stack Clear page says \"6-month replacement\" and free shipping above ₹1199.",
                 "basis": "ads:" + TERMS_B, "effort": "Low",
                 "first_test": "Today: use the page's words in that link line, then add the same line to the Taiga ads."},
            ],
        },
        "workhorse_read": "You spread 83 ads over 79 ideas; only four ideas run twice, each an older ad re-run as a new one. Your largest sets are 13 artist-collection case ads, 10 iPhone 18 case ads, 10 Stack, 9 Loop and now 7 Node, four of them new films each on a different line; your longest-running ad is an Idyll Tote image (144 days), and your all-ads view by impressions ranks two bag images first. Mokobara leans on sale templates: 21 Holiday Sale ads and 9 receipts, 30 of 79 ads; in bags, its catalogue cards run up to 200 days and its Work Backpack and Astrid films 124, the Astrid re-sent on 5 Dec.",
        "now_read": "68 of your 83 had run 30 days or fewer when pulled (23 Nov, 10 Dec, 11 and 12 Dec); 45 started 30 Nov to 11 Dec, 10 of them bag ads, none with your price or a sale. Of the 15 videos added late on 11 Dec, 11 are creator-style, 8 have no speech and 5 never name the product on screen. Mokobara's figure is 65 of 79, among them 17 Black Friday ads from 19 to 21 Nov and 21 Holiday Sale ads from 3 to 8 Dec, all naming a sale, and 4 Jeanius launch cards of 11 Dec, priced, naming none.",
        "india_read": [
            "Language: video, your 74 are 40 silent, 28 English, 4 Hinglish (a Loop test, its re-list, a case review and a Link Steel band presenter), 1 Hindi and 1 Japanese and Hindi with English captions; Mokobara's 33 sit on 30 videos, 21 silent, 8 English and 1 Hinglish. Image: your 8 written up carry English words on 3 and none on 5; Mokobara's 46 are English. Bags: 12 of your 14 bag videos are silent.",
            "Timing: your busiest day was 7 Dec (13 ads), naming no sale or festival, and one 8 Dec ad text says \"Just in time for October\"; your gifting pair started 4 and 5 Nov, days before Diwali (8 Nov 2026). Mokobara's 17 Black Friday ads started 19 to 21 Nov, 6 to 8 days before Black Friday (27 Nov 2026), its Holiday cards 3 to 8 Dec, five of them with Black Friday ad text; none names a last day.",
            "Destination: all 83 of yours go to dailyobjects.com (two through an Instagram redirect), 7 to the home page; of your 17 bag ads, 8 land on the backpacks list, 3 on the bags category, 2 on the home page, 2 on the Idyll list, 1 on the Puft page and 1 on the crossbody list. All 79 of Mokobara's go to mokobara.com, its bag ads mostly to product pages.",
        ],
        "scripts": B_SCRIPTS,
    },
    "extras": {
        "source": "Read from each brand's ads by hand (research/<brand>/concepts.md) and from each brand's website (research/<brand>/site.md, both read 3 Dec 2026, after Black Friday). DailyObjects' delivery, warranty, Loop, Puft and watch-band pages were read again on 10 Dec, Mokobara's tote, crossbody, wallet, backpack, Aisle Trunk and lunch bag pages and DailyObjects' Idyll, Loft, gifting, watch-band, charging-station, tech-organiser and crossbody pages on 11 Dec, and Mokobara's two Jeanius pages, Astrid and Belle pages and home-page banner on 12 Dec. Mokobara's sample is 79 ads, six more than the Library's header of about 73, most of its newer ads from views sorted by impressions and its last 4 from a keyword search; DailyObjects' is 83 ads, 74 of them video, against a header of about 70, its newer ones from relevancy views and, for the last 15, a view sorted by impressions. Compare shares, not counts.",
        "contradictions": {
            "A": [
                {"text": "The Astrid film's text, re-sent unchanged on 5 Dec, says \"Up to 50% off at the Going Places sale\"; the site sold the Astrid at 22% to 28% off on 3 Dec and 22% or 33% off on 11 Dec, under a Holiday Sale banner.",
                 "ads": ASTRID_GP_A},
                {"text": "Seven Holiday luggage cards (eight ads) cut 51.8% to 58.2% under a sticker that says UP TO 50% OFF; the other thirteen Holiday cards cut 20.6% to 50.0%.",
                 "ads": HOLIDAY_OVER[1:] + HOLIDAY_OVER[:1]},
                {"text": "Five Holiday cards, started 3 to 8 Dec, carry ad text that names Black Friday and up to 60% off, under the card's UP TO 50% OFF sticker.",
                 "ads": HOLIDAY_BF_TEXT},
                {"text": "The same item and MRP cost more on the Holiday cards than on the Black Friday receipts: Transit Set of 3 ₹16,299 against ₹15,999, Aisle Trunk Set of 2 ₹9,799 against ₹8,999, Stash Bifold ₹2,199 against ₹1,999.",
                 "ads": PRICE_PAIRS},
                {"text": "Four Jeanius cards started 11 Dec share one headline, \"Introducing the Transit Z in Jeanius\", two of them over the Easy Going Tote; their ad text sells \"classic, well stitched denim\" where the Transit Z page says reverse-coated nylon and the tote page water-resistant vegan leather.",
                 "ads": JEANIUS_A},
            ],
            "B": [
                {"text": "One Stack Clear ad's link line says \"Free delivery · 30-day returns · 1-year warranty\"; on 10 Dec the Stack Clear page says \"6-month replacement\" and free shipping only above ₹1199, and the warranty policy \"upto six months\".",
                 "ads": [TERMS_B]},
                {"text": "One creator discount code, DOX[name]5, sits in three ads for two products (a Loop test, its re-list and a Stack case video); none says what it takes off or until when.",
                 "ads": CODE_B},
                {"text": "The Loop launch film says \"India's 1st Qi2 Power Bank\" with no source and no ad text; a sister ad and the product page say \"Qi2-certified\"; one ad shows three sizes and \"true MagSafe\", two print only \"10000 mAh\".",
                 "ads": QI2_B},
                {"text": "An ad started 8 Dec opens its text with \"Just in time for October\".",
                 "ads": [OCT_B]},
                {"text": "A creator video calls the Loft a \"power strip\" and captions \"4 devices at once\" with two cables plugged in; the site names it \"Loft Charging Station 65W\" and gives no device count; the Loft image ad, re-run on 11 Dec, says \"Charge everything you need\" over one phone.",
                 "ads": LOFT_B},
            ],
        },
        "comparable": {
            "title": "Wallets against phone wallets, and other like for like",
            "lede": "Mokobara's wallets are leather wallets and card cases; the wallets in DailyObjects' ads are Stack add-ons that clip to a phone case, and its own card wallets appear in no sampled ad. They are different products, so neither is in the bag map above. These are the things the two samples can fairly be set side by side on.",
            "rows": [
                {"label": "The wallet each one advertises",
                 "A": {"text": "Leather Stash wallets: 16 of 79 ads, 8 of them the 24k Mokogram set, 1 a 24k shoot riff in Hinglish, 2 Black Friday receipts and 5 Holiday Sale cards.",
                       "ads": WALLET_A[:4] + ids("A", "MK-c39") + ["29016083868062139", "2028656561121967"]},
                 "B": {"text": "No wallet on its own; the Stack wallet stand appears inside Stack and gift ads. The site sells RFID MagSafe card wallets in no ad.",
                       "ads": STACK_WALLET_B + ids("B", "DO-c28")}},
                {"label": "A price in the ad",
                 "A": {"text": "44 of 79 ads show a price: 21 Holiday Sale ads, 9 receipts, 5 model cards, 5 wallet cards and 4 Jeanius launch cards (₹6999 from ₹10999 and ₹11999, about 36% and 42% off, as the site shows on 12 Dec).",
                       "ads": JEANIUS_A[2:3] + JEANIUS_A[:1] + HOLIDAY_NEW[:2] + HOLIDAY_A[:2] + RECEIPTS_A[:2] + CARDS_A[:2] + WALLET_A[2:4]},
                 "B": {"text": "None of 83 ads shows or says a DailyObjects price, the 8 image ads included; three give a discount code with no amount. One Node review opens on a reviewer's own ₹8,05,000 tech spend, which is not a price.",
                       "ads": IDYLL_B + CODE_B + SPEND_B}},
                {"label": "A sale and its last day",
                 "A": {"text": "43 of 79 ads name a sale (Black Friday, Holiday or Going Places); none gives a last day, and the 4 Jeanius cards show a struck price with no sale name.",
                       "ads": HOLIDAY_A[:2] + RECEIPTS_A[:2] + ASTRID_GP_A[:1] + WORK_A[:1] + [GREEN_CARD]},
                 "B": {"text": "No ad names a sale; one gifting ad names Diwali, and one 8 Dec ad says \"Just in time for October\".",
                       "ads": ids("B", "DO-c28") + [OCT_B]}},
                {"label": "A voice on camera",
                 "A": {"text": "11 of 33 video ads have a voice: the 5 Black Friday reviews, the Work Backpack and Astrid films (2 ads each), the Transit Autopilot review and the 24k shoot riff.",
                       "ads": VOICE_A[:2] + WORK_A[:1] + ASTRID_GP_A + ids("A", "MK-c25") + ids("A", "MK-c39")},
                 "B": {"text": "34 of 74 video ads have speech, one of them a single line that is probably a sound; 16 are a person to camera, among them creators on cases, the Loop, the Node, a watch band, a desk and gifts.",
                       "ads": LOOP_TEST_B + ids("B", "DO-c70") + ids("B", "DO-c67") + ids("B", "DO-c14") + ids("B", "DO-c28")}},
                {"label": "Made against sent",
                 "A": {"text": "30 videos and 39 distinct images behind 79 ads and 94 versions; one Holiday template carries 21 ads, the Astrid film went out twice, and each Jeanius card file runs as two ads.",
                       "ads": HOLIDAY_A[:3] + ASTRID_GP_A + JEANIUS_A[:2]},
                 "B": {"text": "71 videos and 7 images behind 83 ads and 83 versions; three older videos went out again as new ads on 7 to 9 Dec and the Loft carousel on 11 Dec; one ad's creative was not saved.",
                       "ads": RELIST_B + ["1138848682392949", "3068383610032307"]}},
            ],
        },
    },
}
OUT.write_text(json.dumps(persp, indent=1, ensure_ascii=False))
print("wrote", OUT)

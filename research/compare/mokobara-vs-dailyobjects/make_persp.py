"""Writes research/compare/mokobara-vs-dailyobjects/perspectives.json (v4 schema: plan + scripts, shared product).

Usage: python3 make_persp.py <out perspectives.json>
A = Mokobara, B = DailyObjects. Focus product: bags (backpacks, totes, briefcase), the only product both advertise
and both sites sell (Mokobara's Toggle backpacks, totes and Transit Briefcase against DailyObjects' Pivot backpacks).
Mokobara's wallets are leather wallets and card cases; DailyObjects' sampled "wallets" are Stack phone-case add-ons
(its own card wallets are on its site but in no sampled ad), so they go in "What is comparable", not in the map.
Every figure was checked against comparison.json, research/<brand>/concepts.md, series.json or site.md
(COMPARE_RUNBOOK.md step 6; check_figures.py in this folder). Scripts use only facts from the brand's own ads or site;
anything that varies or is unknown is a [placeholder]. No founder appears in any ad of either brand, and no person
is named: people on screen are described by role only.
"""
import json
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
HERE = Path(__file__).resolve().parent
COMP = json.loads((HERE / "comparison.json").read_text())


def ids(k, idea):
    return [l for l, a in COMP["ads"].items() if a["brand"] == k and a["tags"].get("concept_id") == idea]


def many(k, *ideas):
    return [l for i in ideas for l in ids(k, i)]


RECEIPTS_A = many("A", "MK-c20", "MK-c21")                 # 9 receipt ads, every one under "up to 60% OFF"
CARDS_A = many("A", "MK-c06", "MK-c07", "MK-c08", "MK-c09", "MK-c10")   # model cards with a struck price
VOICE_A = many("A", "MK-c01", "MK-c02", "MK-c03", "MK-c04", "MK-c05")   # Black Friday voice reviews
TRUNK_A = ids("A", "MK-c01")                               # pack-with-me for the Aisle Trunk
ASTRID_A = ids("A", "MK-c05")                              # three reasons, Astrid tote
TERRA_A = ids("A", "MK-c10")                               # "TRY IT FOR 30 DAYS", 200 days
CATALOGUE_A = many("A", "MK-c09", "MK-c10", "MK-c11")
BEETLE_RECEIPT = "1482740150489154"
ROGUE_RECEIPT = "1407990971415347"
BEETLE_CARD = "1771069263997569"
ROGUE_CARD = "1850971816029084"
WALLET_A = many("A", "MK-c12", "MK-c13", "MK-c14", "MK-c15", "MK-c16", "MK-c17")
PIVOT_B = many("B", "DO-c01", "DO-c02")                    # silent studio pack-ups, 125 and 91 days
CREATOR_BAG_B = ids("B", "DO-c03")                         # creator packs his shoot kit
OTHER_BAG_B = many("B", "DO-c04", "DO-c05")                # outfit montage, calendar clip: bags category page
LOOP_TEST_B = ids("B", "DO-c17")                           # creator tests three Loop sizes, Hinglish
CODE_B = many("B", "DO-c08", "DO-c17")                     # one discount code, two products
STACK_WALLET_B = many("B", "DO-c12", "DO-c13", "DO-c14")   # Stack page ads (wallet stand among the add-ons)

# ---------------------------------------------------------------- compliance and measures
COMPLIANCE_A = [
    "Price and MRP exactly as the product page shows them on the day the ad runs, with \"Incl. of all taxes\"; never a struck price the page does not show.",
    "\"Up to X% off\" only when an item in the same ad reaches X; otherwise print each item's own cut.",
    "Name the sale's last day whenever a sale is named; none of your 17 Black Friday ads gives one.",
    "Warranty and trial as the bag page words them: \"12 Months Warranty\", \"Order and try mokobara for 30 days\"; the trial page excludes wallets, personalised items and marketplace purchases.",
    "Laptop size and capacity as the page states (Beetle fits a 14'' Mac and expands by up to 5 litres; Rogue 16\", 32 litres).",
    "Every creator or voice review carries a paid-partnership label; two of your five voice reviews say ad and three do not.",
]
COMPLIANCE_B = [
    "Price and MRP exactly as the product page shows them on the day the ad runs (\"MRP Inclusive of all taxes\"); a struck MRP only if the page shows it.",
    "\"Marine Weave\", \"recycled\" and \"ocean waste\" only in the page's own words, with the supplier's proof on file; \"water-repellent\", never \"waterproof\".",
    "Returns as the page states: \"30-day return or replacement\" for unused items in brand packaging; \"6-month replacement\" for defects. No \"lifetime\" claim.",
    "Laptop fit as the page lists it (Taiga and Lunar: padded 14 inch sleeve).",
    "Every creator video carries #ad or a paid-partnership label, as your creator pack-up does; a discount code states what it takes off and when it ends.",
    "People on screen give written consent; no names unless they agree in writing.",
]
MEASURE_A = [
    "Hold to 3 seconds and to 15 seconds, against the Astrid tote review (your only bag video longer than 6 seconds)",
    "Clicks to the named bag's product page, not the home page, and add-to-cart there",
    "Saves and comments asking about laptop fit or capacity",
    "Trial claims in the 30 days after, against the month before",
]
MEASURE_B = [
    "Hold to 3 seconds and to 15 seconds, against the Taiga pack-up (your oldest ad, 125 days)",
    "Clicks to the Taiga or Lunar product page, and add-to-cart there",
    "Comments asking for the price, a sign the price line is missing",
    "Saves, for a backpack bought ahead of a trip",
]


def beats(rows, names):
    return [{"t": r["t"], "beat": n, "note": r.get("note", "")} for n, r in zip(names, rows)]


# ---------------------------------------------------------------- scripts: Mokobara (A)
A_SCRIPTS = []

rows = [
    {"t": "0-3 s", "voice": "Packing for a workday that ends in a different city.",
     "screen": "Overhead: an empty Beetle open on a bed, a laptop, charger, bottle and a jacket beside it.", "note": "The bag in frame from second 1."},
    {"t": "3-10 s", "voice": "Laptop first. The Beetle fits my 14 inch Mac in its own compartment.",
     "screen": "Laptop slides into the tech compartment. Caption: \"Fits a 14'' Mac\".", "note": "The page's own fit line."},
    {"t": "10-17 s", "voice": "Four quick pockets outside: phone, earphones, cards, keys.",
     "screen": "Each pocket opened once. Caption: \"4 quick-access pockets\".", "note": "A count the viewer can follow."},
    {"t": "17-25 s", "voice": "Then the jacket. And when it doesn't fit, I expand it.",
     "screen": "Zip opens the expansion; jacket goes in. Caption: \"Expands by up to 5 litres\".", "note": "The one move a studio pack-up never shows."},
    {"t": "25-31 s", "voice": "Twelve months warranty, and thirty days to try it.",
     "screen": "Caption: \"12 Months Warranty / Try it for 30 days\".", "note": "Terms as the page words them."},
    {"t": "31-35 s", "voice": "The Beetle, from Mokobara.",
     "screen": "End card.", "note": "Brand and product named aloud."},
]
A_SCRIPTS.append({
    "title": "Pack the Beetle for a workday, then expand it by 5 litres",
    "persona": "25 to 35, spends workdays in offices, cafes and trains, buys one good backpack for work and short trips.",
    "why": "DailyObjects' Pivot pack-ups, 2 ads live 125 and 91 days, load a backpack on camera, and its creator pack-up names the Pivot aloud. Your Aisle Trunk pack-with-me does this for luggage; your 4 bag videos are a tote review and three 5-second receipts.",
    "evidence_ads": PIVOT_B + TRUNK_A + [BEETLE_RECEIPT],
    "format": "First-person pack-with-me, phone footage, overhead shots and hands, vertical 9:16, captions on",
    "length": "35 seconds", "language": "English",
    "openings": ["Packing for a workday that ends in a different city.",
                 "Everything I carry on a work trip, in one backpack.",
                 "Can a 25 litre backpack take a jacket too? Watch."],
    "beats": beats(rows, ["Hook", "Laptop", "Pockets", "Expansion", "Terms", "End card"]), "script": rows,
    "on_screen": "Bag in frame from second 1; one caption per feature in the page's wording; no price unless it is the page's price that day.",
    "end_card": "Mokobara Beetle Toggle Backpack, \"Expands by up to 5 litres\", [price] (MRP [MRP]), mokobara.com.",
})

rows = [
    {"t": "0-3 s", "voice": "Three reasons the Rogue is my work bag.",
     "screen": "A woman to camera, the Rogue on one shoulder. Caption: \"3 reasons\".", "note": "Your tote review's shape, on a backpack."},
    {"t": "3-11 s", "voice": "One: it takes my 16 inch laptop and still closes flat.",
     "screen": "Laptop into the compartment. Caption: \"16 inch laptop compartment\".", "note": "Page fact."},
    {"t": "11-19 s", "voice": "Two: 32 litres, so the gym kit comes too.",
     "screen": "Kit goes in. Caption: \"32 litres\".", "note": "Page fact."},
    {"t": "19-27 s", "voice": "Three: it looks like it belongs at a meeting, not a trek.",
     "screen": "Walk into an office; the bag on a chair.", "note": "The look, which the model card already sells."},
    {"t": "27-33 s", "voice": "Twelve months warranty. Thirty days to try it.",
     "screen": "Caption with the page's two lines.", "note": "Terms."},
    {"t": "33-38 s", "voice": "The Rogue, by Mokobara. Link below.",
     "screen": "End card.", "note": "Spoken ask."},
]
A_SCRIPTS.append({
    "title": "Three reasons I carry the Rogue: the tote review, on a backpack",
    "persona": "Working woman or man, 25 to 40, who wants one bag from desk to gym; watches short reviews before buying.",
    "why": "Your 5 voice reviews, 26 to 37 seconds, sell four luggage pieces and the Astrid tote; none sells a backpack. The Astrid review gives three numbered reasons. DailyObjects' only bag ad with a voice is its creator pack-up.",
    "evidence_ads": ASTRID_A + VOICE_A[:2] + CREATOR_BAG_B,
    "format": "Creator review to camera, three numbered reasons, phone footage, vertical, captions",
    "length": "38 seconds", "language": "English",
    "openings": ["Three reasons the Rogue is my work bag.",
                 "I tried to find a backpack that doesn't look like a trek bag. Found it.",
                 "This backpack takes a 16 inch laptop and my gym kit."],
    "beats": beats(rows, ["Hook", "Reason 1", "Reason 2", "Reason 3", "Terms", "Ask"]), "script": rows,
    "on_screen": "Reasons numbered on screen; each figure as the Rogue page states it; spell it Rogue, as the page does.",
    "end_card": "Mokobara Rogue Toggle Backpack, \"16 inch laptop, 32 litres\", [price], mokobara.com.",
    "label": "A recommendation: name the paid partnership in the ad text and on screen, as two of your five voice reviews do.",
})

rows = [
    {"t": "0-4 s", "voice": "Day one with the Boxer Studio. Thirty days to decide.",
     "screen": "A man unboxes the Boxer Studio at a desk. Caption: \"Day 1 of 30\".", "note": "The trial is the story."},
    {"t": "4-12 s", "voice": "It fits my 16 inch Mac, and the charger has its own pocket.",
     "screen": "Laptop in; charger pocket. Caption: \"Fits a 16'' Mac\".", "note": "Ad text and page facts."},
    {"t": "12-20 s", "voice": "Day 9: a late night, so it expands for the extra kit.",
     "screen": "Caption \"Day 9\"; expansion zip, a jumper goes in. Caption: \"Up to 5 litres more\".", "note": "A second feature, on a real day."},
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
    "why": "Your Terra card with \"TRY IT FOR 30 DAYS\" is your oldest ad, live 200 days, and every bag page offers the trial; no other bag ad says so. DailyObjects' bag ads give no terms at all.",
    "evidence_ads": TERRA_A + ["1163239279410812"],
    "format": "Diary across 30 days, three short scenes, one man, phone footage, vertical, day counter on screen",
    "length": "38 seconds", "language": "English",
    "openings": ["Day one with the Boxer Studio. Thirty days to decide.",
                 "I had thirty days to send this backpack back.",
                 "Would you pay for a backpack you can return in a month?"],
    "beats": beats(rows, ["Trial hook", "Fit", "Expansion", "Decision", "Trial line", "End card"]), "script": rows,
    "on_screen": "Day counter; the trial line exactly as the page has it; say that personalised items are not covered if the bag shown is personalised.",
    "end_card": "Mokobara Boxer Studio Backpack, \"Try it for 30 days\", \"12 Months Warranty\", [price], mokobara.com.",
})

rows = [
    {"t": "0-4 s", "voice": "(no voice; printer sound)",
     "screen": "The yellow-tile receipt printer starts. Caption: \"[Sale name]: [first day] to [last day]\".", "note": "Your receipt template, with a last day."},
    {"t": "4-12 s", "voice": "(no voice)",
     "screen": "Receipt 1: [product 1], MRP [MRP 1], sale price [price 1], \"You save [rupees 1], [cut 1]%\".", "note": "The cut printed, not only the price."},
    {"t": "12-20 s", "voice": "(no voice)",
     "screen": "Receipt 2: [product 2], same layout.", "note": "A bag, so the bag cut is visible."},
    {"t": "20-28 s", "voice": "(no voice)",
     "screen": "Receipt 3: [product 3], same layout.", "note": "The item with the largest cut last."},
    {"t": "28-33 s", "voice": "(no voice)",
     "screen": "Total line: \"Cuts from [lowest]% to [highest]%\".", "note": "The range, true to what is shown."},
    {"t": "33-36 s", "voice": "(no voice)",
     "screen": "End card: \"Ends [last day]\".", "note": "Deadline."},
]
A_SCRIPTS.append({
    "title": "One receipt, one true cut: the printer prints the saving",
    "persona": "Sale shopper comparing a Mokobara backpack with others during a sale week.",
    "why": "Your receipt series is your largest set, 9 of 31 ads on eight products, all under up to 60% OFF; the cuts run 28.6% to 59.1%, and the Beetle and Rogue receipts repeat their 13 Nov launch prices. DailyObjects names no price at all.",
    "evidence_ads": RECEIPTS_A[:4] + [BEETLE_CARD, ROGUE_CARD],
    "format": "Animated receipt, your existing template, silent with printer sound, vertical, three products",
    "length": "36 seconds", "language": "English (on-screen only)",
    "openings": ["[Sale name]: [first day] to [last day].",
                 "Your receipt: [product 1], you save [rupees 1].",
                 "Three receipts. Three real cuts."],
    "beats": beats(rows, ["Dates", "Receipt 1", "Receipt 2", "Receipt 3", "Range", "Deadline"]), "script": rows,
    "on_screen": "Each cut worked out from the MRP and sale price the page shows that day; a headline figure only if a receipt in the ad reaches it; the last day on the first and last frame.",
    "end_card": "Mokobara [Sale name], \"Cuts from [lowest]% to [highest]%\", \"Ends [last day]\", mokobara.com.",
})
for s in A_SCRIPTS:
    s.setdefault("compliance", COMPLIANCE_A)
    s.setdefault("measure", MEASURE_A)

# ---------------------------------------------------------------- scripts: DailyObjects (B)
B_SCRIPTS = []
rows = [
    {"t": "0-3 s", "voice": "This backpack used to be ocean waste.",
     "screen": "Your studio: the Taiga swung on. Caption: \"PIVOT / TAIGA BACKPACK\".", "note": "Your opening shot, with a line."},
    {"t": "3-10 s", "voice": "The fabric is Marine Weave: recycled nylon ripstop, made from ocean waste.",
     "screen": "Close-up of the weave. Caption in the page's words.", "note": "The page's lead claim, said."},
    {"t": "10-18 s", "voice": "A padded 14 inch laptop sleeve. A slot for the iPad.",
     "screen": "Laptop and iPad go in. Caption: \"Padded 14 inch laptop sleeve\".", "note": "Fit."},
    {"t": "18-25 s", "voice": "Bottle pockets that fold flat when they're empty.",
     "screen": "Bottle in; pocket flattened.", "note": "A detail the film shows but never names."},
    {"t": "25-31 s", "voice": "And a strap that slides it onto your suitcase.",
     "screen": "Trolley strap over a suitcase handle.", "note": "Travel."},
    {"t": "31-35 s", "voice": "Pivot Taiga. Always somewhere.",
     "screen": "End card.", "note": "Your ad-text line, said."},
]
B_SCRIPTS.append({
    "title": "The Pivot pack-up, with its claims said out loud",
    "persona": "28 to 40, city professional who prefers recycled materials and a quiet design.",
    "why": "Your two silent studio pack-ups run 125 and 91 days, your oldest bag ads; their only words are the product names, with \"Marine Weave\" in ad-text tags. The Taiga page leads on Marine Weave, a 14 inch sleeve and a trolley strap.",
    "evidence_ads": PIVOT_B,
    "format": "Re-cut of the existing studio footage plus three new close-ups, voiceover, captions, vertical",
    "length": "35 seconds", "language": "English",
    "openings": ["This backpack used to be ocean waste.",
                 "What the Pivot carries, and what it's made of.",
                 "Meetings to errands, in one backpack."],
    "beats": beats(rows, ["Material hook", "Material", "Fit", "Detail", "Travel", "End card"]), "script": rows,
    "on_screen": "Every claim in the Taiga page's wording; the recycled claim only with proof on file; capacity 16.2 litres if shown.",
    "end_card": "DailyObjects Pivot Taiga Backpack, \"Marine Weave\", [price], dailyobjects.com.",
})

rows = [
    {"t": "0-4 s", "voice": "Desk at nine, airport at six. Same bag.",
     "screen": "A woman closes a laptop at a desk and zips the Taiga.", "note": "The day, in one line."},
    {"t": "4-12 s", "voice": "Laptop in its padded sleeve, charger, a book, the bottle.",
     "screen": "Fast pack, hands only.", "note": "What goes in."},
    {"t": "12-20 s", "voice": "Out of the cab, onto the suitcase.",
     "screen": "Trolley strap slides over a suitcase handle at a terminal kerb.", "note": "The trolley strap, which no ad of yours shows."},
    {"t": "20-28 s", "voice": "Water-repellent, so a little rain is fine.",
     "screen": "Rain drops bead on the fabric. Caption: \"Water-repellent\".", "note": "The page's word, not waterproof."},
    {"t": "28-34 s", "voice": "Carry-on for a week away.",
     "screen": "Bag under an airline seat.", "note": "The backpacks page's own line."},
    {"t": "34-38 s", "voice": "Pivot, by DailyObjects.",
     "screen": "End card.", "note": "Ask."},
]
B_SCRIPTS.append({
    "title": "Desk to departures: the Taiga rides the suitcase",
    "persona": "Frequent work traveller, 28 to 45, who wants one backpack for office days and short flights.",
    "why": "Mokobara's 5 voice reviews, live 2 to 4 days, sell luggage and a tote on travel. Your backpacks page says \"Carry-on travel backpack for week-long trips\" and the Taiga has a trolley strap; none of your 5 bag ads shows travel beyond a calendar clip.",
    "evidence_ads": VOICE_A[:3] + OTHER_BAG_B[1:],
    "format": "Persona story, office then airport, phone footage, vertical, voiceover",
    "length": "38 seconds", "language": "English",
    "openings": ["Desk at nine, airport at six. Same bag.",
                 "One backpack for the office and the flight.",
                 "The strap on the back is for your suitcase."],
    "beats": beats(rows, ["Day hook", "Pack", "Trolley strap", "Weather", "Carry-on", "End card"]), "script": rows,
    "on_screen": "\"Water-repellent\" as the page says; airline size rules not claimed unless the page states them.",
    "end_card": "DailyObjects Pivot Taiga Backpack, [price], dailyobjects.com.",
})

rows = [
    {"t": "0-3 s", "voice": "(no voice)",
     "screen": "The Taiga on the studio desk. Large text: \"[price]\" with \"[MRP]\" struck through.", "note": "Price as the hook, which Mokobara puts on 9 of 11 bag ads."},
    {"t": "3-10 s", "voice": "(music) ",
     "screen": "Five colours in a row: Basalt, Coral, Lagoon, Sand, Seagrass.", "note": "The five sea tones the page lists."},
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
    "title": "Price first: the Taiga at [price], five colours, 33 seconds",
    "persona": "Shopper comparing backpacks on price in a sale season who scrolls past films with no price.",
    "why": "Mokobara's model cards, 5 bag ads live up to 200 days, show a backpack and a struck price, and 9 of its 11 bag ads show a price. None of your 30 ads shows one, though every product page read does.",
    "evidence_ads": CARDS_A[:3] + RECEIPTS_A[:1],
    "format": "Silent text-and-product film from studio footage, vertical, plus four image cards cut from its frames",
    "length": "33 seconds", "language": "English (on-screen only)",
    "openings": ["[price]. Pivot Taiga.", "The Taiga, now [price].", "Five sea tones. One price: [price]."],
    "beats": beats(rows, ["Price hook", "Colours", "Material", "Fit", "Returns", "End card"]), "script": rows,
    "on_screen": "Price and struck MRP as the page shows them on the day; the five colour names as the page lists them; no \"sale\" without an end date.",
    "end_card": "DailyObjects Pivot Taiga Backpack, [price] (MRP [MRP]), \"30-day return or replacement\", dailyobjects.com.",
})

rows = [
    {"t": "0-4 s", "voice": "Guys, yeh Pivot backpack sach mein meri poori shoot kit utha sakta hai?",
     "screen": "A creator to camera, the Pivot on a table with a camera, iPad and lights around it.", "note": "Your Loop test's opening, on the bag."},
    {"t": "4-12 s", "voice": "Pehle laptop: 14 inch ki padded sleeve. Phir iPad, alag slot mein.",
     "screen": "Each item in; caption with the page's fit line.", "note": "Test 1, fit."},
    {"t": "12-20 s", "voice": "Camera, charger, bottle. Bottle pockets khaali ho toh flat ho jaate hain.",
     "screen": "Items in; pocket flattened.", "note": "Test 2, load."},
    {"t": "20-28 s", "voice": "Paani? Yeh water-repellent hai. Thoda paani, koi tension nahi.",
     "screen": "Water splashed on the fabric; it beads. Caption: \"Water-repellent\".", "note": "Test 3, as the page words it."},
    {"t": "28-35 s", "voice": "Aur suitcase pe slide ho jaata hai. Verdict: haan, kit fit.",
     "screen": "Trolley strap on a suitcase.", "note": "Test 4, travel."},
    {"t": "35-40 s", "voice": "Pivot, DailyObjects pe. Link neeche.",
     "screen": "End card.", "note": "Ask."},
]
B_SCRIPTS.append({
    "title": "A creator tests the Pivot the way your creator tested the Loop",
    "persona": "18 to 30, creator or student who carries camera and tech kit, watches Hinglish gadget tests.",
    "why": "Your Loop set runs 6 ads; in one, a creator tests three sizes on camera in Hinglish for 81 seconds. Of your 5 bag ads, one has a voice, and it says only that his shoot kit fits.",
    "evidence_ads": LOOP_TEST_B + CREATOR_BAG_B,
    "format": "Creator test to camera, four checks, phone footage, vertical, captions",
    "length": "40 seconds", "language": "Hinglish",
    "openings": ["Guys, yeh Pivot backpack sach mein meri poori shoot kit utha sakta hai?",
                 "Chaar test, ek backpack. Dekhte hain.",
                 "Shoot kit, laptop aur bottle: sab ek bag mein?"],
    "beats": beats(rows, ["Question hook", "Fit test", "Load test", "Water test", "Travel test", "Ask"]), "script": rows,
    "on_screen": "Each test's claim in the page's words; #ad on screen and in the ad text; if a code is given, its amount and last day.",
    "end_card": "DailyObjects Pivot [model], [price], dailyobjects.com.",
    "label": "A recommendation: the Hinglish lines are a non-native draft; have a native writer check them before the shoot.",
})
for s in B_SCRIPTS:
    s.setdefault("compliance", COMPLIANCE_B)
    s.setdefault("measure", MEASURE_B)

SER_A_CARDS = "series:A:Model cards with a struck price"
SER_A_VOICE = "series:A:Black Friday voice reviews"
SER_B_PIVOT = "series:B:Pivot studio pack-ups"
SER_B_LOOP = "series:B:Loop power banks"

persp = {
    "A": {
        "verdict": "Bags: DailyObjects puts its bags in scenes in 3 of its 5 bag videos; you show none. Your edge: a price on 9 of your 11 bag ads.",
        "plan": {
            "focus": {"title": "Film the Beetle packed for a workday.",
                      "why": "DailyObjects' Pivot pack-ups, 2 of its 5 bag ads, live 125 and 91 days, load a backpack on camera. No bag video of yours shows a backpack being packed.",
                      "basis": SER_B_PIVOT, "evidence": "strong", "effort": "Low",
                      "first_test": "One person, 35 seconds, English captions: pack the Beetle for work, a 14 inch Mac, four quick pockets, then expand it by 5 litres.",
                      "script": 1},
            "start": [
                {"title": "Give backpacks the voice review luggage gets.",
                 "why": "Your voice reviews, 5 of your 12 videos, 26 to 37 seconds, sell four luggage pieces and the Astrid tote; none sells a backpack. DailyObjects' creator names his Pivot aloud.",
                 "basis": SER_A_VOICE, "evidence": "strong", "effort": "Low",
                 "first_test": "One reviewer, 38 seconds: three numbered reasons for the Rogue (16 inch laptop, 32 litres, the look), with a paid-partnership label.",
                 "script": 2},
                {"title": "Put the 30-day trial back on a backpack.",
                 "why": "Your Terra card with \"TRY IT FOR 30 DAYS\", 1 of your 11 bag ads, is your oldest ad at 200 days. Every bag page offers the trial; no other bag ad says so.",
                 "basis": "idea:A:MK-c10", "evidence": "moderate", "effort": "Low",
                 "first_test": "A 38-second diary of 30 days with the Boxer Studio, ending on the page's line \"Order and try mokobara for 30 days\".",
                 "script": 3},
                {"title": "Add one feature line to each model card.",
                 "why": "Your model cards, 5 of your 11 bag ads in 7 versions, show a model and a struck price; the features sit in the ad text, none on the image. DailyObjects has no written-up image ad.",
                 "basis": SER_A_CARDS, "evidence": "strong", "effort": "Low",
                 "first_test": "Beetle and Rogue cards with one line each from the page: \"Expands by up to 5 litres\", \"16 inch laptop, 32 litres\"."},
            ],
            "stop": [
                {"title": "Print each card's real cut; drop \"up to 60%\".",
                 "why": "Your 9 receipts cut 28.6% to 59.1% under one up to 60% OFF tag. The Beetle and Rogue receipts repeat their 13 Nov launch prices, still the prices on 3 Dec.",
                 "basis": "ads:" + ",".join(RECEIPTS_A + [BEETLE_CARD, ROGUE_CARD]), "effort": "Low",
                 "first_test": "Next sale: each card prints its own cut (Beetle: ₹4,000, 31%) and the last day; a headline figure only if a card reaches it.",
                 "script": 4},
                {"title": "Fill catalogue names; fix Rouge and the Beetle link.",
                 "why": "Three catalogue cards ran 189 to 200 days with an unfilled product-name headline. One card spells Rogue as Rouge; the Beetle receipt video opens the Teleporter page.",
                 "basis": "ads:" + ",".join(CATALOGUE_A + [ROGUE_CARD, BEETLE_RECEIPT]), "effort": "Low",
                 "first_test": "Today: fill the product name in the catalogue feed, correct the Rogue image, point the Beetle video at the Beetle page."},
            ],
        },
        "workhorse_read": "Your largest set is the Black Friday receipt series, 9 of 31 ads on eight products, live 3 to 4 days; in bags you lean on model cards with a struck price, 5 ads up to 200 days. DailyObjects spreads 30 ads over 30 ideas; its longest bag idea is the Taiga pack-up, 125 days.",
        "now_read": "28 of your 31 started in the last 30 days, 17 of them on 19 to 21 Nov for Black Friday, with prices on 9 receipts and no last day. DailyObjects started 21 of 30 in that time, 6 on 4 Nov, none with a price or a sale.",
        "india_read": [
            "Language: video, your 12 are English, 7 of them silent with English text; DailyObjects' 29 are 15 silent, 11 English, 2 Hinglish (a Loop test and a case review) and 1 Hindi. Image: your 19 are English; DailyObjects has none written up. Bags: English or silent on both sides.",
            "Timing: your 17 Black Friday ads started 19 to 21 Nov, 6 to 8 days before Black Friday (27 Nov 2026), and none names a last day; your 6 wallet cards started 24 Oct, 15 days before Diwali (8 Nov 2026). DailyObjects' busiest day was 4 Nov, 4 days before Diwali, with two gifting ads on 4 and 5 Nov.",
            "Destination: all 31 of yours go to mokobara.com, 4 to the home page; all 30 of DailyObjects' to dailyobjects.com, 5 to the home page. Your bag ads land on product pages except the grey catalogue card (home page) and the Beetle video (the Teleporter page).",
        ],
        "scripts": A_SCRIPTS,
    },
    "B": {
        "verdict": "Bags: Mokobara puts prices on 9 of its 11 bag ads; none of your 30 ads shows one. Your edge: scenes, 3 of your 5 bag videos; Mokobara has none.",
        "plan": {
            "focus": {"title": "Run Pivot image cards with the price on them.",
                      "why": "Mokobara's model cards, 5 of its 11 bag ads, live up to 200 days, show a backpack and its struck price. No ad of yours shows a price.",
                      "basis": SER_A_CARDS, "evidence": "strong", "effort": "Low",
                      "first_test": "Four Taiga cards, one colour each: [price] from [MRP], Marine Weave, padded 14 inch sleeve, trolley strap.",
                      "script": 3},
            "start": [
                {"title": "Say the Taiga's claims in your Pivot pack-up.",
                 "why": "Your silent pack-ups, 2 of your 5 bag ads, run 125 and 91 days with only the product names on screen. The Taiga page leads on Marine Weave, a 14 inch sleeve and a trolley strap.",
                 "basis": SER_B_PIVOT, "evidence": "strong", "effort": "Low",
                 "first_test": "Re-cut the Taiga film to 35 seconds with a voiceover: Marine Weave from ocean waste, the 14 inch sleeve, the trolley strap.",
                 "script": 1},
                {"title": "Test the Pivot on camera, as you tested the Loop.",
                 "why": "Your Loop set runs 6 of your 30 ads; in one a creator tests three sizes on camera in Hinglish. No bag ad of yours tests the bag; your creator says only that his kit fits.",
                 "basis": SER_B_LOOP, "evidence": "strong", "effort": "Low",
                 "first_test": "One creator, 40 seconds, Hinglish: four checks (laptop, load, water, suitcase strap), #ad on screen.",
                 "script": 4},
                {"title": "Show the Taiga on a suitcase, desk to airport.",
                 "why": "Mokobara's voice reviews, 5 of its 12 videos, sell luggage and a tote on travel. Your backpacks page calls the Pivot a carry-on for week-long trips; no bag ad shows its trolley strap.",
                 "basis": SER_A_VOICE, "evidence": "strong", "effort": "Medium",
                 "first_test": "One woman, 38 seconds: office, cab, the strap over a suitcase handle, the bag under a seat.",
                 "script": 2},
            ],
            "stop": [
                {"title": "Name and show the bag in both bag-category ads.",
                 "why": "Your office outfit montage names its bags only in the ad text, and the 8-second calendar clip shows a packed bag with no name; both send people to the bags category, not a bag.",
                 "basis": "ads:" + ",".join(OTHER_BAG_B), "effort": "Low",
                 "first_test": "Today: add the bag's name on screen in both edits and point each at that bag's page."},
                {"title": "Say what the creator code takes off, and when.",
                 "why": "One code sits in the ad text of a Loop test and a Stack case video, two products, with no amount and no end date.",
                 "basis": "ads:" + ",".join(CODE_B), "effort": "Low",
                 "first_test": "Today: add \"[amount] off until [last day]\" beside the code in both ads, or remove it."},
            ],
        },
        "workhorse_read": "You spread 30 ads over 30 ideas; your largest sets are the iPhone 18 cases and the Loop, 6 ads each, and your longest bag idea is the Taiga pack-up, 125 days. Mokobara leans on its receipt series, 9 of 31, and in bags on model cards with a price, 5 ads up to 200 days.",
        "now_read": "21 of your 30 started in the last 30 days, 6 of them on 4 Nov; two bag ads, none with a price. Mokobara started 28 of 31 in that time, 17 on 19 to 21 Nov for Black Friday, 9 of them receipts with a price.",
        "india_read": [
            "Language: video, your 29 are 15 silent, 11 English, 2 Hinglish (a Loop test and a case review) and 1 Hindi; Mokobara's 12 are English, 7 silent with English text. Image: Mokobara's 19 are English; you have none written up. Bags: English or silent on both sides.",
            "Timing: your busiest day was 4 Nov (6 ads), 4 days before Diwali (8 Nov 2026), with two gifting ads on 4 and 5 Nov; Mokobara's 17 Black Friday ads started 19 to 21 Nov, 6 to 8 days before Black Friday (27 Nov 2026), and name no last day.",
            "Destination: all 30 of yours go to dailyobjects.com, 5 to the home page; 3 bag ads land on the backpacks list and 2 on the bags category. All 31 of Mokobara's go to mokobara.com, its bag ads mostly to product pages.",
        ],
        "scripts": B_SCRIPTS,
    },
    "extras": {
        "source": "Read from each brand's ads by hand (research/<brand>/concepts.md) and from each brand's website (research/<brand>/site.md, both read 3 Dec 2026, after Black Friday). Mokobara's sample is 31 of about 73 live ads; DailyObjects' is 30 of about 63, all but one video. Compare shares, not counts.",
        "contradictions": {
            "A": [
                {"text": "Nine receipts sit under one up to 60% OFF tag but cut 28.6% to 59.1%; none reaches 60, and the two headed Up to 60% off cut 40.0% and 33.3%.",
                 "ads": ["1890081169096371", "2013639655972253", "29016083868062139", ROGUE_RECEIPT]},
                {"text": "The Beetle and Rogue receipts show the prices of the 13 Nov launch cards (₹8,999 from ₹12,999; ₹9,999 from ₹13,999), and the site lists the same prices on 3 Dec, after the sale.",
                 "ads": [BEETLE_CARD, BEETLE_RECEIPT, ROGUE_CARD, ROGUE_RECEIPT]},
                {"text": "The Sunflower Tote receipt reads MRP ₹10,000 at half a second and ₹10,999 from one second, over the same ₹5,999 sale price.",
                 "ads": ["29041923218770272"]},
                {"text": "The Beetle receipt video lands on the Teleporter backpack page, with a link description written for another bag.",
                 "ads": [BEETLE_RECEIPT, "29041923218770272"]},
                {"text": "The 24k cards price the Stash Bifold at ₹2,499 and the Card Case at ₹1,999; the receipts say ₹1,999 and ₹1,799. The site shows these are different colours, which no ad says.",
                 "ads": ["1021945340935116", "1683853953096506", "29016083868062139", "2013639655972253"]},
            ],
            "B": [
                {"text": "One discount code sits in two ads for two products, a Loop test and a Stack case video, and neither says what it takes off.",
                 "ads": CODE_B},
                {"text": "Loop sizes and wording differ: three sizes and \"true MagSafe\" in one ad, \"10000 mAh\" on the unit and \"Qi2-certified\" in others, \"20,000\" by voice in a bag reveal.",
                 "ads": ["28858961853760943", "2219639381939147", "2006853093331617", "1757183232006825"]},
                {"text": "The phone changes between speech and link: iPhone 17 Pro said over the iPhone 18 page, iPhone 18 Pro said over a link that says iPhone 18.",
                 "ads": ["4594272790820701", "1082503661262265"]},
                {"text": "A Loop monologue spends about half its script on Stack while its ad text and link name only the Loop.",
                 "ads": ["1788239835589553"]},
                {"text": "A creator says Stack has won international design awards with nothing on screen; the Stack page names Red Dot 2026, iF Design 2026 and a 2025 European award.",
                 "ads": ["1668887338277124"]},
            ],
        },
        "comparable": {
            "title": "Wallets against phone wallets, and other like for like",
            "lede": "Mokobara's wallets are leather wallets and card cases; the wallets in DailyObjects' ads are Stack add-ons that clip to a phone case, and its own card wallets appear in no sampled ad. They are different products, so neither is in the bag map above. These are the things the two samples can fairly be set side by side on.",
            "rows": [
                {"label": "The wallet each one advertises",
                 "A": {"text": "Leather Stash wallets: 10 of 31 ads, 8 of them the 24k Mokogram set, six cards started together on 24 Oct.",
                       "ads": WALLET_A[:6]},
                 "B": {"text": "No wallet on its own; the Stack wallet stand appears inside Stack and gift ads. The site sells RFID MagSafe card wallets in no ad.",
                       "ads": STACK_WALLET_B + ids("B", "DO-c28")}},
                {"label": "A price in the ad",
                 "A": {"text": "19 of 31 ads show a price: the 9 receipts, 5 model cards and 5 wallet cards.",
                       "ads": RECEIPTS_A[:3] + CARDS_A[:2] + WALLET_A[2:4]},
                 "B": {"text": "None of 30 ads shows or says a price; two give a discount code with no amount.",
                       "ads": CODE_B}},
                {"label": "A sale and its last day",
                 "A": {"text": "17 ads name Black Friday or up to 60% off; none gives a last day.",
                       "ads": RECEIPTS_A[:2] + VOICE_A[:2]},
                 "B": {"text": "No ad names a sale; one gifting ad names Diwali.",
                       "ads": ids("B", "DO-c28")}},
                {"label": "A voice on camera",
                 "A": {"text": "5 of 12 videos have a voice, all Black Friday reviews: 4 on luggage, 1 on a tote, none on a backpack.",
                       "ads": VOICE_A},
                 "B": {"text": "14 of 29 videos have a voice; 8 are a person to camera, among them creators on cases, the Loop, a desk and gifts.",
                       "ads": LOOP_TEST_B + ids("B", "DO-c14") + ids("B", "DO-c28")}},
                {"label": "Made against sent",
                 "A": {"text": "12 videos and 15 distinct images behind 31 ads and 40 versions; one receipt template carries 9 ads.",
                       "ads": RECEIPTS_A[:2] + many("A", "MK-c14")}},
            ],
        },
    },
}
persp["extras"]["comparable"]["rows"][-1]["B"] = {
    "text": "29 videos behind 30 ads and 30 versions, no video re-sent; one ad's creative was not saved.",
    "ads": ["3068383610032307"]}
OUT.write_text(json.dumps(persp, indent=1, ensure_ascii=False))
print("wrote", OUT)

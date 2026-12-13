"""Writes research/compare/giva-vs-caratlane/perspectives.json (v4 schema: plan + scripts, no shared product).

Usage: python3 make_persp.py <out perspectives.json>
A = GIVA (156 written-up ads, 113 ideas), B = CaratLane (32 ads, 28 ideas). Every figure was checked against comparison.json,
research/<brand>/concepts.md and research/<brand>/site.md (both sites read 10 Dec 2026, CaratLane's offer, latest-designs and Dhruva pages again 11 Dec, GIVA's Heer
page and CaratLane's two offer pages again 12 Dec, GIVA's Heer, Pataka and sale pages and CaratLane's six offer pages again 13 Dec); check_figures.py re-checks them.
The pair is lopsided: CaratLane's 32 ads all started 15 Nov to 10 Dec, 25 of them on 8 Dec or later, so its plan rests on one December push and says so.
Rebuilt 12 Dec 2026 on GIVA's 130 ads (5 new Heer cards among 16 new) and CaratLane's 32 (a Dhruva catalogue ad). On 12 Dec
CaratLane's offer pages switched to "Flat 100% off on Making Charges" while its 23 ads say 50%: the plan says so.
Refreshed 13 Dec 2026 on GIVA's 156 ads (26 new image ads from a keyword search: 15 Pataka cards, 4 BOSS gift-box cards, 3 Heer cards,
2 jewellery swap carousels, 2 repeat-wear cards). The Pataka series (15 ads) gets a Start item and a script; CaratLane's pages still say 100% on 13 Dec.
No face is identified: CaratLane's 18-years film has a name in its ad text only, and the page never ties it to the woman shown.
"""
import json
import sys
from pathlib import Path

OUT = Path(sys.argv[1])

# ---------------------------------------------------------------- compliance and measures
COMPLIANCE_GIVA = [
    "Name the metal as the page does: \"925 silver\" for silver, \"gold-plated 925 silver\" or \"rose-gold plated\" when the piece on screen is gold- or rose-gold toned; never \"pure silver\" over a plated piece.",
    "Say \"lab-grown\" every time a Heer diamond is named, in voice and on screen, and \"0% making charges\" as the site words it.",
    "Heer trust lines as the Heer page words them: \"hallmarked\" gold and \"lifetime exchange\"; no \"BIS Hallmark\", \"buyback\" or \"100% Certified\" until the page says so, and any struck price only as the page shows it that day.",
    "One NEW15 condition, the site's (\"New here?\"), in voice, card and ad text; \"*T&C apply\" only with the terms one tap away.",
    "\"Up to\" only when the page's own cuts stay inside it, and say what the percentage is off; no struck price the page does not show that day.",
    "Warranty and plating as the policy words them: the site says lifetime replating \"on select pieces\"; say which pieces.",
    "One current store count and customer count in every film and text; creator and paid films keep #ad and the partnership label, and no face is named unless the ad itself names the person with consent.",
]
COMPLIANCE_CARAT = [
    "Always \"off making charges\", never \"50% off\" alone, and show the rupee saving on a named piece as the listing prices it on the day of the edit.",
    "Put the offer's end date on the card (the pages say 27 Dec; Shaya's 20% ends 16 Dec); \"*TCA\" only with the terms one tap away.",
    "Say the offer the landing page shows that day: on 12 and 13 Dec every listed piece says 100% off making charges while the ads, and the offer page's own heading, say 50%.",
    "No extra (\"EXTRA 25% on ₹1 lakh+\") in an ad until the landing page and end card show it with its terms.",
    "\"Under ₹X\" only over pieces that are under ₹X on the page the button opens.",
    "BIS hallmark, diamond certification, return and exchange lines exactly as the site words them, with their conditions (\"Online Only\" on returns).",
    "Anyone on camera is a consenting staff member or customer, named only if they agree and the ad says so; no name is tied to a face the ad does not name.",
]
MEASURE_GIVA = [
    "Hold to 3 seconds and to 15 seconds against the current film in the same row",
    "NEW15 redemptions and first orders by ad, the one signal shared by 73 of your 156 ads",
    "Add to cart and orders from the landing page; installs for the 23 ads that open the Play Store",
    "Comments asking about silver, plating, lab-grown or price",
]
MEASURE_CARAT = [
    "Hold to 3 seconds and to 15 seconds against the silent phone carousel on the same offer",
    "Listing views to add to cart on the making-charge offer page, by ad",
    "Store Locator and Try at Home bookings from the ad",
    "Orders above ₹1 lakh while any extra on big bills runs",
]

# ---------------------------------------------------------------- scripts: GIVA
A_SCRIPTS = [
    {
        "title": "Heer in 30 seconds: diamonds in real gold, 0% making charges",
        "persona": "26 to 35, buying a first diamond piece as a gift or for herself with ₹6,000 to ₹25,000 in mind, and seeing a big jeweller's making-charge offer the same week.",
        "why": "CaratLane's largest series, 23 of its 32 ads, sells 50% off making on diamonds; from 12 Dec its page says 100% off making, a median 12.6% off its first 20 pieces on 13 Dec. Your site prints 0% making charges under every Heer piece, from ₹6,000; only ten October image ads say so, and no film.",
        "evidence_ads": ["1098069136144231", "2313116952778069", "4532349197038583", "2901340426909219", "1985191039531895", "1140734635439378"],
        "format": "Presenter to camera at a desk or counter, close-ups of one stud pair and one ring, vertical 9:16, captions on",
        "length": "32 seconds",
        "language": "English, with one Hinglish opening to test",
        "openings": [
            "Making charges on a diamond piece? Here they are zero.",
            "Real gold, real lab-grown diamonds, and 0% making charges.",
            "Diamond lena hai, par making charges nahi dene? Yeh dekho.",
        ],
        "beats": [
            {"t": "0-3 s", "beat": "Hook", "note": "The making-charge question, answered in the first line."},
            {"t": "3-10 s", "beat": "What it is", "note": "Lab-grown diamonds in 9, 14 or 18 KT gold, no plating, as the site says."},
            {"t": "10-18 s", "beat": "Price", "note": "From ₹6,000, and one real piece at its price on the day."},
            {"t": "18-25 s", "beat": "Proof", "note": "Certified lab diamonds, hallmarked gold, 15-day return, as the Heer page words them."},
            {"t": "25-32 s", "beat": "Call to action", "note": "0% making charges on the whole collection; Shop now."},
        ],
        "script": [
            {"t": "0-3 s", "voice": "Making charges on a diamond piece? Here they are zero.", "screen": "Caption: \"0% making charges\". Presenter opens a Heer box."},
            {"t": "3-10 s", "voice": "Heer by GIVA is lab-grown diamonds set in real gold: 9, 14 or 18 karat. No plating.", "screen": "Close-up of the studs. Caption: \"Lab-grown diamonds | 9K, 14K, 18K gold\"."},
            {"t": "10-18 s", "voice": "The collection starts at ₹6,000. These studs are [price on the day].", "screen": "Price on screen: \"[piece name], [price on the day]\"."},
            {"t": "18-25 s", "voice": "Certified lab-grown diamonds, hallmarked gold, and 15 days to return.", "screen": "Three captions in turn: \"Certified lab-grown diamonds\", \"Hallmarked gold\", \"15-day returns\"."},
            {"t": "25-32 s", "voice": "0% making charges, on the whole Heer collection. Tap Shop now.", "screen": "End card."},
        ],
        "on_screen": "\"Lab-grown\" beside every diamond, in voice and caption. One real price from the page on the day of the edit; if the page shows a struck price and a discount beside 0% making charges, show both or neither. No \"BIS Hallmark\" or \"buyback\": the page says neither.",
        "end_card": "Heer by GIVA | Lab-grown diamonds in gold | 0% making charges | From ₹6,000 | Shop now",
    },
    {
        "title": "The wedding guest's gift rule, to camera",
        "persona": "22 to 35, invited to two or three weddings this season, wants a gift that looks more than it costs.",
        "why": "Person to camera is your row alone: 7 of your 42 videos, 6 ideas; CaratLane has none in 8. Your 9 wedding ads carry no offer, and only the car talk, a guest on Punjabi and Bengali customs, speaks to camera.",
        "evidence_ads": ["1799050587814614", "1032357245781607", "1468476385471717", "1655569609248443"],
        "format": "One guest to camera, phone, in a car or while getting ready, vertical, captions on",
        "length": "40 seconds",
        "language": "English with Hindi wedding words, as the car talk",
        "openings": [
            "Three weddings this month, and I have one gift rule.",
            "Shaadi season. Here's what I'm gifting the bride's side.",
            "Return gift ya shagun? I do both, in silver.",
        ],
        "beats": [
            {"t": "0-3 s", "beat": "Hook", "note": "The rule, said before anything is shown."},
            {"t": "3-12 s", "beat": "Custom", "note": "One wedding tradition from the guest's own family, in her words."},
            {"t": "12-24 s", "beat": "Gift", "note": "One piece, its metal named as the page names it, in the GIVA box."},
            {"t": "24-32 s", "beat": "Offer", "note": "NEW15 with the site's condition."},
            {"t": "32-40 s", "beat": "Call to action", "note": "Gift sorted; link in the ad."},
        ],
        "script": [
            {"t": "0-3 s", "voice": "Three weddings this month, and I have one gift rule.", "screen": "Guest in a car, dressed for a wedding. Caption: \"My wedding gift rule\"."},
            {"t": "3-12 s", "voice": "Something she'll wear after the wedding, not just at it. [one custom from the guest's family, in her words].", "screen": "The guest's own wedding clip or photo."},
            {"t": "12-24 s", "voice": "So it's silver. This is [piece name], 925 silver, and it comes in this box.", "screen": "Close-up of the piece and the GIVA box. Caption: \"[piece name], 925 silver\" (\"gold-plated 925 silver\" if gold-toned)."},
            {"t": "24-32 s", "voice": "If it's your first GIVA order, NEW15 takes 15% off.", "screen": "Caption: \"NEW15: 15% off your first order\"."},
            {"t": "32-40 s", "voice": "Gift sorted. Link's right here.", "screen": "End card."},
        ],
        "on_screen": "#ad in the text and the partnership label on; the guest's name only if she agrees and the ad says it.",
        "end_card": "GIVA | 925 silver gifts | NEW15: 15% off your first order | [current store count] stores | Shop now",
    },
    {
        "title": "Read the stars aloud: one bestseller, its rating, its reviews",
        "persona": "Buying silver online for the first time, unsure a ₹2,000 piece will look like the photo.",
        "why": "None of your 114 image ads leads with proof, yet three catalogue texts claim it (\"20 lakh+ customers\", \"the pieces GIVA customers rate highest\"). On 10 Dec your price-drop page showed 4.85 to 4.89 stars on 1,679 to 5,178 reviews a piece.",
        "evidence_ads": ["1919395042743834", "1129714790039248", "1785047006039991", "1655569609248443"],
        "format": "Hands and packshot, the rating and review lines on screen as the page shows them, voice-over, vertical",
        "length": "30 seconds",
        "language": "English",
        "openings": [
            "[rating] stars from [review count] buyers. Here's why.",
            "This necklace has [review count] reviews. I read them.",
            "Don't take our word for it. Take [review count] buyers'.",
        ],
        "beats": [
            {"t": "0-3 s", "beat": "Hook", "note": "The rating and the review count, from the product page that day."},
            {"t": "3-12 s", "beat": "Piece", "note": "Name and metal, one design line from the page."},
            {"t": "12-22 s", "beat": "Proof", "note": "Three review lines quoted word for word."},
            {"t": "22-27 s", "beat": "Offer", "note": "NEW15 with the site's condition."},
            {"t": "27-30 s", "beat": "Call to action", "note": "Read the reviews; Shop now."},
        ],
        "script": [
            {"t": "0-3 s", "voice": "[rating] stars from [review count] buyers. Here's why.", "screen": "The piece turning in a hand; rating and review count as the page shows them."},
            {"t": "3-12 s", "voice": "This is [piece name] in 925 silver. [one design line from the page].", "screen": "Close-ups. Caption: \"[piece name], 925 silver\"."},
            {"t": "12-22 s", "voice": "Buyers say: [review line 1]. [review line 2]. [review line 3].", "screen": "Three real review lines, quoted exactly, with no surname."},
            {"t": "22-27 s", "voice": "New to GIVA? NEW15 takes 15% off your first order.", "screen": "Caption: \"NEW15: 15% off your first order\"."},
            {"t": "27-30 s", "voice": "Tap to read every review.", "screen": "End card."},
        ],
        "on_screen": "Rating and count exactly as the product page shows them on the day of the edit; no customer count until one current figure is agreed (the ads say 20 lakh+ and 1 crore+).",
        "end_card": "GIVA | [rating] stars, [review count] reviews | NEW15 | Shop now",
    },
    {
        "title": "Thirty minutes to the sangeet: the getting-ready film, wedding edition",
        "persona": "24 to 32, a wedding guest or bridesmaid who leaves jewellery to the last minute.",
        "why": "Your getting-ready pair, a woman late for the big day and one with 30 minutes before girls' night, runs 4 ads, live up to 42 days, as long as any film of yours. Your wedding set is 9 ads, none older than 13 days.",
        "evidence_ads": ["1618294676370194", "1247021461306981", "1032357245781607", "1678983720332799"],
        "format": "Scene, one actor, a timer on screen, phone or light crew, vertical",
        "length": "35 seconds",
        "language": "English with Hinglish lines",
        "openings": [
            "Sangeet in 30 minutes, and I haven't picked a single piece.",
            "Mehendi done, sangeet in half an hour. Jewellery? Kuch nahi.",
            "Thirty minutes. One outfit. Zero jewellery.",
        ],
        "beats": [
            {"t": "0-3 s", "beat": "Hook", "note": "The timer and the empty tray, as the 30-minutes film opens."},
            {"t": "3-10 s", "beat": "Pressure", "note": "A cousin's call; the clock moves."},
            {"t": "10-22 s", "beat": "Pieces", "note": "Three pieces, each named with its metal."},
            {"t": "22-30 s", "beat": "Promise", "note": "Plating and warranty as the policy words them."},
            {"t": "30-35 s", "beat": "Call to action", "note": "Ready with time to spare; the end card."},
        ],
        "script": [
            {"t": "0-3 s", "voice": "Sangeet in 30 minutes, and I haven't picked a single piece.", "screen": "Timer 30:00. Outfit on the bed, an empty jewellery tray."},
            {"t": "3-10 s", "voice": "Cousin on the phone: \"Kahan hai tu?\" Me: \"Five minutes!\"", "screen": "Phone call; timer 25:00."},
            {"t": "10-22 s", "voice": "Earrings, done. Layered chains, done. A ring that goes with everything.", "screen": "Three close-ups, each captioned \"[piece name], 925 silver\"."},
            {"t": "22-30 s", "voice": "Silver that keeps its shine all night. [plating line as the policy words it].", "screen": "Caption: \"[warranty and plating as the policy words them]\"."},
            {"t": "30-35 s", "voice": "Ready, with two minutes to spare.", "screen": "End card; timer stops at 02:00."},
        ],
        "on_screen": "Same timer device and pace as the 30-minutes film so it reads as the series; no offer unless one condition is set.",
        "end_card": "GIVA | Wedding edit | [current offer, one condition] | Shop now",
    },
    {
        "title": "One code, said once and right: NEW15 for your first order",
        "persona": "A first-time visitor who has seen three GIVA ads give NEW15 three different conditions.",
        "why": "NEW15 is your largest series: 73 of your 156 ads, 52 ideas. Of the 67 texts that carry it, 18 tie it to a first order, 36 to ₹999 and above, 13 to nothing; your site's banner says \"New here?\".",
        "evidence_ads": ["933997239574786", "1129714790039248", "1044702731949010", "1801625404293475"],
        "format": "Creator to camera, phone, with the checkout screen recorded, vertical",
        "length": "30 seconds",
        "language": "English, with one Hinglish opening to test",
        "openings": [
            "First time on GIVA? Here's the only code you need.",
            "NEW15. Here's exactly what it does.",
            "Pehli baar GIVA se le rahe ho? Yeh code yaad rakho.",
        ],
        "beats": [
            {"t": "0-3 s", "beat": "Hook", "note": "The code named in the first line."},
            {"t": "3-12 s", "beat": "Piece", "note": "One piece and its price on the day."},
            {"t": "12-22 s", "beat": "Mechanism", "note": "The code at checkout, with its one condition."},
            {"t": "22-27 s", "beat": "Proof", "note": "The total after the code, on the recorded screen."},
            {"t": "27-30 s", "beat": "Call to action", "note": "Code in the caption."},
        ],
        "script": [
            {"t": "0-3 s", "voice": "First time on GIVA? Here's the only code you need.", "screen": "Caption: \"NEW15\"."},
            {"t": "3-12 s", "voice": "I picked [piece name], 925 silver, [price on the day].", "screen": "The product page, recorded."},
            {"t": "12-22 s", "voice": "At checkout: NEW15. 15% off, [the one condition].", "screen": "Checkout recording with the discount line."},
            {"t": "22-27 s", "voice": "So it's [price after code].", "screen": "The total on screen."},
            {"t": "27-30 s", "voice": "Code's in the caption.", "screen": "End card."},
        ],
        "on_screen": "The real checkout and discount; the condition in the same words as the banner, the card and the ad text.",
        "end_card": "NEW15 | 15% off [the one condition] | GIVA | Shop now",
    },
    {
        "title": "Pataka with prices: the piece, its page price, then the code",
        "persona": "18 to 30, buying a small party piece under ₹2,500 for herself or as a gift, who sees a code but no price.",
        "why": "Your 15 Pataka cards, 13 ideas, started 18 and 24 Nov, print one bar, Flat 15% off above ₹999, and no price. The page they open lists its first 20 at ₹499 to ₹2,499, each 38% to 55% below a struck price.",
        "evidence_ads": ["1121912830751983", "1662894485224520", "1419911140332017", "1466478501565617", "4683664245238719"],
        "format": "Your Pataka card template (ON YOU and UP CLOSE photos) with the page price and struck price added, and a 30-second motion cut of four cards, music, captions; plays silent",
        "length": "30 seconds",
        "language": "English with pataka and dhamaka in Roman script, as the cards",
        "openings": [
            "Pataka pieces from [lowest price on the day].",
            "The rocket ring, [price on the day]. Total pataka.",
            "Not just a spark: [piece name] at [price on the day].",
        ],
        "beats": [
            {"t": "0-3 s", "beat": "Hook", "note": "A pun line and the lowest price the page shows that day."},
            {"t": "3-10 s", "beat": "Piece one", "note": "ON YOU and UP CLOSE, with the price and the struck price."},
            {"t": "10-18 s", "beat": "Piece two", "note": "A second piece in another price band, the same way."},
            {"t": "18-25 s", "beat": "Code", "note": "NEW15 only with the condition the terms give, and whether it adds to the page price."},
            {"t": "25-30 s", "beat": "Call to action", "note": "The Pataka bar and Shop now."},
        ],
        "script": [
            {"t": "0-3 s", "voice": "(Music, no voice; the cards play silent.)", "screen": "Card: \"Pataka pieces from [lowest price on the day]\"."},
            {"t": "3-10 s", "voice": "", "screen": "Rocket ring ON YOU and UP CLOSE. Caption: \"[piece name] | [price on the day], was [struck price]\"."},
            {"t": "10-18 s", "voice": "", "screen": "Pinwheel studs the same way: \"[piece name] | [price on the day], was [struck price]\"."},
            {"t": "18-25 s", "voice": "", "screen": "\"[NEW15 with its condition, as the terms word it]\"."},
            {"t": "25-30 s", "voice": "", "screen": "End card with the Pataka bar and SHOP NOW."},
        ],
        "on_screen": "Price and struck price exactly as the page shows them that day; \"925 silver\" with \"gold-plated\" where the piece is gold-toned; no Diwali line now that Diwali (8 Nov) has passed, and ask for the page title to match.",
        "end_card": "GIVA | The Pataka Collection | From [lowest price on the day] | [NEW15 with its condition] | Shop now",
    },
]

# ---------------------------------------------------------------- scripts: CaratLane
B_SCRIPTS = [
    {
        "title": "The making-charge offer in rupees: the phone carousel with three numbers a piece",
        "persona": "28 to 40, shopping a diamond piece for a wedding or anniversary, who knows the term making charges but not what half of them saves.",
        "why": "Your largest series, 23 of your 32 ads, says 50% off making; no film or card shows a price. Since 12 Dec every piece on the page they open says 100% off making: on 13 Dec its first 20 were 1.5% to 22.2% below list, median 12.6%. No ad says so.",
        "evidence_ads": ["1985191039531895", "1075102452284633", "1242555411427878", "1140734635439378"],
        "format": "Text and motion on your phone mock-up, one piece per slide with three numbers, music, captions; plays silent",
        "length": "30 seconds",
        "language": "English captions, optional Hinglish voice-over",
        "openings": [
            "Making charges, cut. Here's what that is in rupees.",
            "Making charges off this necklace: [₹ saved].",
            "Making charges pe offer ka matlab? Is piece pe [₹ saved].",
        ],
        "beats": [
            {"t": "0-3 s", "beat": "Hook", "note": "The offer and the promise of a rupee figure."},
            {"t": "3-12 s", "beat": "Piece one", "note": "List price, making saved, price paid, from the listing that day."},
            {"t": "12-21 s", "beat": "Piece two", "note": "A second piece in another price band."},
            {"t": "21-27 s", "beat": "Terms", "note": "On all diamond designs, with the end date."},
            {"t": "27-30 s", "beat": "Call to action", "note": "Tata line and Shop now."},
        ],
        "script": [
            {"t": "0-3 s", "voice": "Making charges, cut. Here's what that is in rupees.", "screen": "Phone mock-up. Caption: \"[offer on the page] off making charges, in rupees\"."},
            {"t": "3-12 s", "voice": "[piece 1 name]: was [list price], making saved [₹ saved], now [price].", "screen": "Slide 1 with the three numbers."},
            {"t": "12-21 s", "voice": "[piece 2 name]: was [list price], now [price].", "screen": "Slide 2 with the three numbers."},
            {"t": "21-27 s", "voice": "On all diamond designs, till [end date].", "screen": "\"FLAT [offer on the page] off making charges | till [end date]\"."},
            {"t": "27-30 s", "voice": "CaratLane, a Tata product. Shop now.", "screen": "End card."},
        ],
        "on_screen": "Three numbers per piece, exactly as the listing shows them that day; \"off making charges\" every time, never \"50% off\" alone.",
        "end_card": "FLAT [offer on the page] off making charges on diamond designs | till [end date] | A TATA PRODUCT | Shop now",
    },
    {
        "title": "The bride's side picks diamonds: a wedding-season scene",
        "persona": "A bride's mother or sister, 30 to 55, buying diamond pieces for the wedding.",
        "why": "GIVA runs a wedding set of 9 of its 156 ads on 8 ideas, started 27 Nov to 8 Dec, a sangeet skit and a guest to camera among them; none of your 32 ads mentions a wedding. Your one film with a voice is in Hinglish.",
        "evidence_ads": ["1032357245781607", "1799050587814614", "1468476385471717", "1136132985712913"],
        "format": "Scene, a family at a store counter or at home, one shoot day, vertical and square",
        "length": "40 seconds",
        "language": "Hinglish",
        "openings": [
            "Shaadi ki list mein sab ho gaya, bas ek cheez baaki hai.",
            "Didi ki shaadi, aur maa ne kaha: diamonds tum chuno.",
            "Bride ke liye sab kuch, aur apne liye ek chhota sa diamond.",
        ],
        "beats": [
            {"t": "0-3 s", "beat": "Hook", "note": "A wedding list with one line left."},
            {"t": "3-12 s", "beat": "Need", "note": "A piece she will wear after the wedding too."},
            {"t": "12-24 s", "beat": "Piece", "note": "One named piece, metal and stone as the page says."},
            {"t": "24-34 s", "beat": "Offer", "note": "The making-charge offer the page shows, said as a rupee saving on that piece."},
            {"t": "34-40 s", "beat": "Call to action", "note": "Store or Try at Home."},
        ],
        "script": [
            {"t": "0-3 s", "voice": "Shaadi ki list mein sab ho gaya, bas ek cheez baaki hai.", "screen": "A wedding checklist, one line unticked: \"diamonds\"."},
            {"t": "3-12 s", "voice": "Maa: \"Kuch aisa jo woh shaadi ke baad bhi roz pehen sake.\"", "screen": "Mother and daughter at a counter, or on a sofa with a phone."},
            {"t": "12-24 s", "voice": "Yeh [piece name]. [metal], [stone as the page says].", "screen": "Close-up. Caption: \"[piece name] | [metal and stone as the page says]\"."},
            {"t": "24-34 s", "voice": "Aur making charges pe [offer on the page] off, matlab is piece pe [₹ saved].", "screen": "Caption: \"[offer on the page] off making charges = [₹ saved] on this piece\"."},
            {"t": "34-40 s", "voice": "CaratLane, a Tata product. Store aaiye, ya ghar pe try kijiye.", "screen": "End card."},
        ],
        "on_screen": "Real family or consenting actors; the rupee saving from the listing that day; no wedding date or offer that the page does not show.",
        "end_card": "CaratLane | [offer on the page] off making charges till [end date] | Try at Home | Store Locator | A TATA PRODUCT",
    },
    {
        "title": "A CaratLane store expert to camera: what making charges are",
        "persona": "A first-time diamond buyer, 25 to 35, who has heard \"making charges\" and does not know what share of the price they are.",
        "why": "GIVA puts one person to camera in 7 of its 42 videos, 6 ideas, among them a star-necklace review; 7 of your 8 videos have no speech and none speaks to camera. No page you link says what share of the price making charges are.",
        "evidence_ads": ["1655569609248443", "1799050587814614", "1985191039531895", "1136132985712913"],
        "format": "Staff expert to camera at a store counter, phone or one-light set-up, vertical",
        "length": "35 seconds",
        "language": "Hinglish",
        "openings": [
            "Making charges kya hote hain? 30 second mein samjhati hoon.",
            "Diamond ka price teen cheezon se banta hai. Ek hai making.",
            "Making charges pe offer. Iska matlab poore price pe kitna?",
        ],
        "beats": [
            {"t": "0-3 s", "beat": "Hook", "note": "The question buyers ask, from a named staff member."},
            {"t": "3-12 s", "beat": "Explain", "note": "Gold, diamond and making: the three parts of the price."},
            {"t": "12-22 s", "beat": "Example", "note": "One ring, its making charge in rupees."},
            {"t": "22-30 s", "beat": "Offer", "note": "The making-charge offer: the price before and after."},
            {"t": "30-35 s", "beat": "Call to action", "note": "Store or Try at Home."},
        ],
        "script": [
            {"t": "0-3 s", "voice": "Making charges kya hote hain? 30 second mein samjhati hoon.", "screen": "Lower-third: \"[first name], CaratLane, [store]\"."},
            {"t": "3-12 s", "voice": "Price mein teen cheezein hoti hain: gold, diamond, aur making, yaani banane ka kharcha.", "screen": "Three blocks on screen: Gold | Diamond | Making."},
            {"t": "12-22 s", "voice": "Is ring pe making [₹ making] hai. December mein us pe [offer on the page] off.", "screen": "The ring; its price split [placeholders from the listing]."},
            {"t": "22-30 s", "voice": "Toh price [list price] se [price] ho jaata hai.", "screen": "Two prices, the saving between them."},
            {"t": "30-35 s", "voice": "Store aaiye, ya Try at Home book kijiye.", "screen": "End card."},
        ],
        "on_screen": "A real staff member, named only by first name with consent; every number from the listing that day.",
        "end_card": "CaratLane | [offer on the page] off making charges on diamond designs till [end date] | Store Locator | Try at Home",
    },
    {
        "title": "What every piece comes with: your site's promises, in one film",
        "persona": "An online jewellery buyer, 25 to 40, worried about returns and exchange on a costly piece.",
        "why": "Your home page lists 15-day returns (online only), lifetime exchange, a 1-year warranty, BIS hallmark and 24/7 support; none of your 32 ad texts carries them; 28 end on \"*TCA\". GIVA lists a 6-month warranty in 68 of its 156 ad texts.",
        "evidence_ads": ["1792767265096075", "1145626634506584", "1985191039531895", "1617652059568448"],
        "format": "Text and motion over packing and unboxing footage, captions, music; plays silent",
        "length": "30 seconds",
        "language": "English",
        "openings": [
            "Every CaratLane piece comes with five promises.",
            "Bought it online and changed your mind? You have 15 days.",
            "Before you buy a diamond online, check these five lines.",
        ],
        "beats": [
            {"t": "0-3 s", "beat": "Hook", "note": "The count of promises."},
            {"t": "3-9 s", "beat": "Returns", "note": "15 days, online only, as the site says."},
            {"t": "9-15 s", "beat": "Exchange", "note": "Lifetime exchange."},
            {"t": "15-21 s", "beat": "Warranty", "note": "1 year."},
            {"t": "21-26 s", "beat": "Hallmark", "note": "BIS Hallmark Certified."},
            {"t": "26-30 s", "beat": "Call to action", "note": "Tata line; Shop now."},
        ],
        "script": [
            {"t": "0-3 s", "voice": "Every CaratLane piece comes with five promises.", "screen": "A box opens. Caption: \"5 promises\"."},
            {"t": "3-9 s", "voice": "Fifteen days to return, when you buy online.", "screen": "\"15 Days Return (Online Only)\"."},
            {"t": "9-15 s", "voice": "Lifetime exchange.", "screen": "\"Lifetime Exchange\"."},
            {"t": "15-21 s", "voice": "A one-year warranty, and support round the clock.", "screen": "\"1 Year Warranty | 24/7 Support\"."},
            {"t": "21-26 s", "voice": "BIS hallmark certified.", "screen": "\"BIS Hallmark Certified\"."},
            {"t": "26-30 s", "voice": "CaratLane, a Tata product.", "screen": "End card."},
        ],
        "on_screen": "Each line in the site's words with its condition; terms one tap away.",
        "end_card": "CaratLane | 15 Days Return (Online Only) | Lifetime Exchange | 1 Year Warranty | BIS Hallmark | A TATA PRODUCT",
    },
    {
        "title": "Nine pieces under ₹25,000, each named and priced",
        "persona": "A gift buyer with a ₹25,000 ceiling, 25 to 40, scrolling for a diamond gift.",
        "why": "Your nine-tile grid, 2 of your 32 ads, says \"Under ₹25000\" and opens the offer page, where 1 of the first 20 pieces was under ₹25,000 on 13 Dec (4 on 12 Dec, 3 on 10 and 11 Dec). GIVA's site lists lab-grown diamonds in gold from ₹6,000.",
        "evidence_ads": ["1242555411427878", "29717509097914887", "2313116952778069"],
        "format": "Your nine-tile grid, one tile at a time with name and price, then the full grid; captions, music",
        "length": "30 seconds",
        "language": "English",
        "openings": [
            "Nine diamond pieces under ₹25,000, with prices.",
            "Under ₹25,000, and here are the nine prices.",
            "Diamond gift, ₹25,000 budget? Start here.",
        ],
        "beats": [
            {"t": "0-3 s", "beat": "Hook", "note": "The budget and the count."},
            {"t": "3-9 s", "beat": "Pieces 1 to 3", "note": "Each tile with name and price, under ₹25,000 on the linked page."},
            {"t": "9-15 s", "beat": "Pieces 4 to 6", "note": "A second price band."},
            {"t": "15-21 s", "beat": "Pieces 7 to 9", "note": "The last three."},
            {"t": "21-27 s", "beat": "Offer", "note": "The making-charge offer the page shows, with the end date."},
            {"t": "27-30 s", "beat": "Call to action", "note": "The button opens those nine."},
        ],
        "script": [
            {"t": "0-3 s", "voice": "Nine diamond pieces under ₹25,000, with prices.", "screen": "The 3 x 3 grid, centre tile \"Under ₹25,000\"."},
            {"t": "3-9 s", "voice": "[piece 1], [piece 2], [piece 3].", "screen": "Tiles 1 to 3 enlarge with \"[name], [price]\"."},
            {"t": "9-15 s", "voice": "[piece 4], [piece 5], [piece 6].", "screen": "Tiles 4 to 6 with name and price."},
            {"t": "15-21 s", "voice": "[piece 7], [piece 8], [piece 9].", "screen": "Tiles 7 to 9 with name and price."},
            {"t": "21-27 s", "voice": "Plus [offer on the page] off making charges, till [end date].", "screen": "\"FLAT [offer on the page] off making charges | till [end date]\"."},
            {"t": "27-30 s", "voice": "Tap to see all nine.", "screen": "End card."},
        ],
        "on_screen": "Every tile a real piece under ₹25,000 at the price the linked page shows that day; the button opens a listing of those pieces.",
        "end_card": "Diamonds under ₹25,000 | [offer on the page] off making charges till [end date] | A TATA PRODUCT | Shop now",
    },
]
for s in A_SCRIPTS:
    s.setdefault("compliance", COMPLIANCE_GIVA)
    s.setdefault("measure", MEASURE_GIVA)
for s in B_SCRIPTS:
    s.setdefault("compliance", COMPLIANCE_CARAT)
    s.setdefault("measure", MEASURE_CARAT)

SER_B_50 = "series:B:Flat 50% off making charges"
SER_A_WED = "series:A:Wedding season set"
SER_A_READY = "series:A:Getting ready against the clock"
NEW15_ADS = "ads:933997239574786,1829936744898440,29586940857609998,1129714790039248,1792767265096075,1044702731949010"
SER_A_PATAKA = "series:A:Pataka cards"
HEER_ADS = "ads:1098069136144231,1153798747306953,1578773300145860,2217443275835970,4532349197038583,1086023991082727,2901340426909219,4670564886510670,2313116952778069,3084999575164828"
PROOF_ADS = "ads:1919395042743834,1129714790039248,1785047006039991"
OFFER_ADS = "ads:1140734635439378,1182609284299485,2622358961510636,1539256091383646,1075102452284633,4792251427728797"
UNDER25 = "ads:1242555411427878,29717509097914887"
TRUST_ADS = "ads:1792767265096075,1145626634506584"

LANG_A = ("Language: your videos are English or silent in 38 of 42 and Hinglish in 4 (one a silent film with a Hinglish title card); "
          "98 of your 114 image ads are in English and 16 in Hinglish (the 15 Pataka cards, English lines with pataka or dhamaka, and a Hindi film-title card). CaratLane's 8 videos carry English on-screen text and no speech, except one Hinglish voice film; "
          "its 24 image ads are in English, and 18 of them are catalogue cards with no words on the picture.")
LANG_B = ("Language: 7 of your 8 videos carry English on-screen text and no speech, one is a Hinglish voice film, and your 24 image ads are in English, "
          "18 of them catalogue cards with no words on the picture. GIVA's videos are English or silent in 38 of 42 and Hinglish in 4; 98 of its 114 image ads are in English and 16 in Hinglish, 15 of them Pataka cards.")
TIME_A = ("Timing: you started 40 ads on 12 to 15 Oct, about four weeks before Diwali (8 Nov), the 10 Heer cards among them; 15 Pataka cards on 18 and 24 Nov, 10 and 16 days after Diwali, "
          "for a page still titled Diwali on 13 Dec; four Black Friday films on 20 to 22 Nov for a sale "
          "\"starting 25th November\", two days before Black Friday (27 Nov); the BOSS sale on 5 to 11 Dec. CaratLane started 28 of its 32 "
          "from 4 Dec, 25 on 8 to 10 Dec; its site's offers end 16 Dec (Shaya) and 27 Dec.")
TIME_B = ("Timing: you started all 32 from 15 Nov to 10 Dec, a week or more after Diwali (8 Nov), 25 of them on 8 to 10 Dec; your site's offers end 16 Dec (Shaya) and 27 Dec, and no ad "
          "says so. GIVA started 40 ads on 12 to 15 Oct, about four weeks before Diwali, its Pataka cards on 18 and 24 Nov, after Diwali, Black Friday films on 20 to 22 Nov and its BOSS sale on 5 to 11 Dec.")
DEST_A = ("Destination: 90 of your 156 go to giva.co, 30 to checkout.giva.co collections, 23 to the app's Play Store page, 6 to Instagram, "
          "4 to a franchise lead form and 3 to the Facebook page; 9 of your 10 Heer ads open a Heer page that returned 404 on 10, 12 and 13 Dec. CaratLane sends 28 of 32 to caratlane.com (7 pages; 20 to its offer page), "
          "2 to Facebook canvas pages and 2 to its Instagram profile.")
DEST_B = ("Destination: 28 of your 32 go to caratlane.com (7 pages; 20 to the offer page, 1 to Dhruva), 2 to Facebook canvas pages and 2 to your Instagram profile. GIVA sends 90 of "
          "156 to giva.co, 30 to checkout.giva.co collections, 23 to its app's Play Store page and 4 to a franchise lead form.")

persp = {
    "A": {
        "verdict": "No product is shared. CaratLane runs 23 of its 32 ads on 50% off making; your Heer, 10 of 156, all image. Your edge: offer-led images, 46 of 114.",
        "plan": {
            "focus": {"title": "Put Heer's 0% making charges on video now.",
                      "why": "CaratLane's largest series sells off making charges: 23 of its 32 ads, started 4 to 10 Dec. Heer's 0% making charges is in 10 of your 156, all October image ads.",
                      "basis": SER_B_50, "evidence": "strong", "effort": "Medium",
                      "first_test": "A 30-second Heer film in English: one stud pair from ₹6,000, \"0% making charges\" said and on the card, beside the current Heer cards.",
                      "script": 1},
            "start": [
                {"title": "Film wedding guests to camera.",
                 "why": "Person to camera is yours alone: 7 of your 42 videos, 6 ideas; CaratLane has none in 8. Of your 9 wedding ads, only the car talk speaks to camera, and none gives an offer.",
                 "basis": "row:V1", "evidence": "moderate", "effort": "Low",
                 "first_test": "Two guests to camera, 40 seconds, English with Hindi wedding words: the gift they take, one piece, NEW15 for new customers.",
                 "script": 2},
                {"title": "Make proof ads from your site's ratings.",
                 "why": "None of your 114 image ads leads with proof, yet three texts claim it (\"20 lakh+ customers\", \"pieces customers rate highest\"). Your price-drop page shows 4.85 to 4.89 stars on 1,679 to 5,178 reviews.",
                 "basis": PROOF_ADS, "effort": "Low",
                 "first_test": "Three cards and one 30-second film: a bestseller each, its rating and review count as the page shows them, and NEW15.",
                 "script": 3},
                {"title": "Print Pataka's page prices on its cards.",
                 "why": "Your 15 Pataka cards, 13 ideas, show only Flat 15% off above ₹999; the page lists its first 20 at ₹499 to ₹2,499, each 38% to 55% below a struck price, 4 under ₹999.",
                 "basis": SER_A_PATAKA, "evidence": "strong", "effort": "Low",
                 "first_test": "Re-cut four Pataka cards with the page price and struck price in the UP CLOSE photo, beside the current four.",
                 "script": 6},
            ],
            "stop": [
                {"title": "Give NEW15 one condition, the site's.",
                 "why": "Of 67 ad texts with NEW15, 18 say first order, 36 say ₹999 and above, 13 neither; one gift-box photo has ₹999 in one text and none in its twin. Your banner says \"New here?\".",
                 "basis": NEW15_ADS, "effort": "Low",
                 "first_test": "Rewrite the NEW15 line in the catalogue ad texts to the banner's condition this week, starting with the 36 that say ₹999.",
                 "script": 5},
                {"title": "Make the Heer cards match the Heer page.",
                 "why": "All 10 Heer texts list \"BIS Hallmark\" and \"Lifetime Exchange & Buyback\"; the page says hallmarked gold and lifetime exchange, no buyback, and shows 6% to 30% off a struck price beside 0% making.",
                 "basis": HEER_ADS, "effort": "Low",
                 "first_test": "Edit the ten texts to the page's words and point nine at the lab-grown collection; their Heer page returned 404 on 13 Dec.",
                 "script": 1},
            ],
        },
        "workhorse_read": "You spread 156 ads over 113 ideas: no idea carries more than 4 (a price-drop card and the franchise cards) and the three highest-scoring carry 10 (6%). What you lean on is a code: NEW15 sits on 73 of your 156 ads across 52 ideas, then the December BOSS sale (18 ads), price-drop lines (14), creator-style films (11) and the Pataka cards (15, one template, no price). CaratLane spreads 32 ads over 28 ideas, but one offer carries 23 of them: 50% off making, all started 4 to 10 Dec.",
        "now_read": "96 of your 156 started in the 30 days to 13 Dec: 44 in December, among them the BOSS sale (18 on 5 to 11 Dec), 4 franchise ads, 3 Christmas films and 2 jewellery swap carousels of 11 Dec whose saved first card of six states no terms; 15 Pataka cards from 18 and 24 Nov and 9 wedding ads from 27 Nov. All 32 of CaratLane's started 15 Nov to 10 Dec, 25 of them on 8 to 10 Dec (15 on 8 Dec alone).",
        "india_read": [LANG_A, TIME_A, DEST_A],
        "scripts": A_SCRIPTS,
    },
    "B": {
        "verdict": "No product is shared. GIVA runs 9 wedding ads of its 156; you, none of 32. Your edge: 50% off making charges, 23 of your 32 ads.",
        "plan": {
            "focus": {"title": "Show the rupees saved in every making-charge ad.",
                      "why": "Your largest series: 23 of your 32 ads, 19 ideas; none shows a price. Since 12 Dec every piece on the page they open says 100% off making, on 13 Dec a median 12.6% below list; no ad says so.",
                      "basis": SER_B_50, "evidence": "strong", "effort": "Low",
                      "first_test": "Frame the 13 catalogue cards on the offer with list price, making saved and price paid, as the listing shows them.",
                      "script": 1},
            "start": [
                {"title": "Make wedding films; GIVA runs nine.",
                 "why": "GIVA's wedding set: 9 of its 156 ads, 8 ideas, started 27 Nov to 8 Dec, among them a sangeet skit and a guest to camera. None of your 32 mentions a wedding.",
                 "basis": SER_A_WED, "evidence": "strong", "effort": "Medium",
                 "first_test": "A 40-second Hinglish scene: the bride's side picks one diamond piece; the making saving said in rupees.",
                 "script": 2},
                {"title": "Put a store expert to camera.",
                 "why": "GIVA puts one person to camera in 7 of its 42 videos, 6 ideas. Seven of your 8 videos have no speech, and none of your 32 ads has anyone speak to camera.",
                 "basis": "row:V1", "evidence": "moderate", "effort": "Low",
                 "first_test": "One staff member, 35 seconds, Hinglish: what making charges are and what the offer saves on one ring.",
                 "script": 3},
                {"title": "Carry your site's promises into the ads.",
                 "why": "Your home page lists 15-day returns, lifetime exchange, a 1-year warranty and BIS hallmark; none of your 32 ad texts carries them; 28 end on \"*TCA\". GIVA lists a 6-month warranty in 68 of its 156 ad texts.",
                 "basis": TRUST_ADS, "effort": "Low",
                 "first_test": "Add the four site lines to the text of the 23 making-charge ads, and a 30-second promise film.",
                 "script": 4},
            ],
            "stop": [
                {"title": "Say the offer the page shows, and drop EXTRA 25%.",
                 "why": "On 12 and 13 Dec every piece on both pages your 23 offer ads open says 100% off making; the ads, and the offer page's heading, still say 50%. 22 also promise an extra 25% no page shows.",
                 "basis": OFFER_ADS, "effort": "Low",
                 "first_test": "Today: put the page's offer and end date on the cards and texts, and take out the extra 25% until a page shows it."},
                {"title": "Make \"Under ₹25000\" true on the page it opens.",
                 "why": "The nine-tile grid says Under ₹25000 and opens the offer page, where 1 of the first 20 pieces was under ₹25,000 on 13 Dec (4 on 12 Dec, 3 on 10 and 11 Dec).",
                 "basis": UNDER25, "effort": "Low",
                 "first_test": "Point both grid ads at a listing filtered to under ₹25,000, or name the nine pieces with prices.",
                 "script": 5},
            ],
        },
        "workhorse_read": "Strictly, your 32 ads are 28 ideas, none above 2 ads; but one offer carries 23 of them, 50% off making, under five text families, and 18 of your 24 image ads are catalogue cards built from 5 templates. GIVA spreads 156 over 113 ideas, none above 4 ads; it leans on the NEW15 code (73 ads), a December BOSS sale (18), price-drop lines (14), Pataka cards (15) and a wedding set (9).",
        "now_read": "All 32 of your ads started 15 Nov to 10 Dec: 4 in November (three catalogue cards and the 18-years film) and 28 in December, 25 of them on 8 to 10 Dec. GIVA started 96 of its 156 in the 30 days to 13 Dec, 44 of them in December; of its 26 newest-read ads, 15 are Pataka cards from 18 and 24 Nov and 3 are Heer cards from 14 and 15 Oct.",
        "india_read": [LANG_B, TIME_B, DEST_B],
        "scripts": B_SCRIPTS,
    },
    "extras": {
        "source": "Read from each brand's ads by hand (research/<brand>/concepts.md: GIVA's 156 written-up ads, CaratLane's 32) and from each brand's website on 10 Dec 2026, CaratLane's offer, latest-designs and Dhruva pages again on 11 Dec, GIVA's Heer page and CaratLane's two offer pages again on 12 Dec, and GIVA's Heer, Pataka and sale pages and CaratLane's six offer pages again on 13 Dec (research/<brand>/site.md): GIVA's collection pages, and CaratLane's India pages read from the body of a redirect to its US shop. Prices are the first 20 pieces of each listing only.",
        "products_note": "Lopsided sample: 156 ads against 32, CaratLane's all started 15 Nov to 10 Dec. No shared product: GIVA sells 925 silver, CaratLane diamonds and gold.",
        "map_note": "These two sell different things, 925 silver from ₹499 against natural diamonds and gold from about ₹15,000, so this map compares each whole sample, not one product; the nearest overlap, diamonds in gold, is in What is comparable below. CaratLane's 8 videos are a small base, so its video cells show counts, are not shaded and carry at most moderate evidence; its 24 image ads are a full base, but 18 of them are catalogue cards whose picture the feed picks. Read every CaratLane row as one December push: 25 of its 32 ads started on 8 to 10 Dec. GIVA's first-30 line comes from its 22 to 23 Nov default view (its all-ads view sorted by most impressions returned 30 ads already held, with no ranks recorded); CaratLane's all-ads view returned ads once, 27 of its 32 sorted lowest impressions first, so its lean is not recorded.",
        "comparable": {
            "title": "What is comparable",
            "lede": "Different products, often the same buyer and the same month. These are the parts of the two brands' ads that can be set side by side.",
            "rows": [
                {"label": "Diamonds in gold, the one near-overlap",
                 "A": {"text": "Heer, lab-grown diamonds in 9 to 18 KT gold: 10 of 156 ads, all image, started 12 to 15 Oct, all \"0 making charges\". On 13 Dec the site printed \"0% Making charges\" under each of its first 20 pieces, beside a struck price and 6% to 30% off it; Heer starts at ₹6,000.",
                       "ads": ["1098069136144231", "2313116952778069", "3084999575164828", "4532349197038583"]},
                 "B": {"text": "Natural diamonds in gold: 23 of 32 ads sell 50% off making on all diamond designs, started 4 to 10 Dec. Since 12 Dec every piece on the pages they open says 100% off making; on 13 Dec the offer page's first 20 ran ₹20,870 to ₹16,04,241 at list, 1 under ₹25,000, and the Dhruva page's from ₹83,236.",
                       "ads": ["1985191039531895", "1182609284299485", "4792251427728797", "1854161102385264"]}},
                {"label": "Silver",
                 "A": {"text": "925 silver on 139 of 156 ads; the site's first 20 pieces run ₹999 to ₹4,499, the Pataka page's ₹499 to ₹2,499.",
                       "ads": ["1129714790039248", "1785816762978457", "1131794193178758"]},
                 "B": {"text": "Shaya, natural diamonds set in 925 silver: 3 of 32 ads (a film and two catalogue cards), 20% off the full price to 16 Dec; all 20 first pieces under ₹25,000. None shows the Shaya name or the 20% on screen.",
                       "ads": ["1780986442970547", "4597823090497138", "1817788369501286"]}},
                {"label": "What the percentage is off",
                 "A": {"text": "The struck price. Codes take 15% (NEW15), 20% (STEAL, ROYAL) or 10% (LOYAL); cards say up to 30% or 50%. On 10 and 13 Dec the first 20 pieces of most pages showed 27% to 72% off a struck price, Pataka's 38% to 55%. Heer's 0% is off the making charge, and the page adds 6% to 30% off a struck price.",
                       "ads": ["1785816762978457", "1097749866583674", "4774264762858697", "1098069136144231"]},
                 "B": {"text": "The making charge, on 25 of 32 ads (50%, 15%, 10%). On 13 Dec the pieces said 100% off making: 1.5% to 22.2% off the price on the offer page, 2.2% to 7.7% on Dhruva (1.1% to 3.8% under the 50% text on 11 Dec). Only the 20% on its 3 silver ads is off the full price.",
                       "ads": ["1985191039531895", "4792251427728797", "1617652059568448", "1780986442970547"]}},
                {"label": "Trust lines in the ads",
                 "A": {"text": "Ad texts list a 6-month warranty (68 of 156) and lifetime plating (70); end cards print a store count; 3 texts a customer count; all 10 Heer texts list BIS Hallmark and buyback, which the Heer page does not. No image ad shows a rating, though the site shows one beside every piece.",
                       "ads": ["1792767265096075", "1129714790039248", "1098069136144231", "1919395042743834"]},
                 "B": {"text": "\"A TATA Product\" in 8 ad texts and on every film; \"*TCA\" ends 28 of 32 texts. The site's 15-day return, lifetime exchange and 1-year warranty are in none.",
                       "ads": ["1617652059568448", "1985191039531895"]}},
                {"label": "Who is on screen",
                 "A": {"text": "One person to camera in 7 of 42 videos, 6 ideas; 11 ads in the first person or credited to a handle, no name on screen.",
                       "ads": ["1655569609248443", "1799050587814614", "1131794193178758"]},
                 "B": {"text": "No one speaks to camera in 32 ads; 7 of 8 videos have no speech. A face is shown in 2 ads, a Hinglish voice film and a portrait; the rest show pieces, hands, an arm, an ear or a cat.",
                       "ads": ["1140734635439378", "2116935985607297", "1136132985712913"]}},
                {"label": "Where the button goes",
                 "A": {"text": "90 of 156 to giva.co, 30 to checkout.giva.co collections, 23 to the app's Play Store page, 6 to Instagram, 4 to a franchise lead form, 3 to the Facebook page.",
                       "ads": ["1801625404293475", "1141463245405595", "1097749866583674"]},
                 "B": {"text": "28 of 32 to caratlane.com, 7 pages (20 to the offer page, 1 to Dhruva), 2 to Facebook canvas pages, 2 to the Instagram profile.",
                       "ads": ["1985191039531895", "4792251427728797", "1136132985712913", "2116935985607297"]}},
                {"label": "Dates and deadlines",
                 "A": {"text": "Ads started 12 Oct to 11 Dec. Black Friday cards give a start date (\"starting 25th November\") and no ad gives an end date; the swap carousels of 11 Dec say the swap \"is coming back\" with no date.",
                       "ads": ["2121373598516440", "1618294676370194", "1631421121636942"]},
                 "B": {"text": "All 32 started 15 Nov to 10 Dec, 25 on 8 to 10 Dec. The site's offers end 16 Dec (Shaya) and 27 Dec; no ad gives an end date.",
                       "ads": ["2016240772378404", "1780986442970547", "1242555411427878"]}},
                {"label": "How the image ads are built",
                 "A": {"text": "43 of 114 image ads are catalogue ads whose picture the feed picks; 46 of 114 put the offer as the largest text, 16 of them December BOSS sale cards and 9 Heer cards; 15 Pataka cards share one template.",
                       "ads": ["1118339297245197", "1581706486594228", "1645445383702495", "1098069136144231"]},
                 "B": {"text": "18 of 24 image ads are catalogue cards with no words on the picture, 5 templates in all; 4 put the 50% on the picture. One offer runs under five ad texts, and the 15 image ads that open the offer page carry 14 campaign tags.",
                       "ads": ["2577128372777645", "1539256091383646", "1355606913287955", "1182609284299485"]}},
            ],
        },
        "contradictions": {
            "A": [
                {"text": "NEW15's condition: of 67 ad texts with the code, 18 say first order, 36 say ₹999 and above, 13 neither; one card prints \"on purchase of ₹999\" over text saying first order. One gift-box photo carries ₹999 in one ad's text and no minimum in its twin's (with STEAL, ₹1,999 and none); no gift-box card prints a minimum. The site's banner says \"New here?\".",
                 "ads": ["933997239574786", "1829936744898440", "29586940857609998", "2242716256316533", "2073868107334724"]},
                {"text": "Heer: all 10 texts list \"BIS Hallmark\" and \"Lifetime Exchange & Buyback\"; on 13 Dec the Heer page said hallmarked gold and lifetime exchange, no buyback, that lab-grown diamonds are \"not typically considered financial investments\", and showed 6% to 30% off a struck price beside \"0% Making charges\". Nine of the ads open a Heer page that returned 404.",
                 "ads": ["1086023991082727", "2901340426909219", "4670564886510670", "1098069136144231", "1153798747306953", "1578773300145860", "2217443275835970", "4532349197038583"]},
                {"text": "Pataka: 15 cards print only \"Flat 15% OFF above ₹999\" and their texts say \"925 Sterling Silver\" over gold-toned and enamel pieces. The page they open is titled \"Shop Diwali Pataka Jewellery Collection\", though no card says Diwali and all started 10 or 16 days after it, and lists its first 20 at ₹499 to ₹2,499, each 38% to 55% below a struck price, 4 under the ₹999 floor.",
                 "ads": ["1121912830751983", "1143822138141325", "1419911140332017", "1466478501565617", "4683664245238719"]},
                {"text": "Store count: end cards say 350+ (six films), 400 (seven) or 400+ (six from 1 Dec); the 350+ wedding films started the same days as a 400+ card, and the franchise cards of 7 Dec say 270+.",
                 "ads": ["1799050587814614", "2190944584828299", "1641202894463916", "1141463245405595"]},
                {"text": "\"Lifetime Plating\" in 70 of 156 ad texts and on end cards; the site's silver page says \"lifetime replating guarantee on select pieces\".",
                 "ads": ["1792767265096075", "933997239574786", "4478219495729119"]},
            ],
            "B": [
                {"text": "The ads say \"FLAT 50% off\" making; on 12 and 13 Dec every piece on both pages they open says \"Flat 100% off on Making Charges\" (12 to 27 Dec), while the offer page's own heading still says \"Flat 50% Off\". On 11 Dec the Dhruva page's 50% came to 1.1% to 3.8% below list; on 13 Dec, 2.2% to 7.7%.",
                 "ads": ["4792251427728797", "1985191039531895", "1140734635439378"]},
                {"text": "\"EXTRA 25%\" on a ₹1 lakh+ bill in 22 ad texts; on the picture of only the 2 gold-plinth cards, in no film, and on no page read on 10 to 13 Dec, the Dhruva page included.",
                 "ads": ["1182609284299485", "2622358961510636", "4792251427728797", "1539256091383646"]},
                {"text": "\"Under ₹25000\" on the nine-tile grid opens the offer page, where 1 of the first 20 pieces was under ₹25,000 on 13 Dec (4 on 12 Dec, 3 on 10 and 11 Dec).",
                 "ads": ["1242555411427878", "29717509097914887"]},
                {"text": "Three ads sell silver diamond at 20% off MRP; none shows the 20% or the Shaya name on screen, and the film that names Shaya Diamonds shows silver rings and a coffee cup.",
                 "ads": ["1780986442970547", "4597823090497138", "1817788369501286"]},
                {"text": "The two \"More to love\" pictures say \"SHOP FLAT 50% OFF ON MAKING CHARGES\" with no limit; their text limits it to diamond designs and adds an extra 25% the picture does not show.",
                 "ads": ["1355606913287955", "1455656176635243"]},
            ],
        },
    },
}
OUT.write_text(json.dumps(persp, indent=1, ensure_ascii=False))
print("wrote", OUT)

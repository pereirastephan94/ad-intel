"""Writes research/compare/cult-fit-vs-fitelo/perspectives.json (v4 schema: plan + scripts, no shared product).

Usage: python3 make_persp.py <out perspectives.json>
Every figure here was checked against comparison.json, concepts.md, extras.json or site.md (see COMPARE_RUNBOOK.md).
Version 8, 12 Dec 2026 (fourth pass): Fitelo 166 ads (119 video, 47 image, 114 ideas, all written up; 30 started 1 to 3 Dec
from its relevance-ordered all-ads view, 30 started 9 Dec from a search for "your" in the relevance order, 24 of those selling
the smart scale, 20 from a search for "the" in the default order: 15 on 10 new videos and 1 new image, 5 on older videos,
11 from a search for "and" in the default order: 8 on 8 new videos, 3 on older videos, and on 12 Dec 17 from two searches
for "and" among video ads: 11 on 11 new videos, 6 on older videos);
Version 9, 12 Dec 2026: Cult.fit grows from 60 to 90 ads (18 ideas plus one ad written up from its ad text only, its video never
captured), about 7% of the 1,356 or so live ads its Library page listed on 12 Dec. The 30 new ads (its image-only view in the
relevance order, all video, started 8 to 12 Dec) are 27 silent sale cards under three sale names (Power Up 25, Price Drop 1,
Goal Rush 1), a square cut of the break-up gag (2) and an empty-gym tour (1); their video files could not be fetched, so their
cuts, tempo and music are not measured (22 of 37 Cult.fit videos measured). Power Up Sale (25 ads) is now Cult.fit's
highest-scoring series. The 24-month ELITE packs rose ₹860 between 25 Nov and 12 Dec; the December cards' Bengaluru, Chennai
and Mumbai prices equal those packs divided by 24, Thane's ₹1,233* matches no pack read, and four ads say "lowest" or
"lowest-ever" prices. Version 10, 13 Dec 2026: Cult.fit grows to 150 ads (121 video, 29 image; 37 ideas plus the ad known from its text only), about 11%
of the 1,355 or so live ads its Library page listed on 13 Dec. Its first 29 image ads (12 Dec, images-and-memes view in the
relevance order) are 11 franchise cards for investors (₹1.5, 1.8 or 2.8 Cr, 20-30% ROI, "Assured Passive Income", a payback
of 36-42 months*, against the franchise page's 1.8 to 3 Cr and average 25% return with no payback claim), 8 Power Up statics
(₹625, ₹949, ₹1,099, ₹1,249, "ends today"), 2 renewal cards, 4 centre or pre-launch cards and 4 wordless stills of the gag man.
Its newest 30 (13 Dec, all-ads view in the relevance order) are one silent Year End Sale card in three passes (PLAY 13, ELITE 8,
PRO 9), no city named; the ELITE figures are 24-month packs divided by 24 as they stood on 13 Dec, when every pack read fell back
₹860 from its 11 and 12 Dec price; four PRO ads carry Power Up Sale text over the Year End card. Fitelo grows to 175 (128 video,
116 ideas; 9 from a search for "for" among video ads): a Vadodara man names the offer three ways (100% cashback in his voice,
10X in the ad text, up to ₹5 lakh in a voice) before an "India's No. 1" ₹60 a day card, and a businesswoman says about 15 kg in
3 months over the 2-3 kg in 4 weeks small print. 61 Cult.fit video ads (28 videos) and 4 Fitelo ads (2 videos) are not measured.
Stop or fix for Cult.fit: the pack and city for the Year End prices, and the franchise cards' returns against their own page.
Version 11, 13 Dec 2026 (later): Cult.fit grows to 174 ads (145 video, 29 image; 42 ideas plus the ad known from its text
only), about 13% of the 1,356 or so live ads its Library page listed. The 24 new ads come from its video-only view sorted by
fewest impressions (the ads the Library shows least, so no sign of weight): 11 on four videos already written up (the break-up
gag +2, the trek montage +5, the workout picker +3, the confession +1) and 13 on 12 videos the write-up could not download, so
they are written up from the ad record only and left out of every figure that needs frames, a script or timing (rows, language
of speech, pacing, standouts): eight Delhi-region centre cards (CF-c42, grouped on identical ad text alone, may split once frames
exist) with a place-first headline and "we'll call you" over a Download button, a free-swim ad with no limit, the "small wins"
brand pair of 9 December (the first link with campaign tags, reach_frequency, and the only Audience Network placement), a Sweat
Squad ad and a yoga ad. The place-first headline series grows to 21 ads and now scores second, but only because of the eight
unseen cards. Site re-read later on 13 Dec: the 24-month ELITE packs unchanged at their 25 Nov prices (Bangalore ₹27,890,
₹1,162 a month); the Indirapuram centre page shows ₹27,890 for 24 months while the Delhi NCR pack page shows ₹33,050; /fitness
names no swimming, badminton or table tennis. The plans keep their Focus, Starts and Stops; contradictions fold the Delhi
cards and the free swim in.
Version 12, 13 Dec 2026 (later still): no new ads. bde57fb rewrote the 12 videos first seen on 13 Dec from their stills and
transcripts (no video file, so still no timing) and split the eight centre cards into three cuts of one presenter script and one
set of gym footage (c42 Noida 3, c43 Ghaziabad and Gurugram 4, c44 Faridabad 1). They now count in rows (person to camera 17 of
145, scene or story 47 of 145), stills, opening lines and scripts; only the timing figures leave them out (13 ads, 12 videos).
The series ranking was recomputed: the eight cards are their own creative, so series.json lists them as their own series
(8 ads, 8 named centres in products.json cities) and the place-first headline set falls to its 13 sale-card and gag ads, fourth
(35.6) behind Power Up (59.1), Year End (42.5) and class variety (42.4). New facts folded in: the cards ask three ways (call,
Download, an end card "Visit the centers for Best Offer" with no figure); the swim film ends on "Buy now" and shows only
swimming; the Pune yoga video offers free sessions in its voice only; a "VN" mark sits on its last frame.
Version 8 notes: The series ranking moved: customer stories ending on one prize or cashback card (32 ads) now score above the
scale (37 ads), so Fitelo's Focus moved from the scale openers to the story openers (the scale openers are a Start item). Scripts on the page are the
write-ups' timed Roman-script readings (post_compute.py); quote only lines that also appear on screen, in the ad text,
or in concepts.md, and say "the transcript hears" where a figure rests on speech alone.
Health and weight-loss claims are reported as what the ads say, never judged true or false.
A = Cult.fit, B = Fitelo.
"""
import json
import sys
from pathlib import Path

OUT = Path(sys.argv[1])

# ---------------------------------------------------------------- compliance and measures
COMPLIANCE_CULT = [
    "Every price says \"starting at\", the pack length it assumes and the city, as the city's pack page shows it on the day of the edit (the 24-month packs rose by ₹860 between 25 November and 12 December and fell back by ₹860 on 13 December, and the December cards' ELITE prices are those packs divided by 24); explain the asterisk on screen.",
    "Drop \"Lowest Prices\" and \"lowest-ever prices\" unless the ad shows what it is lower than and on what date; never while the same packs cost more than a month earlier.",
    "Say what the free offer is (two free group workouts on the Cult app) in voice and on the card; never put a free-trial headline over a voice that says buy.",
    "Film the centre the ad names. No other city's shopfront or app screen under a local caption.",
    "No result promises: no kilos, no \"guaranteed to show results\" (a line on Cult's own pack pages). A result such as \"I gained muscle & lost fat\" is one named member's own, with written consent, and the ad text says \"I\" as the captions do, not \"him\".",
    "Name the sale one way (Fitstart Days or Fitstart Sale, not both; Power Up, Price Drop, Goal Rush and Year End ran within five days of December, and one PRO ad says Power Up Sale over a Year End card) and show its end date; \"ends today\" only on the day it ends; a \"Price Drop\" shows the price it dropped from; discounts, pauses, gift cards and extensions as the site words them that day.",
    "A centre card asks one thing: a call-back form if the text says \"we'll call you\" (eight Delhi-region cards of 26 November put it over a Download button and end on \"Visit the centers for Best Offer\" with no figure); a ranking headline such as QTOPSPOTQ only with its source and date, and never for three centres of one city at once.",
    "A free offer states its limit, centre and end date on the card (\"Try Swimming for FREE\" over unlimited swimming, badminton and table tennis states none, its film shows only swimming and ends on \"Buy now\", and the /fitness page names none of the three sports); a free offer said only in the voice (a Pune yoga video's \"free sessions\") goes on the card too.",
    "Franchise cards state returns and investment as the franchise page does (\"1.8 - 3Cr Investment\", \"Avg. 25% Return on Investment\"); no \"assured\" income, no payback period and no return range the page does not carry, unless the terms sit beside it.",
]
COMPLIANCE_FITELO = [
    "Keep \"In 4 weeks, a typical Fitelo user can expect to lose 2-3 Kgs. Individual results may vary.\" on screen from the first kilo figure through the end card, and add it to every image that names kilos (none of the 47 image ads carries it); a video with a kilo figure and no such line (the 30-day PCOD story) does not run.",
    "Every kilo figure is the member's own, with its start weight and timeframe, said once and the same in voice, caption and ad text; keep the member's consent and records, since ASCI's code expects testimonials to be genuine and claims backed. A promise such as \"up to 5 kg by New Year\" needs the same backing as a result.",
    "No \"guaranteed weight loss\", \"100% money back\", \"if you don't lose weight, don't pay\" or \"paise poore wapas\", in a presenter's voice or a customer's, unless the ad states the condition, period and refund route, and they match the terms (which today say \"No Refunds\", that Fitelo \"claims no Guarantee of results\" and keep a non-refundable fee of 40% of the plan price); never a 10X cheque beside a refund story, and one offer per ad in voice, cheque, ad text and end card.",
    "One price per product in voice, image, ad text and store or landing page on the same day (₹949, ₹960 or ₹999 for the scale, ₹199 or ₹499 for the Body Map Review); a percentage off only if the price shown gives it (one video says 80% off while its own Amazon screen shows 72%); \"lowest price ever\", \"this week\" or a sale name only with a date and one name for the sale.",
    "Product claims (\"2-Year Warranty\", \"Dual Frequency BIA\", \"version 2.0\", 18 to 25 metrics, a consultation \"worth ₹500\", a \"30-Min\" review) only as the store or landing page and the box state them; no medical outcome (\"reversed PCOD and thyroid\", hormones and belly fat) without a named, qualified doctor and a source; no rating without its source and date (one video says 4.3 stars, an October video shows 4.2).",
    "A public figure's name only with their written agreement, and never in a way that ties the name to a face the ad does not state is theirs; no slot or stock line (\"first 100\", \"Only 200 scales left\") that is not true on the day the ad runs.",
]
MEASURE_CULT = [
    "Hold to 3 seconds and to 15 seconds against the current tour or \"don't go\" film in the same city",
    "Lead form completion rate and cost per lead, by centre (79 of your 174 sampled ads open a lead form; 84 go to the app or its store page, eight of them centre cards that say \"we'll call you\", and 11 franchise cards to the franchise site)",
    "Calls connected, free workouts booked and centre visits, by centre",
    "Passes bought within 14 days of the lead, and which pack length",
]
MEASURE_FITELO = [
    "Hold to 3 seconds and to 15 seconds against the nursing officer video (your 7-ad control) or the matching 9 December scale video",
    "Bookings or store orders (168 of 175 sampled ads go to your web pages, 37 of them to the scale store; 7 open a WhatsApp chat) and cost per booking or order",
    "Booked review or consultation to paid plan, within 14 days",
    "Comments asking \"kitne din mein\", about refunds or about the price, a sign of which claim the viewer doubts",
]

# ---------------------------------------------------------------- scripts: Cult.fit
A_SCRIPTS = [
    {
        "title": "Member-led stories: one real member per centre, filmed in that centre",
        "persona": "25 to 40, lives near one named centre, has paid for a gym before and stopped going.",
        "why": "Fitelo hands 35 of its 175 ads to customer stories and puts a customer on screen in 69 of its 128 videos, many with a name and a town. Your first-person films (a trek montage on 12 ads, a mother's first class, a confession, a Pune yoga voiceover) name nobody and no centre, none of your 92 December ads names a member, and eight Delhi centre cards put one unnamed presenter in front of eight centres.",
        "evidence_ads": ["4723519161196734", "1449280067157528", "1018165951266899", "1428286499400835", "1143121995193400", "29334490719526262"],
        "format": "Member to camera in the centre, phone, vertical, with B-roll of the class they do",
        "length": "40 seconds",
        "language": "Hinglish",
        "openings": [
            "Main [member name], [centre name] mein [months] se aa rahi hoon.",
            "Gym join kiya, do hafte mein chhod diya. Phir yahan aayi.",
            "Mujhe gym pasand nahi tha. Phir dance class try ki.",
        ],
        "beats": [
            {"t": "0-3 s", "beat": "Hook", "note": "Member's name and centre in the first line and caption."},
            {"t": "3-12 s", "beat": "Problem", "note": "Why earlier gyms did not stick, in the member's own words."},
            {"t": "12-24 s", "beat": "Mechanism", "note": "What changed: choosing a format (strength, yoga, dance fitness) and booking it on the app."},
            {"t": "24-32 s", "beat": "Proof", "note": "The member in their class at that centre; coach in frame."},
            {"t": "32-37 s", "beat": "Offer", "note": "Two free group workouts on the Cult app; price only as the city's pack page shows it."},
            {"t": "37-40 s", "beat": "Call to action", "note": "Tap Get offer, we call you; centre name on the card."},
        ],
        "script": [
            {"t": "0-3 s", "voice": "Main [member name], [centre name] mein [months] se aa rahi hoon.", "screen": "Caption: \"[member name], member, Cult [centre name]\"."},
            {"t": "3-12 s", "voice": "Pehle do baar gym join kiya, dono baar do hafte mein chhod diya. Roz wahi machine, wahi routine.", "screen": "Member at the centre entrance, the real signboard in frame."},
            {"t": "12-24 s", "voice": "Yahan mann ho toh strength, mann ho toh yoga ya dance fitness. App pe class book karti hoon aur aa jaati hoon.", "screen": "Three quick shots of the formats she names; app booking screen."},
            {"t": "24-32 s", "voice": "Coach naam se jaante hain. Isliye ab chhodne ka mann nahi karta.", "screen": "Her class, coach correcting form."},
            {"t": "32-37 s", "voice": "Aap bhi pehle do free group workouts try karo, Cult app pe.", "screen": "Text: \"2 free group workouts on the Cult app\"."},
            {"t": "37-40 s", "voice": "Get offer dabao, team aapko call karegi.", "screen": "End card: Cult [centre name], [city price and pack length as on the pack page]."},
        ],
        "on_screen": "Real member, real centre: the signboard and app screen must show the centre the caption names. No weight or body figures. Export clean: the Pune yoga video ends on a \"VN\" mark, which looks like an editing app's.",
        "end_card": "Cult [centre name], \"2 free group workouts\", \"starting at [city price] a month, [pack length] pack\", Get offer.",
    },
    {
        "title": "A character series: the break-up guy, one life event per episode, two first lines per cut",
        "persona": "22 to 30, uses humour as a reason, would not watch a gym advert but would watch a running joke.",
        "why": "Your break-up gag is your second-highest-scoring idea: 10 ads, 22 versions, live up to 56 days, one man, four events, one answer; four run under named centres, and from 10 December a square cut runs twice and four image ads open on a wordless still of the same man. Fitelo's 16 scale videos of 9 December share one script, and five pairs change only the first line.",
        "evidence_ads": ["1533712601774060", "1644460903932522", "1088984333744777", "1178315918019044", "1858362758701204", "1199449746370711", "1895033751734344"],
        "format": "Scene, phone, vertical; same actor, same line, a title card that repeats",
        "length": "30 seconds",
        "language": "Hinglish",
        "openings": [
            "Diet shuru ki? Chalo cult chalte hai.",
            "Exam khatam? Chalo cult chalte hai.",
            "Doston ne gym ka mazaak udaya? Chalo cult chalte hai.",
        ],
        "beats": [
            {"t": "0-3 s", "beat": "Hook", "note": "Event one and the catchphrase, title card \"Chalo cult chalte hai\"."},
            {"t": "3-10 s", "beat": "Repeat", "note": "Event two, same answer, a beat faster."},
            {"t": "10-18 s", "beat": "Twist", "note": "Event three turns the joke: a friend asks him first."},
            {"t": "18-25 s", "beat": "Proof", "note": "Inside the named centre: the class he walks into."},
            {"t": "25-28 s", "beat": "Offer", "note": "Two free group workouts on the app."},
            {"t": "28-30 s", "beat": "Call to action", "note": "Get offer; centre name."},
        ],
        "script": [
            {"t": "0-3 s", "voice": "Friend: Diet shuru ki? Guy: Chalo cult chalte hai.", "screen": "Title card: \"Chalo cult chalte hai\", episode [n]."},
            {"t": "3-10 s", "voice": "Friend: Exam khatam? Guy: Chalo cult chalte hai.", "screen": "Same framing, new location."},
            {"t": "10-18 s", "voice": "Friend: Yaar, aaj kuch naya karte hai? Guy: Tujhe pata hai main kya bolunga. Friend: Chalo cult chalte hai!", "screen": "Friend says the line first; the guy grins."},
            {"t": "18-25 s", "voice": "Guy: Aaj dance fitness, kal strength. Jo mann kare.", "screen": "Both walk into a class at Cult [centre name]; real signboard."},
            {"t": "25-28 s", "voice": "Do free group workouts, Cult app pe.", "screen": "Text: \"2 free group workouts on the Cult app\"."},
            {"t": "28-30 s", "voice": "Chalo cult chalte hai.", "screen": "End card: Cult [centre name], Get offer."},
        ],
        "on_screen": "Same actor, wardrobe and title card in every episode so the series is known by the first frame; shoot the centre each cut names. Cut each episode twice with a different first event and nothing else changed, sent the same day to the same centre.",
        "end_card": "\"Chalo cult chalte hai\", Cult [centre name], \"2 free group workouts\", Get offer. No price unless the city's pack page gives it.",
    },
    {
        "title": "Centre tour scripts: the same tour, re-shot in each centre it is sent to",
        "persona": "Someone searching for a gym near home in one city, comparing two or three on the way to work.",
        "why": "Your gym tour runs as 9 ads with 12 versions, and three films run as 11 ads across 7 named places; but the tour's app screen reads Cult Vaishali Nagar under Indore, Amritsar, VIP Road and Prahlad Nagar. Eight Delhi centre cards of 26 November reuse one presenter script and one set of gym footage under eight centre names, and your December Viman Nagar tour shows an empty centre, no person, no price.",
        "evidence_ads": ["1153711787290276", "1114356351358840", "1142965181654720", "1645883207287485", "1944219560276581", "29334490719526262", "2124059788316707", "1889192198934268"],
        "format": "Presenter to camera, then a walk-through with voice-over, phone, vertical",
        "length": "40 seconds",
        "language": "Hinglish",
        "openings": [
            "So I recently checked out Cult [centre name]. Dikhati hoon kaisa hai.",
            "[Centre name] mein naya gym dhoondh rahe ho? Andar se dekho.",
            "Cult [centre name], 40 second mein poora tour.",
        ],
        "beats": [
            {"t": "0-3 s", "beat": "Hook", "note": "Presenter outside the named centre, signboard readable."},
            {"t": "3-12 s", "beat": "Tour", "note": "Floor, free weights and cardio, as the current tour."},
            {"t": "12-22 s", "beat": "Proof", "note": "A group class in progress and a coach helping."},
            {"t": "22-30 s", "beat": "Mechanism", "note": "App screen of this centre: book a class, check in."},
            {"t": "30-36 s", "beat": "Offer", "note": "Two free group workouts; the city's price with pack length."},
            {"t": "36-40 s", "beat": "Call to action", "note": "Get offer, we call you."},
        ],
        "script": [
            {"t": "0-3 s", "voice": "So I recently checked out Cult [centre name]. Dikhati hoon kaisa hai.", "screen": "Signboard of the named centre; caption \"Cult [centre name], [city]\"."},
            {"t": "3-12 s", "voice": "Gym clean hai, spacious hai. Strength training, free weights, cardio, sab ke options hain.", "screen": "Walk-through of this centre's floor."},
            {"t": "12-22 s", "voice": "Par best part hai group workouts: strength, dance fitness, yoga. Aur coaches help ke liye hote hain.", "screen": "Class in progress; coach in frame."},
            {"t": "22-30 s", "voice": "Class app pe book hoti hai, aur yahan aake phone se check-in.", "screen": "App screen showing Cult [centre name], not another centre."},
            {"t": "30-36 s", "voice": "Pehle do group workouts free. Uske baad cultpass ELITE, [city price] a month se, [pack length] pack pe.", "screen": "Text: \"2 free group workouts\" / \"cultpass ELITE from [city price]/month*, [pack length]\"."},
            {"t": "36-40 s", "voice": "Get offer dabao, team call karegi.", "screen": "End card with the asterisk explained."},
        ],
        "on_screen": "Every shot, the app screen and the caption show the same centre; re-shoot, do not re-caption.",
        "end_card": "Cult [centre name], \"from [city price]/month* (*[pack length] pack)\", \"2 free group workouts\", Get offer.",
    },
    {
        "title": "Coach-led scripts for the weight-loss buyer: a cult Transform coach to camera",
        "persona": "28 to 45, wants to lose weight, does not want a gym, is weighing a diet coaching app.",
        "why": "Fitelo's ₹199 Body Map Review, asking what blocks your weight loss, runs as 30 of its 175 ads, among them a 62-second talk by a woman in a white coat on BMI 30+; a doctor to camera ties men's belly fat to hormones; its nursing officer story runs as 7 ads. cult Transform, your weight-loss coaching on the site, is in none of your 174.",
        "evidence_ads": ["2605110029938293", "3087798818278235", "1666542261852259", "995872249468747", "1663088048606271"],
        "format": "Coach to camera, phone, vertical, with phone screens of the WhatsApp check-in",
        "length": "40 seconds",
        "language": "Hinglish",
        "openings": [
            "Weight kam karna hai, par gym nahi jaana? Sahi hai.",
            "Main [coach name], cult Transform coach. Gym membership ki zaroorat nahi.",
            "Diet chart mil gaya, phir bhi weight wahi? Coach chahiye.",
        ],
        "beats": [
            {"t": "0-3 s", "beat": "Hook", "note": "The objection: weight loss without a gym."},
            {"t": "3-12 s", "beat": "Problem", "note": "Plans fail when nobody checks in."},
            {"t": "12-24 s", "beat": "Mechanism", "note": "What Transform gives, as the site says: a coach on WhatsApp and calls, a workout plan, nutrition guidance."},
            {"t": "24-32 s", "beat": "Proof", "note": "A real check-in thread on screen, names blurred."},
            {"t": "32-37 s", "beat": "Offer", "note": "[your Transform price] and the live offer as the site words it."},
            {"t": "37-40 s", "beat": "Call to action", "note": "Get offer; results vary line."},
        ],
        "script": [
            {"t": "0-3 s", "voice": "Weight kam karna hai, par gym nahi jaana? Sahi hai.", "screen": "Caption: \"Weight loss, no gym needed\". Lower-third: [coach name], cult Transform coach."},
            {"t": "3-12 s", "voice": "Plan sabke paas hota hai. Problem yeh hai ki teesre hafte koi poochta nahi.", "screen": "Phone with an unopened diet chart."},
            {"t": "12-24 s", "voice": "cult Transform mein ek coach hota hai, WhatsApp aur call pe. Workout plan, nutrition guidance, aur roz ki aadatein.", "screen": "Three captions: Coach on WhatsApp / Workout plan / Nutrition guidance."},
            {"t": "24-32 s", "voice": "Yeh dekho, roz ka check-in. Aaj kya khaya, kitna chale. Main jawab deti hoon.", "screen": "A check-in thread, names and numbers blurred."},
            {"t": "32-37 s", "voice": "Gym membership is mein shamil nahi hai. Price [your Transform price].", "screen": "Text: \"cult Transform, [your Transform price]\" / \"[live offer]\"."},
            {"t": "37-40 s", "voice": "Get offer dabao. Results har kisi ke alag hote hain.", "screen": "End card plus \"Individual results vary\"."},
        ],
        "on_screen": "Say plainly that Transform does not include a gym membership, as the site does. No kilos or timeframes unless a real member's, with consent.",
        "end_card": "cult Transform logo, \"Your coach on WhatsApp and calls\", [your Transform price], [live offer], \"Individual results vary\".",
    },
    {
        "title": "Workout-picker re-cuts: the picker film, sent under one named centre",
        "persona": "Someone who quit a gym because every day was the same routine, and lives near one Cult centre.",
        "why": "Your longest-running series sells class variety: five films, 23 ads, 53 versions, live up to 73 days, all to the app link with no centre or price; the workout-picker teaser alone runs as 13 ads. Your centre ads use three other films, silent sale cards, image cards and eight centre cards cut from one presenter script.",
        "evidence_ads": ["1644316817619217", "1411563457759054", "1736977457415163", "1539942324830414"],
        "format": "Captioned teaser, one member moving through that centre's formats, phone, vertical",
        "length": "30 seconds",
        "language": "Hinglish voice, English captions as in the current teaser",
        "openings": [
            "The hardest part at Cult [centre name]? Picking today's workout.",
            "Aaj kya karein: [format 1], [format 2] ya [format 3]?",
            "Roz wahi machine? Yahan roz naya format.",
        ],
        "beats": [
            {"t": "0-3 s", "beat": "Hook", "note": "The teaser's own caption, with the centre's name, over its signboard."},
            {"t": "3-10 s", "beat": "Problem", "note": "One line on the same routine every day."},
            {"t": "10-20 s", "beat": "Mechanism", "note": "Three formats from this centre's timetable, about three seconds each."},
            {"t": "20-25 s", "beat": "Proof", "note": "This centre's class list on the app screen."},
            {"t": "25-28 s", "beat": "Offer", "note": "Two free group workouts on the Cult app."},
            {"t": "28-30 s", "beat": "Call to action", "note": "Get offer, we call you; centre name on the card."},
        ],
        "script": [
            {"t": "0-3 s", "voice": "Cult [centre name] mein sabse mushkil kaam? Aaj ka workout chunna.", "screen": "Caption: \"The hardest part at Cult [centre name]... picking today's workout\"; signboard in frame."},
            {"t": "3-10 s", "voice": "Pehle gym mein roz wahi machine, wahi reps. Teesre hafte bore.", "screen": "One shot of a lone treadmill."},
            {"t": "10-20 s", "voice": "Yahan aaj [format 1], kal [format 2], parson [format 3].", "screen": "Captions name each format as it plays; only formats on this centre's timetable."},
            {"t": "20-25 s", "voice": "Sab app pe dikhta hai, class book karo aur aa jao.", "screen": "App screen showing Cult [centre name] and its classes."},
            {"t": "25-28 s", "voice": "Pehle do group workouts free.", "screen": "Text: \"2 free group workouts on the Cult app\"."},
            {"t": "28-30 s", "voice": "Get offer dabao, team call karegi.", "screen": "End card: Cult [centre name], Get offer."},
        ],
        "on_screen": "Show only formats that this centre's timetable lists that week; the app screen names the same centre as the caption.",
        "end_card": "Cult [centre name], \"2 free group workouts\", Get offer; a price only as the city's pack page gives it, with pack length.",
    },
    {
        "title": "Founder-to-camera scripts: what \"starting at\" means in your city",
        "label": "Recommendation: no sampled ad of either brand puts a declared founder on screen, so this is untested in this sample.",
        "persona": "A price-checker who saw ₹1,099 in one ad and a different figure in another and now distrusts both.",
        "why": "Your Year End card shows ELITE from ₹1,162*, ₹1,185, ₹1,377 or ₹1,691 and PRO from ₹670 to ₹979, with no city; the ELITE figures are 24-month packs divided by 24 on 13 December. Days earlier a Power Up card said ₹1,727 for Mumbai. No ad says which pack.",
        "evidence_ads": ["1044012265425475", "1147900271456268", "1874618030422952", "1869852760873210", "3599698933522387", "1563410295600247"],
        "format": "Founder to camera, one take, lower-third with name and role",
        "length": "40 seconds",
        "language": "Hinglish",
        "openings": [
            "Main [founder name], cult.fit. Aapne humare ads mein alag alag price dekhe honge.",
            "₹1,162 ya ₹1,691? Seedha batata hoon.",
            "\"Starting at\" ka matlab kya hai? 40 second.",
        ],
        "beats": [
            {"t": "0-3 s", "beat": "Hook", "note": "Name, role, the price question."},
            {"t": "3-12 s", "beat": "Problem", "note": "Prices differ by city and by pack length; say so."},
            {"t": "12-24 s", "beat": "Mechanism", "note": "Packs of 1, 3, 6, 12 and 24 months; \"starting at\" is the longest pack, a month."},
            {"t": "24-32 s", "beat": "Proof", "note": "The pack page for one city on screen."},
            {"t": "32-37 s", "beat": "Offer", "note": "Two free group workouts first."},
            {"t": "37-40 s", "beat": "Call to action", "note": "Check your city's price on the app."},
        ],
        "script": [
            {"t": "0-3 s", "voice": "Main [founder name], cult.fit. Aapne humare ads mein alag alag price dekhe honge.", "screen": "Lower-third: [founder name], [role], cult.fit."},
            {"t": "3-12 s", "voice": "Wajah simple hai: har sheher ka price alag hai, aur pack kitne mahine ka hai, us pe bhi.", "screen": "Caption: \"Price = city + pack length\"."},
            {"t": "12-24 s", "voice": "Pack 1, 3, 6, 12 aur 24 mahine ke hote hain. Ad mein jo \"starting at\" likha hai, woh [pack length] pack ka ek mahine ka hissa hai.", "screen": "Five tiles: 1 / 3 / 6 / 12 / 24 months; one highlighted."},
            {"t": "24-32 s", "voice": "Yeh dekho, [city] ka pack page. Yahi price app pe bhi milega.", "screen": "The city's pack page as on the day of the edit."},
            {"t": "32-37 s", "voice": "Aur decide karne se pehle, do group workouts free.", "screen": "Text: \"2 free group workouts on the Cult app\"."},
            {"t": "37-40 s", "voice": "Apne sheher ka price app pe dekho, phir join karo.", "screen": "End card: logo, \"Your city's price on the app\"."},
        ],
        "on_screen": "The founder must be named in the ad itself; the page counts a founder only where the ad says so. Every price read out must be on the pack page shown.",
        "end_card": "Name and role, logo, \"from [city price]/month on a [pack length] pack\", \"2 free group workouts\".",
    },
]


# ---------------------------------------------------------------- scripts: Fitelo
TYPICAL = "In 4 weeks, a typical Fitelo user can expect to lose 2-3 Kgs. Individual results may vary."
SCALE_LINE = "This content promotes Fitelo's products. Individual results may vary."
B_SCRIPTS = [
    {
        "title": "Scale opener tests: one script, two first lines, one price on every card",
        "persona": "Already weighs themselves at home, has a New Year weight goal, and compares a ₹1,000 smart scale with a basic one.",
        "why": "The smart scale carries 37 of your 175 ads; 16 videos of 9 December share one script and five pairs change only the first line. But from 3 to 11 December the price is ₹949 on 20 ads, ₹999 on 7 and ₹960 on 2, one calling ₹960 \"80% off\" over an Amazon screen that shows 72%.",
        "evidence_ads": ["1199449746370711", "1895033751734344", "1725020489349987", "1203942995544297", "1342611761292873", "1629588565635672", "1890494279049372", "1139379422429614", "1516675790385071", "2381802932575655"],
        "format": "Presenter to camera holding the scale, then app screens, phone, vertical; the current set and wardrobe",
        "length": "40 seconds",
        "language": "Hinglish",
        "openings": [
            "5000 ka smart scale ab sirf [scale price] mein.",
            "Want to lose weight before New Year?",
            "Sirf weight track karne ke liye weighing scale use kar rahe ho, to ye smart scale dekho.",
        ],
        "beats": [
            {"t": "0-3 s", "beat": "Hook", "note": "Cut A opens on the price line, cut B on the question; everything after 3 s is the same file."},
            {"t": "3-12 s", "beat": "Problem", "note": "A plain scale shows one number; it does not say whether fat or muscle moved."},
            {"t": "12-24 s", "beat": "Mechanism", "note": "The readings the ads already name: body fat percentage, visceral fat, muscle mass, BMI; app with step counter and AI food logger."},
            {"t": "24-32 s", "beat": "Proof", "note": "Step on, the reading arrives in the app; the free 1:1 consultation from the ad text."},
            {"t": "32-37 s", "beat": "Offer", "note": "One price and one old price, the same as the store page that day, with the sale's end date."},
            {"t": "37-40 s", "beat": "Call to action", "note": "Shop now; warranty only as the store page states it."},
        ],
        "script": [
            {"t": "0-3 s", "voice": "Cut A: 5000 ka smart scale ab sirf [scale price] mein. Cut B: Want to lose weight before New Year?", "screen": "Cut A: struck [old price] and [scale price]. Cut B: caption of the question. Foot line: \"" + SCALE_LINE + "\""},
            {"t": "3-12 s", "voice": "Normal weighing scale sirf weight batata hai. Kitna fat gaya, kitna muscle, woh nahi.", "screen": "She sets down a plain scale; caption \"Weight is just one number\"."},
            {"t": "12-24 s", "voice": "Fitelo smart scale body fat percentage, visceral fat, muscle mass aur BMI jaise [metric count] body parameters track karta hai, aur app mein step counter aur AI food logger bhi.", "screen": "App screens showing those four readings; the count matches the store page."},
            {"t": "24-32 s", "voice": "Bas scale pe chadho, reading seedha app mein. Saath mein ek free 1:1 expert consultation.", "screen": "Foot on the scale, reading arrives on the phone; text \"Free 1:1 consultation\"."},
            {"t": "32-37 s", "voice": "Abhi [scale price], pehle [old price]. Sale [end date] tak.", "screen": "Text: \"[scale price] (was [old price])\" / \"Sale ends [end date]\" / \"[warranty, as the store page states it]\"."},
            {"t": "37-40 s", "voice": "Shop now dabao.", "screen": "End card: Fitelo Smart Scale, Shop now."},
        ],
        "on_screen": "Only the first 3 seconds differ between cut A and cut B; same headline, same ad text, same day, same price. One sale name on card, voice and ad text. Call it \"version 2.0\" or give a metric count only as the store page and box do; a percentage off only if the price on the card gives it, and no other listing's discount on screen.",
        "end_card": "Fitelo Smart Scale, [scale price] (was [old price]), \"Sale ends [end date]\", [warranty, as the store page states it], Shop now.",
        "measure": ["Hold to 3 seconds for cut A against cut B (the only difference)", "Hold to 15 seconds and store visits per 1,000 impressions, by cut",
                    "Orders on the store page within 7 days, by cut", "Comments asking the price or the warranty, a sign the card left a doubt"],
    },
    {
        "title": "Dietitian-led Body Map Review explainers: what the review looks at, and what happens on the call",
        "persona": "Has tried two or three diets, lost and regained, and does not know why the weight stopped moving.",
        "why": "The ₹199 Body Map Review is 30 of your 175 ads, 21 ideas, live up to 58 days. The images say 50+ factors and, on 11 December, a 30-minute 1:1 review; the site says 100+ parameters and a 2-minute test. A 62-second white-coat talk and an 85-second costume skit reach the price only at the end. Your dietitian videos sell ₹60 a day.",
        "evidence_ads": ["2193363178212994", "1635294828221300", "3087798818278235", "1664895198719786", "1666542261852259", "944394641687812", "1174228541777322"],
        "format": "Dietitian to camera, phone, vertical, with the review's own screens",
        "length": "40 seconds",
        "language": "Hinglish voice, English captions as on the Body Map images",
        "openings": [
            "Teen diet try kiye, weight wahi ka wahi? Pehle blocker dhoondo.",
            "Agli diet se pehle, apni body samjho.",
            "Main [dietitian name], Fitelo dietitian. Yeh hai Body Map Review.",
        ],
        "beats": [
            {"t": "0-3 s", "beat": "Hook", "note": "The images' own question, said aloud: what is blocking your weight loss?"},
            {"t": "3-12 s", "beat": "Problem", "note": "Diet after diet, and nobody asked why the weight stopped."},
            {"t": "12-24 s", "beat": "Mechanism", "note": "What the review asks and reads, as the landing page lists it; no figure the page does not give."},
            {"t": "24-32 s", "beat": "Proof", "note": "The dietitian call that follows: what to change first, what to leave alone."},
            {"t": "32-37 s", "beat": "Offer", "note": "One price, the same as image, ad text and landing page, with a real end date."},
            {"t": "37-40 s", "beat": "Call to action", "note": "Book now; no kilos promised in this direction."},
        ],
        "script": [
            {"t": "0-3 s", "voice": "Teen diet try kiye, weight wahi ka wahi? Pehle blocker dhoondo.", "screen": "Caption: \"What's your weight-loss blocker?\""},
            {"t": "3-12 s", "voice": "Main [dietitian name], Fitelo mein dietitian. Har nayi diet ke saath koi yeh nahi poochta ki weight ruka kyun.", "screen": "Lower-third: [dietitian name], dietitian, Fitelo."},
            {"t": "12-24 s", "voice": "Body Map Review mein aap apni neend, khana, routine aur health ke sawaalon ke jawab dete ho. Hum [parameter count] cheezein dekhte hain.", "screen": "The review's own screens; caption \"[parameter count, as the landing page states it]\"."},
            {"t": "24-32 s", "voice": "Phir [call length] ki call pe main batati hoon ki aapke case mein pehle kya badalna hai, aur kya waisa hi rehne dena hai.", "screen": "Video call, names blurred; caption \"[call length] call: what to change first\"."},
            {"t": "32-37 s", "voice": "Body Map Review [review price] mein, [end date] tak.", "screen": "Text: \"Body Map Review [review price]\" / \"till [end date]\"."},
            {"t": "37-40 s", "voice": "Book now dabao, apna slot chuno.", "screen": "End card: Book now."},
        ],
        "on_screen": "One name for the product (Body Map Review or Consultation, as the landing page uses it), one parameter count (the images say 50+, the site 100+), one call length (an image says 30 minutes, the site a 2-minute test) and one price; no kilos, days or hormone claims in this direction.",
        "end_card": "\"Find your weight-loss blocker\", Body Map Review [review price] till [end date], Book now. A slot count only if it is true that day.",
    },
    {
        "title": "Scene scripts: a family dinner where the plan changes the timing, not the food",
        "persona": "The person who cooks for a family and will not cook a separate diet meal.",
        "why": "Cult.fit runs scene or story in 47 of its 145 videos across 12 ideas, among them a mother trying her first group class. Your 9 of 128 all started in December: a guarantee skit, a gym question and answer, two women on hair fall, an aunty skit, on 8 December a costume skit that sells the ₹199 review, and on 9 December two women on a balcony explaining a weight plateau.",
        "evidence_ads": ["1428286499400835", "1529622859191185", "4769930746562039", "2354967378622548", "1713856883423551", "1664895198719786", "2377383802801054"],
        "format": "Scene, phone, vertical, a kitchen and dining table, no talking to camera",
        "length": "40 seconds",
        "language": "Hinglish",
        "openings": [
            "Mummy, aapki diet ke liye alag sabzi banegi kya?",
            "Diet pe ho? Toh roti kyun kha rahi ho?",
            "Ek hi khana, poore ghar ke liye.",
        ],
        "beats": [
            {"t": "0-3 s", "beat": "Hook", "note": "A family member's question at the stove."},
            {"t": "3-12 s", "beat": "Problem", "note": "Past diets meant separate food; it never lasted."},
            {"t": "12-24 s", "beat": "Mechanism", "note": "Dietitian call on speaker: same food, timing and portions change."},
            {"t": "24-32 s", "beat": "Proof", "note": "The app's weekly plan on the phone; the smart scale reading next morning."},
            {"t": "32-37 s", "beat": "Offer", "note": "The live offer, one figure."},
            {"t": "37-40 s", "beat": "Call to action", "note": "Book your consultation; typical line."},
        ],
        "script": [
            {"t": "0-3 s", "voice": "Beti: Mummy, aapki diet ke liye alag sabzi banegi kya?", "screen": "Kitchen, two pans on the stove."},
            {"t": "3-12 s", "voice": "Mummy: Pehle har diet mein alag khana banta tha. Do hafte chala, phir band.", "screen": "Caption: \"Har baar alag khana. Har baar band.\""},
            {"t": "12-24 s", "voice": "Dietitian (on speaker): Roti aur chawal rehne dijiye. Bas dinner thoda jaldi, aur portion yeh rakhiye.", "screen": "Phone on speaker; caption \"Roti and rice stay. Timing and portions change.\""},
            {"t": "24-32 s", "voice": "Mummy: Plan har hafte app pe update hota hai.", "screen": "App weekly plan; next morning a scale reading on the phone, no figure invented: [her own reading]."},
            {"t": "32-37 s", "voice": "VO: Fitelo, [live offer, one figure], [condition].", "screen": "Text: \"[live offer]\"."},
            {"t": "37-40 s", "voice": "VO: Consultation book karo.", "screen": "End card, Book now, typical-result line at the foot."},
        ],
        "on_screen": "No before and after figure in this direction; it sells the method. If a reading is shown it is the actor's real one or left out.",
        "end_card": "\"Ghar ka khana, aapka plan\", [live offer] with its condition, Book now, typical-result line.",
    },
    {
        "title": "Member stories, two openers: one shoot, one kilo figure, the typical line to the end",
        "persona": "Has seen Fitelo's ads for a long time and not trusted them; tried diets and the gym and stopped; eats at home.",
        "why": "Customer stories ending on one prize or cashback card carry 35 of your 175 ads, 16 ideas, 57 versions. One Mumbai shoot runs under two openers and, as the readings hear it, says 15 kg in 6 months in one and 26 kg in 4 months in the other; two December stories open on not trusting your ads.",
        "evidence_ads": ["2327304661176046", "1837072045088979", "1681827516731559", "2691180654658830", "4723519161196734", "1766138788026622"],
        "format": "Member to camera at home, phone, vertical, captions on; cut A opens on the member, cut B on the presenter's question; presenter only for the last 5 seconds",
        "length": "40 seconds",
        "language": "Hinglish",
        "openings": [
            "Cut A: Online plans pe mujhe bilkul bhi trust nahi tha.",
            "Cut B: [Timeframe] mein kya ho sakta hai? Inse suniye.",
            "Main [member name], [town] se. [Kilos] kilo kam hue, [timeframe] mein.",
        ],
        "beats": [
            {"t": "0-3 s", "beat": "Hook", "note": "Cut A: the member's own doubt. Cut B: the presenter's question, with the same timeframe the member gives later. Everything after 3 s is one file."},
            {"t": "3-12 s", "beat": "Problem", "note": "What failed before, in the member's words."},
            {"t": "12-24 s", "beat": "Mechanism", "note": "BodyMap test, a dietitian call, a plan on home food."},
            {"t": "24-32 s", "beat": "Proof", "note": "One kilo figure with its start weight and dates, said once, the same in caption and voice."},
            {"t": "32-37 s", "beat": "Offer", "note": "The live offer, one figure, with its condition."},
            {"t": "37-40 s", "beat": "Call to action", "note": "Book your consultation; typical line still on screen."},
        ],
        "script": [
            {"t": "0-3 s", "voice": "Cut A: Online plans pe mujhe bilkul bhi trust nahi tha. Cut B: Presenter: [Timeframe] mein kya ho sakta hai? Inse suniye.", "screen": "Cut A: member, caption of the line. Cut B: presenter, caption of the question. Foot line in both: \"" + TYPICAL + "\""},
            {"t": "3-12 s", "voice": "Main [member name], [town] se. Pehle gym join kiya, phir diet chart. Har baar teesre hafte tak chhod deta tha.", "screen": "Caption: \"[member name], [town]\"; old photo, dated [month, year]."},
            {"t": "12-24 s", "voice": "Fitelo pe pehle BodyMap test kiya, phir dietitian se baat hui. Plan ghar ke khane pe bana: roti, chawal, sab raha, bas timing aur portion badle.", "screen": "Captions: \"BodyMap test\" / \"Dietitian call\" / \"Home food, timing and portions\"."},
            {"t": "24-32 s", "voice": "[Start weight] se [end weight], [timeframe] mein. Har hafte weight check hota tha aur plan badalta tha.", "screen": "Caption: \"[start weight] to [end weight] kg, [start date] to [end date]\"; her or his dated photos."},
            {"t": "32-37 s", "voice": "Presenter: Abhi [live offer, one figure], [condition].", "screen": "Text: \"[live offer]\" / \"[condition, e.g. first 100 customers, till date]\"."},
            {"t": "37-40 s", "voice": "Presenter: Consultation book karo.", "screen": "End card: Book now. Typical line still at the foot."},
        ],
        "on_screen": "One kilo figure with its start weight and timeframe, identical in both cuts and in caption, voice and ad text (the two Mumbai cuts give 15 kg in 6 months and 26 kg in 4 months; the 9 December nursing cut captions 26 kg while the voice gives 87 to 60 kg). The presenter's question uses the member's own timeframe, not a bigger one. The typical-result line never leaves the screen.",
        "end_card": "\"[live offer]\" with its condition, Book now, and \"" + TYPICAL + "\"",
        "measure": ["Hold to 3 seconds for cut A against cut B (the only difference)", "Hold to 15 seconds and bookings per 1,000 impressions, by cut",
                    "Booked consultation to paid plan within 14 days, by cut", "Comments asking \"kitne din mein\" or whether the story is real, by cut"],
    },
    {
        "title": "Town-led re-cuts: one member story per town, the town in the first frame",
        "persona": "A viewer in a smaller city who doubts a national app knows food like theirs.",
        "why": "Cult.fit re-sends three films with the place in the text: 11 of its 174 ads across 7 places, and names more centres on its sale cards, tour, image cards and eight Delhi-region centre cards. Your stories already caption towns (Bareilly, Indore, Delhi, Hyderabad, Mumbai, Guntur, Vadodara), but almost every story runs once, under shared ad text.",
        "evidence_ads": ["2404800830259411", "4606351752947622", "2190284715234477", "1669494814565492", "1134654099604572", "1154104250725270"],
        "format": "Member to camera with a town caption, three cuts of one shoot, vertical",
        "length": "35 seconds",
        "language": "Hinglish",
        "openings": [
            "[Town] se [member name]. Yahan ka khana, yahin ka plan.",
            "[Town] mein rehkar weight loss? Haan.",
            "[State] ki thali, Fitelo ka plan.",
        ],
        "beats": [
            {"t": "0-3 s", "beat": "Hook", "note": "Town name first, spoken and captioned."},
            {"t": "3-12 s", "beat": "Problem", "note": "Diet charts that ignore local food."},
            {"t": "12-22 s", "beat": "Mechanism", "note": "Plan built on the food she already cooks; dietitian call."},
            {"t": "22-28 s", "beat": "Proof", "note": "Her result, own figure and timeframe, typical line on screen."},
            {"t": "28-32 s", "beat": "Offer", "note": "The live offer, one figure."},
            {"t": "32-35 s", "beat": "Call to action", "note": "Book now; ad text names the town too."},
        ],
        "script": [
            {"t": "0-3 s", "voice": "[Town] se [member name]. Yahan ka khana, yahin ka plan.", "screen": "Caption: \"[member name], [town]\"."},
            {"t": "3-12 s", "voice": "Diet chart mein oats aur salad. Humare ghar mein yeh kaun banata hai?", "screen": "A generic chart crossed out."},
            {"t": "12-22 s", "voice": "Fitelo ke dietitian ne mera roz ka khana dekha, aur usi mein plan banaya.", "screen": "Her own kitchen and dishes."},
            {"t": "22-28 s", "voice": "[Kilos] kilo kam hue, [timeframe] mein.", "screen": "Caption with the same figure; typical-result line at the foot."},
            {"t": "28-32 s", "voice": "Presenter: [live offer, one figure], [condition].", "screen": "Text: \"[live offer]\"."},
            {"t": "32-35 s", "voice": "Presenter: Book karo.", "screen": "End card, Book now, typical line."},
        ],
        "on_screen": "Send each cut only to the state of its town and put the town in the ad text as well; shoot the member's own kitchen.",
        "end_card": "\"[town] ki thali, aapka plan\", [live offer], Book now, typical-result line.",
    },
    {
        "title": "Founder-to-camera scripts: what a typical member can lose by New Year",
        "label": "Recommendation: no sampled ad of either brand puts a declared founder on screen (three December videos label a dietitian \"Founding member\", which is not a founder), so this is untested in this sample.",
        "persona": "A sceptic who has seen \"Lose up to 5 kg by New Year\", \"up to 10 kgs before New Year\" and \"25 kg in 90 days\" and wants to know what is realistic.",
        "why": "Seven ads of 8 to 11 December end on \"Lose up to 5 kg by New Year\" from ₹1800 a month, one straight after a student's 7.4 kg in 25 days; on 11 December a presenter promises up to 10 kg before New Year or your money back; eleven ads say 25 or 26 kg in 90 days and three say about 15 kg in 3 months. Your small print says 2-3 kg in 4 weeks, your site about half a kilo a week.",
        "evidence_ads": ["1533852281974871", "2685987351863777", "1699502211561725", "4769930746562039", "1094818710232952", "1469878795317774", "5070494383177886", "1166338922940451"],
        "format": "Founder to camera, one take, lower-third with name and role",
        "length": "40 seconds",
        "language": "Hinglish",
        "openings": [
            "Main [founder name], Fitelo. New Year tak kitna weight kam ho sakta hai? Seedha batata hoon.",
            "Ek typical member 4 hafte mein 2 se 3 kilo kam karta hai. Yahi sach hai.",
            "25 kilo 90 din mein? Woh ek member ki kahani hai. Aapke liye kya realistic hai, suniye.",
        ],
        "beats": [
            {"t": "0-3 s", "beat": "Hook", "note": "Name, role, the New Year question."},
            {"t": "3-12 s", "beat": "Problem", "note": "Big numbers are individual stories, not what to expect."},
            {"t": "12-22 s", "beat": "Mechanism", "note": "BodyMap, the dietitian, weekly changes; the site's pace line."},
            {"t": "22-32 s", "beat": "Proof", "note": "What the plan includes and what it costs, as the site and the plan page state it."},
            {"t": "32-37 s", "beat": "Offer", "note": "First consultation, as the site words it."},
            {"t": "37-40 s", "beat": "Call to action", "note": "Book; the typical line on screen."},
        ],
        "script": [
            {"t": "0-3 s", "voice": "Main [founder name], Fitelo. New Year tak kitna weight kam ho sakta hai? Seedha batata hoon.", "screen": "Lower-third: [founder name], [role], Fitelo."},
            {"t": "3-12 s", "voice": "Ads mein aapne bade numbers dekhe honge. Woh kuch members ki apni kahaniyan hain. Ek typical member 4 hafte mein 2 se 3 kilo kam karta hai.", "screen": "Caption: \"" + TYPICAL + "\""},
            {"t": "12-22 s", "voice": "Pehle BodyMap test, phir dietitian aapke khane pe plan banata hai, aur har hafte badalta hai. Pehle do hafte thoda tez, phir lagbhag aadha kilo har hafte.", "screen": "Captions: BodyMap / Dietitian / Weekly changes; \"estimate for a typical member\"."},
            {"t": "22-32 s", "voice": "Plan [plan price] se shuru hota hai, [plan length] ke liye. Kya shamil hai, sab screen pe hai.", "screen": "Text: \"[plan price] for [plan length]\" / what the plan includes, as the plan page lists it."},
            {"t": "32-37 s", "voice": "Pehli consultation pe plan samjho, phir decide karo.", "screen": "Text: \"First consultation: [as the site words it]\"."},
            {"t": "37-40 s", "voice": "Consultation book karo.", "screen": "End card, Book now, typical-result line."},
        ],
        "on_screen": "The founder must be named in the ad itself; the page counts a founder only where the ad says so. No promise for a date unless the small print on the same frame supports it.",
        "end_card": "Name and role, logo, \"Typical: 2-3 kg in 4 weeks. Individual results may vary.\", [plan price] for [plan length], Book now.",
    },
]
for s in A_SCRIPTS:
    s.setdefault("compliance", COMPLIANCE_CULT)
    s.setdefault("measure", MEASURE_CULT)
A_SCRIPTS[1]["measure"] = ["Hold to 3 seconds for each first event, two cuts of one episode sent the same day"] + MEASURE_CULT[1:]
for s in B_SCRIPTS:
    s.setdefault("compliance", COMPLIANCE_FITELO)
    s.setdefault("measure", MEASURE_FITELO)

SER_A_CITY = "series:A:One film, a new centre and price each time"
SER_A_FORMATS = "series:A:Many formats, never bored"
SER_B_STORY = "series:B:Customer story, same cashback end card"
SER_B_MAP = "series:B:Body Map Review at ₹199"
SER_B_SCRIPT = "series:B:One scale script, many presenters"
SER_B_SCALE = "series:B:Smart scale at ₹949, ₹960 or ₹999"

persp = {
    "A": {
        "verdict": "No product is shared. Fitelo puts a person to camera in 89 of its 128 videos; you, 17 of 145. Your edge: scene or story, 47 of 145 videos.",
        "plan": {
            "focus": {"title": "Name real members of each centre, on camera.",
                      "why": "Fitelo hands 35 of its 175 ads, 16 ideas, to customer stories ending on one offer card, its highest-scoring series. Your first-person films name nobody, and none of your 92 December ads names a member.",
                      "basis": SER_B_STORY, "evidence": "strong", "effort": "Medium",
                      "first_test": "Two members of one centre, 40 seconds each, Hinglish: why they joined and what they do there, named and filmed in that centre.",
                      "script": 1},
            "start": [
                {"title": "Re-send the many-formats films by centre.",
                 "why": "Five films, 23 ads, 53 versions, live up to 73 days, all to the app link with no centre or price. Your centre ads use three other films, sale cards, image cards and centre cards.",
                 "basis": SER_A_FORMATS, "evidence": "strong", "effort": "Low",
                 "first_test": "Re-send the 13-ad workout-picker film under two centres' names with the lead form, beside its app-link version.",
                 "script": 5},
                {"title": "Test two first lines on one film.",
                 "why": "Fitelo's 16 scale videos of 9 December share one script, and five pairs change only the first line. Your break-up gag already repeats one line over new events, in 10 ads.",
                 "basis": SER_B_SCRIPT, "evidence": "strong", "effort": "Low",
                 "first_test": "Two cuts of the break-up gag, one opening on \"Break-up hua hai?\", one on \"Shaadi fix hua hai?\", same centre, same day.",
                 "script": 2},
                {"title": "Answer Fitelo's ₹199 review with cult Transform.",
                 "why": "Fitelo's ₹199 Body Map Review runs as 30 of its 175 ads, 21 ideas, now also as a 62-second white-coat talk and a costume skit. cult Transform, your weight-loss coaching, is in none of your 174.",
                 "basis": SER_B_MAP, "evidence": "strong", "effort": "Medium",
                 "first_test": "A Transform coach answers \"why is my weight stuck?\" to camera, 40 seconds, price as [your Transform price].",
                 "script": 4},
            ],
            "stop": [
                {"title": "Say the pack and city for every price.",
                 "why": "Your Year End card shows ELITE from ₹1,162* to ₹1,691 with no city; each is a 24-month pack divided by 24 on 13 December. Days earlier a Power Up card said ₹1,727 for Mumbai.",
                 "basis": "ads:1044012265425475,1869852760873210,1147900271456268,1874618030422952,1563410295600247",
                 "effort": "Low",
                 "first_test": "Add \"24-month pack, [city]\" under the price on the eight ELITE Year End cards first, and say what the asterisk means.",
                 "script": 6},
                {"title": "Quote franchise returns as your page does.",
                 "why": "Eleven franchise cards print a 20-30% or \"up to 30%\" return, one \"Assured Passive Income\", one a payback in 36-42 months*; the page they link to says an average 25% and no payback.",
                 "basis": "ads:1804295587293081,2526243634532307,1964582681653490,1197525526106648,1882017099599138,1917414492437807,2051209195570679,1110726211999954,1758301602616688,1698889618306462,1732170405152112",
                 "effort": "Low",
                 "first_test": "Reprint the cards with the page's \"Avg. 25%\" and \"1.8 - 3Cr\"; drop \"Assured\" and the payback line until their terms sit beside them."},
            ],
        },
        "workhorse_read": "You spread 174 ads over 45 ideas (one a September ad known only from its ad text). Your highest-scoring series is the silent Power Up Sale card, 34 ads on 8 to 12 December with 8 image statics, then the Year End Sale card, 30 ads on 12 December, with prices that change by city while the card names none, and five films selling class variety, 23 ads and 53 versions. A headline ranking a place first for fitness comes fourth, 13 ads: the eight Delhi centre cards that share it are, on their frames, one presenter script and one set of gym footage cut three ways, so they count as a series of their own (8 ads, 8 named centres). The Power Up dumbbell card is your highest-scoring idea (12 ads). Fitelo spreads 175 ads over 116 ideas but hands 35 to customer stories that end on one offer card (its highest-scoring series), 37 to one smart scale and 30 to a ₹199 Body Map Review.",
        "now_read": "124 of your 174 started in the 30 days to 13 December: 10 on 16 and 17 November (9 Fitstart sale cards), 22 on 26 November (11 on four older films; 11 on new videos: eight Delhi centre cards cut from one presenter script, a free-swim headline over a pool film that ends on \"Buy now\", a free-class card and a Pune yoga voiceover) and 92 on 8 to 12 December: 58 silent video sale cards under four sale names (30 of them Year End cards on 12 December, PRO from ₹670 to ₹979), 29 image ads (11 franchise cards for investors, 8 Power Up images, 2 renewal cards), a 9 December \"small wins\" brand pair, your first link with campaign tags (a reach-and-frequency buy) and your only ads placed on Audience Network, and 3 other videos. The 24 newest came from a view of the ads the Library shows least. Your 174 are about 13% of the 1,356 or so live ads your Library page listed. Fitelo started 125 of its 175 in that window, 78 on 6 to 11 December, 27 of those selling the scale at ₹949, ₹999 or ₹960.",
        "india_read": [
            "Language: your videos speak Hinglish in 28 of 145 and English in 117 (67 of those are silent sale cards, and one is known from its ad text only); all 29 of your image ads are in English; Fitelo's videos are Hinglish in 110 of 128 and English or silent in 18, and all 47 of its image ads are in English.",
            "Timing: you launched 28 ads in September (19 on 25 September), 12 on 4 November, four days before Diwali (8 November), the Fitstart sale on 16 and 17 November, 22 ads on 26 November and 92 ads on 8 to 12 December, 30 of them Year End Sale cards on 12 December, 20 days before 1 January; Fitelo launched 37 of 175 in October, 22 in November and 108 in December (40 on 9 December, 23 days before 1 January), seven of them ending on a \"Lose up to 5 kg by New Year\" card.",
            "Destination: 79 of your 174 ads open a lead form on Facebook (\"we'll call you\"; 11 of December's say \"Request A Callback\"), 84 go to the Cult app or its store page (eight centre cards among them say \"we'll call you\" over a Download button and end on \"Best Offer\" with no figure) and your 11 franchise cards to business.cult.fit; 168 of Fitelo's 175 go to its own web pages (37 to its scale store) and 7, all selling the Body Map Review, open a WhatsApp chat.",
        ],
        "scripts": A_SCRIPTS,
    },
    "B": {
        "verdict": "No product is shared. Cult.fit runs scene or story in 47 of its 145 videos; you, 9 of 128. Your edge: person to camera, 89 of your 128 videos.",
        "plan": {
            "focus": {"title": "Test two openers on one customer story.",
                      "why": "Stories ending on one prize or cashback card carry 35 of your 175 ads, your highest-scoring series. Your nursing officer story already runs under two openers: a presenter's question and her own 26 kg line.",
                      "basis": SER_B_STORY, "evidence": "strong", "effort": "Low",
                      "first_test": "Cut one member shoot twice: the member's doubt against the presenter's question, one kilo figure and card in both; keep the higher 3-second hold.",
                      "script": 4},
            "start": [
                {"title": "Test the scale openers at one price.",
                 "why": "The scale carries 37 of your 175 ads. Sixteen videos of 9 December share one script and five pairs change only the first line, yet from 3 to 11 December it sold at ₹949, ₹999 and ₹960.",
                 "basis": SER_B_SCALE, "evidence": "strong", "effort": "Low",
                 "first_test": "Run the four pairs that share a headline at one price for 14 days; keep the first line with the higher 3-second hold.",
                 "script": 1},
                {"title": "Tell one story as a scene, as Cult.fit does.",
                 "why": "Cult.fit runs scene or story in 47 of its 145 videos across 12 ideas, among them a gym tour and a mother's first group class. You run 9 of 128, all started in December.",
                 "basis": "row:V2", "evidence": "strong", "effort": "Medium",
                 "first_test": "A 40-second kitchen scene: a family dinner, roti stays, the dietitian's call changes the timing; typical line on screen.",
                 "script": 3},
                {"title": "Open each story on the customer's town.",
                 "why": "Cult.fit re-sends three films with the place in the text: 11 of its 174 ads across 7 places. Your stories caption towns such as Bareilly, Indore and Guntur, nearly all in a single ad.",
                 "basis": SER_A_CITY, "evidence": "strong", "effort": "Low",
                 "first_test": "Three cuts of one story, each opening \"[town] se [member name]\", each sent to that town's state.",
                 "script": 5},
            ],
            "stop": [
                {"title": "One scale price and discount in every ad.",
                 "why": "From 3 to 11 December scale ads said ₹949 (20 ads), ₹999 (7) and ₹960 (2); one calls ₹960 \"80% off\" while its own Amazon screen shows 72%. 24 add a \"2-Year Warranty\" no page read carries.",
                 "basis": "ads:1516675790385071,1139379422429614,2381802932575655,1491370569593067,2216206239012426,1890494279049372,2425973574607027",
                 "effort": "Low",
                 "first_test": "Put every live scale ad on the store page's price and the percentage it gives; link the warranty terms in the ad text.",
                 "script": 1},
                {"title": "Match money-back and kilo claims to your terms.",
                 "why": "A presenter fanning cash says \"if you don't lose weight, don't pay\", 100% money back, no terms; six more ads say it. Your terms say \"No Refunds\". Stories run 15 kg in 3 months over \"2-3 Kgs\".",
                 "basis": "ads:1699502211561725,1510461357674245,1688368072797079,1848289789851160,2354967378622548,974833855460047,2027444694598004,1166338922940451",
                 "effort": "Low",
                 "first_test": "Pause the seven money-back ads until the terms carry the offer; put each kilo figure's dates on screen beside the typical line.",
                 "script": 6},
            ],
        },
        "workhorse_read": "You spread 175 ads over 116 ideas, the three highest-scoring carrying 14 (8%), but lean on sets: customer stories ending on one prize or cashback card on 35 ads across 16 ideas, the smart scale on 37 across 29 (16 of them one script), and a ₹199 Body Map Review on 30 across 21. Cult.fit spreads 174 ads over 45 ideas; its highest-scoring series is a silent sale card drawn once per pass (Power Up, 34 ads with 8 image statics), then the Year End card (30 ads on 12 December), five films selling class variety (23) and a place-first headline (13); it re-sends three films by place, 11 ads in 7 places, and one presenter script to eight Delhi centres.",
        "now_read": "125 of your 175 started in the 30 days to 13 December: 17 in November, 30 on 1 to 3 December and 78 on 6 to 11 December (27 sell the scale at ₹949, ₹999 or ₹960; on 11 December a presenter promises 100% money back with no terms and two stories open on not trusting your ads). Cult.fit's 174 are about 13% of the 1,356 or so live ads its Library page listed on 13 December; 124 started in the same window, 67 of them silent sale cards under five sale names (Fitstart in November; Power Up, Price Drop, Goal Rush and Year End on 8 to 12 December), 11 franchise cards for investors and, on 26 November, eight Delhi-region centre cards.",
        "india_read": [
            "Language: your videos are Hinglish in 110 of 128 and English or silent in 18, and all 47 of your image ads are in English; Cult.fit's videos speak Hinglish in 28 of 145 and English in 117 (67 of those are silent sale cards), and all 29 of its image ads are in English.",
            "Timing: you launched 37 of 175 in October (9 on 16 October), 22 in November, among them a bride card dated 15 to 21 November and a wedding-plan film (18 November), and 108 in December (40 on 9 December, 23 days before 1 January), seven of them ending on a \"Lose up to 5 kg by New Year\" card and one promising up to 10 kg before New Year; Cult.fit launched 28 in September, 12 on 4 November, four days before Diwali (8 November), its Fitstart sale on 16 and 17 November, 22 ads on 26 November and 92 ads on 8 to 12 December, 58 of them video sale cards under four sale names (30 Year End cards on 12 December), 8 Power Up images and 11 franchise cards.",
            "Destination: 168 of your 175 ads go to your own web pages, 37 of them to the scale store and the rest to coaching or the review, and 7, all selling the Body Map Review, open a WhatsApp chat; 79 of Cult.fit's 174 open a lead form on Facebook (\"we'll call you\"), 84 go to its app or app store page and 11 franchise cards to its franchise site.",
        ],
        "scripts": B_SCRIPTS,
    },
    "extras": {
        "source": "Read from each brand's ads by hand (research/<brand>/concepts.md: Cult.fit's 174 ads, Fitelo's 175) and from each brand's own website on 20 and 25 Nov 2026 and again on 11 to 13 Dec 2026 (Cult.fit's offers page, its 24-month ELITE pack pages, which rose ₹860 between 25 November and 12 December and fell back by ₹860 on 13 December, unchanged at a later read that day, its franchise page and the eight Delhi-region centre pages; its PLAY and PRO pages and the December centres' pages could not be read, so the December PLAY and PRO prices and those centres are unchecked; Fitelo's home page, plans and terms, the home page and terms again on 13 December; its scale store, where the ₹960 ad lands, and its landing pages were refused by this session's proxy, so the ₹960 price could not be checked) (research/<brand>/site.md). Video scripts are the write-ups' timed Roman-script readings; silent films show none; one Cult.fit ad is known from its ad text only (a September ad whose video was never captured); 13 ads on 12 videos first seen 13 December have no video file, so their stills and scripts come from the stills and transcript left by the puller, checked against the captions; they, 61 December Cult.fit video ads (28 videos) and 4 Fitelo ads (2 videos) have no timing, so all of these are left out of the pacing figures; names printed beside a face are blurred or shown as [name].",
        "products_note": "No shared product: gym and sports passes priced by city (and, on 11 image ads, a gym franchise sold to investors) against remote weight-loss coaching, a ₹199 review and a smart scale.",
        "map_note": "These two sell different things, a gym and sports pass against remote diet coaching and a device, so this map compares each whole sample, not one product. The like-for-like is the buyer's job, get fit or lose weight: see What is comparable below. Cult.fit's 29 image ads all come from one view on 12 December, 20 of them multi-card ads with only the first card captured, and 11 sell a gym franchise to investors, not a pass, so its image rows (Proof most of all) describe one week, not its image advertising. 117 of Fitelo's 175 ads came from its seven newest views (four in the relevance order: its all-ads view, a search for \"your\" and searches for \"and\" and \"for\" among video ads; three in the default order: searches for \"the\" and \"and\", and \"and\" among video ads), so its sample leans to its latest work. Cult.fit's side is thinner than its count looks: its 174 are about 13% of the 1,356 or so live ads its Library page listed on 13 December, its newest 114 came from three views in the relevance order and one sorted by fewest impressions, and one of its 145 video ads has no row because its video was never captured (a September ad). The first-30 line below uses Fitelo's 19 November view, in the default order.",
        "comparable": {
            "title": "What is comparable",
            "lede": "Different products, the same buyer. These are the parts of the two brands' ads that can be set side by side.",
            "rows": [
                {"label": "Offer mechanics",
                 "A": {"text": "A monthly price \"starting at\", by place and pass: ELITE ₹1,099 to ₹1,727, PLAY ₹1,104 or ₹1,145, PRO ₹625 to ₹979; 67 are silent sale cards from five sales in four weeks; 8 Power Up images print ₹625 to ₹1,249 with no unit or pass and a free month; 2 renewal cards offer members ₹1,250 or ₹750 off; two free group workouts on 8, a free gym trial headline on 3, \"Try Swimming for FREE\" on 1 (its film ends on \"Buy now\"), \"BOOK A FREE CLASS NOW\" on 1 and free sessions in Pune said only in the voice of 1, none with a limit. No price card names its pack. The September app-link ads and the 24 ads first seen 13 December show no price; eight centre cards end on \"Best Offer\" with no figure.",
                       "ads": ["1044012265425475", "1563410295600247", "1684943180036763", "1166462825742087", "3599698933522387", "1127893670241018", "1175615474878658", "1529622859191185", "1129988176106848", "2964778107212428", "1143121995193400", "29334490719526262"]},
                 "B": {"text": "The scale at ₹949, ₹960 or ₹999 on 36 of its 37 ads (one image shows no price), a ₹199 Body Map Review on 30, cashback or a prize on 49 (10X, 100% or up to ₹5 lakh), plans from ₹60 a day or ₹1800 a month on 27, up to 30% off on 7, \"100% money back\" on 7; 18 show no offer.",
                       "ads": ["1165653799294332", "2605110029938293", "1912200749756133", "1174228541777322", "1711017009950319", "2354967378622548"]}},
                {"label": "Proof",
                 "A": {"text": "The venue: a voice tours a clean gym with coaches and classes on 9 ads, and a December tour walks an empty new centre with no person (1 ad). First-person films name nobody: a trek montage captioned \"I gained muscle & lost fat\" (12 ads), a mother's first class, a confession, a Pune yoga voiceover. No rating or named member in any of the 174; eight centre cards rank their city's centre first with no source, over one unnamed presenter's script and one set of gym footage, and the franchise cards cite 700+ gyms to investors.",
                       "ads": ["1153711787290276", "1944219560276581", "1018165951266899", "1428286499400835", "1143121995193400", "29334490719526262", "1197525526106648"]},
                 "B": {"text": "Customers: 69 of 128 videos put a customer on screen, many named with a town and kilos, and a cheque collage stamped \"100 % CASHBACK OFFER\" appears in 31 ads; two December stories open on not trusting the ads; 7 of 47 image ads show a customer or a review card. One scale video cites 4.3 stars from 10,000-plus Amazon customers with no listing shown; an October video shows 4.2.",
                       "ads": ["4723519161196734", "1685798322850756", "2327304661176046", "1681827516731559", "1136777495913811", "1814364119823195", "2941541369549817"]}},
                {"label": "Results claims against small print",
                 "A": {"text": "One, with no figure: the trek montage says \"I gained muscle & lost fat\" with no kilos, dates or days (12 ads). Cult.fit's own pack pages say its workouts \"are guaranteed to show results\". To investors, franchise cards print a 20-30% return and one \"Assured Passive Income\"; the franchise page says an average 25%.",
                       "ads": ["1018165951266899", "4479660248969408", "2526243634532307", "1804295587293081"]},
                 "B": {"text": "Eleven ads say 25 or 26 kg in 90 days beside the small print \"In 4 weeks, a typical Fitelo user can expect to lose 2-3 Kgs\", 2.6 to 3.9 times that pace; December customers add 20 kg in 100 days, 15 kg in 90 days and about 15 kg in 3 months, two narrated stories 7.1 kg and 7.4 kg in 25 days, one Mumbai man 15 kg in 6 months in one cut and 26 kg in 4 months in another (as the readings hear them), and one film 9 kg and PCOD and thyroid \"reversed\" in 30 days with no small print. Images: 10 kg in 90 days, 15 kg in 120 days, 7 kg in 25 days, the line on none of 47.",
                       "ads": ["5070494383177886", "1663088048606271", "1766138788026622", "1469878795317774", "1166338922940451", "1931934337774472", "2685987351863777", "2327304661176046", "1837072045088979", "1162492456181198", "2605110029938293", "1885107459323348"]}},
                {"label": "Concentration",
                 "A": {"text": "45 ideas in 174 ads, one a September ad known only from its ad text: the Power Up dumbbell card, highest by score, carries 12 (7%), the three highest-scoring ideas 35 (20%); the Power Up and Year End cards in three passes carry 34 (20%) and 30 (17%), five films on class variety 23 (13%), a place-first headline on sale cards and the gag 13 (7%), and one presenter script cut for eight Delhi centres 8 (5%).", "ads": ["1143885071600837", "1932178124895219", "1533712601774060", "1411563457759054", "29334490719526262"]},
                 "B": {"text": "116 ideas in 175 ads: the highest-scoring carries 7 (4%), the three highest 14 (8%); but customer stories ending on one offer card carry 35 across 16 ideas, one product, the smart scale, 37 across 29 ideas (21%), and the ₹199 review 30.", "ads": ["995872249468747", "1165653799294332", "1635294828221300", "1912200749756133"]}},
                {"label": "Where the button goes",
                 "A": {"text": "79 of 174 to a lead form on Facebook with a \"Get offer\" button and \"we'll call you\" (11 December headlines say \"Request A Callback\"); 54 to the Cult app link with \"Learn more\", \"Download\", \"See details\" or \"Sign up\", eight of them centre cards whose text says \"we'll call you\" over \"Download\" and whose end card says \"Visit the centers for Best Offer\"; 30 to Google Play, among them 19 Year End cards and the 8 Power Up images; 11 franchise cards to business.cult.fit. One link carries campaign tags: the 9 December brand pair, a reach-and-frequency buy.", "ads": ["1645883207287485", "1943213433703883", "1736977457415163", "1719942523128486", "1804295587293081", "1138270535586234", "2450491432430497"]},
                 "B": {"text": "168 of 175 to Fitelo's own web pages: coaching and the ₹199 review on wellness.fitelo.co (131), the scale on fitelostore.co (37, every 9 December scale ad with \"Shop now\"); 7, all selling the Body Map Review, open a WhatsApp chat.", "ads": ["1912200749756133", "1165653799294332", "1802973824311203", "1711257340655176"]}},
                {"label": "Deadlines and age",
                 "A": {"text": "No dated deadline: \"Limited-time deal\" on 2 ads, \"Limited-time offer\" and \"Do not miss this deal\" on 2 December cards, five sales (Fitstart Days or Sale, Power Up, Price Drop, Goal Rush, Year End) with no end date, and \"Offer ends today\" on 8 Power Up images started 11 December and \"ENDS TONIGHT\" on a card started 9 December, all still listed live on 12 December. Ads started between 8 September and 12 December; seven started on 8 September had run 73 days on 20 November, the 22 of 26 November 17 days on 13 December, and the 92 December ads 1 to 4 days on their pull dates.",
                       "ads": ["4606351752947622", "1501361555267832", "1127893670241018", "1143885071600837", "1411563457759054", "1932178124895219"]},
                 "B": {"text": "\"31st October\" on 3 ads still live on 20 November; \"this week\" with no date on scale ads from 16 October to 9 December, and \"SALE ENDS THIS WEEK!\"; \"by New Year\" on 2 and \"before New Year\" on 1. Ads date from 14 July to 11 December; two scale ads had run 129 days by 20 November.",
                       "ads": ["2148142946075233", "2941541369549817", "1551864863664470", "1137074425792518", "1533852281974871", "1699502211561725", "925451983928233"]}},
            ],
        },
        "contradictions": {
            "A": [
                {"text": "Same card, many prices, no city on the card: the Power Up card shows ELITE from ₹1,099 to ₹1,727, the Year End card ELITE from ₹1,162* to ₹1,691 and PRO from ₹670 to ₹979 across four versions, and the Power Up images \"Starting\" ₹625, ₹949, ₹1,099 or ₹1,249 with no unit or pass. No price card names its pack.",
                 "ads": ["1044012265425475", "1869852760873210", "3599698933522387", "1650064600191604", "1563410295600247", "1684943180036763", "1484223417244730", "1184440607855294"]},
                {"text": "Against the site: the Year End ELITE ₹1,162*, ₹1,185, ₹1,377 and ₹1,691 are the 13 December 24-month packs divided by 24 (Bangalore and Hyderabad, Chennai and Pune, Delhi NCR, Mumbai), back at their 25 November prices; the Power Up ₹1,198*, ₹1,221 and ₹1,727 are the same packs on 12 December, ₹860 higher, so Mumbai shows ₹1,727 on one card and ₹1,691 on the next, while three Power Up texts of 9 December say \"one of our lowest-ever prices\" and a PRO card \"Lowest Price on Cultpass\". \"Starting at\" ₹1,162* sits above Ahmedabad's ₹1,062; Thane's ₹1,233* matches no pack read.",
                 "ads": ["1044012265425475", "1869852760873210", "1563410295600247", "2313800742808787", "1021904277048820", "1152570931000380", "2199437447451896"]},
                {"text": "Franchise cards against the franchise page: a 20-30% return on most cards, \"up to 30%\" and \"Assured Passive Income\" on one, \"Payback in 36-42 months*\" on another, investment from ₹1.5, 1.8 or 2.8 Cr; the page they link to says \"1.8 - 3Cr Investment\" and \"Avg. 25% Return on Investment\", with no payback period and nothing assured.",
                 "ads": ["2526243634532307", "1964582681653490", "1917414492437807", "1804295587293081", "1110726211999954"]},
                {"text": "Offers the site does not carry: five sale names in four weeks, none on any page and none with an end date (Fitstart, then Power Up, Price Drop, Goal Rush and Year End); four PRO ads say \"Power Up Sale\" over a \"YEAR END SALE\" card; the Power Up images say \"Offer ends today\" while still listed live the next day; a 26 November ad says \"Try Swimming for FREE\" over unlimited swimming, badminton and table tennis while its film shows only swimming and ends on \"Buy now\", with no limit, centre or price, and the /fitness page names none of the three sports; and a Pune yoga video offers free sessions in its voice only, over a \"Learn more\" button.",
                 "ads": ["3599698933522387", "1554864516697158", "2958662064496104", "2199437447451896", "1127893670241018", "1129988176106848", "1143121995193400"]},
                {"text": "Eight Delhi-region centre cards of 26 November, one presenter script and one set of gym footage under eight centre names, ask three ways: the text says \"Sign up today and we'll call you\", the button says \"Download\" to the app and the end card says \"Visit the centers for Best Offer\" with no figure. Each headline calls the centre its city's QTOPSPOTQ, so three Noida and three Ghaziabad centres share one claim, and no page read ranks any centre. The Indirapuram centre page prices the 24-month ELITE at ₹27,890, the Delhi NCR pack page at ₹33,050.",
                 "ads": ["1138270535586234", "29334490719526262", "1774299601367670", "29252107371107986", "1468533175224902", "2191513174778754", "2124059788316707", "1889192198934268"]},
            ],
            "B": [
                {"text": "Scale price in nine days: of the 29 scale ads started 3 to 11 December, 20 say ₹949, 7 say ₹999 and two of 11 December ₹960, each against ₹4,999 or ₹5,000 and each \"lowest price ever\", \"Biggest Price Drop Ever\" or first 100; one calls ₹960 \"80% off\" while the Amazon screen in the same video shows 72% off. The sale has three names and no end date, and the store page was refused, so ₹960 could not be checked.",
                 "ads": ["1516675790385071", "1139379422429614", "2381802932575655", "1491370569593067", "2216206239012426", "1165653799294332", "2425973574607027", "1725020489349987"]},
                {"text": "Scale claims no page read carries: 24 add a \"2-Year Warranty\", \"Advanced Dual Frequency BIA Technology\" and a consultation \"worth ₹500\"; three 11 December videos sell a \"version 2.0\" or \"7 new\" metrics that went from 18 to 25, where ads since July already said 25 and one December video says \"24 plus\" and 4.3 stars on Amazon against 4.2 in another.",
                 "ads": ["1139379422429614", "2381802932575655", "1516675790385071", "1165653799294332", "1814364119823195", "925451983928233"]},
                {"text": "Results against \"2-3 Kgs\" in 4 weeks on the same frames: two narrated stories say 7.1 kg and 7.4 kg in 25 days (about 8 kg per four weeks), customers 20 kg in 100 days, 15 kg in 90 days and about 15 kg in 3 months, eleven ads 25 or 26 kg in 90 days; one Mumbai man says 15 kg in 6 months in one cut and 26 kg in 4 months in the other (as the readings hear them); a 30-day story says 9 kg and PCOD and thyroid \"reversed completely\" with no small print and no doctor or test shown.",
                 "ads": ["1931934337774472", "2685987351863777", "2327304661176046", "1837072045088979", "1162492456181198", "1766138788026622", "1469878795317774", "1166338922940451", "5070494383177886"]},
                {"text": "Money back against the terms: on 11 December a presenter fanning rupee notes says \"if you don't lose weight, don't pay\" and 100% money back, with no condition; a skit, a voiceover and a customer in her own voice say it too. One mother's video names the offer three ways: 100% cashback in her voice (as the reading hears it), a \"10X CASHBACK OFFER\" cheque and a \"win upto ₹5,00,000\" card; a Vadodara man's does too (100% cashback in his voice, 10X in the ad text, up to 5 lakh in a voice over cheques), then ends on \"India's No. 1 Weight loss plan\", ₹60 a day, valid this week only. The terms, re-read on 13 December, say \"No Refunds\", no guarantee of results and a 40% non-refundable fee; no page read names a ranking.",
                 "ads": ["1699502211561725", "1319110903791240", "1393589586024839", "1513844857309096", "1688368072797079", "1510461357674245", "2354967378622548", "974833855460047"]},
                {"text": "Body Map Review against the site: the ₹199 images say 50+ factors, and an 11 December image adds a \"30-Min 1:1 Expert Review\"; the site says BodyMap counts 100+ parameters, the test \"takes 2 minutes\" and is included in the app, with no ₹199 on any page read.",
                 "ads": ["2193363178212994", "1635294828221300", "944394641687812"]},
            ],
        },
    },
}
OUT.write_text(json.dumps(persp, indent=1, ensure_ascii=False))
print("wrote", OUT)

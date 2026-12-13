"""Writes research/compare/atomberg-vs-qubo/perspectives.json (v4 schema: plan + scripts, shared product).

Refresh of 13 Dec 2026 on Qubo's 95 ads (write-up 2a1aa59): 5 more Qubo ads from a keyword search for "your" among all ads
in the default order (read 13 Dec; 30 shown of about 67, 25 already held), started 5 to 11 Dec: a 54 s cut of the Sunny
heater test (joins QB-c32, now 16 ads on two cuts and 30 versions, Qubo's highest-scoring idea), a fifteenth ad on the long
heater video, a "3 reasons not to buy" film for the Sunny 1200W run as 2 ads (QB-c58, joins the Don't buy lists, now 6 ads on
four products) and a Puro Max car purifier film (QB-c59; speech lost, captions only). Qubo now 95 ads on 59 ideas, 59 video
(31 videos, 3 of them unmeasured) and 36 image. Atomberg unchanged (128). What moved the plan: the 54 s cut's energy screen
reads 16.00 against 20.96 kWh (23.7% less) while its voice and ad text say 30%, and the 1200W film says 30% with no test, so
Qubo's second Stop or fix is now the saving figure (the sale-terms fix moves to the contradictions, with one day of the sale
left); "a smart-plug test with no readable figure" became false. Heater prices appear in ad text only (₹5,490 and ₹2,990),
matching the pages read 13 Dec; the 1200W page shows "Sold out" that day. The car film's "30 CADR" has no unit; its page
says 30 m³/h. The snapshot moves to 13 Dec, so the now window starts 13 Nov (Atomberg 56, one Velza ad of 12 Nov out).

Refresh of 12 Dec 2026 (evening) on Atomberg's 128 ads (write-up 2561994): 14 more Atomberg ads from a keyword search for
"your" among video ads in the default order (read 12 Dec; 30 shown of about 149, 16 already held): 12 new videos in 11
ideas (AT-c80 to c90) and a second ad on a technician film (AT-c11, now 3 ads). Atomberg now 128 ads on 90 ideas, 89 video
(79 videos) and 39 image. What moved the plan: a second lock film (AT-c85, a Hinglish skit with a box-headed character,
28 Oct), so "your only lock film", "no lock ad is a sketch" and "no lock ad has a character" became false; the lock map's
Scene or story row is now Even (3 against 3). New facts folded in: Malayalam is new (2 films), and the machine could not
read the speech of a Tamil, a Telugu, two Malayalam films and part of a Hindi skit (two scripted from English captions;
AT-c88 and AT-c90 show no script); the Zenova Flex blender under mixer-grinder ad text; a white pedestal fan with a black
end card; the Bengaluru film's unspoken 300 TDS card; three Intellon warranty wordings; a ₹3629 pedestal price on a phone
screen in both cuts of one monsoon skit (site ₹3,799); one filter cutaway in three Intellon videos; site prices of 12 Dec
(Flex ₹7,399, Aris Contour ₹7,099, Renesa Prime ₹3,949, Intellon ₹18,999, ₹17,999 on 8 Dec).

Earlier refresh of 12 Dec 2026 on Atomberg's 114 ads (write-up 7dac118): 8 more Atomberg ads from a keyword search for "you" in
the default order (read 12 Dec; 23 shown, 15 already held): the exhaust fan voiceover film (AT-c78), two Zenova Fresh juice
cards (AT-c79, 4:5 and 9:16), a third copy of the statue card (AT-c59) and a second of the compliments card (AT-c58), two
more city tier-list ads (AT-c44, now 4 ads, level with the Nani review) and a second ad on the Velza gift video started
12 Nov, a month before the 7 Dec start the earlier build used for the Velza set. Atomberg now 114 ads on 79 ideas, 75
video and 39 image; the AMC cards 9; the now window 55 from 12 Nov. Site re-read 12 Dec: the Studio exhaust page says
6.8 W and "Low Noise" (silent only in customer reviews), ₹1,799 to ₹1,899; the Zenova Fresh ₹6,999; no ad states a price.

Earlier refresh of 12 Dec 2026 on Qubo's 90 ads (write-up 3cd9b5a): Atomberg 106 ads on 77 ideas, unchanged; Qubo 90 ads on 57
ideas, 54 video and 36 image. Qubo's 18 new ads came from its image-and-meme view in the relevancy order (read 12 Dec):
all one Rewards Days Sale template (11 to 14 Dec, a free gift with every order), started 11 Dec; five cards name no gift,
ten name a wireless charger or power bank, three are carousels that say charger or power bank; none shows a price, and
the site header's "above Rs 6,000" is in none. The 106 against 72 version (66b5f7b) is superseded: its Qubo counts on 72
(14 lock ads, 18 image ads, 32 in the now window), its "none of your lock ads names battery life" (the Essential sale
card's link line says 12+ months) and its second Qubo Stop or fix (now the sale's gift terms; the 4G dashcam and SD card
items stay in the contradictions, merged into one). Atomberg's third Start now answers the sale with a dated SL 1 offer
card. Usage: python3 make_persp.py <out perspectives.json>
A = Atomberg, B = Qubo. Focus product: smart door locks, still the only product both advertise (Atomberg's two SL 1 films
and lock card, 5 of 128 ads, against Qubo's lock range, 19 of 95; five of Qubo's lock ads are new sale cards). Atomberg's Intellon is a
water purifier and Qubo's purifiers clean air, so the purifiers sit in "What is comparable", with the seasonal pair (fan
savings against the heater test) and the image ads in the one Library order both share, impressions highest first.
Every figure was checked against comparison.json, research/<brand>/concepts.md, series.json or site.md
(COMPARE_RUNBOOK.md step 6; check_figures.py in this folder). Scripts use only facts from the brand's own ads or
site; anything that varies or is unknown is a [placeholder]. No founder appears in any ad of either brand.
Most new Atomberg Hinglish lines are first-pass romanisations marked [?] in the write-ups: none is quoted here
inside quotation marks; the page quotes only English captions, ad text, page captures or lines without [?].
"""
import json
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
HERE = Path(__file__).resolve().parent
COMP = json.loads((HERE / "comparison.json").read_text())


def ids(k, idea):
    return sorted(l for l, a in COMP["ads"].items() if a["brand"] == k and a["tags"].get("concept_id") == idea)


LOCK_A = ids("A", "AT-c02")                      # the parents' front door film, 2 ads
BOLT_A = ids("A", "AT-c68")                      # "5 levels of security" card, 2 ads, 5 deadbolts in the text
NOAMC_A = ["28098474333186217", "1062084809957046", "2571147786638285"]                      # AT-c57 x2 "No AMC required, even after warranty"; AT-c74 12k pincodes
SER_A_AMC = "series:A:No AMC and service cards (Intellon)"
AMC_A = next(x for x in json.loads((HERE / "series.json").read_text())["A"] if x["name"] == "No AMC and service cards (Intellon)")["ads"]
ALTHEA_IMG_A = ids("A", "AT-c64")                # red unit, link says Midnight Black and free shipping
FANCARD_A = ["1700453278334466"]                 # AT-c77, exhaust fan picture over ceiling fan copy
EXH_A = ["1246300528558883"]                     # AT-c78: super silent said, Low Noise on the page; black fan, grey end card
CHABI_A = ids("A", "AT-c85")                     # 128-ad pull: the second lock film, a Hinglish skit, no end card
MONSOON_A = ids("A", "AT-c80")                   # two cuts of one pedestal skit; phone screen ₹3629, site ₹3,799
WHITEFAN_A = ids("A", "AT-c82")                  # white fan on screen, black fan on the end card; English captions, Tamil voice
FLEX_A = ids("A", "AT-c84")                      # Zenova Flex blender shown under mixer-grinder ad text
TDS_A = ids("A", "AT-c81")                       # Bengaluru film: "Uses RO + UV when TDS > 300" on a card, never said
MALAYALAM_A = ids("A", "AT-c86")                 # Malayalam ceiling fan skit, English captions, ₹1,500 in the text
WARRANTY_A = ["1117522517412863", "2058235642240378", "2183846322173122"]   # AT-c89 spoken, AT-c83 text, AT-c90 text
CUTAWAY_A = ["1117522517412863", "2183846322173122"]                    # AT-c89, AT-c90: pay for the part, one cutaway
COMBO_B = ids("B", "QB-c34") + ids("B", "QB-c35") + ids("B", "QB-c36")
BELLCARD_B = ids("B", "QB-c38") + ids("B", "QB-c39")
TECH_A = ids("A", "AT-c11") + ids("A", "AT-c12") + ids("A", "AT-c18") + ids("A", "AT-c52")
GAG_A = ids("A", "AT-c17") + ids("A", "AT-c25")
RISHTA_A = ["1494601506115953", "1754539192680425", "2156801711636525"]                      # AT-c49, 550 W, watts a scam
SHOWROOM_A = ["2647846785717110", "1589347576554298", "3692540840911606"]                    # AT-c50, 2647... says lock detection
TDS300_A = ["1443134857996098"]                                                              # AT-c53, the only 300 TDS rule
WALL_A = ["982554518140882"]                                                                 # AT-c54, summer in voice, season in text
HEAT_B = ids("B", "QB-c32")                      # Sunny heater test, 9 ads on one video
Q450_B = ids("B", "QB-c33") + ids("B", "QB-c34")
ZEN_A = ids("A", "AT-c23") + ids("A", "AT-c24")
NANI_A = ["1486010713665550", "2227837814497192", "1838029863936128", "1513899883925813"]   # AT-c34, three openings
CHUTNEY_A = ["1164191323007732", "2489411161591082", "4724666681137937"]                    # AT-c32, page captures
ORDER_A = ["29528257043534372", "1204283752273376"]                                          # AT-c35, 550 W, order screen
DIWALI_A = ["1153564520868595", "1056682517458166", "1795840945050719"]                      # AT-c36
VELZA_CUT = ["1691521475936945", "1473547564253001", "1460767229368871"]                     # 20 seconds: c41, c40, image
ZEPHYR_CUT = ["1515037817397216", "1092527247145312"]                                       # 1 minute: c37, c38
CUST_B = ids("B", "QB-c04")                      # four customers on the lock, 620 days
CARDS_B = ids("B", "QB-c08") + ids("B", "QB-c09") + ids("B", "QB-c06") + ids("B", "QB-c07")
DONT_B = ids("B", "QB-c16") + ids("B", "QB-c21") + ids("B", "QB-c29") + ids("B", "QB-c58")
HEAT54_B = ["1105424265876410"]                  # 95-ad pull: the 54 s cut, kWh screen 16.00 against 20.96 (23.7%), says 30%
DONTHEAT_B = ids("B", "QB-c58")                  # Sunny 1200W "3 reasons not to buy", 2 ads, 30% said with no test
CAR_B = ids("B", "QB-c59")                       # Puro Max car film: "30 CADR" caption, no unit; the page 30 m³/h
HEAT_ALL_B = HEAT54_B + [l for l in HEAT_B if l not in HEAT54_B] + DONTHEAT_B
assert len(HEAT54_B + DONTHEAT_B + CAR_B) == 4 and len(HEAT_ALL_B) == 18 and HEAT54_B[0] in HEAT_B
BELL_B = ids("B", "QB-c03") + ids("B", "QB-c02")
AIG_B = ids("B", "QB-c12")
SD_B = ids("B", "QB-c41")                        # SD card film: 1,200 said, ₹995 drawn, "Up to 44% off" end card
DASH4G_B = ids("B", "QB-c42")                    # 4G dashcam: 2K in voice and text, the 4G Live page lists 1920*1080
SMART_Q450_B = ["2418312845648219"]              # the seventh smoke-demo ad: Smart Presence text to the Q450 page
Q450_SKIT_B = ids("B", "QB-c33")                 # "330 CADR" banter, both ads to Q450 pages
SALE_B = ids("B", "QB-c50") + ids("B", "QB-c54") + ids("B", "QB-c55") + ids("B", "QB-c57")   # the five lock sale cards
SALE_ALL_B = sorted((l for l, a in COMP["ads"].items() if a["brand"] == "B" and "QB-c43" <= a["tags"].get("concept_id", "") <= "QB-c57"),  # c58, c59 (13 Dec) are films
                    key=lambda l: (COMP["ads"][l]["tags"]["concept_id"], l))
SALE_ALL_B = ids("B", "QB-c43") + [l for l in SALE_ALL_B if l not in ids("B", "QB-c43")]   # the all-lines card first: "every order"
assert len(SALE_B) == 5 and len(SALE_ALL_B) == 18
DASH_NOW_B = sorted((l for l, a in COMP["ads"].items() if a["brand"] == "B" and a["product_key"] == "dashcam"
                     and a["start_date"] >= "2026-11-11" and a["medium"] == "video"), key=lambda l: COMP["ads"][l]["start_date"])
assert len(SD_B) == 1 and len(DASH4G_B) == 1 and len(Q450_SKIT_B) == 2 and len(DASH_NOW_B) == 7
for name, group, n in [("LOCK_A", LOCK_A, 2), ("TECH_A", TECH_A, 6), ("CHABI_A", CHABI_A, 1), ("MONSOON_A", MONSOON_A, 2),
                       ("WHITEFAN_A", WHITEFAN_A, 1), ("FLEX_A", FLEX_A, 2), ("TDS_A", TDS_A, 1), ("MALAYALAM_A", MALAYALAM_A, 1), ("GAG_A", GAG_A, 3),
                       ("RISHTA_A", RISHTA_A, 3), ("SHOWROOM_A", SHOWROOM_A, 3), ("HEAT_B", HEAT_B, 16), ("Q450_B", Q450_B, 3), ("NANI_A", NANI_A, 4),
                       ("CHUTNEY_A", CHUTNEY_A, 3), ("ORDER_A", ORDER_A, 2), ("DIWALI_A", DIWALI_A, 3),
                       ("CUST_B", CUST_B, 1), ("CARDS_B", CARDS_B, 8), ("DONT_B", DONT_B, 6), ("BELL_B", BELL_B, 2),
                       ("BOLT_A", BOLT_A, 2), ("AMC_A", AMC_A, 9), ("ALTHEA_IMG_A", ALTHEA_IMG_A, 2), ("COMBO_B", COMBO_B, 3), ("BELLCARD_B", BELLCARD_B, 2)]:
    assert len(group) == n and all(l in COMP["ads"] for l in group), name

# ---------------------------------------------------------------- compliance and measures
COMPLIANCE_A = [
    "Say \"6 ways to unlock\" only when all six are shown or listed: fingerprint, PIN, remote OTP, NFC card, the Atomberg Home App and the key.",
    "Data claims exactly as the SL 1 page puts them: \"Data Stored in India\", AES256 from app to cloud. No \"unhackable\", \"100% safe\" or \"no break-in\".",
    "Price and EMI as on the product page on the day of the edit (₹14,999 on 11 and 12 Dec and from ₹1,667 a month on 11 Dec, ₹1,250 on 23 Nov), with \"M.R.P. incl. of all taxes\".",
    "Bolts in the SL 1 page's words, \"5 Stainless Steel Bolt\"; not \"5 deadbolts\" or \"5 levels of security\", which no lock page says.",
    "Free installation in the page's own words on the day (\"in select pincodes\" on 23 Nov); never \"free installation everywhere\".",
    "Warranty: 2 years, as the SL 1 page states; no \"3 years\" borrowed from the kitchen range.",
    "Written consent from every family member or character actor on screen; hide house numbers, gate names and the street.",
]
COMPLIANCE_B = [
    "One warranty per model, as its product page states (Select 2 years, Nova 3 years); never \"2+ years\" or a figure the page does not show.",
    "Free installation \"in 60+ cities\" for locks, as the lock page says (70+ is the doorbell page's figure).",
    "\"Starting at\" names the model at that price (Optima, ₹7,990 on 23 Nov); a Select card shows the Select's price; \"best price\" carries the figure (Ultra Wi-Fi ₹19,990 on 11 Dec).",
    "No \"hack-proof\", \"unbreakable\" or \"India's #1\" without a test report or a source on screen.",
    "Fill the brand field before any catalogue ad goes live; no unfilled placeholder text.",
    "A free gift names the gift and its order floor as the site states it (\"above Rs 6,000\" in the 12 Dec header), with the sale's end date.",
    "A saving is the figure your own test shows on screen, with what it was tested against and for how long (your 54-second heater cut shows 16.00 against 20.96 kWh, 23.7%, under a spoken 30%).",
    "Written consent from customers and any staff shown; hide house numbers; show the maid's access as a feature, never her face without consent.",
]
MEASURE_A = [
    "Hold to 3 seconds and to 15 seconds, against the 71.5-second parents' film and the 44-second Chabi skit (your two lock films)",
    "Clicks to the SL 1 page and add-to-cart there",
    "Comments asking for the price or for fitting in a named city",
    "Installation bookings by pincode in the 14 days after",
]
MEASURE_B = [
    "Hold to 3 seconds and to 15 seconds, against the four-customer film (your oldest lock ad, 620 days)",
    "Clicks to the lock collection and the Select page, and add-to-cart",
    "Installation bookings in the 60+ fitting cities",
    "Comments that name the maid, guests or parents, a sign the persona landed",
]


def beats(rows, names):
    return [{"t": r["t"], "beat": n, "note": r.get("note", "")} for n, r in zip(names, rows)]


# ---------------------------------------------------------------- scripts: Atomberg (A)
A_SCRIPTS = []

rows = [
    {"t": "0-5 s", "voice": "Mummy ko ab chaabi dhoondhni nahi padti.",
     "screen": "Mother's finger on the SL 1 reader; the door opens. Caption: \"Bina chaabi\".", "note": "The payoff first; the lock in frame from second 1."},
    {"t": "5-12 s", "voice": "Pehle door ka purana lock tha. Bahar se kholna unke liye mushkil hota tha.",
     "screen": "The old key lock; father turning a key.", "note": "The problem your film already uses, in 7 seconds instead of 24."},
    {"t": "12-20 s", "voice": "Ab fingerprint, PIN, phone, OTP, card ya chaabi. Chhe tareeke.",
     "screen": "Six icons, one per word: Fingerprint, PIN, Remote OTP, NFC card, App, Key.", "note": "All six, so the ad text's \"6 ways\" is true on screen."},
    {"t": "20-28 s", "voice": "Koi aaye toh main office se hi access de deta hoon. Log mein dikh jaata hai kaun aaya, kaun gaya.",
     "screen": "The app's access screen, readable; caption \"Access from your phone\".", "note": "The son's job in the story."},
    {"t": "28-34 s", "voice": "Aur data India mein hi store hota hai.",
     "screen": "Caption: \"Data stored in India\".", "note": "The trust line, as the product page words it."},
    {"t": "34-40 s", "voice": "Atomberg SL 1. Parents ke ghar ke liye. Link neeche hai.",
     "screen": "End card: SL 1, 6 ways to unlock, [price], [EMI a month], free installation as the page words it.", "note": "An end card, which the current film lacks."},
]
A_SCRIPTS.append({
    "title": "Parents' front door in 40 seconds: the lock opens by second 5",
    "persona": "30 to 40, lives away from their parents, buys for the parents' home; speaks Hinglish.",
    "why": "Your parents' film runs as 2 ads and 3 versions: a son fits the SL 1 for his parents. The lock appears at 25 s of 71.5, and the film ends with no card or price, as your Chabi skit does. All 19 of Qubo's lock ads are in English, and none of your 56 ads started from 13 Nov is a lock.",
    "evidence_ads": LOCK_A,
    "format": "Family vlog, phone footage, one voiceover, vertical 9:16, captions on",
    "length": "40 seconds", "language": "Hinglish",
    "openings": ["Mummy ko ab chaabi dhoondhni nahi padti.",
                 "Papa ne pehli baar bina chaabi ke darwaza khola.",
                 "Har mahine parents ke ghar ke liye ek chhota sa upgrade."],
    "beats": beats(rows, ["Payoff hook", "Problem", "Six ways", "Phone access", "Trust", "Ask"]), "script": rows,
    "on_screen": "Lock in frame from second 1; six icons when the six ways are said; app screen readable; no house number.",
    "end_card": "Atomberg SL 1, \"6 Ways to Unlock\", [price] or [EMI a month], free installation in the page's words, atomberg.com.",
})

rows = [
    {"t": "0-3 s", "voice": "Ek darwaza, chhe tareeke. Ginte jaana.",
     "screen": "SL 1 on a door, close up. Counter \"0 of 6\".", "note": "A count the viewer follows."},
    {"t": "3-9 s", "voice": "Ek: fingerprint. Do: PIN.",
     "screen": "Finger on the reader, then a hand on the keypad; counter 2 of 6.", "note": "Hands only, no face needed."},
    {"t": "9-16 s", "voice": "Teen: NFC card. Chaar: Atomberg Home App.",
     "screen": "Card tap, then the app's unlock button; counter 4 of 6.", "note": "The two the current film never shows."},
    {"t": "16-23 s", "voice": "Paanch: remote OTP, guest ke liye. Chhe: chaabi, emergency ke liye.",
     "screen": "An OTP on a phone, typed on the keypad; the key in the cylinder; counter 6 of 6.", "note": "Ends the six; the key as backup."},
    {"t": "23-30 s", "voice": "Paanch galat PIN par lock ek minute ke liye ruk jaata hai.",
     "screen": "Caption: \"Restricted access for 1 minute after 5 false PIN attempts\".", "note": "A safety fact from the product page."},
    {"t": "30-35 s", "voice": "Atomberg SL 1. Do saal ki warranty.",
     "screen": "End card.", "note": "Warranty as the page states it."},
]
A_SCRIPTS.append({
    "title": "Six ways, one door: count them on screen, one by one",
    "persona": "First-time smart lock buyer comparing feature lists, who has seen Qubo's \"7 ways\" cards.",
    "why": "Your parents' film promises 6 ways of unlocking in its text, while the box shows five icons and the voice names four; your Chabi skit says three aloud and captions four; your lock card names bolts, not ways. Qubo says \"7 ways to unlock\" in 7 of its 19 lock ads and never lists them.",
    "evidence_ads": LOCK_A + CHABI_A + BOLT_A[:1] + ids("B", "QB-c07")[:1] + ids("B", "QB-c11"),
    "format": "Product demo, hands only, one door, macro shots, vertical, on-screen counter",
    "length": "35 seconds", "language": "Hinglish",
    "openings": ["Ek darwaza, chhe tareeke. Ginte jaana.",
                 "Chaabi sirf chhatha tareeka hai.",
                 "Is lock ko kholne ke chhe tareeke hain. Dekho."],
    "beats": beats(rows, ["Count hook", "Ways 1 and 2", "Ways 3 and 4", "Ways 5 and 6", "Safety", "End card"]), "script": rows,
    "on_screen": "A counter from 0 of 6 to 6 of 6; each way named as it is shown; the safety line in the page's own words.",
    "end_card": "Atomberg SL 1, \"6 Ways to Unlock\", \"2 Year Warranty\", [price], atomberg.com.",
})

rows = [
    {"t": "0-4 s", "voice": "Smart lock lagane se pehle ek sawaal: aapke darwaze ka data jaata kahan hai?",
     "screen": "Presenter to camera beside a door with the SL 1. Lower-third: [name], [role], Atomberg.", "note": "The doubt, as your technician films open on one."},
    {"t": "4-12 s", "voice": "Atomberg SL 1 mein data India mein store hota hai, aur app se cloud tak AES256 encryption.",
     "screen": "Captions: \"Data stored in India\" / \"AES256, app to cloud\".", "note": "The page's security lines, word for word."},
    {"t": "12-20 s", "voice": "Koi PIN guess karne ki koshish kare? Paanch galat try ke baad lock ek minute ruk jaata hai.",
     "screen": "Keypad, wrong PIN, lock-out tone; caption with the page's line.", "note": "One safety mechanism, shown."},
    {"t": "20-27 s", "voice": "Aur access aap dete ho, phone se. Log mein sab dikhta hai.",
     "screen": "App access and log screens, readable.", "note": "Control stays with the owner."},
    {"t": "27-32 s", "voice": "Battery khatam? Chaabi hamesha backup hai.",
     "screen": "Key in the cylinder.", "note": "The last worry."},
    {"t": "32-36 s", "voice": "Atomberg SL 1. Details neeche.",
     "screen": "End card.", "note": "Spoken ask."},
]
A_SCRIPTS.append({
    "title": "Where does your door's data go? A presenter answers in 36 seconds",
    "persona": "35 to 50, careful about privacy and apps, unsure a lock should be online.",
    "why": "Your technician series, 6 Intellon ads live up to 242 days, has a presenter answer one doubt to camera in four of them. Your parents' film says data stays in India in one line; no lock ad of either brand has a presenter.",
    "evidence_ads": TECH_A[:3] + LOCK_A[:1],
    "format": "Presenter to camera beside a fitted door, one set, captions, vertical",
    "length": "36 seconds", "language": "Hinglish",
    "openings": ["Smart lock lagane se pehle ek sawaal: aapke darwaze ka data jaata kahan hai?",
                 "Smart lock hack ho sakta hai? Yeh poochna bilkul theek hai.",
                 "Darwaza aapka, data bhi aapka. Dekhiye kaise."],
    "beats": beats(rows, ["Doubt", "Where data lives", "PIN safety", "Owner control", "Backup", "Ask"]), "script": rows,
    "on_screen": "Every security line as the SL 1 page words it; the presenter named with a role; no comparison with another brand.",
    "end_card": "Atomberg SL 1, \"Data Stored in India\", \"6 Ways to Unlock\", [price], atomberg.com.",
})

rows = [
    {"t": "0-4 s", "voice": "Bachchon, aaj Nani review karegi smart lock ka.",
     "screen": "The same costumed grandmother, goggles on, at a front door; the young man on his phone behind her.", "note": "Your Nani review's opening shape: character to camera, a gag behind."},
    {"t": "4-12 s", "voice": "Chaabi? Woh toh main har roz bhool jaati hoon. Isme bas ungli lagao.",
     "screen": "Her finger on the SL 1 reader; the door opens. Caption in English.", "note": "Fingerprint, shown in her hands."},
    {"t": "12-20 s", "voice": "PIN, card, phone, OTP, aur chaabi bhi. Chhe tareeke, maine gine.",
     "screen": "Six icons pop up one by one as she counts on her fingers.", "note": "All six ways, as the page lists them."},
    {"t": "20-28 s", "voice": "Mera naati office se hi darwaza khol deta hai, aur dekh leta hai kaun aaya.",
     "screen": "The young man's phone: access and log screens, readable.", "note": "Phone access and the log, the job the son does in your family film."},
    {"t": "28-35 s", "voice": "Aur data India mein rehta hai. Nani approves!",
     "screen": "Caption: \"Data stored in India\"; she gives a thumbs up.", "note": "Your headline's own close."},
    {"t": "35-40 s", "voice": "(no voice)",
     "screen": "End card: SL 1, 6 ways to unlock, [price], atomberg.com.", "note": "The same end card shape as the fan review."},
]
A_SCRIPTS.append({
    "title": "Nani approves the SL 1: your costumed reviewer, at the front door",
    "persona": "Hinglish-speaking families who stop for a character; grown children buying for parents and grandparents.",
    "why": "Your Nani review of the pedestal fan runs as 4 ads and 5 versions in three openings, all started 4 Dec; 21 of your 89 video ads put a person to camera. Your Chabi skit's lock character wears a paper box and never speaks; no lock ad of either brand has a character who talks to camera.",
    "evidence_ads": NANI_A + CHABI_A,
    "format": "Character review to camera, a living-room gag cut in, vertical, English captions",
    "length": "40 seconds", "language": "Hinglish",
    "openings": ["Bachchon, aaj Nani review karegi smart lock ka.",
                 "Chaabi? Woh toh main har roz bhool jaati hoon.",
                 "Nani ko chaabi nahi, ungli chahiye."],
    "beats": beats(rows, ["Character hook", "Fingerprint", "Six ways", "Phone access", "Trust and sign-off", "End card"]), "script": rows,
    "on_screen": "English captions as in the fan review; six icons when she counts; no claim the fan review makes about savings.",
    "end_card": "Atomberg SL 1, \"6 Ways to Unlock\", [price], atomberg.com.",
})

rows = [
    {"t": "0-6 s", "voice": "Uncle, yeh dekhiye: AutoChaabi. Chaabi khud dhoondh ke deta hai.",
     "screen": "A man holds a fake \"AutoChaabi\" box out to an older man at a gate.", "note": "The gag box, as your AutoMatka and AutoSilbatta films open."},
    {"t": "6-12 s", "voice": "Beta, chaabi dhoondhni hi kyun hai?",
     "screen": "The older man presses his finger on an SL 1; the door opens.", "note": "The turn: the real product beats the joke."},
    {"t": "12-20 s", "voice": "Fingerprint, PIN, phone, OTP, card, aur chaabi bhi. Chhe tareeke.",
     "screen": "Six icons over quick shots.", "note": "All six."},
    {"t": "20-28 s", "voice": "Beta access de deta hai phone se, aur pata chal jaata hai kaun aaya.",
     "screen": "Phone access and log.", "note": "Phone access."},
    {"t": "28-34 s", "voice": "AutoChaabi wapas le jao.",
     "screen": "The fake box goes back in a bag.", "note": "Close the gag."},
    {"t": "34-40 s", "voice": "Atomberg SL 1.",
     "screen": "End card.", "note": "Brand and product."},
]
A_SCRIPTS.append({
    "title": "AutoChaabi: a fake gadget box, then the real SL 1 at the gate",
    "persona": "Hinglish-speaking family audience who stops for a sketch; parents in their 60s and their grown children.",
    "why": "Your gag-box series runs 3 ads on two products, live up to 197 days: a fake AutoMatka box before the Intellon (two ads, one from 27 May) and a fake AutoSilbatta box before the Zenova. Your Chabi lock skit is one voice over a silent character, and no lock ad of either brand opens on a gag product.",
    "evidence_ads": GAG_A,
    "format": "Two-person sketch at a house gate, phone footage, vertical, captions",
    "length": "40 seconds", "language": "Hinglish",
    "openings": ["Uncle, yeh dekhiye: AutoChaabi. Chaabi khud dhoondh ke deta hai.",
                 "Naya gadget aaya hai, AutoChaabi!",
                 "Beta, chaabi dhoondhni hi kyun hai?"],
    "beats": beats(rows, ["Gag hook", "Turn", "Six ways", "Phone access", "Close gag", "End card"]), "script": rows,
    "on_screen": "The fake box clearly a prop (no real brand on it); six icons when the six ways are said.",
    "end_card": "Atomberg SL 1, \"6 Ways to Unlock\", [price], atomberg.com.",
})

rows = [
    {"t": "0-5 s", "voice": "Tamil cut: \"Amma ippo saaviya thedave vendaam.\" Telugu cut: \"Amma ippudu taalam chevi vetakakkarledu.\" Malayalam cut: [a native writer's line for \"Mother no longer hunts for the key.\"]",
     "screen": "Mother's finger on the reader, door opens. Caption in the same language.", "note": "The same payoff hook as direction 1."},
    {"t": "5-12 s", "voice": "[Voice of: \"The old lock was hard for her from outside.\"]",
     "screen": "Old key lock.", "note": "Problem."},
    {"t": "12-20 s", "voice": "[Voice of: \"Fingerprint, PIN, phone, OTP, card or key: six ways.\"]",
     "screen": "Six icons, labels in English with the language caption under them.", "note": "Six ways."},
    {"t": "20-28 s", "voice": "[Voice of: \"I give access from my phone and see who came in.\"]",
     "screen": "App screens.", "note": "Phone access."},
    {"t": "28-34 s", "voice": "[Voice of: \"The data stays in India.\"]",
     "screen": "Caption: \"Data stored in India\".", "note": "Trust."},
    {"t": "34-40 s", "voice": "[Voice of: \"Atomberg SL 1. Link below.\"]",
     "screen": "End card in the same language.", "note": "Ask."},
]
A_SCRIPTS.append({
    "title": "The same door in Tamil, Telugu and Malayalam, for South Indian homes",
    "persona": "Tamil, Telugu or Malayalam speaking son or daughter buying for parents in Chennai, Hyderabad or Kochi.",
    "why": "12 of your 89 video ads are in Tamil (6), Telugu (4) or Malayalam (2), all started 2 Aug to 5 Oct; two carry English captions over the voice. None of Qubo's 59 video ads is regional, and all 19 of its lock ads are English.",
    "evidence_ads": ZEN_A[:3] + WHITEFAN_A + MALAYALAM_A + ids("A", "AT-c14"),
    "format": "Direction 1's footage, three new voiceovers by native speakers, captions in each language with English captions under them, vertical",
    "length": "40 seconds", "language": "Tamil, Telugu and Malayalam (one cut each)",
    "openings": ["Tamil: Amma ippo saaviya thedave vendaam.",
                 "Telugu: Amma ippudu taalam chevi vetakakkarledu.",
                 "Tamil: Appa Amma veettu kadhava aaru vazhiyila thirakkalaam."],
    "beats": beats(rows, ["Payoff hook", "Problem", "Six ways", "Phone access", "Trust", "Ask"]), "script": rows,
    "on_screen": "Captions in the voice's language with English under them, as your Tamil pedestal film and Malayalam fan skit carry; product names and \"6 ways\" in English, as your Zenova regional ads keep the product name.",
    "end_card": "Atomberg SL 1, \"6 Ways to Unlock\", [price], free installation in the page's words, in the cut's language.",
    "label": "A recommendation: the opening lines are a non-native draft and the lines in [brackets] are for a native Tamil, Telugu or Malayalam writer to write; have all three checked before the shoot.",
})
for s in A_SCRIPTS:
    s.setdefault("compliance", COMPLIANCE_A)
    s.setdefault("measure", MEASURE_A)

# ---------------------------------------------------------------- scripts: Qubo (B)
B_SCRIPTS = []
rows = [
    {"t": "0-3 s", "voice": "Smart door lock bilkul mat khareedna.",
     "screen": "A man at a front door, holding a bunch of keys. Caption: \"Don't buy a smart lock\".", "note": "Your Don't buy opening, on the lock."},
    {"t": "3-11 s", "voice": "Reason number one: chaabi dhoondhne ka alag hi maza hai. Roz subah, bag mein, pocket mein.",
     "screen": "Keys spilling from a bag; then a finger on the Select's reader, door opens.", "note": "Fingerprint, shown under the joke."},
    {"t": "11-20 s", "voice": "Reason number two: maid subah saat baje aaye, toh aapko ghar pe rukna hi chahiye.",
     "screen": "App: timed passcode, 7 to 9 am. Caption: \"Timed access\".", "note": "The site's timed access for support staff."},
    {"t": "20-28 s", "voice": "Reason number three: kaun aaya, kaun gaya, jaanna hi kyun hai?",
     "screen": "App event log, readable.", "note": "Access logs."},
    {"t": "28-34 s", "voice": "Aur free installation 60+ cities mein? Itni aasaan life kisko chahiye?",
     "screen": "Fitter at a door; caption \"Free installation in 60+ cities\".", "note": "The site's offer, inside the sarcasm."},
    {"t": "34-40 s", "voice": "Agar yeh aapki lifestyle hai, toh smart lock mat lena. Warna, aapko pata hai kya karna hai.",
     "screen": "End card.", "note": "Your series' own close."},
]
B_SCRIPTS.append({
    "title": "\"Don't buy a smart lock\": three sarcastic reasons, in Hinglish",
    "persona": "25 to 40, rents or owns a flat in a city with domestic help, scrolls past product cards.",
    "why": "Your Don't buy lists run 6 ads on four products, live up to 154 days; the newest, for the Sunny 1200W heater, started 8 Dec. All 19 of your lock ads are English; none has a presenter. Atomberg's 3 lock films are Hinglish.",
    "evidence_ads": DONT_B + LOCK_A[:1] + CHABI_A,
    "format": "One man to camera at a door, sarcastic list, cutaways to the lock and app, vertical",
    "length": "40 seconds", "language": "Hinglish",
    "openings": ["Smart door lock bilkul mat khareedna.",
                 "Three reasons not to buy a Qubo smart lock.",
                 "Chaabi dhoondhne ka maza hi kuch aur hai, hai na?"],
    "beats": beats(rows, ["Reverse hook", "Reason 1, keys", "Reason 2, the maid", "Reason 3, the log", "Offer", "Close"]), "script": rows,
    "on_screen": "Each reason numbered on screen; the lock and app shown under every joke; the fitting cities as the lock page states them.",
    "end_card": "Qubo Smart Door Lock Select, \"7 Ways to Unlock\", [price], \"Free installation in 60+ cities\", quboworld.com.",
})

rows = [
    {"t": "0-4 s", "voice": "Main office mein hoon, aur ghar pe mehmaan aa gaye.",
     "screen": "A woman at an office desk, phone buzzing. Lower-third optional.", "note": "The working couple's moment."},
    {"t": "4-12 s", "voice": "Unko ek one-time OTP bhej diya. Bas.",
     "screen": "Phone sends a one-time code; at the door, a guest types it and walks in.", "note": "One time guest access, from the site."},
    {"t": "12-20 s", "voice": "Didi ke liye passcode sirf subah saat se nau.",
     "screen": "App: timed access 7 to 9 am.", "note": "Timed access for support staff."},
    {"t": "20-27 s", "voice": "Aur shaam ko log dekh leti hoon, kaun kab aaya.",
     "screen": "Event log, readable.", "note": "Access logs."},
    {"t": "27-33 s", "voice": "Fingerprint, passcode, card, app, remote, OTP, aur chaabi. Saat tareeke.",
     "screen": "Seven icons.", "note": "All seven, which the cards never list."},
    {"t": "33-40 s", "voice": "Qubo Smart Door Lock. Free installation, 60+ cities mein.",
     "screen": "End card.", "note": "Offer and ask."},
]
B_SCRIPTS.append({
    "title": "The office desk: a one-time OTP for guests, the maid's 7 to 9 passcode",
    "persona": "Working couple, 28 to 40, both out all day, with domestic help and visitors.",
    "why": "Atomberg's two lock films are Hinglish stories: a son gives his parents access from his phone and reads the log (2 ads, 3 versions), and a skit on hidden keys shows guest access and entry logs (1 ad). Your lock ads tell no story; your four-customer film mentions maids only in passing.",
    "evidence_ads": LOCK_A + CHABI_A + CUST_B,
    "format": "Persona story, two locations (office, front door), phone footage, vertical, captions",
    "length": "40 seconds", "language": "Hinglish",
    "openings": ["Main office mein hoon, aur ghar pe mehmaan aa gaye.",
                 "Didi aa gayi, aur main ghar pe nahi hoon. Koi baat nahi.",
                 "Chaabi ki copy banwana band."],
    "beats": beats(rows, ["Situation", "Guest OTP", "Maid's slot", "Log", "Seven ways", "Offer and ask"]), "script": rows,
    "on_screen": "Codes and log screens readable; the seven ways named as the lock page lists them; no house number.",
    "end_card": "Qubo Smart Door Lock [model], [price], \"Free installation in 60+ cities\", quboworld.com.",
})

rows = [
    {"t": "0-4 s", "voice": "\"The installation process was very easy.\"",
     "screen": "Customer 1, from the existing film. Caption in English and Hinglish.", "note": "Keep the film's own first line."},
    {"t": "4-14 s", "voice": "\"We are able to kind of provide remote access to maids.\" \"Same goes with the gardener.\"",
     "screen": "Customer 1 or 2; cut to the app.", "note": "Remote access, the strongest use."},
    {"t": "14-22 s", "voice": "\"And it has different logs, so that definitely makes it more secure.\"",
     "screen": "Customer 2; event log on a phone.", "note": "Logs."},
    {"t": "22-30 s", "voice": "\"The rose gold finish was very premium.\"",
     "screen": "Customer 3; the lock in rose gold on the door.", "note": "Design, a reason nobody else gives."},
    {"t": "30-36 s", "voice": "(no voice)",
     "screen": "Caption: \"Trusted by 1,00,000+ lock users\" / \"7 ways to unlock\".", "note": "Two site lines."},
    {"t": "36-40 s", "voice": "(no voice)",
     "screen": "End card.", "note": "Ask."},
]
B_SCRIPTS.append({
    "title": "Your four customers, cut to 40 seconds with captions",
    "persona": "Homeowner who has just renovated or is about to, and trusts other owners more than a brand.",
    "why": "Your oldest ad, live 620 days, is four customers on easy fitting, remote access for maids and gardeners, logs and a rose gold finish. It is your only lock film in which customers speak, and it runs over a minute.",
    "evidence_ads": CUST_B,
    "format": "Customer testimonials recut from existing footage, vertical, burned-in captions",
    "length": "40 seconds", "language": "English with Hinglish captions",
    "openings": ["\"The installation process was very easy.\"",
                 "\"We are able to kind of provide remote access to maids.\"",
                 "\"The rose gold finish was very premium.\""],
    "beats": beats(rows, ["Customer hook", "Remote access", "Logs", "Design", "Scale line", "End card"]), "script": rows,
    "on_screen": "Customers' own words only, as said in the film; no names unless each customer agrees in writing.",
    "end_card": "Qubo Smart Door Locks, \"Free installation in 60+ cities\", quboworld.com/smart-locks.",
})

rows = [
    {"t": "0-4 s", "voice": "Purana lock nikalo, Qubo lagao. Dekhte hain kitna time lagta hai.",
     "screen": "Fitter at a wooden door, a timer starts on screen.", "note": "Your card says \"Installed in Minutes\"; show it."},
    {"t": "4-14 s", "voice": "Pehle purana lock. Phir mortise, phir bolt.",
     "screen": "Old lock out, Select body in, bolts throw.", "note": "The fitting, in steps."},
    {"t": "14-22 s", "voice": "Fingerprint register karo, family ke sabke.",
     "screen": "Family members register fingerprints.", "note": "Set-up in the app."},
    {"t": "22-30 s", "voice": "Bas. [fitting time] mein ho gaya. Darwaze pe koi naya ched nahi.",
     "screen": "Timer stops at [fitting time]; door edge close up.", "note": "\"No damage\", which your renovation card claims, shown."},
    {"t": "30-35 s", "voice": "Trained aur authorised carpenters, free, 60+ cities mein.",
     "screen": "Caption with the lock page's line.", "note": "The offer, as the site states it."},
    {"t": "35-40 s", "voice": "Qubo Smart Door Lock. Book karo.",
     "screen": "End card.", "note": "Ask."},
]
B_SCRIPTS.append({
    "title": "Test it like the heater: one door, one fitter, a timer on screen",
    "persona": "Owner who wants a smart lock but fears drilling, damage or a long visit.",
    "why": "Your highest-scoring idea, the Sunny heater test, runs as 16 of your 95 ads and 30 versions on two cuts, started 8, 9 and 11 Dec: a presenter puts three problems to the product and tests each on camera. Two lock cards say \"Installed in Minutes\"; no lock ad of yours shows a fitting from start to end.",
    "evidence_ads": HEAT_B[:1] + CARDS_B[:4],
    "format": "Test format, as in the heater film: a presenter, one fitter at one door, a timer on screen, vertical",
    "length": "40 seconds", "language": "Hinglish",
    "openings": ["Purana lock nikalo, Qubo lagao. Dekhte hain kitna time lagta hai.",
                 "Renovation ka wait mat karo. Dekho.",
                 "Qubo claim karta hai: installed in minutes. Let's test it."],
    "beats": beats(rows, ["Timer hook", "Fitting", "Set-up", "Done, no damage", "Offer", "Ask"]), "script": rows,
    "on_screen": "A real timer, never sped up without saying so; the fitting time as filmed, in [brackets] until then.",
    "end_card": "Qubo Smart Door Lock [model], \"Free installation in 60+ cities\", [price], quboworld.com.",
})

rows = [
    {"t": "0-4 s", "voice": "Ghanti baji, aur main ghar pe nahi hoon.",
     "screen": "Phone shows a doorbell video call; a delivery person at the door.", "note": "Your doorbell skits' opening, on a working day."},
    {"t": "4-12 s", "voice": "Phone pe dekha, baat ki.",
     "screen": "Two-way talk on the Video Doorbell Pro.", "note": "See and talk."},
    {"t": "12-20 s", "voice": "Aur wahin se darwaza khol diya.",
     "screen": "Remote unlock in the app; the Select opens.", "note": "Remote unlock, which needs the doorbell or Wi-Fi gateway."},
    {"t": "20-28 s", "voice": "Parcel andar, darwaza phir se lock.",
     "screen": "Door closes and locks; log entry appears.", "note": "Close the loop."},
    {"t": "28-34 s", "voice": "Qubo Smart Entrance: dekho, baat karo, kholo. Ek app se.",
     "screen": "Caption: \"See, talk, and unlock your door from anywhere with one app\".", "note": "The site's own line."},
    {"t": "34-40 s", "voice": "Doorbell aur lock, saath mein.",
     "screen": "End card.", "note": "The bundle ask."},
]
B_SCRIPTS.append({
    "title": "See, talk, unlock: the doorbell and the lock on one phone",
    "persona": "Owner who gets deliveries and visitors while out, already looking at a video doorbell.",
    "why": "Your November doorbell pair, 2 ads started 11 Nov, shows the doorbell and, in one, a fingerprint lock beside it; your site sells them as Smart Entrance. Your Ultra lock card puts an Unlock button on a phone, but no lock ad of yours shows a remote unlock happen.",
    "evidence_ads": BELL_B,
    "format": "Persona story, phone screen and door cut together, vertical, captions",
    "length": "40 seconds", "language": "Hinglish",
    "openings": ["Ghanti baji, aur main ghar pe nahi hoon.",
                 "Darwaze pe kaun hai? Phone pe dekho.",
                 "Delivery aayi, main office mein. Koi baat nahi."],
    "beats": beats(rows, ["Ring", "See and talk", "Unlock", "Relock and log", "Brand line", "Bundle ask"]), "script": rows,
    "on_screen": "Say that remote unlock needs the Video Doorbell Pro or the Wi-Fi gateway, as the Select page states.",
    "end_card": "Qubo Smart Entrance: Video Doorbell Pro and Smart Door Lock, [bundle price], \"Free installation\", quboworld.com.",
})
for s in B_SCRIPTS:
    s.setdefault("compliance", COMPLIANCE_B)
    s.setdefault("measure", MEASURE_B)

SER_B_CARDS = "series:B:Smart lock catalogue cards"
SER_B_DONT = "series:B:Don't buy X reverse-psychology lists"
LOCK_FILL_B = [l for l in sorted(COMP["ads"]) if COMP["ads"][l]["brand"] == "B"
               and COMP["ads"][l]["product_key"] == "smart_lock" and ("{{product.brand}}" in COMP["ads"][l]["body"] or "body" in COMP["ads"][l].get("unfilled", []))]
LOCK_FILL_B = ["1795297537743787", "2040285316467019"] + [l for l in LOCK_FILL_B if l not in ("1795297537743787", "2040285316467019")]
assert len(LOCK_FILL_B) == 10, len(LOCK_FILL_B)
SAVE_A = ids("A", "AT-c03") + ids("A", "AT-c05") + ids("A", "AT-c06") + ids("A", "AT-c07") + ids("A", "AT-c08") \
    + ids("A", "AT-c09") + ids("A", "AT-c34") + ids("A", "AT-c43") + ids("A", "AT-c45") + ids("A", "AT-c54") + ids("A", "AT-c77") \
    + MONSOON_A + WHITEFAN_A + MALAYALAM_A
assert len(SAVE_A) == 20, len(SAVE_A)
INSTALL_B = ids("B", "QB-c08") + ids("B", "QB-c09") + ids("B", "QB-c10") + ids("B", "QB-c11") + ids("B", "QB-c37") + BELL_B + BELLCARD_B
assert len(INSTALL_B) == 11, len(INSTALL_B)


def meme(k):
    """The 11 Dec image-and-meme view, sorted by impressions highest first: rank -> ad id, per brand.
    The crawler records Qubo's 12 Dec image-and-meme view in the relevancy order under the same "meme" key (ranks 1 to 18
    again, for the 18 sale cards it added, all started 11 Dec and read 12 Dec); those are left out here."""
    raw = json.loads((HERE.parents[1] / ("atomberg" if k == "A" else "qubo") / "ads.json").read_text())
    return [l for r, l in sorted((a["sample_views"]["meme"], l) for l, a in raw.items() if "meme" in (a.get("sample_views") or {})
                                 and not (k == "B" and a["start_date"] == "2026-12-11" and not a.get("video_asset")))]


MEME_A, MEME_B = meme("A"), meme("B")
assert len(MEME_A) == 30 and len(MEME_B) == 18
assert [MEME_A.index(l) + 1 for l in BOLT_A] in ([19, 20], [20, 19])
CARD_TOP_B = [l for l in MEME_B[:10] if l in CARDS_B]
assert len(CARD_TOP_B) == 7

persp = {
    "A": {
        "verdict": "Smart locks: Qubo's cards are 7 of its 10 most shown image ads; yours, 2 of 30. Your edge: 3 Hinglish lock films; Qubo's 19 lock ads are English.",
        "plan": {
            "focus": {"title": "Run SL 1 cards, one claim each.",
                      "why": "Qubo's 8 lock catalogue cards, live 373 to 605 days, are 7 of its 10 image ads with the most Library impressions on 11 Dec. They lead on fingerprint, 7 ways, free fitting or warranty.",
                      "basis": SER_B_CARDS, "evidence": "strong", "effort": "Low",
                      "first_test": "Four SL 1 cards: 6 ways to unlock, data stored in India, [price] or [EMI a month], free installation in the page's words."},
            "start": [
                {"title": "Cut the parents' door film to 40 seconds.",
                 "why": "Your parents' film, 2 ads and 3 versions in Hinglish, shows the lock at 25 s of 71.5 and ends with no end card or price; your Chabi skit has none either. All 19 of Qubo's lock ads are English.",
                 "basis": "idea:A:AT-c02", "evidence": "moderate", "effort": "Low",
                 "first_test": "Recut: fingerprint unlock by second 5, phone access and the log, end card with SL 1, 6 ways and [price].",
                 "script": 1},
                {"title": "Answer lock doubts on cards, as for the Intellon.",
                 "why": "Your 9 Intellon cards on no AMC, upkeep after the warranty and service, live 77 to 263 days, are 4 of your 10 most shown image ads.",
                 "basis": SER_A_AMC, "evidence": "strong", "effort": "Low",
                 "first_test": "Three SL 1 question cards: battery dead (the key is backup), wrong PIN (1-minute lock-out after 5 tries), where data sits (India)."},
                {"title": "Answer Qubo's sale with a dated SL 1 offer card.",
                 "why": "Qubo's Rewards Days Sale is 18 image ads started 11 Dec, 5 of them locks: a free gift, an end date, no price, no order floor. None of your 39 image ads leads on an offer.",
                 "basis": "series:B:Rewards Days Sale, Winter Edition (11 to 14 Dec)", "evidence": "strong", "effort": "Low",
                 "first_test": "Two SL 1 cards with an end date: [offer] or [price] with the M.R.P. line, free installation in the page's words, terms on the card."},
            ],
            "stop": [
                {"title": "Say 5 steel bolts, as the SL 1 page does.",
                 "why": "Your 2 lock cards say 5 levels of security on the image and 5 deadbolts in the headline and text; the SL 1 title says 5 Stainless Steel Bolt, and their landing page says neither.",
                 "basis": "ads:" + ",".join(BOLT_A), "effort": "Low",
                 "first_test": "Today: one bolt line across image, headline and text, in the SL 1 title's words; send the cards to the SL 1 page."},
                {"title": "Word the Intellon warranty one way, as the site does.",
                 "why": "Two cards say No AMC required, even after warranty; three films say 2 years then pay per part, a 2-year unconditional warranty, and a no-cost warranty. The site: 2-year No Service Cost, then pay for parts.",
                 "basis": "ads:" + ",".join(NOAMC_A[:2] + WARRANTY_A), "effort": "Low",
                 "first_test": "Today: \"2-year No Service Cost warranty, then pay only for parts\" on every Intellon card and text; drop 12k pincodes or show its source."},
            ],
        },
        "workhorse_read": "By the leaning score your ₹400 saving line leads (15 pedestal and wall fan ads, up to 168 days), then your Intellon no-AMC and service cards (9 image ads, 77 to 263 days) and the technician films (6 Intellon ads, up to 242 days). Your 128 ads sit on 90 ideas, none above 4 ads (the Nani review and the city tier list have 4 each); 8 of your 12 ads live 183 days or more are image cards, and one monsoon pedestal skit runs in two cuts with different openings. Qubo leans on its lock catalogue set, 10 ads up to 605 days, inside the product you share; its second series is a four-day sale, 18 image cards started 11 Dec, 5 of them locks, and its heater test, 16 ads on two cuts started 8 to 11 Dec, is now its highest-scoring idea.",
        "now_read": "56 of your 128 started 13 Nov to 11 Dec: 19 Zenova (two Zenova Fresh juice cards and a second Flex blender ad among them), 6 Velza, 6 Intellon, 6 Zephyr, 5 Althea, 5 pedestal fan, 3 wall fan, 3 ceiling fan, 2 catalogue cards, 1 exhaust fan; 15 are image ads; no lock. Qubo's 52 from 16 Nov include 18 sale cards of 11 Dec (5 of them locks), 18 heater ads started 8 to 11 Dec, 7 dashcam videos and a car purifier film of 5 Dec.",
        "india_read": [
            "Language: video, you speak Hinglish in 59 of 89, English in 15, Tamil in 6, Telugu in 4, Malayalam in 2, Hindi in 1 (2 unclear); the machine could not read 4 of the regional films and part of the Hindi one. Qubo Hinglish in 45 of 59, English in 14 (8 of them silent with English text; the car purifier film's speech was lost, its captions Hinglish). Image: 38 of your 39 English, 1 Hinglish; all 36 of Qubo's English. Locks: your 3 films Hinglish, 2 cards English; Qubo's 19 English.",
            "Timing: your Diwali clean-up skit started 4 Dec (3 ads, 2 of them name Diwali), 26 days after Diwali (8 Nov 2026); your 8 ads of 4 to 6 Nov came 2 to 4 days before it, and your Zenova Fresh list (19 Oct) cites a festive-season upgrade; your monsoon pedestal skit started 14 Aug and your two Malayalam films 17 Sep and 5 Oct. Qubo's 10 ads of 26 Oct to 3 Nov, 8 of them purifiers, came 5 to 13 days before it; its 18 heater ads started 8 to 11 Dec and a car purifier film 5 Dec, and its 18 sale cards on 11 Dec for a sale of 11 to 14 Dec that names no festival.",
            "Destination: 127 of your 128 go to atomberg.com and 1 to Amazon.in; all 95 of Qubo's go to quboworld.com. Your parents' film lands on the SL 1 page, your Chabi skit and 2 lock cards on the smart-locks collection; 11 of Qubo's 19 land on its lock collection and 8 on a model's page.",
        ],
        "scripts": A_SCRIPTS,
    },
    "B": {
        "verdict": "Smart locks: Hinglish lock films are 3 of Atomberg's 128 ads; your 19 lock ads are all English. Your edge: lock cards, 7 of your 10 most shown image ads.",
        "plan": {
            "focus": {"title": "Run \"Don't buy a smart lock\" in Hinglish.",
                      "why": "Your Don't buy lists run 6 ads on four products, live up to 154 days; the newest, on the Sunny 1200W, started 8 Dec. All 19 of your lock ads are English, and none has a presenter.",
                      "basis": SER_B_DONT, "evidence": "strong", "effort": "Low",
                      "first_test": "One man, 40 seconds, Hinglish: three sarcastic reasons (keys, the maid's hours, who came in), then fingerprint, timed passcode, free fitting.",
                      "script": 1},
            "start": [
                {"title": "Answer Atomberg's cost cards on your locks.",
                 "why": "Atomberg's 9 Intellon cards on no AMC, upkeep after the warranty and service, live 77 to 263 days, sell owning, not buying. One of your 19 lock ads names battery life, in a link line; none names upkeep.",
                 "basis": SER_A_AMC, "evidence": "strong", "effort": "Low",
                 "first_test": "Three lock cards, one line each: battery life as the model's page states, free installation in 60+ cities, the model's warranty."},
                {"title": "Cut your four-customer film to 40 seconds.",
                 "why": "Your oldest ad, live 620 days, is four customers on easy fitting, remote access for maids and gardeners, logs and a rose gold finish; your only lock film where customers speak.",
                 "basis": "idea:B:QB-c04", "evidence": "moderate", "effort": "Low",
                 "first_test": "Three customers, 40 seconds, English with Hinglish captions, end card with 7 ways and free fitting in 60+ cities.",
                 "script": 3},
                {"title": "Test the lock on camera, like the heater.",
                 "why": "Your heater test, now your highest-scoring idea, is 16 of 95 ads in 30 versions, started 8 to 11 Dec; heater ads hold 4 of the first 11 places in your video view by impressions. No lock ad tests.",
                 "basis": "idea:B:QB-c32", "evidence": "strong", "effort": "Medium",
                 "first_test": "One fitting filmed in one take with a timer, 40 seconds, Hinglish, the fitting time as filmed.",
                 "script": 4},
            ],
            "stop": [
                {"title": "Fill the brand field; state one warranty per lock.",
                 "why": "10 of your 19 lock ads show unfilled brand text in the Library. Two cards say 3 Years Warranty, two say 2+ Years; the Select page says 2 years, the Nova 3.",
                 "basis": "ads:" + ",".join(LOCK_FILL_B), "effort": "Low",
                 "first_test": "Today: check the catalogue fills the brand, set each card's warranty to its product page, drop \"Get offer\" where none exists."},
                {"title": "Say the heater saving your own screen shows.",
                 "why": "Your 54-second heater cut shows 16.00 against 20.96 kWh, 23.7% less, while its voice and text say 30%; your 1200W film says 30% with no test. The two product pages give no figure.",
                 "basis": "ads:" + ",".join(HEAT54_B + DONTHEAT_B), "effort": "Low",
                 "first_test": "Today: \"about 24% less than a blower in our test\" in every heater text and voice, kWh screen shown, or the test behind 30%."},
            ],
        },
        "workhorse_read": "Your highest-scoring series is the lock catalogue set, 10 of 95 ads live 373 to 605 days, all made in 2025; its 8 cards were 7 of your 10 most shown image ads on 11 Dec. Next come the Rewards Days Sale, 18 image cards in 15 ideas, all started 11 Dec, then, level, the Don't buy lists (6 ads on four products, the heater the newest) and the dashcam rank line on all 11 dashcam videos. Your heater test is now your highest-scoring idea, 16 of 95 ads in 30 versions on two cuts, though no ad of it is older than 5 days. Atomberg's 128 ads sit on 90 ideas, none above 4 ads; its lock is two Hinglish films and one card.",
        "now_read": "52 of your 95 started 16 Nov to 11 Dec: 18 sale cards on 11 Dec (5 locks, 6 dashcams, 5 purifiers, a doorbell, an all-lines card), 18 heater ads (8 to 11 Dec: 16 on two cuts of the test, 2 on the 1200W Don't buy film), 7 dashcam videos (five road clips, the Pro 2K install film and the 4G service-centre film), 7 purifier ads (three combo cards, a second Q450 skit ad, two smoke-demo ads and the Puro Max car film of 5 Dec), the AI Guard explainer and the SD card bundle film; your only new lock ads are the 5 sale cards. Atomberg's 56 from 13 Nov are mostly kitchen: 19 Zenova, 6 Velza, 6 Zephyr, 5 Althea; no lock.",
        "india_read": [
            "Language: video, you speak Hinglish in 45 of 59 and English in 14 (8 of them silent with English text; the car purifier film's speech was lost, its captions Hinglish); Atomberg Hinglish in 59 of 89, English in 15, Tamil in 6, Telugu in 4, Malayalam in 2, Hindi in 1 (2 unclear). Image: all 36 of yours are English; Atomberg's 39 are 38 English and 1 Hinglish. Locks: your 19 English, Atomberg's 3 films Hinglish and 2 cards English.",
            "Timing: your 10 ads of 26 Oct to 3 Nov, 8 of them purifiers, came 5 to 13 days before Diwali (8 Nov 2026); your 18 heater ads started 8 to 11 Dec and the car purifier film 5 Dec. Atomberg started a Diwali clean-up skit on 4 Dec, 26 days after it (3 ads, 2 name Diwali). 11 of your 19 lock ads started between March and November 2025; your 18 sale cards started 11 Dec for a sale of 11 to 14 Dec that names no festival.",
            "Destination: all 95 of yours go to quboworld.com, 11 lock ads to the lock collection, 4 to the Select page, 2 to the Ultra Wi-Fi page and 2 to the Essential page; 127 of Atomberg's 128 go to atomberg.com and 1 to Amazon.in.",
        ],
        "scripts": B_SCRIPTS,
    },
    "extras": {
        "source": "Read from each brand's ads by hand (research/<brand>/concepts.md) and from each brand's website (research/<brand>/site.md: Atomberg read 8 Dec 2026, its Althea, Intellon, fan, lock, Zephyr and mixer pages again 11 Dec and its exhaust fan and Zenova Fresh pages 12 Dec, and its Zenova Flex, Aris Contour, Renesa Prime, pedestal fan, Intellon and SL 1 pages on the evening of 12 Dec; Qubo read 23 Nov 2026, its heater and Q450 pages 10 Dec, its lock, doorbell, combo, dashcam, bundle, Q450 and heater pages 11 Dec, the store and the 11 pages its sale ads land on 12 Dec, and its two heater pages and the Puro Max car purifier page 13 Dec). Atomberg's sample is 128 of about 308 live ads, Qubo's 95 of about 110; the 29 Atomberg and 5 Qubo image ads read 11 Dec came from the image-and-meme view sorted by impressions, highest first, Qubo's 12 video ads of 11 Dec from its video view sorted the same way, Qubo's 18 sale cards from its image-and-meme view in the relevancy order on 12 Dec, 7 Atomberg and 13 Qubo ads from the view sorted lowest first, Atomberg's 22 newest additions from keyword searches for \"you\" (8 ads) and \"your\" among video ads (14 ads) in the default order on 12 Dec, and Qubo's 5 newest from a keyword search for \"your\" in the default order on 13 Dec. Compare shares, not counts.",
        "contradictions": {
            "A": [
                {"text": "Lock: the 2 lock cards say 5 levels of security on the image and 5 deadbolts in the text; the SL 1 title says 5 Stainless Steel Bolt and the landing collection says neither. The parents' film promises 6 ways in its text while the voice names four; the Chabi skit says three aloud and four in captions. The site lists six.",
                 "ads": BOLT_A + LOCK_A[:1] + CHABI_A},
                {"text": "Intellon upkeep: two cards say No AMC required, even after warranty; the site says no fixed AMC, pay only for parts, about ₹4,000 once in 2 years at worst. Three films word the warranty three ways (2 years, then pay only for a failed part with 2 years on it; a 2-year unconditional warranty; a 2-year no-cost warranty, No AMC), none with terms. A review card's 12k pincodes is not on the page.",
                 "ads": NOAMC_A + WARRANTY_A},
                {"text": "Intellon rule: the Bengaluru film's card says it uses RO + UV when TDS > 300, which its voice never says (it only analyzes your water quality), and its text says it switches mode on TDS; a Telugu Intellon film says TDS alone does not decide water quality. The bucket-test film and the site's FAQ give the same 300 split.",
                 "ads": TDS_A + ids("A", "AT-c14") + TDS300_A},
                {"text": "Zenova: the rishta skit calls mixers sold on 750 to 1000 watts a scam and says 550 W; the chutney films show a page capture saying it grinds what \"a 1000W* mixer can\" and \"2+1* Year Warranty\" while their voice says 3 years. The Zenova Flex blender video, with three lids and two blend-and-carry jars, runs under mixer-grinder text on Coarse Mode and no auto-restarts, linked to the mixer collection; the Flex page lists ₹7,399.",
                 "ads": RISHTA_A[:1] + CHUTNEY_A[:1] + ORDER_A[:1] + FLEX_A[:1]},
                {"text": "Fans: ₹1,500 is every season, per year or has no period across 5 ceiling fan ads; ₹400 is a season or a summer across 15 pedestal and wall fan ads, and the pedestal page gives no ₹400. Both cuts of the monsoon skit show the pedestal fan at ₹3629 on a phone; the site says ₹3,799. One pedestal film shows a white fan and ends on a black one; the exhaust film shows a black fan, ends on a grey one and says super silent where the page says Low Noise.",
                 "ads": MONSOON_A[:1] + WHITEFAN_A + EXH_A + WALL_A + ["903369339373221", "1322308182660958"] + MALAYALAM_A},
            ],
            "B": [
                {"text": "Heater saving: the 54-second cut of the heater test shows 16.00 kWh against 20.96 kWh for a blower, 23.7% less, while its voice says approximately 30% and its text up to 30%; the blower panel reads 10 hours 29 minutes where the voice says over an hour. The 1200W Don't buy film says 30% with no test, and its text's second reason (tip-over) is not the spoken one (the bill). The heaters page says up to 30%; the two product pages give no figure. Both 1200W ads say now ₹2,990, shop now; its page showed Sold out on 13 Dec.",
                 "ads": HEAT54_B + DONTHEAT_B + HEAT_B[:1]},
                {"text": "Warranty: the lock cards say 3 Years Warranty with no asterisk in one pair of ads and 2+ Years Warranty with unstated terms in another, where the Select page says 2 years; three combo cards promise 2 years and save up to ₹3,000 with no base price, where the Q450 pages give a 1 year warranty and filter life up to 9,000 hours.",
                 "ads": ["1795297537743787", "1401638150930044", "2040285316467019", "972112558410325"] + COMBO_B},
                {"text": "All 18 sale cards promise a free gift with every order; the site header on every page they land on says above Rs 6,000. Five cards name no gift, ten name a wireless charger or power bank with no rule for which, three carousels say either; none shows a price, while the pages list Rs 6,990 to 19,990 at 33 to 56% off.",
                 "ads": SALE_ALL_B},
                {"text": "The 4G dashcam ad says 2K in its text and voice; its page lists 1920*1080 and sells it with 1 or 3 years of CloudPlay, which the ad never names. The SD card film ends on Up to 44% off; the three bundles on the page are 27, 29 and 38% off.",
                 "ads": DASH4G_B + SD_B},
                {"text": "CADR: the Q450 skit claims 330 CADR against a rival's 250, where the Q450 page lists 300 m3/h (the 330 model is the Q400); the car purifier film captions 30 CADR with no unit, where its text and page say 30 m³/h, a tenth of the Q450. A smoke-demo ad sends a Smart Presence text to the Q450 page, which does not name Smart Presence.",
                 "ads": Q450_SKIT_B + CAR_B + SMART_Q450_B},
            ],
        },
        "comparable": {
            "title": "Water purifier against air purifier, fans against heaters, and other like for like",
            "lede": "Atomberg's Intellon cleans drinking water; Qubo's purifiers clean room air. Atomberg sells summer fans, Qubo has just started winter heaters. They are different products, so neither is in the lock map above. These are the things the two samples can fairly be set side by side on.",
            "rows": [
                {"label": "Image ads with the most Library impressions (11 Dec)",
                 "A": {"text": "Its 30 most shown image ads: 14 Intellon, 5 Zenova, 4 Althea, 3 Zephyr, 2 ceiling fan, 2 lock; the 2 lock cards are 19th and 20th.",
                       "ads": MEME_A[:1] + BOLT_A + MEME_A[3:5]},
                 "B": {"text": "All 18 image ads the view listed: 11 locks, 3 purifier combos, 2 doorbells, a bundle and a camera; 8 of the first 10 are locks. The 18 sale cards came a day later, in the relevancy order.",
                       "ads": CARD_TOP_B[:4] + COMBO_B[:1]}},
                {"label": "The purifier each one sells",
                 "A": {"text": "The Intellon water purifier: 37 of 128 ads in 26 ideas, 15 of them image ads; 15 lean on service visits, AMC or the cost after the warranty, and 2 more films say pay only for the part that fails, over one filter cutaway.",
                       "ads": AMC_A[:3] + TECH_A[:2] + CUTAWAY_A},
                 "B": {"text": "Air purifiers: 22 of 95 ads in 14 ideas; the smoke demo carries 7, three combo cards promise 2 years, 3 are presenters on room size, auto mode or the Don't buy list, 5 are sale cards with a free gift, and a car purifier film (5 Dec) captions 30 CADR with no unit.",
                       "ads": ids("B", "QB-c27")[:1] + COMBO_B[:1] + ids("B", "QB-c29") + ids("B", "QB-c30") + ids("B", "QB-c31") + ids("B", "QB-c46") + CAR_B}},
                {"label": "An electricity saving",
                 "A": {"text": "20 fan ads give a rupee saving, ₹400 on 15 pedestal and wall fans and ₹1,500 on 5 ceiling fans, each a summer, a season or a year.",
                       "ads": SAVE_A},
                 "B": {"text": "18 heater ads say about 30% less electricity: 16 on two cuts of a smart-plug test against a blower, 2 on a Don't buy film with no test. The one readable screen, in the 54-second cut, gives 16.00 against 20.96 kWh, 23.7%; the heaters page says up to 30%.",
                       "ads": HEAT_ALL_B}},
                {"label": "The newest push",
                 "A": {"text": "A kitchen launch: 38 of the 56 ads started from 13 Nov sell the Zenova, the Velza, the Zephyr, the Althea juicer or unnamed kitchen cards.",
                       "ads": RISHTA_A[:1] + ids("A", "AT-c40") + ids("A", "AT-c37") + ids("A", "AT-c47")[:1] + ids("A", "AT-c27")},
                 "B": {"text": "A heater launch and a sale: 18 heater ads on three videos (two cuts of a presenter test and a Don't buy film), started 8 to 11 Dec, and 18 sale cards on 11 Dec, beside 7 dashcam videos started 16 Nov to 5 Dec and a car purifier film of 5 Dec.",
                       "ads": HEAT54_B + DONTHEAT_B[:1] + SALE_ALL_B[:2] + DASH_NOW_B[:2] + CAR_B}},
                {"label": "A price in the ad",
                 "A": {"text": "None of 128 states a price in text, voice or image; 2 Zenova films show a phone order screen at ₹7,399, 2 cuts of the pedestal skit a phone screen at ₹3629, and the Althea couple debate 15K. On 12 Dec the site lists the Zenova Flex at ₹7,399, the Aris Contour at ₹7,099, the Renesa Prime at ₹3,949, the pedestal fan at ₹3,799 and the Intellon at ₹18,999 (₹17,999 on 8 Dec); no ad for them gives one.",
                       "ads": ORDER_A + MONSOON_A + ids("A", "AT-c48") + FLEX_A[:1] + ids("A", "AT-c87") + MALAYALAM_A},
                 "B": {"text": "9 of 95 show or state one: ₹3,490 and ₹7,990 on images, INR 5990 and ₹6,490 in text, 19,900 and a 2,500 camera said aloud, and in 3 heater texts only ₹5,490 (2000W) and ₹2,990 (1200W), both as on the pages 13 Dec. Three combo cards say save up to ₹3,000 with no base price; the sale cards give none.",
                       "ads": ["1088717086222561", "1011962618598558", "1828691691913803", "1068646366168711", "1158325139855724"] + SD_B + HEAT54_B + DONTHEAT_B + COMBO_B}},
                {"label": "Free installation",
                 "A": {"text": "None of 128 ads offers free installation; the SL 1 page does.", "ads": []},
                 "B": {"text": "11 of 95 ads say free installation: 7 lock ads and 4 doorbell ads; no sale card does.",
                       "ads": INSTALL_B}},
                {"label": "Made against sent",
                 "A": {"text": "110 distinct videos and images behind 128 ads and 157 versions; nine shoots are cut into 26 videos with different openings (the newest, a monsoon skit opened on the sofa or on the balcony), six image files run as two ads each and the statue card as three.",
                       "ads": MONSOON_A + RISHTA_A[:2] + NANI_A[:2] + BOLT_A},
                 "B": {"text": "60 distinct videos and images behind 95 ads and 125 versions; the long heater video runs as 15 ads, the smoke demo as 7, the 1200W film, four lock cards and three sale cards as two ads each.",
                       "ads": HEAT_B[:2] + ids("B", "QB-c27")[:2] + CARDS_B[:2]}},
            ],
        },
    },
}
OUT.write_text(json.dumps(persp, indent=1, ensure_ascii=False))
print("wrote", OUT)

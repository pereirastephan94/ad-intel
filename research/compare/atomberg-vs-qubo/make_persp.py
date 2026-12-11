"""Writes research/compare/atomberg-vs-qubo/perspectives.json (v4 schema: plan + scripts, shared product).

Refresh of 10 Dec 2026 (commit d13f870 write-ups): Atomberg 77 ads on 54 ideas (17 more read 10 Dec: 7 from the
all-ads view sorted by impressions lowest first, 10 from the video view sorted by relevancy), Qubo 55 ads on 34 ideas
(13 more read 10 Dec from the impressions-lowest-first view: 9 Sunny heater ads on one video, the Q450 skit twice,
the Q450 combo card and a sixth smoke-demo ad). Usage: python3 make_persp.py <out perspectives.json>
A = Atomberg, B = Qubo. Focus product: smart door locks, still the only product both advertise (Atomberg's SL 1,
2 of 77 ads, against Qubo's lock range, 13 of 55; no new lock ad on either side). Atomberg's Intellon is a water
purifier and Qubo's purifiers clean air, so the purifiers sit in "What is comparable", with the new seasonal pair:
Atomberg's fan saving lines against Qubo's heater test, both electricity claims with no figures shown.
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
DONT_B = ids("B", "QB-c16") + ids("B", "QB-c21") + ids("B", "QB-c29")
BELL_B = ids("B", "QB-c03") + ids("B", "QB-c02")
AIG_B = ids("B", "QB-c12")
for name, group, n in [("LOCK_A", LOCK_A, 2), ("TECH_A", TECH_A, 5), ("GAG_A", GAG_A, 3),
                       ("RISHTA_A", RISHTA_A, 3), ("SHOWROOM_A", SHOWROOM_A, 3), ("HEAT_B", HEAT_B, 9), ("Q450_B", Q450_B, 3), ("NANI_A", NANI_A, 4),
                       ("CHUTNEY_A", CHUTNEY_A, 3), ("ORDER_A", ORDER_A, 2), ("DIWALI_A", DIWALI_A, 3),
                       ("CUST_B", CUST_B, 1), ("CARDS_B", CARDS_B, 8), ("DONT_B", DONT_B, 4), ("BELL_B", BELL_B, 2)]:
    assert len(group) == n and all(l in COMP["ads"] for l in group), name

# ---------------------------------------------------------------- compliance and measures
COMPLIANCE_A = [
    "Say \"6 ways to unlock\" only when all six are shown or listed: fingerprint, PIN, remote OTP, NFC card, the Atomberg Home App and the key.",
    "Data claims exactly as the SL 1 page puts them: \"Data Stored in India\", AES256 from app to cloud. No \"unhackable\", \"100% safe\" or \"no break-in\".",
    "Price and EMI as on the product page on the day of the edit (₹14,999 and from ₹1,667 a month on 8 Dec, ₹1,250 on 23 Nov), with \"M.R.P. incl. of all taxes\".",
    "Free installation in the page's own words on the day (\"in select pincodes\" on 23 Nov); never \"free installation everywhere\".",
    "Warranty: 2 years, as the SL 1 page states; no \"3 years\" borrowed from the kitchen range.",
    "Written consent from every family member or character actor on screen; hide house numbers, gate names and the street.",
]
COMPLIANCE_B = [
    "One warranty per model, as its product page states (Select 2 years, Nova 3 years); never \"2+ years\" or a figure the page does not show.",
    "Free installation \"in 60+ cities\" for locks, as the lock page says (70+ is the doorbell page's figure).",
    "\"Starting at\" names the model at that price (Optima, ₹7,990 on 23 Nov); a Select card shows the Select's price.",
    "No \"hack-proof\", \"unbreakable\" or \"India's #1\" without a test report or a source on screen.",
    "Fill the brand field before any catalogue ad goes live; no unfilled placeholder text.",
    "Written consent from customers and any staff shown; hide house numbers; show the maid's access as a feature, never her face without consent.",
]
MEASURE_A = [
    "Hold to 3 seconds and to 15 seconds, against the 71.5-second parents' film (your only lock idea)",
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
    "why": "Your only lock idea runs as 2 ads and 3 versions: a son fits the SL 1 for his parents. The lock appears at 25 s of 71.5, and the film ends with no card or price. All 13 of Qubo's lock ads are in English, and none of your 42 ads started from 26 Nov is a lock.",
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
    "why": "Both your lock ads promise 6 ways of unlocking in the text, while the box shows five icons and the voice names four. Qubo's lock cards say \"7 ways to unlock\" on three cards and never list them.",
    "evidence_ads": LOCK_A + ids("B", "QB-c07")[:1] + ids("B", "QB-c11"),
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
    "why": "Your technician series, 5 Intellon ads live up to 242 days, has a presenter answer one doubt to camera in three of them. Your lock film says data stays in India in one line; no lock ad of either brand puts a person to camera.",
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
    "why": "Your Nani review of the pedestal fan runs as 4 ads and 5 versions in three openings, all started 4 Dec; 18 of your 71 video ads put a person to camera. No lock ad of either brand does.",
    "evidence_ads": NANI_A,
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
    "why": "Your gag-box series runs 3 ads on two products, live up to 197 days: a fake AutoMatka box before the Intellon (two ads, one from 27 May) and a fake AutoSilbatta box before the Zenova. No lock ad of either brand is a sketch.",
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
    {"t": "0-5 s", "voice": "Tamil cut: \"Amma ippo saaviya thedave vendaam.\" Telugu cut: \"Amma ippudu taalam chevi vetakakkarledu.\"",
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
    "title": "The same door in Tamil and in Telugu, for South Indian homes",
    "persona": "Tamil or Telugu speaking son or daughter buying for parents in Chennai, Coimbatore or Hyderabad.",
    "why": "8 of your 71 video ads are Tamil or Telugu, 4 of them in your Zenova regional set; all 8 started before December, and none of Qubo's 42 video ads is regional. All 13 of Qubo's lock ads are English.",
    "evidence_ads": ZEN_A[:3] + ids("A", "AT-c05") + ids("A", "AT-c14"),
    "format": "Direction 1's footage, two new voiceovers by native speakers, captions in each language, vertical",
    "length": "40 seconds", "language": "Tamil and Telugu (one cut each)",
    "openings": ["Tamil: Amma ippo saaviya thedave vendaam.",
                 "Telugu: Amma ippudu taalam chevi vetakakkarledu.",
                 "Tamil: Appa Amma veettu kadhava aaru vazhiyila thirakkalaam."],
    "beats": beats(rows, ["Payoff hook", "Problem", "Six ways", "Phone access", "Trust", "Ask"]), "script": rows,
    "on_screen": "Captions in the voice's language; product names and \"6 ways\" in English, as your Zenova regional ads keep the product name.",
    "end_card": "Atomberg SL 1, \"6 Ways to Unlock\", [price], free installation in the page's words, in the cut's language.",
    "label": "A recommendation: the opening lines are a non-native draft and the lines in [brackets] are for a native Tamil or Telugu writer to write; have both checked before the shoot.",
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
    "why": "Your Don't buy lists run 4 ads on a camera, a dashcam and a purifier, live up to 154 days. All 13 of your lock ads are English; none puts a person to camera. Atomberg's lock film is Hinglish.",
    "evidence_ads": DONT_B + LOCK_A[:1],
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
    "why": "Atomberg's one lock idea is a Hinglish family film: a son gives his parents access from his phone and reads the log, 2 ads and 3 versions. Your lock ads tell no story; your four-customer film mentions maids only in passing.",
    "evidence_ads": LOCK_A + CUST_B,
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
    {"t": "14-22 s", "voice": "\"And it has different logs so that's definitely makes it more secure.\"",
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
    "why": "Your newest idea, the Sunny heater test, runs as 9 of your 55 ads and 21 versions, started 8 and 9 Dec: a presenter puts three problems to the product and tests each on camera. Two lock cards say \"Installed in Minutes\"; no lock ad of yours shows a fitting from start to end.",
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
    "why": "Your November doorbell pair, 2 ads started 11 Nov, shows the doorbell and, in one, a fingerprint lock beside it; your site sells them as Smart Entrance. No lock ad of yours shows a remote unlock.",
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
SAVE_A = ids("A", "AT-c03") + ids("A", "AT-c05") + ids("A", "AT-c06") + ids("A", "AT-c07") + ids("A", "AT-c08") \
    + ids("A", "AT-c09") + ids("A", "AT-c34") + ids("A", "AT-c43") + ids("A", "AT-c45") + ids("A", "AT-c54")
assert len(SAVE_A) == 15, len(SAVE_A)

persp = {
    "A": {
        "verdict": "Smart locks: Qubo's catalogue set is 10 of 55 ads, up to 605 days; yours are 2 of 77. Your edge: one Hinglish family film; Qubo's 13 are English.",
        "plan": {
            "focus": {"title": "Run SL 1 image cards, one claim each.",
                      "why": "Qubo's lock catalogue set is 10 of its 55 ads, 8 of them image cards, live 373 to 605 days. Your 6 image ads sell the Velza, the Intellon and two kitchen cards; none sells the lock.",
                      "basis": SER_B_CARDS, "evidence": "strong", "effort": "Low",
                      "first_test": "Four SL 1 cards: 6 ways to unlock, data stored in India, [price] or [EMI a month], free installation in the page's words."},
            "start": [
                {"title": "Cut the parents' door film to 40 seconds.",
                 "why": "Your only lock idea, 2 ads and 3 versions in Hinglish, shows the lock at 25 s of 71.5 and ends with no end card or price. All 13 of Qubo's lock ads are English.",
                 "basis": "idea:A:AT-c02", "evidence": "moderate", "effort": "Low",
                 "first_test": "Recut: fingerprint unlock by second 5, phone access and the log, end card with SL 1, 6 ways and [price].",
                 "script": 1},
                {"title": "Put a presenter on the lock's data and PIN safety.",
                 "why": "Your technician series, 5 Intellon ads live up to 242 days, answers one doubt about service bills in each. No lock ad of either brand puts a person to camera.",
                 "basis": "series:A:Technician and AMC trust (Intellon)", "evidence": "strong", "effort": "Low",
                 "first_test": "One presenter, 36 seconds, Hinglish: data stored in India, the lock-out after 5 wrong PINs, the key as backup.",
                 "script": 3},
                {"title": "Send your Nani reviewer to the front door.",
                 "why": "Your Nani pedestal fan review runs as 4 ads and 5 versions in three openings, all from 4 Dec; no lock ad of either brand puts a person to camera.",
                 "basis": "idea:A:AT-c34", "evidence": "moderate", "effort": "Low",
                 "first_test": "Same character and set, 40 seconds, Hinglish: fingerprint, the six ways counted on her fingers, phone access, English captions.",
                 "script": 4},
            ],
            "stop": [
                {"title": "Say one Zenova wattage line and one warranty.",
                 "why": "Your rishta skit calls mixers sold on 750 to 1000 watts a scam and says 550 W; your chutney films show a 1000W* mixer and 2+1* Year Warranty while their voice says 3 years.",
                 "basis": "ads:" + ",".join(RISHTA_A[:1] + CHUTNEY_A), "effort": "Low",
                 "first_test": "Today: drop the 1000W* capture; \"3 years with registration\" in voice, captions and ad text."},
                {"title": "Put the ad text's promises into the films.",
                 "why": "Your 6 rishta and showroom ads promise a 3-Year Warranty and jar-lock detection in the ad text; none says 3 years aloud, and the 3 rishta cuts never name lock detection.",
                 "basis": "ads:" + ",".join(RISHTA_A + SHOWROOM_A), "effort": "Low",
                 "first_test": "Add a 3-second end card to the six cuts: 550 W BLDC, jar-lock detection, 3 years with registration."},
            ],
        },
        "workhorse_read": "By the leaning score your ₹400 saving line leads (12 pedestal and wall fan ads, up to 168 days), then the technician films (5 Intellon ads, up to 242 days) and the gag-box films (3 ads, up to 197 days). Your 77 ads sit on 54 ideas, none above 4 ads; your December mixer sets (8 and 6 ads) are 1 to 4 days old. Qubo leans on its lock catalogue set, 10 ads up to 605 days, inside the product you share.",
        "now_read": "42 of your 77 started 26 Nov to 10 Dec: 15 Zenova, 6 Velza, 5 pedestal fan, 4 Intellon, 3 each Althea, Zephyr and wall fan, 2 catalogue cards, 1 exhaust fan; no lock. Qubo's 17 from 11 Nov include 9 heater ads started 8 and 9 Dec.",
        "india_read": [
            "Language: video, you speak Hinglish in 51 of 71, English in 10, Tamil in 5, Telugu in 3 (2 unclear); Qubo Hinglish in 31 of 42, English in 11. Image: your 6 and Qubo's 13 are English. Your 8 Tamil and Telugu ads all started before December. Locks: your 2 Hinglish, Qubo's 13 English.",
            "Timing: your Diwali clean-up skit started 4 Dec (3 ads, 2 of them name Diwali), 26 days after Diwali (8 Nov 2026); your 7 ads of 4 to 6 Nov came 2 to 4 days before it. Qubo's 10 ads of 26 Oct to 3 Nov, 8 of them purifiers, came 5 to 13 days before it; its heater ads started 8 and 9 Dec.",
            "Destination: 76 of your 77 go to atomberg.com (2 catalogue cards to the home page) and 1 to Amazon.in; all 55 of Qubo's go to quboworld.com. Both your lock ads land on the SL 1 page; 11 of Qubo's land on its lock collection.",
        ],
        "scripts": A_SCRIPTS,
    },
    "B": {
        "verdict": "Smart locks: Atomberg's one Hinglish family film is 2 of 77 ads; your 13 are English. Your edge: the lock catalogue set, 10 of 55, up to 605 days.",
        "plan": {
            "focus": {"title": "Run \"Don't buy a smart lock\" in Hinglish.",
                      "why": "Your Don't buy lists run 4 ads on a camera, a dashcam and a purifier, live up to 154 days. All 13 of your lock ads are English, and none puts a person to camera.",
                      "basis": SER_B_DONT, "evidence": "strong", "effort": "Low",
                      "first_test": "One man, 40 seconds, Hinglish: three sarcastic reasons (keys, the maid's hours, who came in), then fingerprint, timed passcode, free fitting.",
                      "script": 1},
            "start": [
                {"title": "Tell one household's door story, in Hinglish.",
                 "why": "Atomberg's one lock idea is a Hinglish family film: a son fits the SL 1 for his parents, gives access from his phone and reads the log; 2 ads, 3 versions.",
                 "basis": "idea:A:AT-c02", "evidence": "moderate", "effort": "Medium",
                 "first_test": "A working couple, 40 seconds, Hinglish: a one-time OTP for a guest, a 7 to 9 am passcode for the maid.",
                 "script": 2},
                {"title": "Cut your four-customer film to 40 seconds.",
                 "why": "Your oldest ad, live 620 days, is four customers on easy fitting, remote access for maids and gardeners, logs and a rose gold finish; your only lock film where customers speak.",
                 "basis": "idea:B:QB-c04", "evidence": "moderate", "effort": "Low",
                 "first_test": "Three customers, 40 seconds, English with Hinglish captions, end card with 7 ways and free fitting in 60+ cities.",
                 "script": 3},
                {"title": "Test the lock on camera, like the heater.",
                 "why": "Your Sunny heater test is 9 of your 55 ads and 21 versions on one video, started 8 and 9 Dec: a presenter names three problems and tests each on camera. No lock ad of yours tests anything.",
                 "basis": "idea:B:QB-c32", "evidence": "strong", "effort": "Medium",
                 "first_test": "One fitting filmed in one take with a timer, 40 seconds, Hinglish, the fitting time as filmed.",
                 "script": 4},
            ],
            "stop": [
                {"title": "Fill the brand field; state one warranty per lock.",
                 "why": "10 of your 13 lock ads show unfilled brand text. Two cards say 3 Years Warranty, two say 2+ Years; the Select page says 2 years, the Nova 3.",
                 "basis": "ads:" + ",".join(LOCK_FILL_B), "effort": "Low",
                 "first_test": "Today: fill the brand in the catalogue, set each card's warranty to its product page, drop \"Get offer\" where none exists."},
                {"title": "Show the heater test's figures, or drop 30%.",
                 "why": "Your 9 heater ads say Sunny used about 30% less electricity than a blower over an hour on a smart plug; no kWh figure is readable, and the ad text lists 4 features the video never says.",
                 "basis": "ads:" + ",".join(HEAT_B), "effort": "Low",
                 "first_test": "Recut 52 to 62 s with both readings on screen and the blower's model, or cut the line; match the ad text to the video."},
            ],
        },
        "workhorse_read": "Your largest series is the lock catalogue set, 10 of 55 ads live 373 to 605 days, all made in 2025. Your heater test carries the most ads of any idea in either sample, 9 of 55, but is 1 to 2 days old, so it scores below older ideas. Atomberg's 77 ads sit on 54 ideas, none above 4 ads; its lock is one family film.",
        "now_read": "17 of your 55 started from 11 Nov: 9 heater ads (8 and 9 Dec), 3 purifier ads (the Q450 skit, the combo card and a smoke-demo ad), the doorbell pair, two dashcam road clips and the AI Guard explainer. Atomberg's 42 from 26 Nov are mostly kitchen: 15 Zenova, 6 Velza, 3 Althea, 3 Zephyr; no lock.",
        "india_read": [
            "Language: video, you speak Hinglish in 31 of 42 and English in 11; Atomberg Hinglish in 51 of 71, English in 10, Tamil in 5, Telugu in 3 (2 unclear). Image: your 13 and Atomberg's 6 are English. Locks: your 13 English, Atomberg's 2 Hinglish.",
            "Timing: your 10 ads of 26 Oct to 3 Nov, 8 of them purifiers, came 5 to 13 days before Diwali (8 Nov 2026); your heater ads started 8 and 9 Dec. Atomberg started a Diwali clean-up skit on 4 Dec, 26 days after it (3 ads, 2 name Diwali). 11 of your 13 lock ads started between March and November 2025.",
            "Destination: all 55 of yours go to quboworld.com, 11 lock ads to the lock collection and 2 to the Select page; 76 of Atomberg's 77 go to atomberg.com and 1 to Amazon.in.",
        ],
        "scripts": B_SCRIPTS,
    },
    "extras": {
        "source": "Read from each brand's ads by hand (research/<brand>/concepts.md) and from each brand's website (research/<brand>/site.md: Atomberg read 8 Dec 2026 and its Althea page 10 Dec; Qubo read 23 Nov 2026 and its heater and Q450 pages 10 Dec). Atomberg's sample is 77 of about 308 live ads, Qubo's 55 of about 98; 7 Atomberg and 13 Qubo ads came from the view sorted by impressions, lowest first. Compare shares, not counts.",
        "contradictions": {
            "A": [
                {"text": "Zenova power: the rishta skit calls mixers sold on 750 to 1000 watts a scam and says 550 W, as do the showroom and order-screen films; the chutney films show a page capture saying it grinds every ingredient that \"a 1000W* mixer can\".",
                 "ads": RISHTA_A[:1] + SHOWROOM_A[:1] + ORDER_A[:1] + CHUTNEY_A[:1]},
                {"text": "Zenova warranty and jar lock: the ad text of the 6 rishta and showroom ads promises a 3-Year Warranty and jar-lock detection; no cut says 3 years, and only the 3 showroom cuts name lock detection. The chutney films' page capture reads \"2+1* Year Warranty\"; the site gives the third year on registration.",
                 "ads": RISHTA_A + SHOWROOM_A + CHUTNEY_A[:1]},
                {"text": "Intellon and TDS: one presenter says it skips RO below 300 TDS, a figure no other ad gives; one ad text says it adapts \"based on your water's TDS\", as the site does; a Telugu presenter says TDS alone does not decide water quality.",
                 "ads": TDS300_A + ["1687402423176618", "1393478602160610"]},
                {"text": "Fan savings: ₹1,500 is every season, per year or has no period across 3 ceiling fan ads; ₹400 is a season or a summer, up to or flat, across 12 pedestal and wall fan ads (the oldest wall fan ad says summer aloud and season in its text). The site gives ₹400 to 1100 a summer for wall fans and no ₹400 for the pedestal fan.",
                 "ads": WALL_A + ["903369339373221", "1322308182660958", "1324690546431376", "1090290693943316"]},
                {"text": "Auto cut-off: 20 seconds on the Velza (image, a presenter and a reviewer who says it cuts off after 20 seconds) and 1 minute on the Zephyr; the site says the Velza resets if no mode is chosen in 20 s and the Zephyr stops after 1 minute running.",
                 "ads": VELZA_CUT + ZEPHYR_CUT},
            ],
            "B": [
                {"text": "The lock cards say 3 Years Warranty with no asterisk in one pair of ads and 2+ Years Warranty with starred free installation and unstated terms in another; the Select page says 2 years.",
                 "ads": ["1795297537743787", "1401638150930044", "2040285316467019", "972112558410325"]},
                {"text": "The heater test says Sunny used about 30% less electricity than a blower over an hour on a smart plug, with no readable kWh figure; the heater page gives no saving figure. The ad text lists a 70° swing, 4 heating modes, a 12-hour timer and tip-over protection, which the video never says.",
                 "ads": HEAT_B[:1]},
                {"text": "Q450 capacity: the skit's ad text says 330 CADR for the same 10,000 budget; the combo card's link calls the Q450 compact and for small rooms; the two Q450 pages they link to say 300 m3/h CADR.",
                 "ads": Q450_B},
                {"text": "The combo card promises \"Breathe Easy for 2 Years\" and \"Save up to ₹3,000\" with no base price, no end date and no word on whether 2 years is filter life or warranty; the Q450 page gives a 1 year warranty.",
                 "ads": ids("B", "QB-c34")},
                {"text": "AI Guard is said to be built in free while the app frame reads AI Guard Pro Current Plan with an Upgrade button; the cameras page says the features need an active AI Guard plan.",
                 "ads": AIG_B[:1]},
            ],
        },
        "comparable": {
            "title": "Water purifier against air purifier, fans against heaters, and other like for like",
            "lede": "Atomberg's Intellon cleans drinking water; Qubo's purifiers clean room air. Atomberg sells summer fans, Qubo has just started winter heaters. They are different products, so neither is in the lock map above. These are the things the two samples can fairly be set side by side on.",
            "rows": [
                {"label": "The purifier each one sells",
                 "A": {"text": "The Intellon water purifier: 16 of 77 ads across 13 ideas; 5 are a person to camera, 3 of them on service visits and bills.",
                       "ads": TECH_A[:3] + ids("A", "AT-c13") + TDS300_A},
                 "B": {"text": "Air purifiers: 13 of 55 ads across 7 ideas; the smoke demo carries 6, and 3 are presenters on room size, auto mode or the Don't buy list.",
                       "ads": ids("B", "QB-c27")[:1] + ids("B", "QB-c29") + ids("B", "QB-c30") + ids("B", "QB-c31")}},
                {"label": "An electricity saving",
                 "A": {"text": "15 fan ads give a rupee saving, ₹400 on 12 pedestal and wall fans and ₹1,500 on 3 ceiling fans, each a summer, a season or a year.",
                       "ads": SAVE_A},
                 "B": {"text": "9 heater ads say about 30% less electricity than a blower, from a smart-plug test shown on a phone with no readable figure.",
                       "ads": HEAT_B}},
                {"label": "The newest push",
                 "A": {"text": "A kitchen launch: 29 of the 42 ads started 26 Nov to 10 Dec sell the Zenova, the Velza, the Zephyr, the new Althea juicer or unnamed kitchen cards.",
                       "ads": RISHTA_A[:1] + ids("A", "AT-c40") + ids("A", "AT-c37") + ids("A", "AT-c47")[:1] + ids("A", "AT-c27")},
                 "B": {"text": "A heater launch: 9 ads on one presenter test video, started 8 and 9 Dec, after a purifier push of 7 ads from 16 Oct.",
                       "ads": HEAT_B[:2] + ids("B", "QB-c27")[:2]}},
                {"label": "A price in the ad",
                 "A": {"text": "None of 77 states a price in text or voice, and none of the 17 read on 10 Dec shows one; 2 show a phone order screen at ₹7,399. The Althea couple debate 15K; the site lists it at ₹14,999.",
                       "ads": ORDER_A + ids("A", "AT-c48")},
                 "B": {"text": "5 of 55 show or state one: ₹3,490 and ₹7,990 on images, INR 5990 and ₹6,490 in text, 19,900 said aloud. The combo card says save up to ₹3,000 with no base price.",
                       "ads": ["1088717086222561", "1011962618598558", "1828691691913803", "1068646366168711", "1158325139855724"] + ids("B", "QB-c34")}},
                {"label": "Free installation",
                 "A": {"text": "None of 77 ads offers free installation; the SL 1 page does.", "ads": []},
                 "B": {"text": "8 of 55 ads say free installation: six lock ads and two doorbell ads.",
                       "ads": ids("B", "QB-c08") + ids("B", "QB-c09") + ids("B", "QB-c10") + ids("B", "QB-c11") + BELL_B}},
                {"label": "Made against sent",
                 "A": {"text": "72 distinct videos and images behind 77 ads and 92 versions; eight shoots are cut into 24 videos with different openings, and two older videos each run as a second ad.",
                       "ads": RISHTA_A[:2] + NANI_A[:2] + GAG_A[:2]},
                 "B": {"text": "34 distinct videos and images behind 55 ads and 80 versions; the heater video runs as 9 ads, the smoke demo as 6 and four lock cards as two ads each.",
                       "ads": HEAT_B[:2] + ids("B", "QB-c27")[:2] + CARDS_B[:2]}},
            ],
        },
    },
}
OUT.write_text(json.dumps(persp, indent=1, ensure_ascii=False))
print("wrote", OUT)

"""Writes research/compare/stable-money-vs-wint-wealth/perspectives.json (v4 schema: plan, scripts, extras).
Rebuild of 12 Dec 2026 on Stable Money 92 ads (60 ideas; 29 image ads read 12 Dec from its image-and-meme view in the
default order: 16 card, 8 FD, 5 RD, no bonds) against Wint Wealth 60 (29 ideas; 30 ads started 9 to 11 Dec and read 12 Dec). Every figure here was checked against comparison.json, the two concepts.md files, the breakdowns or
site.md (check_figures.py re-checks them). Inherited sentences were re-read against the 60-ad sample: Wint Wealth's
"Focus" of the 11 Dec page (a second presenter for its Rs 10,000 script) is what it did on 9 Dec, so its plan moved on.
92-ad pass: every sentence about Stable Money's image ads, ideas, products and rate labels was re-read. The bonds map
is unchanged (none of the 29 new ads sells bonds); the card is now Stable Money's largest product (33 of 92), which
Wint Wealth does not sell, so it is named as not comparable rather than set against bonds.
13 Dec, 100-ad pass: 8 Stable Money films (SM-c61 to c68, 6 FD and 2 RD, started 13 Oct to 27 Nov) read 13 Dec from its
all-ads view sorted by lowest impressions. None sells bonds, so the bonds map, both verdicts and both Focus items stand
(re-read against the new films). New facts folded in: the voices put the FD ceiling at 8.3% "India ki highest" (two films)
or 8.5% (four), against 8.70% "India's highest FD rates" on the site; one film captions "Last 2 Years" over a chart of
about 11 months; the Diwali-sale RD skit ends on an 8.50% that its small print makes Shivalik Small Finance Bank's Senior
Citizen rate, which the RD page lists as "Coming soon"; one film claims "30-40% zyada return" from comparing banks; every
new film that shows 8.50% calls it a Senior Citizen rate in the small print (30 of 100 ads now); the 5 s RD card is
silent. Stable Money's first Stop or fix now leads on the ceiling; the withdraw fix counts the skit (seven RD films); the
contradictions fold the deposit-cover item into the bonds item to stay at five.
13 Dec, 83 Wint Wealth ads: 23 image ads (WW-c30 to c40 and six more on c15, c16, c22; started 15 May and 16 Sep to 24 Oct)
read 13 Dec from its image-and-meme view sorted by lowest impressions. Each is dynamic creative with 3 or 4 cards and only
the first card was saved, so every image count and description says "first cards". Re-read against them: the image family
(34 ads) now outscores second income, but only through the 23 cards from a view of the ads Wint Wealth shows least, so
Wint Wealth's Focus stays on second income (its highest-scoring film series) and says why; "the longest-running bond ad
in either sample" (Papa's 200 days) and "your longest-running ad" (the creator, 193) fell to the 212-day Sell Anytime
table card, so both say films; Monthly Interest and Sell Anytime fixes count the new cards; the minimum item now says
the site disagrees with itself (title ₹1,000, FAQ ₹10,000); a contradiction adds the stone card's dropped "not
guaranteed or assured" sentence, the Navi Bond at 6 months and AA- against 3 months and A, and 11.75% on a 14-month
A- bond. Image claims are set side by side with Stable Money's 32 image ads only where fair (how each states its rate
and where the condition sits), never rate against rate.
13 Dec, 94 Wint Wealth ads: 11 video ads started 12 Dec (read 13 Dec from its all-ads view sorted by relevancy): ten on
older films (the sofa couple c11 four, c24 to c29 one each) and one split-screen re-edit of the man's Rs 10,000 take (c23)
whose foot strip names "Navi Finserv | 22 months tenure | A rating | ... | 11% YTM | Monthly Payout" under "No lock-in" ad
text and a "Sell Anytime" end card. Series recomputed: second income 26 (from 20) stays the highest-scoring film series
(38.97, "only 10%" next at 37.47); the image family still ranks first only through the 23 fewest-impressions cards (50.57,
14.47 without). Wint Wealth's inherited Focus ("one bond on screen") is half done by the re-edit, which shows a bond only
in a strip and never says its tenure, so the Focus now asks for the tenure said aloud. Counts move: 60 films, 41 December
films, 29 on the Sell Anytime card, 44 "No lock-in" texts, 26 films saying Rs 10,000, video language 47 Hinglish and 13
English. Contradictions add the 22-month bond against the site's bond list and the old broker name in the strips against
the site's "Wint Securities Private Limited (formerly known as Fourdegreewater Services Private Limited)".
Usage: python3 make_persp.py <out perspectives.json>"""
import json
import sys
from pathlib import Path

OUT = Path(sys.argv[1])

COMPLIANCE_BONDS = [
    "Say \"9 to 12%\" (or the live range) with \"up to\", never \"up to 12%\" alone, and put the tenure next to every rate: a rate with no tenure reads as a promise.",
    "Never \"guaranteed\", \"assured\" or plain \"safe\" for bonds. Both brands carry \"Fixed returns do not constitute guaranteed or assured returns\"; keep it on screen and in the voice-over tail.",
    "Keep the credit, market and default risk line and the broker name and SEBI registration strip on every frame, as both brands do now.",
    "Selling before maturity depends on a buyer and the rate on the day; say so in the voice wherever \"sell any time\" appears, not only in a strip.",
    "Say \"secured\" only with \"not risk-free\" beside it: an asset behind the bond does not make the money safe.",
    "Never say the money comes back (\"paisa wapas\") without \"if the company pays\" and the tenure; a \"not guaranteed\" banner under the line does not fix it.",
    "DICGC cover of up to ₹5 lakh per bank, per depositor is for bank deposits, not bonds, and it is a ceiling, not a minimum; never call it an RBI guarantee.",
    "The minimum, rate, tenure and payout schedule spoken must match the bond shown on the app screen in the same ad.",
]
COMPLIANCE_DEPOSITS = [
    "Say \"up to\" with every rate and name who gets it: if the rate is a senior-citizen rate at one bank and tenure, say so in the voice and on the card.",
    "An RD rate is an RD rate: never put an RD pitch under an \"FD rates\" end card.",
    "Withdrawal is \"anytime after 7 days of booking\" with an early-withdrawal penalty (your RD page); never \"kabhi bhi\" alone, and say \"stop\", not \"pause\", unless the app offers a pause.",
    "DICGC insures up to ₹5 lakh per bank, per depositor; it is not an RBI guarantee and not a minimum.",
]
MEASURE = [
    "Hold to 3 seconds and to 15 seconds against your current control ad",
    "Click-through to the app store, and installs",
    "First bond purchase within 7 days of install, and cost per first purchase",
    "Comments asking the question the script answers (a sign the hook landed on the right worry)",
]
DISC = "Fixed returns guaranteed nahi hote. Bonds mein credit risk hota hai; documents padh ke invest karein."


def S(t, voice, screen):
    return {"t": t, "voice": voice, "screen": screen}


def B_(t, beat, note):
    return {"t": t, "beat": beat, "note": note}


A_SCRIPTS = [
    {
        "title": "The idle-money bond script, fourth take: same words, 9 to 12%, the buyer rule said aloud",
        "persona": "Salaried, 28 to 40, keeps a few lakh in a savings account as an emergency fund and knows it earns little.",
        "why": "This one script carries 8 of your 11 bond ads, told by three performers since 5 Aug; the 9 Dec take says \"up to 12% per annum fixed returns\" while its own strip says 9-12%.",
        "evidence_ads": ["1183267224436441", "1318322580372486", "3115844495284358"],
        "format": "Person to camera, phone, vertical, one presenter, captions on (your bond workhorse format)",
        "length": "45 seconds",
        "language": "Hinglish",
        "openings": [
            "Aapke account mein kuch idle paise pade hain, jo na invest ho rahe hain, na use ho rahe hain.",
            "Emergency fund savings mein rakha hai? Ek baar yeh dekh lo.",
            "Salary aayi, kharch hua, baaki paisa? Wahin pada hai na.",
        ],
        "beats": [
            B_("0-3 s", "Hook", "The idle-money line, as in all three takes; caption \"IDLE\"."),
            B_("3-12 s", "Problem", "Savings interest is low; keep the emergency part, look at the rest."),
            B_("12-24 s", "Mechanism", "What a bond is in one line; payout schedule and tenure as the app shows them."),
            B_("24-34 s", "Offer", "From [your minimum], 9 to 12% range said in full, with tenure."),
            B_("34-40 s", "Catch", "Sell before maturity only if a buyer is there, at the rate of the day."),
            B_("40-45 s", "Call to action", "Download, open Bonds; disclaimer read."),
        ],
        "script": [
            S("0-3 s", "Aapke account mein kuch idle paise pade hain, jo na invest ho rahe hain, na use ho rahe hain.", "Caption: \"IDLE: not invested, not spent\"."),
            S("3-12 s", "Emergency ke liye rakha hai, theek hai. Par us paise ka ek hissa saalon se wahin pada hai, aur savings ka interest kam hai.", "Caption: \"Savings interest: [your bank's rate]\"."),
            S("12-24 s", "Bond matlab aap company ko udhaar dete ho; woh aapko [payout schedule] interest deti hai, aur tenure ke end pe aapka paisa wapas.", "App screen: one bond with rating, tenure, payout schedule."),
            S("24-34 s", "Stable Money app pe bonds [your minimum] se shuru, 9 se 12 percent tak ke fixed returns, alag alag tenure ke saath.", "Text: \"9-12% p.a. | [tenure] | from [your minimum]\". Broker strip."),
            S("34-40 s", "Aur beech mein paise chahiye toh bech sakte ho, agar buyer mile, us din ke rate pe.", "Caption: \"Sale before maturity: subject to a buyer\"."),
            S("40-45 s", "Stable Money download karo, Bonds section kholo. " + DISC, "End card, disclaimer, SEBI strip."),
        ],
        "on_screen": "Keep the \"IDLE\" caption from the first take so the series reads as one; never show a real person's balance.",
        "end_card": "\"stable bonds\", 9-12% p.a. with tenure, from [your minimum], broker name and SEBI number, risk line.",
    },
    {
        "title": "Papa Explaining, bond episode: \"bech na paaye toh?\"",
        "persona": "The 25 to 35 year old son or daughter who handles the family's money questions and asks a parent what a bond really is.",
        "why": "Papa Explaining is 7 of your 100 ads across bonds, FDs and RD; its bond film has run 200 days, longer than any bond film in either sample (only one Wint Wealth image card, 212 days, has run longer). Its son already asks \"bonds mein paise atak to nahi jaate?\"",
        "evidence_ads": ["1359085176241049", "1690045142234207", "2029258324332952"],
        "format": "Scene or story, vertical 9:16, same cast and set, title card \"Papa Explaining\"",
        "length": "45 seconds",
        "language": "Hinglish",
        "openings": [
            "Papa, bond beech mein bechna pada aur koi kharidne wala nahi mila toh?",
            "Papa, yeh 12% wala bond hai na?",
            "Papa, FD aur bond mein farak kya hai?",
        ],
        "beats": [
            B_("0-3 s", "Hook", "Son asks one worried question; caption repeats it; title card."),
            B_("3-12 s", "Answer", "Papa: a sale before maturity needs a buyer, at the day's rate."),
            B_("12-24 s", "Mechanism", "Hold to maturity and the money comes back; rating and secured tag on the app."),
            B_("24-34 s", "Proof", "App screen: one bond's rate, tenure and payout date, as shown that day."),
            B_("34-40 s", "Offer", "From [your minimum]; 9 to 12% range with tenure."),
            B_("40-45 s", "Call to action", "Download, Bonds section; disclaimer."),
        ],
        "script": [
            S("0-3 s", "Son: Papa, bond beech mein bechna pada aur koi kharidne wala nahi mila toh?", "Title card \"Papa Explaining\"; caption of the question."),
            S("3-12 s", "Papa: Sahi sawaal. Maturity se pehle bechna ho toh buyer chahiye, aur us din ka rate lagta hai. Isliye utna hi daalo jitna tenure tak ruk sako.", "Caption: \"Sale before maturity: subject to a buyer\"."),
            S("12-24 s", "Papa: Tenure tak ruke toh interest milta rehta hai aur end pe original paisa wapas. Rating aur secured hai ya nahi, yeh pehle dekho.", "Captions: \"Rating\" / \"Secured?\" / \"Paisa wapas at maturity\"."),
            S("24-34 s", "Papa: Yeh dekh, app pe har bond ke saath rate, tenure aur payment date likhi hai.", "Phone: one bond, rate and tenure as listed on the day of the edit."),
            S("34-40 s", "Son: Aur shuru kitne se? Papa: [your minimum] se. Rates 9 se 12 percent tak, tenure ke hisaab se.", "Text: \"9-12% p.a. | [tenure] | from [your minimum]\"."),
            S("40-45 s", "Papa: Stable Money app download kar, Bonds section khol. " + DISC, "End card, disclaimer, SEBI strip."),
        ],
        "on_screen": "Keep the title card and the son's question as a caption in the first frame, as in the running episodes.",
        "end_card": "Logo, \"Bonds from [your minimum]\", 9-12% p.a. with tenure, broker name and SEBI number, risk line.",
    },
    {
        "title": "Answer \"second income\": one bond's payout dates, read off the app",
        "persona": "Salaried, 26 to 40, who has seen Wint Wealth's \"second source of income\" ads and wants to know what lands in the account, and when.",
        "why": "Second income carries 26 of Wint Wealth's 94 ads in seven ideas; its lead script (11 ads, a woman and from 9 Dec a man, line for line) opens \"10,000 rs se kaise second source of income banate [?] hain?\" None of your 11 bond ads promises a second income.",
        "evidence_ads": ["1608750657392609", "2928029234264890", "1953272729391464"],
        "format": "Person to camera holding the phone to the lens, vertical, captions",
        "length": "40 seconds",
        "language": "Hinglish",
        "openings": [
            "Second income ka matlab: kis date ko kitna aayega. Yeh dekho.",
            "Har mahine interest? Pehle payout date dekho.",
            "Bond se income kab aati hai? App pe likha hota hai.",
        ],
        "beats": [
            B_("0-3 s", "Hook", "The promise turned into a date: phone held up."),
            B_("3-14 s", "Mechanism", "Payout schedule differs by bond: monthly, quarterly or at maturity."),
            B_("14-26 s", "Proof", "One bond on screen: payout dates, tenure, rate."),
            B_("26-34 s", "Offer", "From [your minimum]; 9 to 12% range."),
            B_("34-40 s", "Call to action", "Download, Bonds; disclaimer."),
        ],
        "script": [
            S("0-3 s", "Second income ka matlab: kis date ko kitna aayega. Yeh dekho.", "Phone to lens; caption \"Kab aur kitna?\"."),
            S("3-14 s", "Har bond alag hai. Kisi mein interest har mahine aata hai, kisi mein har teen mahine, kisi mein end pe.", "Three tags: Monthly / Quarterly / At maturity."),
            S("14-26 s", "Is bond mein [payout schedule] interest, tenure [tenure], aur rate [rate shown that day]. Dates pehle se likhi hain.", "App: payout calendar of one bond."),
            S("26-34 s", "Stable Money pe bonds [your minimum] se, 9 se 12 percent tak.", "Text: \"9-12% p.a. | [tenure] | from [your minimum]\"."),
            S("34-40 s", "Bonds section kholo, dates dekho, phir decide karo. " + DISC, "End card, disclaimer, SEBI strip."),
        ],
        "on_screen": "Say \"monthly\" only over a bond the app shows paying monthly; record on the day of the edit.",
        "end_card": "\"Kab aur kitna, pehle se pata\", logo, 9-12% p.a. with tenure, risk line, broker strip.",
    },
    {
        "title": "App walkthrough: pick a bond on screen in 30 seconds",
        "persona": "Someone who already uses the app for an FD, RD or the card and has never opened the Bonds tab.",
        "why": "Product or app demo is open ground: 0 of your 11 bond videos and 0 of Wint Wealth's 60. 89 of your 100 ads sell FDs, RD or the card and send people into the same app.",
        "evidence_ads": [],
        "format": "Screen recording with voice-over and a thumb cursor, vertical",
        "length": "30 seconds",
        "language": "Hinglish",
        "openings": [
            "FD toh book kar li. Bonds tab kabhi khola?",
            "30 second mein ek bond choose karte hain.",
            "Bonds tab, teen cheezein dekho.",
        ],
        "beats": [
            B_("0-3 s", "Hook", "Home screen, thumb taps Bonds."),
            B_("3-12 s", "Mechanism", "Filter a tenure; read rate, rating and payout date aloud."),
            B_("12-20 s", "Proof", "One bond's detail: issuer, secured or not, maturity date."),
            B_("20-26 s", "Offer", "The minimum as the buy screen shows it that day."),
            B_("26-30 s", "Call to action", "Open the app; disclaimer."),
        ],
        "script": [
            S("0-3 s", "FD toh book kar li. Bonds tab kabhi khola?", "App home, thumb on Bonds."),
            S("3-12 s", "Tenure choose karo, [tenure option]. Ab har bond pe teen cheezein dekho: rate, rating, aur payment date.", "Filter tapped; three fields highlighted in turn."),
            S("12-20 s", "Bond kholo. Company kaun hai, bond secured hai ya nahi, aur maturity kab hai, sab yahan.", "Bond detail page."),
            S("20-26 s", "Minimum [your minimum]. Rate [rate shown on that bond].", "Buy screen with the minimum."),
            S("26-30 s", "Stable Money app kholo, Bonds tab. Fixed returns guaranteed nahi hote.", "End card, disclaimer, SEBI strip."),
        ],
        "on_screen": "Every figure the voice reads must be visible on screen in the same frame.",
        "end_card": "\"Bonds tab, 3 cheezein dekho\", logo, risk line, broker strip.",
    },
    {
        "title": "Founder to camera: what DICGC covers, and what a bond is not",
        "label": "Recommendation: neither brand's sampled ads show a declared founder, so this is untested in this sample.",
        "persona": "A cautious saver over 40 who trusts FDs and is weighing a bond for the first time.",
        "why": "Your car film says DICGC cover is \"minimum 5 lakh\" and \"RBI ki guarantee\"; two FD pictures print \"₹5L (per depositor) insured by DICGC\"; your home page says \"up to ₹5 lakh per bank, per depositor\". A plain answer fixes both and keeps bonds apart from deposits.",
        "evidence_ads": ["2326904344601231", "1702488834906758", "1360779826133616", "1843147880066782"],
        "format": "Person to camera, office, one take, lower-third with name and \"Founder, Stable Money\"",
        "length": "40 seconds",
        "language": "Hinglish",
        "openings": [
            "Main [founder name], Stable Money ka founder. FD safe kyun hai, aur bond alag kyun hai?",
            "DICGC ka cover 5 lakh tak hai. Minimum nahi, maximum.",
            "Aapka paisa FD mein aur bond mein, do alag cheezein hain.",
        ],
        "beats": [
            B_("0-3 s", "Hook", "Name, role, the question."),
            B_("3-14 s", "Fact", "DICGC insures bank deposits up to ₹5 lakh per bank, per depositor."),
            B_("14-26 s", "Contrast", "A bond is a loan to a company: no DICGC; rating, secured tag, tenure."),
            B_("26-34 s", "Offer", "FDs up to [your FD rate]; bonds 9 to 12% with tenure."),
            B_("34-40 s", "Call to action", "Read, then decide; disclaimers."),
        ],
        "script": [
            S("0-3 s", "Main [founder name], Stable Money ka founder. FD safe kyun hai, aur bond alag kyun hai?", "Lower-third: [founder name], Founder, Stable Money."),
            S("3-14 s", "Bank FD pe DICGC ka insurance hota hai: ek bank mein, ek depositor ke, 5 lakh tak. Yeh limit hai, minimum nahi.", "Caption: \"DICGC: up to ₹5 lakh per bank, per depositor\"."),
            S("14-26 s", "Bond FD nahi hai. Bond mein aap company ko udhaar dete ho, DICGC wahan nahi hai. Isliye rating, secured hai ya nahi, aur tenure dekho.", "Captions: \"Bond: no DICGC\" / Rating / Secured / Tenure."),
            S("26-34 s", "FDs up to [your FD rate], tenure ke saath. Bonds 9 se 12 percent tak.", "Text with tenure for each."),
            S("34-40 s", "Padho, phir decide karo. " + DISC, "End card, disclaimers, SEBI strip."),
        ],
        "on_screen": "The founder must be named in the ad itself; the page counts a founder only where the ad says so.",
        "end_card": "Name and role, logo, the two products with their rates and tenures, risk lines.",
        "compliance": COMPLIANCE_BONDS[:3] + COMPLIANCE_DEPOSITS[3:],
    },
]

B_SCRIPTS = [
    {
        "title": "Second-income script, third take: one bond on screen, the catch said aloud",
        "persona": "Salaried, 26 to 40, wants a side income without trading, has heard of bonds but not bought one.",
        "why": "Second income is your highest-scoring film series (26 of your 94 ads). Its Rs 10,000 script runs in two voices: a woman drawing (6 ads, 11 versions) and from 9 Dec a man at a desk (5 ads), who says \"wapas milta hai\"; his 12 Dec split-screen cut names a 22-month bond only in a foot strip, under \"No lock-in\". Stable Money's idle-money script has three performers.",
        "evidence_ads": ["1608750657392609", "2928029234264890", "1180241311631352"],
        "format": "Person to camera with a notebook, phone, vertical (your workhorse format)",
        "length": "45 seconds",
        "language": "Hinglish",
        "openings": [
            "10,000 rs se kaise second source of income banate hain? Chalo woh sikhata hoon.",
            "Salary ke alawa ek aur income? Pehle yeh drawing dekho.",
            "Second income ke liye trading zaroori nahi.",
        ],
        "beats": [
            B_("0-3 s", "Hook", "The workhorse's opening line, a third presenter, pen on the page."),
            B_("3-15 s", "Mechanism", "Draw: you lend, the company pays interest, principal back at maturity if it pays."),
            B_("15-25 s", "Proof", "One bond on the app: payout schedule, tenure and rate as listed."),
            B_("25-35 s", "Offer", "From ₹10,000 on that bond, or [your minimum]; 9 to 12% range."),
            B_("35-40 s", "Catch", "Credit risk; a sale before maturity needs a buyer."),
            B_("40-45 s", "Call to action", "Download Wint Wealth; disclaimer."),
        ],
        "script": [
            S("0-3 s", "10,000 rs se kaise second source of income banate hain? Chalo woh sikhata hoon.", "Notebook, pen; caption repeats the line."),
            S("3-15 s", "Bond matlab aap company ko udhaar dete ho. Woh aapko [payout schedule] interest deti hai, aur tenure ke end pe paisa wapas, agar company pay kare.", "Drawing: money out, interest back, principal back \"if the company pays\"."),
            S("15-25 s", "Yeh bond dekho: [payout schedule] interest, [tenure] tenure, [rate shown that day].", "App screen of the same bond."),
            S("25-35 s", "Wint Wealth pe bonds 9 se 12 percent tak, aur yeh wala [minimum on that bond] se.", "Text: \"9-12% p.a. | [tenure] | from [minimum]\"."),
            S("35-40 s", "Risk bhi samjho: company late kar sakti hai, aur beech mein bechna ho toh buyer chahiye.", "Caption: \"Credit risk | Sale subject to a buyer\"."),
            S("40-45 s", "Wint Wealth download karo. " + DISC, "End card, disclaimer, SEBI strip."),
        ],
        "on_screen": "The tenure, payout schedule and minimum must be the same in voice, app screen and end card; no \"3 Month\" card and no \"No lock-in\" text over a longer bond. Say the minimum the app shows for that bond: the script and your site's FAQ say ₹10,000, your site's title \"Start with just ₹1,000\".",
        "end_card": "One bond: rate, tenure and payout schedule as on the app that day; minimum; risk line; broker strip.",
    },
    {
        "title": "A parent and an adult child on bonds, every episode the same pair",
        "persona": "The young professional who helps a parent move savings, and the parent who saved all their life in FDs.",
        "why": "Stable Money's Papa Explaining runs 7 of its 100 ads across three products; its bond film has run 200 days, longer than any of your films (193; one image card of yours has run 212). Your first-salary skit already has a son help his mother invest; it runs once.",
        "evidence_ads": ["1359085176241049", "2029258324332952", "2292299894864285"],
        "format": "Scene or story, vertical, one fixed pair and one set, a title card that repeats every episode",
        "length": "45 seconds",
        "language": "Hinglish",
        "openings": [
            "Maa, FD ke alawa bhi kuch hota hai.",
            "Beta, yeh bond mein paisa atak toh nahi jaayega?",
            "Maa ne poocha: bond hota kya hai?",
        ],
        "beats": [
            B_("0-3 s", "Hook", "The parent's worried question; title card."),
            B_("3-14 s", "Mechanism", "Child explains lending to a company, interest, money back at maturity."),
            B_("14-26 s", "Catch", "Risk and the buyer rule, said plainly."),
            B_("26-36 s", "Proof", "App screen of one bond, the same one the end card shows."),
            B_("36-45 s", "Offer and call to action", "Minimum, 9 to 12% range, disclaimer."),
        ],
        "script": [
            S("0-3 s", "Maa: Beta, yeh bond mein paisa atak toh nahi jaayega?", "Title card \"[series name]\"; caption of the question."),
            S("3-14 s", "Beta: Maa, bond mein hum company ko udhaar dete hain. Woh interest deti hai, aur tenure ke end pe paisa wapas.", "Captions: \"Udhaar\" / \"Interest\" / \"Paisa wapas\"."),
            S("14-26 s", "Beta: Risk hai, company late kar sakti hai. Aur beech mein bechna ho toh buyer milna chahiye. Isliye rating dekhte hain.", "Caption: \"Credit risk | Sale subject to a buyer\"."),
            S("26-36 s", "Beta: Yeh dekho, [tenure] ka bond, [payout schedule] interest, [rate shown that day].", "App screen of that bond."),
            S("36-45 s", "Maa: Aur shuru kitne se? Beta: [minimum]. " + DISC, "End card, disclaimer, SEBI strip."),
        ],
        "on_screen": "Same title card, same cast and set every episode, so viewers know the series by the first frame.",
        "end_card": "One bond's rate with its own tenure, the minimum, risk line, broker strip.",
    },
    {
        "title": "Creator first person: \"I buy bonds on Wint Wealth, and here is who should not\"",
        "persona": "25 to 35, follows finance creators, distrusts paid posts, wants to hear the catch.",
        "why": "Your creator's \"first paid post\" has run 193 days, your longest-running film, and a creator skit carries the second-income promise. Stable Money names or credits no creator in 100 ads.",
        "evidence_ads": ["1452959666055721", "1953272729391464"],
        "format": "Creator to camera in their own setting, \"#ad\" and partnership label, vertical",
        "length": "45 seconds",
        "language": "Hinglish",
        "openings": [
            "Main bonds mein invest karta hoon. Par sabke liye nahi hai.",
            "Paid post hai, toh pehle catch sun lo.",
            "Bonds kisko nahi lene chahiye? Main batata hoon.",
        ],
        "beats": [
            B_("0-3 s", "Hook", "The catch first; \"#ad\" on screen."),
            B_("3-15 s", "Who should not", "Money needed soon, no emergency fund, no time to read a rating."),
            B_("15-27 s", "Who might", "Wants a fixed payout schedule and will hold to maturity."),
            B_("27-37 s", "Proof", "Creator's own app screen: one bond, tenure, payout schedule."),
            B_("37-45 s", "Offer and call to action", "Minimum, range, disclaimer."),
        ],
        "script": [
            S("0-3 s", "Main bonds mein invest karta hoon. Par sabke liye nahi hai.", "\"#ad, paid partnership\" label."),
            S("3-15 s", "Agar paisa agle kuch mahine mein chahiye, ya emergency fund nahi hai, toh bond mat lo. Beech mein bechna ho toh buyer chahiye.", "Captions: \"Paisa jaldi chahiye? Ruk jao.\""),
            S("15-27 s", "Agar aapko fixed payout schedule chahiye aur aap maturity tak ruk sakte ho, toh bond dekho. Rating aur secured hai ya nahi, pehle padho.", "Captions: \"Maturity tak ruk sakte ho?\" / Rating / Secured."),
            S("27-37 s", "Main Wint Wealth pe yeh bond dekh raha hoon: [tenure], [payout schedule], [rate shown that day].", "Creator's phone screen."),
            S("37-45 s", "[minimum] se shuru hota hai, rates 9 se 12 percent tak. " + DISC, "End card, disclaimer, SEBI strip."),
        ],
        "on_screen": "Keep the partnership label visible; the creator's screen must show the same bond the voice names.",
        "end_card": "Creator's own sign-off, logo, minimum, 9-12% p.a. with tenure, risk line.",
    },
    {
        "title": "App walkthrough: your first bond in 30 seconds",
        "persona": "Someone who installed after a second-income ad and has not bought yet.",
        "why": "Product or app demo is open ground: 0 of your 60 bond videos and 0 of Stable Money's 11. Your ads already flash app lists, with tenures from 55 days to 29 months; the 10 Dec railway film shows two bonds at 11% YTM, \"Min. ₹10k\", and the 12 Dec split-screen cut an \"Invest now\" screen.",
        "evidence_ads": ["1577736273613796", "26996845726680317", "2707367999779364", "1180241311631352"],
        "format": "Screen recording with voice-over, vertical",
        "length": "30 seconds",
        "language": "Hinglish",
        "openings": [
            "App download kar liya? Ab pehla bond chunte hain.",
            "30 second, ek bond, teen cheezein.",
            "Bond list mein kya dekhna hai?",
        ],
        "beats": [
            B_("0-3 s", "Hook", "The bond list."),
            B_("3-12 s", "Mechanism", "Filter a tenure; read rate, rating and payout schedule."),
            B_("12-20 s", "Proof", "One bond's page: issuer, secured, maturity."),
            B_("20-26 s", "Offer", "Minimum on the buy screen."),
            B_("26-30 s", "Call to action", "Open the app; disclaimer."),
        ],
        "script": [
            S("0-3 s", "App download kar liya? Ab pehla bond chunte hain.", "Bond list."),
            S("3-12 s", "Tenure choose karo. Har bond pe teen cheezein: rate, rating, aur interest kab aata hai.", "Filter tapped; three fields highlighted."),
            S("12-20 s", "Bond kholo: company kaun hai, secured hai ya nahi, maturity kab hai.", "Bond page."),
            S("20-26 s", "Minimum [minimum on that bond]. Rate [rate shown].", "Buy screen."),
            S("26-30 s", "Wint Wealth kholo, pehla bond chuno. Fixed returns guaranteed nahi hote.", "End card, disclaimer, SEBI strip."),
        ],
        "on_screen": "Record on the day of the edit; every figure spoken must be on screen.",
        "end_card": "\"Pehla bond, 3 cheezein dekho\", logo, risk line, broker strip.",
    },
    {
        "title": "Founder to camera: \"we put our own money into every bond\"",
        "label": "Recommendation: neither brand's sampled ads show a declared founder, so this is untested in this sample.",
        "persona": "A saver weighing whether a bond platform has anything at stake when a company does not pay.",
        "why": "Your site says \"Our initial investment into a particular bond is minimum 2%\"; one sofa-couple ad says it in passing. No ad of either brand has its founder say it.",
        "evidence_ads": ["1122130514055415"],
        "format": "Person to camera, office, one take, lower-third with name and role",
        "length": "40 seconds",
        "language": "Hinglish",
        "openings": [
            "Main [founder name], Wint Wealth ka founder. Har bond mein hamara bhi paisa hota hai.",
            "Agar company paisa na de, toh hamara bhi jaata hai.",
            "Ek bond platform ka apna kya daav pe hai?",
        ],
        "beats": [
            B_("0-3 s", "Hook", "Name, role, the claim."),
            B_("3-14 s", "Fact", "The 2% line exactly as the site says it, and that it may vary."),
            B_("14-26 s", "Catch", "Credit risk stays; the buyer rule."),
            B_("26-34 s", "Offer", "Minimum, 9 to 12% range with tenure."),
            B_("34-40 s", "Call to action", "Read, then decide; disclaimer."),
        ],
        "script": [
            S("0-3 s", "Main [founder name], Wint Wealth ka founder. Har bond mein hamara bhi paisa hota hai.", "Lower-third: [founder name], Founder, Wint Wealth."),
            S("3-14 s", "Kisi bond mein hamara shuruaati investment kam se kam 2% hota hai. Bond ke dauraan yeh badal sakta hai.", "Caption: \"Minimum 2% initial investment, may vary\"."),
            S("14-26 s", "Iska matlab risk khatam nahi hota. Company late kar sakti hai, aur beech mein bechna ho toh buyer chahiye.", "Caption: \"Credit risk | Sale subject to a buyer\"."),
            S("26-34 s", "[minimum] se shuru, 9 se 12 percent tak, har bond ka apna tenure.", "Text with tenure."),
            S("34-40 s", "Padho, phir decide karo. " + DISC, "End card, disclaimer, SEBI strip."),
        ],
        "on_screen": "Quote the 2% line exactly as the site states it, including that it may vary during the bond's term.",
        "end_card": "Name and role, logo, minimum, 9-12% p.a. with tenure, risk line.",
    },
]
for s in A_SCRIPTS + B_SCRIPTS:
    s.setdefault("compliance", COMPLIANCE_BONDS)
    s.setdefault("measure", MEASURE)

# 12 Dec, 92 ads: nine image ads (eight pictures) print 8.50% over small print that calls it a Senior Citizen rate; the
# "Top FD rates in India" picture (c48, which also prints "Standard 8.00%") goes first, since an ads: basis links its first ad.
SENIOR_IMG = ["1360779826133616", "1843147880066782", "1043836498015685", "1130178269758626", "1466546842036552",
              "29054333844192397", "2238650030367038", "40104116149175314", "878936188242410"]
# 13 Dec: six of the 8 new films show 8.50% over Senior Citizen small print (c68, c61, c66, c67, c65, c62).
SENIOR_NEW = ["1153974680463849", "1625743432027538", "1673939567425617", "1134375615639638", "1263314566242667", "28376893855321482"]
# The voices' FD ceiling: 8.3% as India's highest in c63 and c64; 8.5% in c61, c66, c67 and c68.
CEIL83 = ["2602060886903458", "1612823406974879"]
CEIL85 = ["1153974680463849", "1673939567425617", "1625743432027538", "1134375615639638"]
SENIOR = ["1905137347588517", "1501556755168336", "4656155021378284", "1803160760774917", "1862308931769531", "1849296963075257",
          "2326904344601231", "1702488834906758", "1422041222644076", "2826793054387425", "1696884795431012", "1414345880897775",
          "1019096030980624", "1044985944652867", "991125217069138"]
ANYTIME = ["1905137347588517", "2351990155577848", "1501556755168336", "2277528889485468", "1100169983001085", "1422473243018979",
           "28376893855321482"]  # 13 Dec: the Diwali-sale RD skit (3 Nov) says pause and withdraw "jab chaahta"
# Wint Wealth's 29 December ads on the new end card with a "Sell Anytime" button (c23 to c28): the 12 Dec split-screen
# re-edit first (Sell Anytime after a 22-month bond strip, under "No lock-in" text), then c23 (its banner frame), then c26
# ("Need money back? Sell Anytime"); the 19 "No lock-in" texts among them are c23, c25, c26 and c27. 13 Dec, 94 ads: the
# six 12 Dec ads on c23 to c28 join (after the first, at the end).
NEWSELL = ["1326456572999237", "921760527631652", "2538825116648041", "1185369574279113", "1207810205510158"]
BOND22 = "1180241311631352"
SELL = [BOND22, "2928029234264890", "2409958773095222", "29645655915093002", "3340963756109879",
        "1632922038037727", "2318170695629754", "1690828056119849",
        "1948479789839633", "2378374249616807", "1178613091412203", "28942695338741891",
        "2106648713389088", "2259099091689631", "2097764487547944", "1681935813433146",
        "2707367999779364", "2461878131218956", "1116168614815630", "1472340687800411",
        "3340406486142467", "2185315722062261", "1192262223238986", "1867593614550948"] + NEWSELL
# 13 Dec: the image card that puts "Sell Anytime" in a table (c40, started 15 May), buyer line in its smallest type.
SELL_IMG = "950483237878001"
# 13 Dec: image ads whose main area says Monthly Interest or Monthly Payouts (23 of 34, first cards), receipt card first.
MONTHLY_IMG = ["1078474831621182", "950483237878001", "1379417083963336", "1375574504560912", "1819131125779645",
               "1637283661235770", "1768821550864003", "955959980393839", "1642456104162744", "1653556886374383",
               "2603917993354573", "2578523755982480", "1117161794302447", "2154558845942948", "2365606494272012",
               "1400019195631049", "1115593127819224", "1475318671441666", "1843857206602403", "2178201562726290",
               "1408416960927836", "1417419656412368", "1736715504082419"]
STONE = "2119782825596262"
MONEYBACK = ["2928029234264890", "2409958773095222", "29645655915093002", "3340963756109879", BOND22]

persp = {
    "A": {
        "verdict": "Bonds: Wint Wealth runs 34 of 94 ads as image cards (first cards only); you, none of 11. Your edge: one idle-money script carries 8 of your 11 bond ads.",
        "plan": {
            "focus": {"title": "Shoot a fourth take of your idle-money bond script, led by 9 to 12%.",
                      "why": "8 of your 11 bond ads use this one script, three performers since 5 Aug. The 9 Dec take says \"up to 12%\" aloud; its own strip says 9-12%.",
                      "basis": "series:A:Idle-money bonds script, three performers", "evidence": "strong", "effort": "Low",
                      "first_test": "Same script, new presenter, 45 s: say \"9 se 12 percent tak\" with tenure, and that a sale needs a buyer.",
                      "script": 1},
            "start": [
                {"title": "Answer Wint Wealth's 11% cards with bond image ads.",
                 "why": "11 of its 30 ads ranked highest by impressions (19 Nov) are image cards; all 34 of its image ads share one 11% card template (first cards only). None of your 32 image ads sells bonds.",
                 "basis": "series:B:Image card family, one template", "evidence": "strong", "effort": "Low",
                 "first_test": "Three cards in your FD picture style: payout schedule as the largest text, 9-12% with tenure, broker line at the foot."},
                {"title": "Shoot a Papa Explaining bond episode on the buyer question.",
                 "why": "Its bond film has run 200 days in 2 ads, longer than any bond film in either sample (Wint Wealth's longest film: 193 days). The series is 7 of your 100 ads.",
                 "basis": "idea:A:SM-c14", "evidence": "strong", "effort": "Medium",
                 "first_test": "45 s episode: the son asks \"bech na paaye toh?\"; Papa explains the buyer rule and maturity.",
                 "script": 2},
                {"title": "Answer second income with one bond's payout dates.",
                 "why": "Second income carries 26 of Wint Wealth's 94 ads in seven ideas, and since 9 Dec its script has two presenters; none of your 11 bond ads promises it.",
                 "basis": "series:B:Second source of income", "evidence": "strong", "effort": "Low",
                 "first_test": "Presenter holds the app to camera: one bond's payout dates, tenure and rate, 40 s, Hinglish.",
                 "script": 3},
            ],
            "stop": [
                {"title": "Say one FD rate, and who gets it.",
                 "why": "Two films call 8.3% India's highest, four say 8.5%, your site 8.70%. In 30 of your 100 ads the small print makes 8.50% a Senior Citizen rate.",
                 "basis": "ads:" + ",".join(CEIL83 + SENIOR_IMG[:1] + SENIOR_NEW + SENIOR + SENIOR_IMG[1:]), "effort": "Low",
                 "first_test": "Voice, card and picture say one rate: \"[rate], senior citizen, [bank], [tenure]\"; RD films get an RD rate card."},
                {"title": "Say \"after 7 days, with a penalty\" where the voice says any time.",
                 "why": "Seven RD films (six from December, the Diwali-sale skit from 3 Nov) say pause or withdraw any time; your RD page says \"anytime after 7 days of booking\" minus a penalty, and never says pause.",
                 "basis": "ads:" + ",".join(ANYTIME), "effort": "Low",
                 "first_test": "Re-voice the seven lines: \"7 din baad kabhi bhi nikaal sakte ho, penalty ke saath\"; keep the small print."},
            ],
        },
        "workhorse_read": "You spread 100 ads over 68 ideas and lean on series: RD as the SIP of FDs (16 ads), Papa Explaining (7) and the idle-money bond script (8); four FD presenters, each with his own script, tell people to compare rates first. Your largest product is the FD-backed card (33 of 100), which Wint Wealth does not sell. Wint Wealth's highest-scoring series is one 11% image card template (all 34 image ads, first cards only), but 23 of them come from a view of the ads it shows least; among films it leans on second income, 26 of its 94 ads (the sofa couple 6), its Rs 10,000 script 11 in two voices.",
        "now_read": "Your 30 December films (1 to 10 Dec): 13 RD, 8 card, 6 FD and 3 a new idle-money bond take; your 29 image ads read 12 Dec started 13 Jul to 18 Nov, none for bonds; 8 films read 13 Dec from the view of fewest impressions (6 FD, 2 RD, 13 Oct to 27 Nov) put the FD rate at 8.3% or 8.5%. Wint Wealth started 41 of its 94 on 9 to 12 Dec, all bond videos: a man re-tells its Rs 10,000 script (on 12 Dec in a split-screen cut naming a 22-month bond), the sofa couple gained four ads, and 29 end on a \"Sell Anytime\" button. Its 23 image cards read 13 Dec (from the view of fewest impressions) started 15 May and 16 Sep to 24 Oct; none is recent.",
        "india_read": [
            "Language: video, you speak Hinglish in 66 of 68 (one English voice-over, one silent English card) and Wint Wealth in 47 of 60 (13 in English, the sofa couple's 6 among them); image, all 32 of yours and all 34 of its (first cards) are in English.",
            "Timing: Wint Wealth started 30 of its 94 on 7 and 8 Oct 2026 (21 image ads, 9 films), a month before Diwali (8 Nov), 16 on 12 to 24 Oct and 41 on 9 to 12 Dec; you started 37 on 13 Oct to 5 Nov (23 films, 14 image ads), and only one, the RD skit of 3 Nov, names the Diwali sale; then 30 films on 1 to 10 Dec; your oldest two started 4 May.",
            "Destination: every sampled ad of both brands opens an app store listing (Google Play or the App Store); none uses a web page, WhatsApp or a form.",
        ],
        "scripts": A_SCRIPTS,
    },
    "B": {
        "verdict": "Bonds: your edge is image cards, 34 of your 94 ads (first cards only); Stable Money runs none of 11. Your gap: its Papa Explaining series, 7 of 100 ads.",
        "plan": {
            "focus": {"title": "Give your second-income script a third take that says the bond's tenure.",
                      "why": "Second income, 26 of your 94 ads, is your highest-scoring film series; image cards lead only through 23 fewest-impressions cards. Your 12 Dec cut names a 22-month bond only in a strip, under \"No lock-in\".",
                      "basis": "series:B:Second source of income", "evidence": "strong", "effort": "Low",
                      "first_test": "Same script, third presenter, 45 s: say one bond's tenure and payout dates aloud as the app shows them; \"paisa wapas, agar company pay kare\".",
                      "script": 1},
            "start": [
                {"title": "Answer Papa Explaining with a parent-and-child series.",
                 "why": "Papa Explaining is 7 of Stable Money's 100 ads across three products; its bond film has run 200 days, longer than any of your films. Your first-salary skit runs once.",
                 "basis": "series:A:Papa Explaining", "evidence": "strong", "effort": "Medium",
                 "first_test": "Two 45 s episodes, one parent and one adult child: \"bond hota kya hai\" and \"paisa atak toh nahi jaayega\".",
                 "script": 2},
                {"title": "Add a creator \"who should not buy\" episode.",
                 "why": "Your creator's first paid post has run 193 days, your longest-running film; Stable Money names or credits no creator in 100 ads.",
                 "basis": "idea:B:WW-c08", "evidence": "moderate", "effort": "Low",
                 "first_test": "Same creator, 45 s: who should not buy a bond, then one bond on his own screen.",
                 "script": 3},
                {"title": "Try an app walkthrough; neither of you runs one.",
                 "why": "Product or app demo is 0 of your 60 bond videos and 0 of Stable Money's 11.",
                 "basis": "row:V3", "evidence": "thin", "effort": "Low",
                 "first_test": "Screen recording: filter a tenure, read rate, rating and payout schedule; 30 s, Hinglish.",
                 "script": 4},
            ],
            "stop": [
                {"title": "Say \"monthly\" only over a bond that pays monthly.",
                 "why": "23 of your 34 image ads (first cards) say Monthly Interest or Monthly Payouts; 19 of their foot lines name a 3-month bond, four 6, 12 or 14 months. One app screen shows \"Interest Quarterly\".",
                 "basis": "ads:" + ",".join(MONTHLY_IMG + ["2292299894864285"]), "effort": "Low",
                 "first_test": "One card per bond: payout schedule, tenure and rate exactly as that bond's page shows them."},
                {"title": "Put the buyer rule beside every \"Sell Anytime\" button.",
                 "why": "29 of your 41 December films end on a \"Sell Anytime\" button, one after a 22-month bond strip; 44 ad texts say \"No lock-in\". Each card's print says a sale needs a buyer.",
                 "basis": "ads:" + ",".join(SELL + [SELL_IMG]), "effort": "Low",
                 "first_test": "Re-cut the end card: \"Sell Anytime, buyer milne par\" on the button line, and say it once in the voice."},
            ],
        },
        "workhorse_read": "Your highest-scoring series is one 11% image card template, all 34 image ads (first cards only), but it ranks first only through 23 cards from a view of the ads you show least; among films you lean on second income, 26 of your 94 ads in seven ideas (the sofa couple now 6, four added 12 Dec), its Rs 10,000 script 11 in two voices. Stable Money spreads 100 ads over 68 ideas and leans on series: RD as the SIP of FDs, Papa Explaining and its idle-money bond script; its largest product is an FD-backed card (33 of 100), which you do not sell.",
        "now_read": "Your 23 image cards read 13 Dec started 15 May and 16 Sep to 24 Oct (none recent). You started 41 of your 94 on 9 to 12 Dec, all video: four new ideas run as two uploads of identical footage, a 7-ad director skit shows no rate, end card or SEBI strip, and the 11 ads of 12 Dec add four to the sofa couple and a split-screen cut of the man's take. Stable Money started 30 films on 1 to 10 Dec; its 29 image ads read 12 Dec (13 Jul to 18 Nov) and 8 films read 13 Dec (13 Oct to 27 Nov) sell the card, FDs and RD, none bonds.",
        "india_read": [
            "Language: video, you speak Hinglish in 47 of 60 (13 in English, the sofa couple's 6 among them) and Stable Money in 66 of 68 (one English voice-over, one silent English card); image, all 34 of yours (first cards) and all 32 of its are in English.",
            "Timing: you started 30 of your 94 on 7 and 8 Oct 2026 (21 image ads, 9 films), a month before Diwali (8 Nov), 16 on 12 to 24 Oct and 41 on 9 to 12 Dec; Stable Money started 37 on 13 Oct to 5 Nov (23 films, 14 image ads; only its RD skit of 3 Nov names the Diwali sale) and 30 films on 1 to 10 Dec.",
            "Destination: every sampled ad of both brands opens an app store listing (Google Play or the App Store); none uses a web page, WhatsApp or a form.",
        ],
        "scripts": B_SCRIPTS,
    },
    "extras": {
        "source": ("Read from each brand's ad text, transcripts, frames and end-card small print (research/<brand>/concepts.md and the breakdowns), "
                   "and from each website, re-read 11, 12 and 13 Dec 2026 (the card page's benefits picture included). 100 Stable Money ads "
                   "(30 films started 1 to 10 Dec, 29 image ads read 12 Dec, 8 films read 13 Dec) against 94 Wint Wealth ads (41 films started 9 to 12 Dec; 23 image ads read 13 Dec, first cards only); "
                   "read shares, not counts."),
        "product_mix": {
            "A": {"items": [["FD-backed credit card", 33], ["Fixed deposits", 31], ["Recurring deposit (RD)", 25], ["Bonds", 11]],
                  "note": "The card is the largest product in the sample, 33 of 100 (14 videos, 19 image ads); Wint Wealth sells no card, so it is not compared, only shown. Of the 29 image ads read 12 Dec, 16 sell the card, 8 FDs and 5 the RD; of the 30 December films, 13 the RD, 8 the card, 6 FDs and 3 bonds; of the 8 films read 13 Dec, 6 FDs and 2 the RD."},
            "B": {"items": [["Bonds", 94]],
                  "note": "Every ad sells bonds in the app: 60 films (26 framed as second income) and 34 image ads on one 11% card template. Each image ad is dynamic creative with 3 or 4 cards and only the first card was saved, so image counts and descriptions are first cards only (27 distinct). Image claims side by side: 27 of its 34 lead on 11% or 11.75%, each tied in the foot line to one named bond (30 on a 3-month Navi Bond rated A); 14 of Stable Money's 32 lead on a rate, and on 9 the small print makes 8.50% a Senior Citizen rate. Both keep the condition in the small print; bonds and deposits differ, so the rates themselves are not compared. The 7 director-skit ads name no product; bonds are Wint Wealth's only product, so they count here."},
        },
        "contradictions": {
            "A": [
                {"text": "FD ceiling: two films (13 and 20 Oct) call 8.3% India's highest FD rate, four say 8.5% (one of them also calls it India's highest), and the ad text over one 8.3% film says 8.5%; the site says 8.70%, \"India's highest FD rates\". One film says comparing banks gives \"30-40% zyada return\", where 8.5% against the 5-6% another film quotes is 42 to 70% more. A presenter says \"pichle 2 saalon\" and captions \"Last 2 Years\" over a chart dated 13 Nov 2025 to 9 Oct 2026, about 11 months.",
                 "ads": CEIL83 + ["1153974680463849", "1673939567425617", "1625743432027538"]},
                {"text": "Rate labels: 30 of 100 ads show 8.50% while the small print says it is a Senior Citizen rate (at select banks, or for 2Y and 2Y 3M at one small finance bank): 21 films, where no voice says so, and 9 image ads (8 pictures), one headlined QTOPFD3Q over 8.50% beside \"Standard 8.00%\"; two new cards print the same strip. Five RD films end on an FD label. The Diwali-sale RD skit ends on QTOPRD1Q 8.50% and one picture says \"RD returns up to 8.50%\", both Shivalik Small Finance Bank's Senior Citizen rate in the small print, which the RD page lists as \"Coming soon\".",
                 "ads": ["1360779826133616", "28376893855321482", "878936188242410"] + SENIOR[:2] + ["1155359334087790", "1606041777962871"]},
                {"text": "Withdraw any time: seven RD films (six from December, the Diwali-sale skit from 3 Nov) say pause or withdraw \"kabhi bhi\", \"jab chaho\" or \"anytime\"; the legible small print on three of them says premature withdrawal may carry penalties, and the RD page says \"anytime after 7 days of booking\", minus an early withdrawal penalty (1% in its example), and speaks of stopping, not pausing.",
                 "ads": ANYTIME},
                {"text": "Card: one picture says \"The only free credit card you need for domestic lounge access\" with no source; 12 of 33 card ads say \"100% approval\" (7 ad texts, 6 pictures) and 4 texts \"No CIBIL check needed\", where the card small print (on all but two card pictures) says approval is subject to the Bank's terms; the card page's text says neither. Films say \"lifetime free\" with no minimum spend; small print ties it to \"CC Limit Maintenance\". Lounge visits: 10 on one picture, 8 elsewhere and on the site.",
                 "ads": ["3404012889759642", "1111323598488251", "1646669466828779", "948406311403969", "4072829226355530"]},
                {"text": "Bonds and cover: 6 of 11 bond ads carry the headline \"Upto 12% p.a. Fixed Returns with Bonds\", and the 9 Dec take says \"up to 12% per annum\" aloud, while the same ads' text and strips say 9-12%; \"kabhi bhi sell\" sits over a strip that says a sale is subject to a buyer. For deposits, the car film says DICGC pays \"minimum 5 lakh\" and \"woh RBI ki guarantee hai\"; the site says DICGC \"insures up to ₹5 lakh per bank, per depositor\", a ceiling, not a minimum.",
                 "ads": ["1183267224436441", "1094477860035639", "1359085176241049", "2326904344601231"]},
            ],
            "B": [
                {"text": "Sell any time: 29 of the 41 December films end on a \"Sell Anytime\" button (one card: \"Need money back? Sell Anytime\"; one, the 12 Dec cut, right after a strip naming a 22-month bond), an image card started 15 May puts \"Sell Anytime\" in a table with the buyer line beneath it in its smallest type, and 44 ad texts say \"No lock-in\"; that print and the site say a sale is \"subject to availability of buyer\". An older film says \"No questions asked\".",
                 "ads": [SELL_IMG, BOND22, "1632922038037727", "2928029234264890", "2556193758207208"]},
                {"text": "Guarantee wording: the man re-telling the Rs 10,000 script says \"woh bhi wapas milta hai\" (the money you put in comes back) under a banner reading \"*Fixed returns are not guaranteed or assured.\", and says it again in the 12 Dec split-screen cut, whose frames show no banner. An image card carves \"11% FIXED RETURNS\" in stone, and its disclaimer drops the sentence \"Fixed returns do not constitute guaranteed or assured returns\", which the site and the 22 other image cards read 13 Dec keep (first cards).",
                 "ads": MONEYBACK + [STONE]},
                {"text": "Secured: the man-in-a-car film and the money-attracts-money film say the bonds are asset backed, \"So yes, secured\" (8 ads); the man-in-a-car film's own ad text says \"Secured bonds are not risk-free\" and warns of \"delays or loss of capital\", and the other ends on a read-out of credit, market and default risk.",
                 "ads": ["3340406486142467", "2106648713389088", "2185315722062261"]},
                {"text": "Minimum: 26 video ads and 7 image cards say Rs 10,000; one older film says \"sirf 1000 rupay\" over a list showing \"Min. 10k\". The site disagrees with itself: its title and headline strip say \"Start with just ₹1,000\", its FAQ (13 Dec) \"as low as ₹10,000\", so the ads match the FAQ and not the title.",
                 "ads": ["2707367999779364", "1379417083963336", "950483237878001", "1577736273613796"]},
                {"text": "Bond, tenure and name: 30 of the 32 image cards naming a Navi Bond say 3 months and an A rating, one 6 months and A, the Sell Anytime table 6 months and AA-; one card offers 11.75% on a 14-month A- bond (first cards). The first film to name a bond (12 Dec) says \"Navi Finserv | 22 months tenure | A rating | 11% YTM\"; the site's bond list on 13 Dec shows its 11% A-rated Navi Finserv bonds with 49 days and 5 months left, none 22 months. Its strips name the broker \"Fourdegreewater Services Private Limited\", as every film strip read and 24 image cards do; the site and 10 image cards say \"Wint Securities Private Limited (formerly known as Fourdegreewater Services ...)\".",
                 "ads": [BOND22, "950483237878001", "1379417083963336", "1119086460654775"]},
            ],
        },
    },
}
OUT.write_text(json.dumps(persp, indent=1, ensure_ascii=False))
print("perspectives written:", len(A_SCRIPTS), len(B_SCRIPTS))

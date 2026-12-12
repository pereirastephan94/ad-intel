"""Writes research/compare/scaler-school-of-business-vs-mesa/perspectives.json (v4 schema: plan + scripts, shared product).

Usage: python3 make_persp.py <out perspectives.json>
A = Scaler School of Business (SSB, the owner's school, primary reader), B = Mesa School of Business.
Focus product: the full-time PGP on both sides (SSB's PGP in Management & Tech against Mesa's PGP in Startup Leadership).
Rebuilt 12 Dec 2026 on SSB's 60 ads (30 of 20 Nov, 30 of 12 Dec; concepts c01 to c22) against Mesa's 249 (unchanged).
Every figure was checked against comparison.json, research/<brand>/concepts.md, series.json or site.md (SSB's pages and
Mesa's PGP, Ascend and home pages re-read on 12 Dec); check_figures.py re-checks them. SSB scripts follow SSB's own
script rules (7 beats, a number every 25 to 31 words, named companies, operators as faculty, a call to action with
seats, deadline and scholarships, never "MBAs are broken"). Anything neither brand's ads nor site state is a
[placeholder]. No person is named beside a face: speakers are [name].
"""
import json
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
HERE = Path(__file__).resolve().parent
COMP = json.loads((HERE / "comparison.json").read_text())


def ids(k, *ideas):
    return [l for l, a in sorted(COMP["ads"].items(), key=lambda x: x[1]["start_date"]) if a["brand"] == k and a["tags"].get("concept_id") in ideas]


C10, C09, C11, C01, C04, C13, C14, C12, C15, C16, C17 = (ids("A", x) for x in (
    "SSB-c10", "SSB-c09", "SSB-c11", "SSB-c01", "SSB-c04", "SSB-c13", "SSB-c14", "SSB-c12", "SSB-c15", "SSB-c16", "SSB-c17"))
INFO = ids("A", "SSB-c18", "SSB-c20", "SSB-c21") + ids("A", "SSB-c19")
M23, M19, M11, M10, M06, M09, M08 = (ids("B", x) for x in ("MS-c23", "MS-c19", "MS-c11", "MS-c10", "MS-c06", "MS-c09", "MS-c08"))
EARLY = ["954275137769376", "1123141853818596", "2019165079057654", "1484401833870017",
         "1406583844890391", "4572207989702796", "1988157539232937", "1674038534045604"]
HIKE_320 = ["1163126759438797", "1603691031799227", "1852827639172471"]  # c14 aloud, c12 9:16 caption (2 ads)
HIKE_32 = C12 + C16 + C17 + ids("A", "SSB-c18")
OUTCOME_B = ["1488536809855650", "1498875895417529", "1615063316971151", "40210023251944395"]

# ---------------------------------------------------------------- compliance and measures
COMPLIANCE_SSB = [
    "Call it the PGP in Management & Tech, a certificate programme. Never \"MBA\", \"degree\" or \"MBA students\": SSB's site says it is not a university and does not confer degrees.",
    "The hike is \"3.2x average salary hike, Cohort 1\", as the home and /v1/ pages say. Never \"320%\": that would be 4.2x.",
    "Every CTC figure carries its cohort and page on screen (\"19 LPA avg. CTC, Cohort 1\", \"23 LPA current avg. CTC, Cohort 2\", landing page). Scaler's online figures (5,000+ placed, 19 lakh median) are Scaler's online programmes, never SSB's.",
    "Seats only as admissions confirm: 8 ads say 100, the /v1/ page says 150 Seats. No \"only 4%\" and no \"entrance test\": no page states either; admission is a video essay and an industry-leaders interview with a case.",
    "One live deadline, the admission page's on the day of the edit (14 Dec 2026 on 12 Dec; the /v1/ page says 20 Dec, so settle one). Take a dated card down the day after it passes.",
    "Hiring partners: one figure. The landing page says 1,200+, the /v1/ page 500+ across two cohorts.",
    "Scholarships are \"up to 100%\", with \"at the discretion of the Scaler Impact Foundation\" on the end card.",
    "Name every speaker with a role on screen, with written consent; the same for named companies (Mokobara, Zomato, Razorpay, Blinkit).",
]
COMPLIANCE_MESA = [
    "Each outcome figure once, defined, with its cohort: the site's \"₹26 lakh, audited by B2K Analytics across Cohorts 1 and 2\" and 2.8X, not \"upwards of 25 lakhs\" in one ad and \"50 to 60%\" in another.",
    "One count per claim in every ad: partner startups (100, 150 or 500), founders (100 or 200), the khakra brand (20 or 25 lakh a month).",
    "Seats only as admissions confirm: the PGP page said 175 on 19 Nov and gives no count on 12 Dec; the cohort call says 200.",
    "Ascend and the PGP are not university degrees (Mesa's own FAQ); say PGP, never MBA.",
    "Any fee shown is \"exclusive of 18% GST\", as the site says.",
    "Name speakers on screen; an outside investor's endorsement needs his written consent and a label.",
]
MEASURE_SSB = [
    "Hold to 3 seconds and to 15 seconds against the square \"By month 3\" cut (tied for your highest-scoring idea)",
    "Form fills on the minimal landing page (54 of your 60 ads go there) and cost per form",
    "Applications with the fee paid within 14 days of the form",
    "Comments asking \"is it an MBA?\", \"how many seats?\" or \"what is the fee?\", a sign of what the ad left unclear",
]
MEASURE_MESA = [
    "Hold to 3 seconds and to 15 seconds against the square cohort call (your 9-ad control)",
    "Applications started on the PGP page, and MAT bookings",
    "Interview slots booked (the ₹1,500 step) within 14 days",
    "Comments that question a figure (\"which cohort?\", \"100 or 500?\")",
]


def seven(t_rows):
    names = ["Handoff", "Problem", "Bridge", "Product specs", "Experiential proof", "Credibility stack", "Call to action"]
    return [{"t": r["t"], "beat": n, "note": r.get("note", "")} for n, r in zip(names, t_rows)]


# ---------------------------------------------------------------- scripts: SSB (A)
A_SCRIPTS = []

rows = [
    {"t": "0-3 s", "voice": "Scaler School of Business. Our first cohort: a 3.2x average salary hike.",
     "screen": "Big text \"3.2x avg. salary hike, Cohort 1\" with \"Source: [SSB placement report]\". Lower-third: [name], [role], SSB.",
     "note": "Brand and the strongest proof in the first line, with its cohort."},
    {"t": "3-12 s", "voice": "Every recruiter asks the same question. Not where you studied. What have you actually built, sold or shipped? Most graduates have read about business. Few have done it.",
     "screen": "Caption: \"What have you actually built?\"",
     "note": "The problem, without running down the MBA."},
    {"t": "12-15 s", "voice": "At SSB, you build from week one.", "screen": "Cut to students selling on a Bangalore street.",
     "note": "One-line pivot."},
    {"t": "15-22 s", "voice": "18 months, full time, on our Bengaluru campus, with 100+ industry leaders who teach and mentor.",
     "screen": "Text: \"18 months | Full time | Bengaluru\".",
     "note": "Format, length, place, operators who teach."},
    {"t": "22-31 s", "voice": "You run a live D2C brand with a ₹5 lakh revenue target in 6 weeks, and build go-to-market plans for brands like Mokobara.",
     "screen": "Real footage of the D2C stall and the Mokobara session; caption \"₹5L+ target in 6 weeks\".",
     "note": "Named company project, set up first."},
    {"t": "31-38 s", "voice": "Cohort 1's average CTC: 19 LPA. Cohort 2 is at 23 LPA today. Scaler has been in education since 2016.",
     "screen": "Text: \"19 LPA avg. CTC, Cohort 1\" / \"23 LPA current avg. CTC, Cohort 2\" with the page named.",
     "note": "Two cohort figures, each labelled; tenure."},
    {"t": "38-45 s", "voice": "[Seats] seats. Applications close [next deadline]. Scholarships up to 100%. Apply now, link below.",
     "screen": "End card: \"PGP in Management & Tech\", [seats] seats, \"Apply by [next deadline]\", \"Scholarships up to 100%*\".",
     "note": "Scarcity, deadline, incentive, one action."},
]
A_SCRIPTS.append({
    "title": "Proof first: open on Cohort 1's 3.2x, cohort and source on screen",
    "persona": "22 to 27, a graduate or 1 to 3 years into a job, weighing a business school, who wants proof of outcomes before anything else.",
    "why": "Mesa states a graduate outcome in 30 of its 93 PGP ads, and its site calls its 26 lakh average audited. Your December films say a hike in 8 of your 56 PGP ads, as 3.2x or 320%, with no cohort or source on screen.",
    "evidence_ads": OUTCOME_B[:3] + [C12[0], C14[0]],
    "format": "Programme or careers lead to camera, vertical, one-camera set, cut to real campus footage for the proof beat",
    "length": "45 seconds",
    "language": "English",
    "openings": [
        "Scaler School of Business. Our first cohort: a 3.2x average salary hike.",
        "Cohort 1 averaged 19 LPA. Cohort 2 is at 23. Here's what they did.",
        "3.2x. That's the average salary hike of our first cohort.",
    ],
    "beats": seven(rows), "script": rows,
    "on_screen": "Every figure with its cohort and page; the speaker's name and role from the first second. 3.2x, never 320%. No MBA comparison.",
    "end_card": "SSB logo, \"PGP in Management & Tech\", \"18-Month | Full-Time | Bangalore Campus\", [seats] seats, \"Apply by [next deadline]\", \"Scholarships up to 100%*\", \"*At the discretion of the Scaler Impact Foundation. Certificate programme.\"",
})

rows = [
    {"t": "0-3 s", "voice": "Scaler School of Business is picking its next [seats] students. Here's who we want.",
     "screen": "Caption: \"[Seats] seats. PGP in Management & Tech.\" Lower-third: [name], [admissions role], SSB.",
     "note": "Brand and scarcity at once; the seat count admissions confirm."},
    {"t": "3-12 s", "voice": "Not the best marks. People who've sold something, built something or run a side hustle. You send a video essay, then meet industry leaders for an interview with a case.",
     "screen": "Captions: \"Sold something?\" / \"Built something?\" / \"Video essay + interview with a case\".",
     "note": "Who it is for, and how they are picked, as the admission page says. No test, no 4%."},
    {"t": "12-15 s", "voice": "Because the PGP is built for doers.", "screen": "Cut to a pitch in a classroom.",
     "note": "Pivot."},
    {"t": "15-22 s", "voice": "18 months, full time, in Bengaluru, with a 3 to 6 month internship and 100+ industry leaders who teach.",
     "screen": "Text: \"18 months | Internship built in | 100+ industry leaders\".",
     "note": "Specs and who teaches."},
    {"t": "22-31 s", "voice": "Term 1, you're on Bangalore streets selling to real customers. By graduation, you've launched 3 real AI products.",
     "screen": "Street-selling footage; caption \"3 AI products\".",
     "note": "What students do."},
    {"t": "31-38 s", "voice": "Our first cohort saw a 3.2x average salary hike. Scaler has been in education since 2016.",
     "screen": "Text: \"3.2x avg. salary hike, Cohort 1\" with source / \"Since 2016\".",
     "note": "Outcome with its cohort; tenure."},
    {"t": "38-45 s", "voice": "[Seats] seats. Apply by [next deadline]. Apply early: it raises your chance at a scholarship of up to 100%.",
     "screen": "End card with the date and \"Scholarships up to 100%*\".",
     "note": "Seats, deadline, scholarship, said aloud."},
]
A_SCRIPTS.append({
    "title": "The cohort call, fixed: seats admissions confirm, one date, scholarships aloud",
    "persona": "Someone who already knows SSB and Mesa and is deciding where to apply this month; needs a reason to apply now.",
    "why": "Your four December recruitment calls (8 ads) say 100 seats where the /v1/ page says 150, add an \"only 4%\" and an \"entrance test\" no page states, and name no date or scholarship. Mesa's cohort call runs as 9 ads and 16 versions.",
    "evidence_ads": C13[:1] + C12[:1] + C14 + C15 + M23[:2],
    "format": "Admissions lead to camera, one room, two angles, captions on, vertical and square",
    "length": "45 seconds",
    "language": "English",
    "openings": [
        "Scaler School of Business is picking its next [seats] students. Here's who we want.",
        "[Seats] seats. One deadline: [next deadline]. Here's how to get one.",
        "No test score. A video essay and one interview. [Seats] seats. That's SSB admissions.",
    ],
    "beats": seven(rows), "script": rows,
    "on_screen": "The seat count only as admissions confirm it; the deadline from the admission page on the day of the edit. No \"only 4%\", no \"entrance test\".",
    "end_card": "\"PGP in Management & Tech\", [seats] seats, \"Apply by [next deadline]\", \"Scholarships up to 100%*\", Apply now.",
})

rows = [
    {"t": "0-3 s", "voice": "Day one at Scaler School of Business: you're on the streets of Bangalore, selling.",
     "screen": "Caption: \"Day 1\". Lower-third: [name], [role], SSB.",
     "note": "Brand, the first milestone, the speaker named with a role."},
    {"t": "3-12 s", "voice": "Most people learn business in a classroom for 2 years and meet a real customer after. Here it's the other way round.",
     "screen": "Caption: \"Customers first\".",
     "note": "The problem, as a contrast in order, not an attack."},
    {"t": "12-15 s", "voice": "Here's your first 6 months.", "screen": "Timeline graphic: Day 1 / Week 6 / Month 6.",
     "note": "Pivot."},
    {"t": "15-22 s", "voice": "It's an 18-month, full-time PGP in Bengaluru, mentored by leaders from McKinsey, Zomato, Razorpay and Apple.",
     "screen": "Text: \"18 months | Full time | Bengaluru\".",
     "note": "Specs; operators named as in your own timeline film."},
    {"t": "22-31 s", "voice": "Week 6: your D2C brand chasing a ₹5 lakh revenue target. Month 6: you're pitching your business to [named VC firm].",
     "screen": "Real footage of each step; caption \"Week 6: ₹5L+ target\" / \"Month 6: investor pitch\".",
     "note": "One named company per step; define every rupee figure."},
    {"t": "31-38 s", "voice": "Our first cohort: a 3.2x average salary hike. Scaler: in education since 2016.",
     "screen": "Text: \"3.2x avg. salary hike, Cohort 1\" with source / \"Since 2016\".",
     "note": "Outcome and tenure."},
    {"t": "38-45 s", "voice": "The next [seats] students start [batch start]. Apply by [next deadline], scholarships up to 100%. Apply now.",
     "screen": "End card with seats, date and scholarship line.",
     "note": "Spoken ask with all three levers."},
]
A_SCRIPTS.append({
    "title": "By month 3: the timeline series, one named company per step",
    "persona": "21 to 26, a recent graduate who wants speed and responds to concrete milestones more than to arguments.",
    "why": "Tied for your highest-scoring idea: the timeline film runs as 6 ads and 8 versions in three cuts, from day one on Bangalore streets to investors by month 6. The speaker has a name and no role, \"50 lakh\" is never defined, and nothing is asked aloud.",
    "evidence_ads": C10[:3],
    "format": "Speaker to camera on campus and in the city, fast cuts to real footage of each step, vertical first, square cut from it",
    "length": "45 seconds",
    "language": "English",
    "openings": [
        "Day one at Scaler School of Business: you're on the streets of Bangalore, selling.",
        "Week 6 at SSB: your own D2C brand, with a ₹5 lakh target.",
        "Month 6 at SSB: you're pitching investors. Here's how you get there.",
    ],
    "beats": seven(rows), "script": rows,
    "on_screen": "Name and role under the speaker in every episode; each step shown with real footage of that step. Drop \"more experience than most MBA graduates\".",
    "end_card": "\"PGP in Management & Tech\", \"18-Month | Full-Time | Bangalore Campus\", [seats] seats, \"Apply by [next deadline]\", \"Scholarships up to 100%*\".",
})

rows = [
    {"t": "0-3 s", "voice": "Preparing for CAT? Good. Scaler School of Business doesn't need your test score.",
     "screen": "Caption: \"No CAT score needed\". Lower-third: [name], [admissions role], SSB.",
     "note": "The strongest claim for MBA aspirants, first."},
    {"t": "3-12 s", "voice": "A percentile tells a school how you did in a 2-hour test. It says nothing about whether you can sell, lead a team or build something people pay for.",
     "screen": "Caption: \"2 hours vs what you've built\".",
     "note": "The problem is the test, not the MBA."},
    {"t": "12-15 s", "voice": "So we look at what you've done.", "screen": "Cut to an interview room.",
     "note": "Pivot."},
    {"t": "15-22 s", "voice": "Your application and a video essay, then an interview with industry leaders, with a case. Results in 3 to 5 days.",
     "screen": "Steps: \"Application + video essay\" / \"Interview with a case\" / \"Result in 3 to 5 days\".",
     "note": "The admission page's steps; no entrance test."},
    {"t": "22-31 s", "voice": "Once you're in: 18 months in Bengaluru, a D2C brand with a ₹5 lakh target in 6 weeks, and GTM plans for brands like Mokobara.",
     "screen": "D2C stall and Mokobara session footage.",
     "note": "Specs and what students do."},
    {"t": "31-38 s", "voice": "Cohort 1's average CTC was 19 LPA, with a 3.2x average salary hike.",
     "screen": "Text: \"19 LPA avg. CTC, Cohort 1\" / \"3.2x avg. salary hike, Cohort 1\" with source.",
     "note": "Outcome with its cohort."},
    {"t": "38-45 s", "voice": "[Seats] seats. Apply by [next deadline], scholarships up to 100%. Keep your CAT plan, and apply here too.",
     "screen": "End card: \"No CAT score needed\", seats, date, scholarships.",
     "note": "Ask that does not ask them to give anything up."},
]
A_SCRIPTS.append({
    "title": "No CAT score needed: the admissions explainer for MBA aspirants",
    "persona": "22 to 26, preparing for CAT or GMAT, wants an MBA and will defend that choice if an ad mocks it.",
    "why": "17 of your 56 PGP ads open by calling the MBA or college outdated, dead or not enough, and a December film tells viewers MBAs are outdated with a negative value; your own rules say this backfires. Mesa takes on the entrance test instead, in a 4-ad CAT video.",
    "evidence_ads": C01[:1] + C17[:1] + C04[:1] + M08[1:3],
    "format": "Admissions lead to camera, then the interview room and campus footage, vertical",
    "length": "45 seconds",
    "language": "English",
    "openings": [
        "Preparing for CAT? Good. Scaler School of Business doesn't need your test score.",
        "No CAT score needed. A video essay and an interview with industry leaders instead.",
        "Your percentile isn't your profile. Here's how SSB admits people.",
    ],
    "beats": seven(rows), "script": rows,
    "on_screen": "No line that mocks the MBA, MBA colleges or their graduates. Say \"PGP\", never \"MBA\". No \"entrance test\": the admission page has none.",
    "end_card": "\"No CAT score needed\", \"PGP in Management & Tech\", [seats] seats, \"Apply by [next deadline]\", \"Scholarships up to 100%*\".",
})

rows = [
    {"t": "0-3 s", "voice": "Yaar, ek baat bolun? Main jab bhi hire karta hoon, 1 cheez dekhta hoon: skills.",
     "screen": "Lower-third: [name], [role, company]. Captions in Roman script.",
     "note": "Speaker named with a role; Hinglish from the first word."},
    {"t": "3-12 s", "voice": "College ka naam nahi, marks nahi. Kya tum bech sakte ho? Team chala sakte ho? Zyada tar log yeh kabhi try hi nahi karte.",
     "screen": "Caption: \"Bech sakte ho? Team chala sakte ho?\"",
     "note": "The problem, about skills, not about the MBA."},
    {"t": "12-15 s", "voice": "Isliye Scaler School of Business alag hai.", "screen": "SSB campus.",
     "note": "Brand pivot."},
    {"t": "15-22 s", "voice": "18 mahine, full time, Bengaluru campus. 100 se zyada industry leaders padhate hain.",
     "screen": "Text: \"18 months | Full time | Bengaluru\".",
     "note": "Specs and operators."},
    {"t": "22-31 s", "voice": "Students 6 hafte mein apna D2C brand chalate hain, ₹5 lakh ke target ke saath, aur Mokobara jaise brands ke liye GTM plan banate hain.",
     "screen": "Stall footage; caption \"₹5L+ target, 6 weeks\".",
     "note": "Named project."},
    {"t": "31-38 s", "voice": "Pehle cohort ka average salary hike: 3.2x. Average CTC: 19 LPA.",
     "screen": "Text with cohort and source.",
     "note": "Outcome, with its cohort."},
    {"t": "38-45 s", "voice": "Sirf [seats] seats. Last date [next deadline]. Scholarships 100% tak. Abhi apply karo.",
     "screen": "End card in English with the same figures.",
     "note": "All three levers, in Hinglish throughout."},
]
A_SCRIPTS.append({
    "title": "Hinglish to camera: a hirer on why he looks at skills, all in Hinglish",
    "persona": "22 to 27, from a Hindi-speaking city, more at ease in Hinglish than in English, sceptical of polished B-school ads.",
    "why": "Your three Hinglish ideas run as 9 of your 56 PGP ads and 17 versions; all 67 of Mesa's PGP videos are in English. No Hinglish speaker of yours has a role on screen, and one film tells viewers MBA colleges teach only case studies.",
    "evidence_ads": C09[:2] + C16[:1] + C11[:1],
    "format": "One speaker to camera, one take, two angles, Roman-script captions, vertical",
    "length": "45 seconds",
    "language": "Hinglish",
    "openings": [
        "Yaar, ek baat bolun? Main jab bhi hire karta hoon, 1 cheez dekhta hoon: skills.",
        "College ka naam? Mujhe farak nahi padta. Skills dikhao.",
        "6 hafte mein ₹5 lakh ka target. Yeh hai Scaler School of Business.",
    ],
    "beats": seven(rows), "script": rows,
    "on_screen": "Keep the whole script in Hinglish; no switch to English halfway. The speaker's name and role on screen, with consent.",
    "end_card": "English card: \"PGP in Management & Tech\", [seats] seats, \"Apply by [next deadline]\", \"Scholarships up to 100%*\".",
})

rows = [
    {"t": "0-3 s", "voice": "Considering an MBA? Hear from Scaler School of Business first: live, [day], [date], 7 pm.",
     "screen": "Caption: \"FREE INFO SESSION, [day] [date], 7 PM IST\". Lower-third: [name], [admissions role], SSB.",
     "note": "The session, its date and that it is free, in the first line."},
    {"t": "3-12 s", "voice": "In one live session you'll hear who teaches, what you build in 18 months and where our first cohort went.",
     "screen": "Three captions: \"Who teaches\" / \"What you build\" / \"Where they went\".",
     "note": "The three questions the main ads leave open."},
    {"t": "12-15 s", "voice": "Bring your questions on the application.", "screen": "Cut to the presenter at the desk.",
     "note": "Pivot to the viewer."},
    {"t": "15-22 s", "voice": "The PGP: 18 months, full time, Bengaluru campus, taught by 100+ industry leaders.",
     "screen": "Text: \"18 months | Full time | Bengaluru\".",
     "note": "Specs."},
    {"t": "22-31 s", "voice": "You'll see the D2C challenge, with a ₹5 lakh target in 6 weeks, and the 3 AI products every student launches.",
     "screen": "Stall and product footage.",
     "note": "Proof of the build."},
    {"t": "31-38 s", "voice": "Cohort 1: a 3.2x average salary hike. Ask us how.",
     "screen": "Text: \"3.2x avg. salary hike, Cohort 1\" with source.",
     "note": "One outcome, labelled."},
    {"t": "38-45 s", "voice": "[Day], [date], 7 pm. Register now, link below.",
     "screen": "End card: date and time, \"Register\" button, \"Free\".",
     "note": "Dated ask, the right button."},
]
A_SCRIPTS.append({
    "title": "Info session with a date: day, date and \"free\" said and printed",
    "persona": "A CAT taker or graduate who is not ready to apply but will give an hour to an online session.",
    "why": "Three of your four December info-session films say \"this Thursday at 7pm\" with no date, under an \"Apply now\" button; only the masterclass prints its date (Tuesday 15 December) and only one says free.",
    "evidence_ads": INFO,
    "format": "The admissions presenter at the white desk, one take, captions on, vertical and 16:9",
    "length": "40 to 45 seconds",
    "language": "English",
    "openings": [
        "Considering an MBA? Hear from Scaler School of Business first: live, [day], [date], 7 pm.",
        "[Day], [date], 7 pm: a free hour on how SSB admits, teaches and places.",
        "Before you choose a B-school, ask three questions. We answer them live on [date].",
    ],
    "beats": seven(rows), "script": rows,
    "on_screen": "The weekday and the date, every time; \"Free\" only if it is. A Register button, not Apply now.",
    "end_card": "\"FREE INFO SESSION\", [day] [date], 7 PM IST, Register.",
})

for s in A_SCRIPTS:
    s.setdefault("compliance", COMPLIANCE_SSB)
    s.setdefault("measure", MEASURE_SSB)

# ---------------------------------------------------------------- scripts: Mesa (B)
B_SCRIPTS = []


def six(rows_):
    names = ["Hook", "Problem", "Mechanism", "Proof", "Offer", "Call to action"]
    return [{"t": r["t"], "beat": n, "note": r.get("note", "")} for n, r in zip(names, rows_)]


rows = [
    {"t": "0-3 s", "voice": "We are looking for [seats] people for the next cohort at Mesa.", "screen": "Caption: \"[Seats] seats\". Lower-third: [name], [role], Mesa.", "note": "Seats only as admissions confirm."},
    {"t": "3-12 s", "voice": "People who would rather build a company, or lead inside a startup, than sit in a back-office role.", "screen": "Caption: \"Build or lead\".", "note": "Who it is for."},
    {"t": "12-24 s", "voice": "12 months, full time, in Bangalore: a curriculum taught by business experts, live projects with startups, and a business you build from scratch.", "screen": "Three captions, one per pillar.", "note": "The three ways, as today."},
    {"t": "24-32 s", "voice": "Our graduates average a 26 lakh CTC, audited across Cohorts 1 and 2.", "screen": "\"₹26L average CTC, Cohorts 1 and 2, audited by B2K Analytics\".", "note": "One figure, defined as the site defines it."},
    {"t": "32-38 s", "voice": "Round 1 closes [Round 1 date].", "screen": "\"Round 1 closes [date]\"", "note": "A date, from the PGP page that day."},
    {"t": "38-42 s", "voice": "Take the MAT and apply now.", "screen": "End card: PGP in Startup Leadership, Apply now.", "note": "Spoken ask."},
]
B_SCRIPTS.append({
    "title": "The cohort call, now with the round date and the ask",
    "persona": "1 to 5 years into work, already curious about startups, who needs a reason to apply this round.",
    "why": "Your cohort call is your highest-scoring PGP idea, 9 ads and 16 versions, and ends \"apply fast\" with no date. It says 200 people; your PGP page said 175 seats on 19 Nov and gives no count on 12 Dec.",
    "evidence_ads": M23[:3],
    "format": "The same speaker and room as the cohort call, two angles, captions on, square and vertical",
    "length": "42 seconds", "language": "English",
    "openings": ["We are looking for [seats] people for the next cohort at Mesa.", "Round 1 closes [Round 1 date]. Here's who we want.", "Mesa's next cohort: people who want to build."],
    "beats": six(rows), "script": rows,
    "on_screen": "The round date and one sourced outcome; a seat count only if admissions confirm one.",
    "end_card": "PGP in Startup Leadership & Entrepreneurship, \"Round 1 closes [date]\", Apply now.",
})
rows = [
    {"t": "0-3 s", "voice": "Week 1 at Mesa, I was selling on the street.", "screen": "Caption: \"Week 1\". Lower-third: [student name], PGP, Cohort [n].", "note": "The student speaks, first person."},
    {"t": "3-12 s", "voice": "Before Mesa I was [previous role]. I'd never sold anything.", "screen": "Old photo at work.", "note": "Where they started."},
    {"t": "12-24 s", "voice": "Week 8: our team's business hit [our revenue] in sales. Month [n]: I was presenting to [named founder or VC].", "screen": "Timeline: Week 1 / Week 8 / Month [n].", "note": "Steps with real figures from that student."},
    {"t": "24-32 s", "voice": "Now I'm [role] at [company].", "screen": "Caption with the role and company, with consent.", "note": "The outcome, this student's own."},
    {"t": "32-38 s", "voice": "Applications for the next cohort close [Round 1 date].", "screen": "\"Round 1 closes [date]\"", "note": "A date from the site."},
    {"t": "38-42 s", "voice": "Apply now.", "screen": "End card.", "note": "Spoken ask."},
]
B_SCRIPTS.append({
    "title": "A student's year, month by month, told by the student",
    "persona": "23 to 28, considering a career switch, who trusts a peer more than staff.",
    "why": "SSB's highest-scoring idea walks a year month by month, from day one on the street to investors by month 6, in 6 ads and three cuts. Your only student voice is one 5-ad video; undergraduate students are talked about and speak in none.",
    "evidence_ads": C10[:2] + M10[:2],
    "format": "Student to camera, cut to footage of each step, vertical",
    "length": "42 seconds", "language": "English",
    "openings": ["Week 1 at Mesa, I was selling on the street.", "8 weeks into Mesa, our team had real customers.", "A year ago I was [previous role]. Here's every step."],
    "beats": six(rows), "script": rows,
    "on_screen": "Every figure is this student's own, with consent; the student is named on screen.",
    "end_card": "PGP in Startup Leadership & Entrepreneurship, \"Round 1 closes [date]\", Apply now.",
})
rows = [
    {"t": "0-3 s", "voice": "I'm [name], I run careers at Mesa. Here's our placement number, and where it comes from.", "screen": "Lower-third: [name], [careers role], Mesa.", "note": "Named speaker, first line."},
    {"t": "3-12 s", "voice": "You'll see a lot of salary numbers in B-school ads. Ask which cohort, and who checked.", "screen": "Caption: \"Which cohort? Who checked?\"", "note": "The doubt the viewer already has."},
    {"t": "12-24 s", "voice": "Our graduates average a 26 lakh CTC across Cohorts 1 and 2, audited, and 58% went into founder-facing roles.", "screen": "\"₹26L average CTC, audited by B2K Analytics\" / \"58% founder-facing roles\".", "note": "Two site figures, defined."},
    {"t": "24-32 s", "voice": "[Number] partner startups. That's the number in our placement report.", "screen": "One partner count, as the report states it.", "note": "One count, everywhere."},
    {"t": "32-38 s", "voice": "Round 1 closes [Round 1 date].", "screen": "\"Round 1 closes [date]\"", "note": "A date."},
    {"t": "38-42 s", "voice": "Read the report, then apply.", "screen": "End card: Download placement report / Apply now.", "note": "Ask."},
]
B_SCRIPTS.append({
    "title": "Named careers lead, one sourced figure: the placement number and where it comes from",
    "persona": "A sceptic comparing B-school placement claims who has seen too many unsourced numbers.",
    "why": "30 of your 93 PGP ads state a graduate outcome, but the figures disagree: 100% placements, upwards of 25 lakhs, 50 to 60% rises, 2.8x; startups hiring are 100, 150 or 500. Your careers lead is unnamed in 4 ads.",
    "evidence_ads": M06[1:2] + M09[:1] + ["40210023251944395", "1615063316971151"],
    "format": "Careers lead to camera, one take, the report page on screen, vertical",
    "length": "42 seconds", "language": "English",
    "openings": ["I'm [name], I run careers at Mesa. Here's our placement number, and where it comes from.", "26 lakh average CTC. Here's which cohorts, and who checked.", "Ask every B-school one question: which cohort?"],
    "beats": six(rows), "script": rows,
    "on_screen": "Only figures the placement report states, each with its cohort.",
    "end_card": "\"₹26L average CTC, Cohorts 1 and 2\", Apply now.",
})
rows = [
    {"t": "0-3 s", "voice": "Ascend: Mesa's PGP for people who keep their job.", "screen": "Gold Ascend caption; lower-third: [name], [role].", "note": "Say Ascend aloud, first line."},
    {"t": "3-12 s", "voice": "You've mastered your role. Now you want to lead the whole business, without quitting.", "screen": "Caption: \"Keep your job\".", "note": "The audience call-out."},
    {"t": "12-24 s", "voice": "12 months of weekends, about 10 hours a week, with three campus weekends in Bangalore.", "screen": "Week grid: Sat / Sun / one evening.", "note": "The site's schedule."},
    {"t": "24-32 s", "voice": "In your first 8 weeks, your team runs a real business with a ₹5 lakh sales target.", "screen": "Caption: \"₹5L+ target, 8 weeks\".", "note": "The site's build claim, defined."},
    {"t": "32-38 s", "voice": "The next round closes [round date]. [Scholarship line].", "screen": "\"Round closes [date]\" / [scholarship line]", "note": "Date and scholarship as the page states them on the day."},
    {"t": "38-42 s", "voice": "Apply to Ascend now.", "screen": "End card in gold.", "note": "Spoken ask."},
]
B_SCRIPTS.append({
    "title": "Ascend by name: weekends, 10 hours a week, keep your job, said aloud",
    "persona": "25 to 38, mid-career, will not quit a salary, has seen the \"don't quit your job\" image ads.",
    "why": "Your Ascend shoot runs as 32 ads across six ideas and the speech never says Ascend; the quit-your-job image cards add 32 more. One image idea says the early bird closes 26 November, your Ascend page 29 Nov; both dates have passed.",
    "evidence_ads": ids("B", "MS-c13")[:2] + ids("B", "MS-s05")[:2],
    "format": "Ascend speaker to camera, the same set, vertical, gold captions",
    "length": "42 seconds", "language": "English",
    "openings": ["Ascend: Mesa's PGP for people who keep their job.", "Keep your job. Learn the whole business. That's Ascend.", "10 hours a week, 12 months of weekends: Ascend."],
    "beats": six(rows), "script": rows,
    "on_screen": "Ascend named in voice and caption; one round date, the site's on the day.",
    "end_card": "Ascend: Hybrid PGP in Business, AI & Entrepreneurship, \"Round closes [date]\", Apply now.",
})
for s in B_SCRIPTS:
    s.setdefault("compliance", COMPLIANCE_MESA)
    s.setdefault("measure", MEASURE_MESA)

SER_A_MBA = "series:A:Openings that run down the MBA"
SER_A_HIN = "series:A:Hinglish films"
SER_B_OUT = "series:B:Graduate outcomes, in figures or named alumni"
FIX_IDS = EARLY + C12 + C13 + C14 + C15 + C17

persp = {
    "A": {
        "verdict": "Full-time PGP: Mesa runs 26 image ads; you run none of 56. Your edge: Hinglish films, 9 of 56; Mesa's 67 PGP videos are English.",
        "plan": {
            "focus": {"title": "Put one sourced outcome on screen: 3.2x, Cohort 1.",
                      "why": "Mesa states a graduate outcome in 30 of its 93 PGP ads. You say a hike in 8 of 56, as 3.2x or 320%, never with cohort or source.",
                      "basis": SER_B_OUT, "evidence": "strong", "effort": "Low",
                      "first_test": "Recut the over-100 recruitment film: \"3.2x average salary hike, Cohort 1\" on screen with its source; 320% out of the 9:16 cut.",
                      "script": 1},
            "start": [
                {"title": "Make the Hinglish films a series, roles on screen.",
                 "why": "Your three Hinglish ideas run as 9 of your 56 PGP ads and 17 versions; none of Mesa's 67 PGP videos is in Hinglish. No Hinglish speaker of yours has a role on screen.",
                 "basis": SER_A_HIN, "evidence": "strong", "effort": "Low",
                 "first_test": "One hirer to camera in Hinglish, 45 seconds, Roman-script captions, role on screen, ending on seats, date and scholarships.",
                 "script": 5},
                {"title": "Make \"By month 3\" a series, role on screen.",
                 "why": "Tied for your highest-scoring idea: 6 ads, 8 versions, three cuts, day one on Bangalore streets to investors by month 6. The speaker has a name and no role; nothing is asked aloud.",
                 "basis": "idea:A:SSB-c10", "evidence": "strong", "effort": "Medium",
                 "first_test": "Recut the square version: role under the name, \"50 lakh rupees\" defined, a spoken close with seats, deadline and scholarships.",
                 "script": 3},
                {"title": "Start PGP image ads; Mesa runs 26, you none.",
                 "why": "Mesa runs 26 image ads for its full-time PGP, 15 of them product or people across 11 ideas. Neither of your two pulls, 60 ads, held an image ad.",
                 "basis": "row:I2", "evidence": "moderate", "effort": "Low",
                 "first_test": "Three image ads: 3.2x with Cohort 1 and source, a dated deadline and scholarships card, a still of the Mokobara project."},
            ],
            "stop": [
                {"title": "Stop telling MBA aspirants that MBAs are outdated.",
                 "why": "17 of your 56 PGP ads open by calling the MBA or college outdated, dead or not enough; a December film says MBAs are outdated, their value negative. Your own rules say this backfires.",
                 "basis": SER_A_MBA, "evidence": "strong", "effort": "Low",
                 "first_test": "Recut the \"outdated\" and \"What does MBA stand for?\" films to open on \"No CAT score needed\", the FAQ's point; keep their middles.",
                 "script": 4},
                {"title": "Fix the passed date, the seat count and 320% today.",
                 "why": "8 ads still show the 1 November early bird; the site says 14 or 20 December. 8 say 100 seats, /v1/ says 150; 6 say only 4%, on no page; 3 say 320%, which is 4.2x.",
                 "basis": "ads:" + ",".join(FIX_IDS), "effort": "Low",
                 "first_test": "Today: drop the dated headline on 4 ads, recut 4 end cards, say 3.2x for 320%, seats as admissions confirm.",
                 "script": 2},
            ],
        },
        "workhorse_read": "You spread 60 ads over 22 ideas: the timeline film carries 6 (10%), the three largest 16 (27%); your largest series reuse one film in two shapes (20 ads) and open by running down the MBA (17). Mesa's PGP leans on the cohort call (9 ads) and one investor recording (11); 127 of its 249 ads sell part-time Ascend.",
        "now_read": "Your 60 ads came in two bursts: 25 started 17 to 19 Nov and 30 on 5 to 10 Dec (11 on 9 Dec), all with days live under 30 when read. Mesa started 191 of its 249 on 16 to 19 Nov and was not pulled again, so its December is not known.",
        "india_read": [
            "Language: video, you speak English in 51 of 60 and Hinglish in 9 (three ideas); Mesa speaks English in all 126 videos. Image: you have none; Mesa's 115 tagged image ads are in English.",
            "Timing: your December films started 5 to 10 Dec, days before the early bird the admission page gives (14 Dec 2026; /v1/ says 20 Dec); Mesa's ads were read 18 and 19 Nov, after Diwali (8 Nov 2026). No other festival date is checked here.",
            "Destination: 54 of your 60 ads go to scaler.com/school-of-business/minimal-landing/, 2 to its /v1/ page (150 seats, 20 Dec) and 4 to registration links; Mesa sends each programme to its own pages: PGP 93, Ascend 127, Undergraduate 29.",
        ],
        "scripts": A_SCRIPTS,
    },
    "B": {
        "verdict": "Full-time PGP: SSB runs Hinglish films, 9 of its 56 PGP ads; your 67 PGP videos are all English. Your edge: image ads, 26 of your 93, SSB none.",
        "plan": {
            "focus": {"title": "Give the cohort call a spoken round date.",
                      "why": "Your highest-scoring PGP idea, 9 ads and 16 versions, calls for 200 people for the fifth cohort and ends \"apply fast\" with no date. Your PGP page now says Round 1 closes 20 Dec.",
                      "basis": "idea:B:MS-c23", "evidence": "strong", "effort": "Low",
                      "first_test": "Recut the square cohort call: the round date as the PGP page states it that day; a seat count only if admissions confirm one.",
                      "script": 1},
            "start": [
                {"title": "Walk one student through the year, month by month.",
                 "why": "SSB's highest-scoring idea runs as 6 ads and 8 versions in three cuts: day one on Bangalore streets, a D2C brand by month 3, investors by month 6. No PGP idea of yours walks the year in steps.",
                 "basis": "idea:A:SSB-c10", "evidence": "strong", "effort": "Medium",
                 "first_test": "One PGP student to camera, 42 seconds: week 1, week 8, month [n], each with footage and the student's own figures.",
                 "script": 2},
                {"title": "Name the investor and your staff on screen.",
                 "why": "Your investor recording runs as 11 ads in two edits, one opening on \"200 plus startups\", one on 5 lakhs in 8 weeks; he is never named on screen.",
                 "basis": "series:B:One investor recording, two edits", "evidence": "strong", "effort": "Low",
                 "first_test": "Add a name and role card in the first 3 seconds of the 8 cold-open ads, with his written consent.",
                 "script": 3},
                {"title": "Test one Hinglish cut.",
                 "why": "SSB's three Hinglish ideas run as 9 of its 56 PGP ads and 17 versions; all 126 of your videos are in English.",
                 "basis": SER_A_HIN, "evidence": "strong", "effort": "Low",
                 "first_test": "A Hinglish cut of the careers lead's placement answer, 40 seconds, captions in Roman script."},
            ],
            "stop": [
                {"title": "Settle one count per claim across your ads.",
                 "why": "Startups hiring from you are 100, 150 or 500 by ad; one student brand does 20 or 25 lakh a month; the 5 lakh line has no stated scope.",
                 "basis": "ads:40210023251944395,4585145681703758,1498875895417529,1634433821103521,1885584672793111,1512248814079802",
                 "effort": "Low",
                 "first_test": "Take the placement report's figure for each and recut the careers-lead, khakra and salary-rise videos first.",
                 "script": 3},
            ],
        },
        "workhorse_read": "In your 93 full-time PGP ads the cohort call carries 9 (10%), the three largest 24 (26%). Across all 249, Ascend leads: 32 quit-your-job image cards and a 32-ad interview shoot. SSB's 60 ads sit on 22 ideas, led by its 6-ad timeline film; in December it added four recruitment calls of its own, built on \"100\" (8 ads).",
        "now_read": "191 of your 249 sampled ads started on 16 to 19 Nov, 93 of them Ascend on 17 Nov; your ads were not pulled again. SSB started 30 more on 5 to 10 Dec, 11 of them on 9 Dec, all for the PGP or its info sessions.",
        "india_read": [
            "Language: video, you speak English in all 126; SSB speaks English in 51 of 60 and Hinglish in 9. Image: your 115 tagged image ads are in English; SSB's sample has no image ads.",
            "Timing: your ads were read 18 and 19 Nov, after Diwali (8 Nov 2026); SSB's December films started 5 to 10 Dec, before its early bird closes 14 Dec (20 Dec on its /v1/ page). No other festival date is checked here.",
            "Destination: you send each programme to its own pages (PGP 93, Ascend 127, Undergraduate 29); 54 of SSB's 60 go to one page, scaler.com/school-of-business/minimal-landing/, and 4 to registration links.",
        ],
        "scripts": B_SCRIPTS,
    },
    "extras": {
        "source": "Read from each brand's ads by hand (research/<brand>/concepts.md) and from each brand's website (research/<brand>/site.md: SSB read 22 Nov and 12 Dec 2026; Mesa's saved text of 19 and 20 Nov, its PGP, Ascend and home pages re-read 12 Dec). The two samples differ in size and date: SSB 60 ads read 20 Nov and 12 Dec; Mesa 249 of about 320 read 18 and 19 Nov. Compare shares, not counts.",
        "contradictions": {
            "A": [
                {"text": "The early bird deadline of 1 November 2026 is in the headline of four ads (two started 19 Nov, two on 7 and 10 Dec) and on the end card of four ads of one film (started 17 Nov, 5 and 9 Dec); SSB's pages give 14 Dec (home, admission) and 20 Dec (/v1/).",
                 "ads": EARLY},
                {"text": "The salary hike is \"3.2x\" in 8 ads and on SSB's pages but \"320%\" in 3 (a caption on the 9:16 cut of one recruitment film, and aloud in another); 320% more pay would be 4.2x. The same film adds \"21 lakhs\" average CTC and \"over 1000\" partners, where the landing page says 23 LPA and 1200+, the /v1/ page 21L and 500+.",
                 "ads": HIKE_320 + C16[:1] + C17[:1]},
                {"text": "Seats are \"100\", \"over 100\" or \"just 100\" in 8 ads, against \"150 Seats\" on the /v1/ page; \"only 4%\" of applicants get in, say 6 ads, a rate no page read states.",
                 "ads": C13 + C14 + C12 + C15 + C17},
                {"text": "One recruitment film (3 ads) says applicants send a video essay \"alongside an entrance test\"; the admission page lists an application, a video essay and an industry-leaders interview with a case, no test, and the FAQ says management test scores are not mandatory.",
                 "ads": C13},
                {"text": "Three info-session ads say \"this Thursday at 7pm\" with no date (one card adds \"FREE\"), under an \"Apply now\" button that leads to a registration link; no page for the Thursday sessions was found. Only the masterclass ad prints its date, Tuesday 15 December.",
                 "ads": INFO},
            ],
            "B": [
                {"text": "Startups that hire from Mesa: one video says 100 plus, the investor cuts say 150 plus, the careers lead says at least 500, and the ad text of the stat video says 100+ live startups.",
                 "ads": ["40210023251944395", "4585145681703758", "1498875895417529", "1634433821103521"]},
                {"text": "One student brand: the khakra business does 20 lakh a month in one video and 25 lakh a month in another, and the two ads started on the same day.",
                 "ads": ["1885584672793111", "1512248814079802"]},
                {"text": "The 5 lakh line has no stated scope: \"every student has to sell 5 lakhs\", \"every single student does 5 lakh\", \"over 5 lakh\" from a D2C business, and \"almost one crore\" for each student business.",
                 "ads": ["4585145681703758", "1576676950895208", "1609473000417031", "29250519677942503", "1358399446249615"]},
                {"text": "Pay claims: an average salary \"upwards of 25 lakhs\", alumni with a \"50 to 60% increase\", a \"2.8x average salary jump\" on an image, beside \"100% placements\" and \"57.5% joined super early stage startups\", none defined in the ad.",
                 "ads": ["1488536809855650", "40210023251944395", "1498875895417529", "1615063316971151"]},
                {"text": "The cohort call asks for \"200 special people\" for the fifth cohort; Mesa's PGP page said 175 seats on 19 Nov and gives no seat count on 12 Dec.",
                 "ads": M23[:3]},
            ],
        },
    },
}
OUT.write_text(json.dumps(persp, indent=1, ensure_ascii=False))
print("wrote", OUT)

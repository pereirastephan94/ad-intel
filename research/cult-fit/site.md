# Cult.fit: what the website sells

Fetched 20 Nov 2026 with curl through the session proxy (and Playwright for two script-only pages); prices and offers re-checked 25 Nov and 12 Dec 2026 (the 35 24-month cultpass ELITE pack pages in the sitemap, /fitness and /fitness/cultpass-live). Comparison: research/compare/cult-fit-vs-fitelo/.

## Pages read
- https://www.cult.fit/fitness (200): product menu, current offers, free-trial buttons, FAQ.
- https://www.cult.fit/cult/cultpack/<city>/<pack>/productsId/<id> (200): one page per cultpass ELITE pack and city, with list price, sale price and offer lines. 53 pack pages read for Delhi NCR, Bangalore, Hyderabad, Jaipur, Ahmedabad, Chandigarh Tricity, Surat, Amritsar and Indore (list of URLs: https://www.cult.fit/sitemap/fitness.xml).
- https://www.cult.fit/fitness/cultpass-live (200): cultpass HOME prices.
- https://www.cult.fit/sitemap.xml, /sitemap/center-pages.xml, /sitemap/fitness.xml (200): centre and pack lists.

## Pages that failed (not guessed)
- https://www.cult.fit/ : a script sends the browser to next.cult.fit/home, which this session's proxy refuses. The home page was not read.
- https://www.cult.fit/fitness/cultpass-elite, /fitness/cultpass-pro, /cult/cult-pass: redirect to next.cult.fit (refused).
- Centre pages for the places the ads name (Mall Road Amritsar /3098, Prahlad Nagar /2918, VIP Road Vesu /2950, Cult Neo Gym Kondapur /2834, Impackt Fitness Kondapur /2568) and the listing pages gyms-in-amritsar, gyms-in-chandigarh, gyms-in-indore: all redirect to next.cult.fit (refused).
- https://www.cult.fit/play and https://www.cult.fit/fitness/cult-transform: script-only shells; empty in Playwright too, because the scripts load from hosts this session cannot reach. https://www.cult.fit/fitness/cultpass-play: 404.

## Products (product_key, headline claim quoted from the site)

| Key | Product | Headline price or claim | In the sampled ads |
|---|---|---|---|
| cultpass_elite | cultpass ELITE | FAQ: "unlimited access to cult group classes, gyms and At-home workouts". Packs of 1, 3, 6, 12 and 24 months; offer on /fitness: "FREE ₹1,500 Amazon Pay Gift Card + 1-Month Extension on cultpass ELITE", with an "Ends In" timer. 24-month pack in Bangalore and Hyderabad ₹27,890 (list ₹32,090), which is ₹1,162 a month. | 41 of 60 ads (tour, break-up gag, Fitstart barbell card, trek montage, format explainer, train anywhere, group truths, workout picker) |
| cult_membership | No product of this name | The ads' "Cult" with "two free group workouts" and no pass named; on the site group classes come with ELITE (unlimited) or PRO (2 a month). /fitness shows "TRY FOR FREE" and "START A FREE TRIAL". | 10 of 60 ads ("don't feel like the gym" 8, the mother's first class 1, the confession 1) |
| cultpass_play | cultpass PLAY (sports) | Listed under SPORTS in the menu; the PLAY page did not load (see above). No price read. | 8 of 60 ads (Fitstart astronaut card) |
| cultpass_pro | cultpass PRO | FAQ: "unlimited access to gyms and At-home workouts and limited access to cult group classes" (2 sessions a month at cult centres or ELITE gyms). Offer: "FREE 2 Months Extension + Extra ₹1,600 OFF on cultpass PRO". No price read. | none |
| home_workouts | cultpass HOME (LIVE) | "Starting at ₹108 / month*", 24 months ₹2,599; "*Effective Monthly Pricing including Extension, if any"; offer "FREE ₹200 Amazon Pay Gift Card + 3 Months Extension". | none |
| weight_loss_coaching | cult Transform | FAQ: a Transform coach on WhatsApp and calls "to achieve your health goals which include fat loss, weight loss and getting fit", workout plan, nutrition guidance; "this does not include a gym membership". Offer: "FREE ₹1,100 Amazon Pay Gift Card + 1.5 Months Extension on cult TRANSFORM". Page itself did not load; no price read. | none |

Also in the menu: Bootcamp, Transform Plus, Luxury Gyms, a store (redirects to cultsport.com).

## cultpass ELITE, price a month by city (pack price divided by months, pack pages read 20 Nov 2026)

| City (pack page) | 24 months | 12 months | 1 month |
|---|---|---|---|
| Indore | ₹25,560 = ₹1,065 | ₹17,490 = ₹1,458 | ₹4,990 |
| Bangalore | ₹27,890 = ₹1,162 | ₹16,950 = ₹1,412 | ₹7,344 |
| Hyderabad | ₹27,890 = ₹1,162 | ₹16,950 = ₹1,412 | ₹7,344 |
| Surat | ₹28,176 = ₹1,174 | ₹18,490 = ₹1,541 | ₹5,390 |
| Jaipur | ₹28,176 = ₹1,174 | ₹18,490 = ₹1,541 | ₹8,500 |
| Ahmedabad | ₹30,576 = ₹1,274 | ₹19,490 = ₹1,624 | ₹5,590 |
| Amritsar | ₹31,790 = ₹1,325 | ₹20,490 = ₹1,708 | ₹6,990 |
| Delhi NCR | ₹33,050 = ₹1,377 | ₹20,990 = ₹1,749 | ₹8,950 |
| Chandigarh Tricity | ₹1,12,100 = ₹4,671 | ₹52,880 = ₹4,407 | ₹6,850 and ₹6,490 (two packs) |

24-month packs carry "Extra ₹4,200 OFF applied" and "₹1000 Instant Discount with ICICI Credit Card"; 12-month packs "Extra ₹2,500 OFF applied" and the ₹1,500 gift card with a 1-month extension; most packs add "Free Kickstart Onboarding Pack (Two 1:1 Trainer Sessions)".

## How the ads differ from the site
- The Fitstart ELITE card's "₹1,162/month*" (Impackt Fitness Kondapur, Hyderabad) equals the Hyderabad 24-month pack divided by 24. "Starting at" in the ads therefore reads as a 24-month price a month; no ad says so.
- Ad prices by place against the 24-month pack a month on the site: Amritsar ₹1,250 (site ₹1,325); Prahlad Nagar, Ahmedabad ₹1,199 (site ₹1,274); Chandigarh ₹1,291 (site's Chandigarh Tricity packs ₹4,671, so the ad price matches no pack read); VIP Road ₹1,199 (the site's only VIP Road centre is in Surat, ₹1,174). The no-city ₹1,099 matches no pack page read (lowest: Indore ₹1,065). Prices may have moved since the ads started, so these are differences on 20 Nov, not errors proven.
- "Fitstart Days", "Fitstart Sale" and "India's biggest fitness sale" appear on none of the pages read; the site's live offers are gift cards and extensions.
- "Lowest Prices Today" (ad headlines): no comparison or date on the site.
- cult Transform, Cult's weight-loss coaching, is on the site and in none of the 60 sampled ads.
- Legal and claims lines: pack pages say the workouts "are guaranteed to show results"; /fitness shows a 4.8 rating. Formats named: boxing, dance fitness, yoga, Adidas Strength+, Burn, HRX.
- The trek montage (7 ads) captions "I gained muscle & lost fat" with no figures; the site's pack pages say the workouts "are guaranteed to show results" (all 35 24-month pages on 25 Nov).
- No person is named in any sampled ad; this file names none either.

## Re-check, 25 Nov 2026
- 24-month cultpass ELITE pack prices are unchanged on 25 Nov for Bangalore and Hyderabad (₹27,890), Indore (₹25,560), Surat and Jaipur (₹28,176), Amritsar (₹31,790), Delhi NCR (₹33,050) and Chandigarh Tricity (₹1,12,100). Ahmedabad fell from ₹30,576 to ₹25,490 (list ₹29,690), which is ₹1,062 a month against the ads' ₹1,199 for Prahlad Nagar. Other 24-month packs read: Mumbai ₹40,590, Chennai and Pune ₹28,450, Lucknow ₹28,176, Kanpur ₹31,150, Patna ₹37,790, Navi Mumbai and Thane ₹27,890; several smaller cities show ₹1,12,100 or ₹86,900. Only 24-month pages were re-read.
- /fitness offers on 25 Nov: "Extra ₹3,000 OFF + 1-Month of membership pause on cultpass ELITE"; "Extra ₹2,000 OFF + 1-Month Membership Pause on cultpass PRO"; "FREE ₹800 Amazon Pay Gift Card + 1-Month Extension on cult TRANSFORM PLUS"; a gift card and 3-month extension on cultpass HOME. The 20 Nov gift-card offers on ELITE (₹1,500), PRO and Transform (₹1,100) are gone. Still no "Fitstart" on the pages read.
- cultpass HOME: still "Starting at ₹108 / month*", 24 months ₹2,599.
- Not retried: the next.cult.fit pages, PLAY and Transform, which failed on 20 Nov for proxy reasons.

## Re-check, 11 Dec 2026
- https://www.cult.fit/fitness (200, curl) and the 24-month cultpass ELITE pack pages for Bangalore, Hyderabad, Ahmedabad, Amritsar, Indore, Surat and Chandigarh Tricity (200, from https://www.cult.fit/sitemap/fitness.xml). Only 24-month pages were re-read; the next.cult.fit pages, PLAY and Transform were not retried.
- 24-month ELITE prices rose by ₹860 since 25 Nov in every city read: Bangalore and Hyderabad ₹28,750 (₹1,198 a month), Ahmedabad ₹26,350 (₹1,098), Indore ₹26,420 (₹1,101), Surat ₹29,036 (₹1,210), Amritsar ₹32,650 (₹1,360), Chandigarh Tricity ₹1,12,960 (₹4,707). Each page now says "Extra ₹3,340 OFF applied" and "15% OFF* on cult activewear"; the line that the workouts "are guaranteed to show results" is unchanged.
- /fitness offers on 11 Dec: "Extra ₹2,200 OFF + 1 Month of membership pause on cultpass ELITE"; "Extra ₹1,700 OFF + 30 days of membership pause on cultpass PRO"; "FREE ₹200 Amazon Pay Gift Card + 3 Months Extension on cultpass HOME"; "FREE ₹800 Amazon Pay Gift Card + 1-Month Extension on cult TRANSFORM PLUS". "TRY FOR FREE" and "START A FREE TRIAL" still shown; the 4.8 rating unchanged. Still no "Fitstart" on the pages read.
- Against the ads (unchanged at 60): the Fitstart ELITE card's ₹1,162 a month (Hyderabad) is now below the Hyderabad 24-month pack a month (₹1,198); Amritsar ₹1,250 against ₹1,360; Prahlad Nagar ₹1,199 against Ahmedabad's ₹1,098; VIP Road ₹1,199 against Surat's ₹1,210; the no-city ₹1,099 is a rupee above Ahmedabad's ₹1,098, the lowest read. Chandigarh's ₹1,291 matches no pack read. The ads' prices are older than the site's, so these are differences on 11 Dec, not errors proven.

## Re-check, 12 Dec 2026
- https://www.cult.fit/fitness (200, curl) and all 36 24-month cultpass ELITE pack pages listed in https://www.cult.fit/sitemap/fitness.xml (200). next.cult.fit, PLAY and Transform were not retried (refused or script-only before).
- 24-month ELITE prices unchanged since 11 Dec in every city the page quotes: Bangalore and Hyderabad ₹28,750, Ahmedabad ₹26,350, Indore ₹26,420, Surat ₹29,036, Amritsar ₹32,650, Chandigarh Tricity ₹1,12,960; every page still says "Extra ₹3,340 OFF applied" and that the workouts "are guaranteed to show results".
- /fitness offers on 12 Dec: ELITE unchanged ("Extra ₹2,200 OFF + 1 Month of membership pause"); PRO changed to "Extra ₹1,300 OFF" (11 Dec: ₹1,700 and 30 days of pause); HOME unchanged ("FREE ₹200 Amazon Pay Gift Card + 3 Months Extension"); TRANSFORM PLUS changed to "FREE ₹300 Amazon Pay Gift Card + 1-Month Extension" (11 Dec: ₹800). No Cult.fit ad names a PRO or TRANSFORM offer, so no ad is contradicted by the change.
- The Library header for the cult page now says about 1,356 live ads (12 Dec, the impressions-ascending all-ads view, which returned none); the sample is still the 60 pulled on 19 and 20 Nov, about 4% of that count.

## Re-check, 12 Dec 2026 (for the 30 December ads)
Read with curl: /sitemap/fitness.xml (200), 14 of the 36 24-month cultpass ELITE pack pages (Delhi NCR, Bangalore, Hyderabad, Mumbai, Chennai, Navi Mumbai and Thane, Pune, Jaipur, Lucknow, Surat, Ahmedabad, Indore, Amritsar, Vijayawada), /fitness and /fitness/cultpass-live (200). Pack price is the sale price a 24-month pack lists; a month is that divided by 24.
- **24-month ELITE packs rose by exactly ₹860 since 25 Nov** wherever both dates were read: Bangalore and Hyderabad ₹27,890 to ₹28,750 (list ₹32,090; ₹1,162 to ₹1,198 a month), Chennai ₹28,450 to ₹29,310 (₹1,221), Mumbai ₹40,590 to ₹41,450 (₹1,727), Navi Mumbai and Thane ₹27,890 to ₹28,750, Indore ₹25,560 to ₹26,420 (₹1,101), Jaipur, Surat and Lucknow ₹28,176 to ₹29,036 (₹1,210), Ahmedabad ₹25,490 to ₹26,350 (₹1,098), Amritsar ₹31,790 to ₹32,650 (₹1,360), Delhi NCR ₹33,050 to ₹33,910 (₹1,413), Pune ₹28,450 to ₹29,310. Vijayawada ₹29,650 (₹1,235; no 25 Nov reading).
- **December ads against the site**: ₹1,198* (Bengaluru), ₹1,221 (Chennai) and ₹1,727 (Mumbai and Kalyan) are the 24-month packs divided by 24, so the cards advertise the longest pack's monthly price as "starting at"; no ad says so. Thane ₹1,233* (Goal Rush) matches no pack read (Navi Mumbai and Thane ₹28,750 is ₹1,198). The no-city ₹1,099 is nearest Ahmedabad (about ₹1,098); no pack divides to exactly ₹1,099. "Lowest prices" and "lowest-ever prices" were stated after the same packs got dearer.
- **Not on the site**: "Power Up Sale", "Year-End Fitness Boost", "Price Drop Sale", "Goal Rush Sale" and "Fitstart" appear on none of the pages read. The PLAY ₹1,104 and ₹1,145 and the PRO ₹699 and ₹625 cannot be checked: PLAY has no pack page, and no cultpass PRO pack page is in the sitemap read.
- **/fitness offers on 12 Dec**: "Extra ₹2,200 OFF + 1 Month of membership pause" on cultpass ELITE (was Extra ₹3,000 OFF on 25 Nov), "FREE 1.5 Months Extension + Extra ₹1,300 OFF" on cultpass PRO (was Extra ₹2,000 OFF + 1-Month pause), "FREE ₹300 Amazon Pay Gift Card + 1-Month Extension" on cult TRANSFORM PLUS (was ₹800), "FREE ₹200 Amazon Pay Gift Card + 3 Months Extension" on cultpass HOME. Each carries an "Ends In" timer; no dates were read. The discount on the ELITE offer shrank by ₹800 while the pack price rose ₹860.
- cultpass HOME unchanged: "Starting at ₹108 / month*".
- Centre pages for Viman Nagar, Lokhandwala, Kalyan, Thane Anand Nagar, T Nagar, Alwarpet, Thubarahalli, Jakkur, Rajajipuram and Eluru Road were not read (next.cult.fit redirects are refused), so the new centres in the ads cannot be confirmed on the site.

## Re-check, 12 Dec 2026 (for the 30 image-view ads)
Read with curl at about 18:20 UTC: /sitemap/fitness.xml (200), all 17 ELITE pack pages in it for Pune, Amritsar and Coimbatore (every tenure, 200), /fitness (200), https://business.cult.fit/franchise/fb1 and /franchise/fb-emerging-cities (both 200; the two pages carry the same text). Not read: the Play Store and cure.app.link landing pages, and the next.cult.fit centre pages (RS Puram, Mall Road, Viman Nagar), which are refused.
- **ELITE pack prices by tenure** (sale price on the page; a month is the price divided by the months). Pune: 1 month ₹6,904, 3 months ₹10,290, 6 months ₹13,850, 12 months ₹17,690 (₹1,474 a month), 24 months ₹29,310 (₹1,221); "12 Month - All India Elite Pack" ₹29,490. Amritsar: ₹6,990, ₹11,380, ₹15,690, ₹20,790 (₹1,733 a month), ₹32,650 (₹1,360); the 12-month pack was ₹20,490 on 20 Nov. Coimbatore: ₹5,850, ₹9,430, ₹12,690, ₹17,790 (₹1,483 a month), ₹29,650 (₹1,235); All India 12-month ₹29,350. Offer lines on the pages: "Extra ₹3,340 OFF applied" (24 months), "Extra ₹2,200 OFF applied" plus "Exclusive Welcome Offer: Extra ₹500 OFF Applied" (12), "Extra ₹1,800 OFF applied" (6), "Extra ₹1,360 OFF applied" (3), none on 1 month; every page adds "15% OFF* on cult activewear". No page shows a free extension.
- **/fitness offers, unchanged since 12 Dec morning**: ELITE "Extra ₹2,200 OFF + 1 Month of membership pause"; PRO "FREE 1.5 Months Extension + Extra ₹1,300 OFF"; HOME "FREE ₹200 Amazon Pay Gift Card + 3 Months Extension"; TRANSFORM PLUS "FREE ₹300 Amazon Pay Gift Card + 1-Month Extension"; each with an "Ends In" timer and no date. "TRY FOR FREE" and "START A FREE TRIAL" still shown.
- **Power Up statics (c28)**: "12+1 Month Free Extension" and "FREE 1 month Extension on cultpass" are on no pack or offer line read; the site's ELITE offer is a membership pause and the extension is on PRO. "Starting ₹625 / ₹949 / ₹1,099 / ₹1,249" with no unit sits below every 12-month ELITE monthly equivalent read (₹1,474 Pune, ₹1,483 Coimbatore, ₹1,733 Amritsar), so the figures are not 12-month prices a month. ₹625 equals the Vijayawada PRO card (1472595077612759, c15), but the static names no pass and no PRO pack page is in the sitemap, so it cannot be checked. "Offer ends today" cannot be checked; no date is on the pages.
- **Renewal cards (c29)**: "Extra ₹1,250 OFF on renewal" (ELITE) and "Extra ₹750 OFF on renewal" (PRO) are on no page read; the new-buyer figures are "Extra ₹2,200 OFF" and "Extra ₹1,300 OFF", so the renewal amounts are about 57% and 58% of them. The renewal terms are not published on the pages read.
- **Centre cards (c32, c34)**: Coimbatore's pre-launch ₹14,490 (₹16,490 less ₹2,000) sits between the 6-month (₹12,690) and 12-month (₹17,790) ELITE packs and matches neither; the card names no pass. Mall Road, Amritsar's "Flat ₹2000 off" matches none of the Amritsar offer lines (₹1,360, ₹1,800, ₹2,200, ₹3,340). "India's Most-Loved Fitness Chain" and "Viman Nagar's Best Gym" are on none of the pages read.
- **Franchise pages (c19 to c27)**: headline "Own a cult Gym Franchise"; "700+ gyms, 60+ cities" in the header, "580+ gyms, Across 50+ cities" lower down; "5M+ Monthly Active Users", "1M+ Paid Customers"; "The best returns in the industry": "1.8 - 3Cr Investment", "Avg. 25% Return on Investment", "Revenue starts pre-launch", "FOCO model, Fully managed by cult"; links to a "Neo brochure" and an "Elite brochure". Not on the pages: "20-30%", "up to 30%", "Assured", "passive income", a payback period, "150+ franchise partners", "₹1.5 Cr" or "₹2.8 Cr" (the ₹2.8 Cr is inside the 1.8-3 Cr range). The cards' 20-30% ROI and the payback of 36-42 months are therefore not backed by the page the ads link to, which says an average of 25%.
- **Still true**: 24-month ELITE packs are ₹860 above their 25 Nov prices wherever both were read (Pune ₹28,450 to ₹29,310); "Power Up Sale", "Year-End Fitness Boost" and "Fitstart" appear on no page read.

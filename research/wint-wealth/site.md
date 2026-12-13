# Wint Wealth: what the website sells

Fetched 20 Nov 2026 with curl from this machine (WebFetch could not resolve the hosts; curl through the session proxy could).
Pages read: https://www.wintwealth.com/ and https://www.wintwealth.com/bonds/listing/ (the listing is rendered in the browser; only its title came back). /bonds/ and /fixed-deposit/ returned a server error (500); /fd/ and /fixed-deposits/ return 404. wintwealth.com without www did not answer to WebFetch.
Footer navigation, PRODUCTS: Bonds (only).

| product_key | Product on the site | Headline rate or claim (exact) | Other stated terms |
|---|---|---|---|
| bonds | Bonds (senior secured and others), bought through Wint Securities, a SEBI-registered stock broker in the debt segment | Page title: "Invest in Bonds with 9-12% fixed returns: Start with ₹1000"; "SEBI Registered Broker \| Start with just ₹1,000 today \| Sell anytime"; "Zero defaults till date" | Disclaimer: "Fixed returns do not constitute guaranteed or assured returns." "The inventories offered on the platform offer interest ranging from 9% to 12% fixed returns p.a." Liquidity: a sale before maturity is "subject to availability of buyer". "Our initial investment into a particular bond is minimum 2%" |
| fixed_deposit (data field only) | The home page data carries a counter "totalAmountOfFdSold": 1962123642 (about ₹196 crore) | Not shown in the navigation; /fixed-deposit/ returned a server error, so whether FDs are on sale today could not be established | |

Scale claims on the site: "28 lakh+ users trust Wint Wealth" (page data: totalUsers 2,814,319; totalInvestors 407,968); bonds sold about ₹13,118 crore and interest repaid about ₹843 crore (page data, shown as animated counters); app ratings 4.5 and 4.7; "10L+ Downloads" Android, "2L+ Downloads" iOS.
Legal lines: Fourdegreewater Capital Private Limited (CIN U66301MH2020PTC338284); Wint Securities Private Limited (formerly Fourdegreewater Services Private Limited), SEBI INZ000313632.

Against the sampled ads: the ads say "3 lakh+ investors" (site data: about 4.1 lakh investors, 28 lakh users), "11% fixed" on a 3 month bond (site: 9-12%), minimum Rs 10,000 in most ads and Rs 1,000 in one (site: ₹1,000). No sampled ad sells FDs.

## Re-read 11 Dec 2026

Fetched 11 Dec 2026 with curl through the session proxy: https://www.wintwealth.com/ (title "Wint Wealth: Invest in Bonds with 9-12% fixed returns: Start with ₹1000"), https://www.wintwealth.com/bonds/ and https://www.wintwealth.com/bonds/listing/ (both now answer, but the listings render in the browser and only the titles came back as text). Unchanged from 20 Nov: "SEBI Registered Broker | Start with just ₹1,000 today | Sell anytime"; "Zero defaults till date" with the note "this does not guarantee that defaults will not occur in the future"; "Fixed returns do not constitute guaranteed or assured returns."; "The inventories offered on the platform offer interest ranging from 9% to 12% fixed returns p.a."; a sale before maturity is "subject to availability of buyer and prevailing interest rate at the time of sell"; "Our initial investment into a particular bond is minimum 2%"; "28 lakh+ users trust Wint Wealth". Footer PRODUCTS: Bonds only. The Ad Library's all-ads view for Wint Wealth returned no ads on 11 Dec, so no ad started after 20 Nov is in the sample.

## Re-read 12 Dec 2026

Fetched 12 Dec 2026 with curl through the session proxy: https://www.wintwealth.com/ (answered, 715 KB including page data) and https://www.wintwealth.com/bonds/ (answered; the listing renders in the browser, only the title "Wint Wealth | Invest in Bonds with 9-12% fixed returns: Start with ₹1000" came back as text). Nothing failed. Read to check the claims in the 30 ads that started on 9 to 11 Dec (concepts c23 to c29).

Unchanged: "SEBI Registered Broker | Start with just ₹1,000 today | Sell anytime"; "Zero defaults till date", with the note that this "does not guarantee that defaults will not occur in the future"; "The inventories offered on the platform offer interest ranging from 9% to 12% fixed returns p.a."; the liquidity line "You are choosing to sell before maturity date therefore the sell transaction will be executed at the rates mentioned above subject to availability of buyer and prevailing interest rate at the time of sell"; "Our initial investment into a particular bond is minimum 2%"; footer PRODUCTS: Bonds only. The FAQ questions (Senior Secured Bonds, minimum amount to invest) are headings only in the fetched text; the answers did not come back, so "asset backed", "secured" and the minimum amount could not be checked against site wording.

Changed: "28 lakh+ users trust Wint Wealth" (page data totalUsers 2,887,201, totalInvestors 417,716, bonds sold about ₹13,684 crore); app ratings shown as 4.5 (Google Play) and 4.7 (App Store) in the text, while the page data holds 4.4 for both.

| Claim in the new ads | Where | On the site (12 Dec) |
|---|---|---|
| "11% fixed", "up to 11% p.a." on every new end card; "10% [?]" spoken in c24 | c23 to c28 | Site range is 9% to 12% fixed; no single 11% rate is stated on the pages read. The ad print repeats the 9-12% line. |
| "Start from Rs 10,000", app cards "Min. ₹10k", ad texts "starting from ₹10,000" | c23, c24, c27, c28 | Site says "Start with just ₹1,000". The ads give a minimum 10 times higher. |
| "Sell Anytime" button; "No lock-in" in 15 ad texts; "Need money back? Sell Anytime" | c23 to c28 | Site says "Sell anytime" in its headline and carries the buyer-dependent liquidity line. |
| "asset backed ... So yes, secured" (c27, c28) against the ad text "Secured bonds are not risk-free" (c28) | c27, c28 | Site says "Senior Secured Bonds"; its risk text says fixed returns are not guaranteed; no wording on "secured" was readable. |
| "3 lakh+ investors", headline "3L+ trusted investors" | c23, c25 to c28 | About 4.2 lakh investors and 28 lakh+ users in the page data; "3 lakh" is an old figure. |
| "Rating A" on the c24 app list; "A rating" on older end cards | c24 | No rating or agency is on the pages read. |
| "Muthoot MCred 11% YTM, 11 months [?]" and "Navi Finserv 11% YTM, 3 months" on a c24 app list | c24 | The listing renders in the browser only; the rows could not be checked. |
| "only 10% of Indians are aware of bonds" (SEBI Investor Survey 2025) | c23, c24 | Not on the site. |
| "Zero defaults" | not in the new ads | On the site; none of the 60 ads uses it. |

## Build-day re-read 12 Dec 2026 (for the 92 against 60 page)

Fetched https://www.wintwealth.com/ again at build time (answered). Unchanged: title "Wint Wealth: Invest in Bonds with 9-12% fixed returns: Start with ₹1000"; "SEBI Registered Broker | Start with just ₹1,000 today | Sell anytime"; "Fixed returns do not constitute guaranteed or assured returns"; the liquidity line "subject to availability of buyer and prevailing interest rate at the time of sell"; "Our initial investment into a particular bond is minimum 2%". No card or deposit product in the text read.

## Re-read 13 Dec 2026 (for the 23 image ads added 12 to 13 Dec)

Fetched https://www.wintwealth.com/ with curl through the session proxy (answered, 679 KB including page data). Nothing failed. Read to check the claims on the 23 new static ads (concepts c30 to c40 and more ads on c15, c16, c22).

Unchanged: title "Wint Wealth: Invest in Bonds with 9-12% fixed returns: Start with ₹1000"; "Start with just ₹1,000 today | Sell anytime"; "Zero defaults" with "zero defaults in bond repayments"; the liquidity line "subject to availability of buyer and prevailing interest rate at the time of sell"; "minimum 2%"; the disclaimer that fixed returns do not constitute guaranteed or assured returns. Page data shows totalUsers 2,891,667 (28 lakh+).

Newly readable: the FAQ answers came back this time. "What is the minimum amount required to invest in bonds?" is answered "You can start investing in Bonds as low as ₹10,000." The page title and the headline strip say ₹1,000; the FAQ says ₹10,000. So the ads' Rs 10,000 matches the FAQ, and the ₹1,000 start in the title is the figure that does not match. The secured-bond FAQ says a secured bond "is backed by some kind of collateral like property or asset of the Issuer", that for an NBFC it is "generally backed by the collaterals behind a pool of personal, gold, and vehicle loans", and that "senior" means higher priority in a default; it does not say secured means risk-free.

| Claim in the new statics | Where | On the site (13 Dec) |
|---|---|---|
| "Sell Anytime" in a table, with the buyer line beneath in the smallest type | 950483237878001 | Site headline says "Sell anytime"; its own liquidity line carries the same buyer and rate condition. |
| "Min Investment ₹ 10,000", "Start with ₹10,000", "₹10,000 Min. Investment" | 950483237878001, 1379417083963336, 1408416960927836 | FAQ: "as low as ₹10,000"; title and headline strip: "₹1,000". The site disagrees with itself. |
| "11% fixed returns", "11.75% p.a", "Earn 11%" | all 23 | Site range is 9-12%; no single 11% rate is stated on the page text read. |
| "Rating AA-" (6 month Navi Bond), "A rating" (3 month Navi Bond), "A- rating" (14 month Midland Bond) | 950483237878001, 21 others, 1379417083963336 | No rating or agency on the pages read; the listing renders in the browser and could not be checked. |
| "Senior Secured Bond" in every foot line | all 23 | FAQ explains the term (collateral, priority in a default) and does not call it risk-free. |
| "3L+ Investors" on a card and "3L+ trusted investors" in 14 ad headlines | 1408416960927836 and the headline | Page data on 12 Dec: about 4.2 lakh investors; 28 lakh+ users. "3L+" is an old figure. |
| "11% FIXED RETURNS" carved in stone, disclaimer without "not guaranteed or assured" | 2119782825596262 | The site's disclaimer includes the sentence; this ad's does not. |
| "No lock-in" in the ad text of 15 of the 23 | statics with the body text | Liquidity line: a sale before maturity depends on a buyer and the rate at the time. |

## Build-day re-read 13 Dec 2026 (for the 100 against 83 comparison page)

Fetched https://www.wintwealth.com/ again at build time with curl through the session proxy (answered, about 679 KB). Nothing failed. Unchanged from the morning read: the title "Wint Wealth: Invest in Bonds with 9-12% fixed returns: Start with ₹1000"; "Start with just ₹1,000 today | Sell anytime" (three times); the FAQ answer "You can start investing in Bonds as low as ₹10,000." (once); "subject to availability of buyer"; "minimum 2%"; "Zero defaults"; "Fixed returns do not constitute guaranteed or assured returns." So the page still gives two minimums: ₹1,000 in the title and headline strip, ₹10,000 in the FAQ. The earlier finding "the ads say ₹10,000, the site says ₹1,000" is revised to: the ads match the FAQ, and the site disagrees with itself.

Ad facts checked against the saved first cards the same day: 950483237878001 shows "Sell Anytime" in a table (with Payout Monthly, Min Investment ₹ 10,000, Rating AA-) and the buyer line only in its smallest type, and its foot line reads "Navi Bond | 6 months tenure | AA- rating", where 30 of the 32 Navi Bond cards say 3 months and an A rating (one more says 6 months and A); 1379417083963336 offers 11.75% p.a. on "Midland Bond | 14 months tenure | A- rating"; 2119782825596262 shows "11% FIXED RETURNS" carved in stone and its disclaimer has no "guaranteed or assured" sentence, which the 22 other image ads read 13 Dec keep (checked on each first card's foot).

## Re-read 13 Dec 2026 (for the 11 video ads added 12 to 13 Dec, 94 ads in all)

Fetched https://www.wintwealth.com/ with curl through the session proxy (answered, about 673 KB). Nothing failed. Read to check the claims of the new split-screen upload (1621029136006836) and the ten ads added to older videos.

Unchanged: title "Wint Wealth: Invest in Bonds with 9-12% fixed returns: Start with ₹1000"; "SEBI Registered Broker | Start with just ₹1,000 today | Sell anytime"; the FAQ answer "You can start investing in Bonds as low as ₹10,000"; "Zero defaults" with the note that this "does not guarantee that defaults will not occur in the future"; the liquidity line "subject to availability of buyer and prevailing interest rate at the time of sell"; "minimum 2%"; "Fixed returns do not constitute guaranteed or assured returns"; "interest ranging from 9% to 12% fixed returns p.a."; page data totalUsers 2,892,099 (28.9 lakh).

| Claim in the new ads | Where | On the site (13 Dec) |
|---|---|---|
| "3 lakh se zyada investors", app card "3 Lakh+ Investors", headline "3L+ trusted investors" | 1621029136006836 and the four headline ads | Page data: about 28.9 lakh users; "3L+" is an old figure. |
| "up to 11%", "11% YTM" on a "Navi Finserv | 22 months tenure | A rating" strip | 1621029136006836 | Site range is 9% to 12% fixed; no rating, agency or single bond is in the text read. |
| "Sell Anytime" button; ad text "No lock-in" | 1621029136006836, all new ads | Site headline says "Sell anytime", and the liquidity line makes a sale depend on a buyer and the rate. |
| "Monthly Payout", "monthly interest" | 1621029136006836, the "3L+" ads | Not stated as a rule on the site; the strip's bond is 22 months. |
| "sirf 10,000 rupaye se start" and the app card "₹10,000 min. Investment" | 1621029136006836, 1326456572999237, 2538825116648041 | FAQ says "as low as ₹10,000"; title and headline say ₹1,000. |
| "Fixed returns are not guaranteed" in the ad text of 1326456572999237 and "Secured bonds are not risk-free" | 1326456572999237 | Matches the site's own "not guaranteed or assured" line. |
| Foot strip "Fourdegreewater Services Private Limited (SEBI Registration No. INZ000313632)" | 1621029136006836 | Site text names "Wint Securities Private Limited (Formerly known as Fourdegreewater Services Private Limited)", registration INZ000313632 unchanged. |
| App ratings (none in the new ads) | none | Site text shows Google Play 4.5 and App Store 4.7 with "10L+ Downloads" on Google Play; page data holds 4.4. |

## Check of 13 Dec 2026 (comparison rebuild on 94 ads)

Fetched https://www.wintwealth.com/ again with curl through the session proxy (answered, about 673 KB). Nothing failed. Checked against the saved frames of 1621029136006836 (stills at 53.7, 56.2 and 70.3 s) and its ad record (1180241311631352).

- The foot strip at 53.7 and 56.2 s reads "Navi Finserv | 22 months tenure | A rating | Senior Secured Bond | 11% YTM | Monthly Payout" (seen in the still). The ad text reads "Start your monthly interest today with bonds. No lock-in. Invest now." and the end card shows a "Sell Anytime" button whose print says a sale before maturity is executed "subject to availability of buyer and prevailing interest rate at the time of sell".
- The page text names no single bond. The bond list in the page data (13 Dec) holds six Navi Finserv bonds; the two at 11% are rated A with monthly interest and 49 days and 5 months left (15 and 27 months at issue); the others are 9.75% to 10.75% and A+. None shows 22 months, so the ad's bond cannot be matched to the list on the day read (the list moves as bonds mature).
- The foot strips read "Fourdegreewater Services Private Limited (SEBI Registration No. INZ000313632)" (0 to 3 s) and "Wint Wealth is the trade name of FOURDEGREEWATER SERVICES PRIVATE LIMITED" (46.9 s); the end-card print says "FOURDEGREEWATER SERVICES PVT. LTD.". The site text twice names "Wint Securities Private Limited (Formerly known as Fourdegreewater Services Private Limited)", the stock broker entity, with registration INZ000313632 once on the page.
- Unchanged: title "Start with ₹1000", FAQ "as low as ₹10,000", "Sell anytime" (seven times, any case), page data totalUsers 2,892,099.
- Image cards, read by eye on the saved first cards (13 Dec): 10 of the 34 image ads (8 distinct first cards: 1119086460654775, 1637283661235770, 1642456104162744, 1843857206602403, 1848886562781650, 2178201562726290, 2402074240326667, 950483237878001, plus byte-identical 2031897274220305 and 2578523755982480) print "Wint Wealth is the brand name of Wint Securities Private Limited (Formerly known as Fourdegreewater Services Private Limited)"; the other 24 print "FOURDEGREEWATER SERVICES PVT. LTD." (concepts.md lists five ids and the statics notes three; neither list is complete). Every video strip read uses the old name.

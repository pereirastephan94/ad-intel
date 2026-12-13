# CaratLane: what the website sells

Fetched 10 Dec 2026 (one day after the newest sampled ads started). Plain `curl -A "Mozilla/5.0"` through the session proxy. Every URL answered HTTP 302 to www.caratlane.us (the US storefront, which the session network blocks), but the answer also carried the full server-rendered India page, with prices in rupees and locale en_IN, so each page was read from that body: the `window.__PRELOADED_STATE__` data holds the offer text, list price and offer price of each listed piece. A Playwright render of the same URLs failed because the browser followed the redirect to the blocked host. Prices are as served on 10 Dec, 1 to 15 days after the ads started, and only the first 20 pieces of each listing (sorted "Featured") are in the page data.

## Pages read
- https://www.caratlane.com/ (home: assurance strip, menu, offer tiles, about text)
- https://www.caratlane.com/jewellery/flat+50+percent+on+making+charges.html (10,652 designs; page FAQ)
- https://www.caratlane.com/jewellery/plain+gold-14kt+yellow-18kt+yellow.html (1,130 designs; landing of the unstudded gold catalogue ad)
- https://www.caratlane.com/jewellery/22kt+gold.html (1,082 designs; landing of the 22KT catalogue ad)
- https://www.caratlane.com/jewellery/silver+diamond.html (685 designs; landing of the Shaya coffee ad)

## Pages not read (not guessed)
- https://fb.com/canvas_doc/29970896129268288 (landing of the "Chosen by Yami" film): a Facebook page, not the brand's site, not fetched.
- https://instagram.com/caratlane (landing of the cat film): not fetched.
- No product detail page, store locator, terms page or app page was opened, so the "*TCA" small print the ads carry was not read.

## Offers on the site against the ads

| Ad group | Landing | Offer text in the page data (valid from, to) | Cut in price on the first 20 listed pieces (offer price against list price) | Ad claim |
|---|---|---|---|---|
| Video x5, "Making Charges? HALF" | flat+50+percent+on+making+charges | "Flat 50% off on Making Charges", 26 Nov 2026 to 27 Dec 2026 | 1.6% to 15.6%, median 6.5% (for example Eternal Petals Gemstone Necklace ₹1,12,898 to ₹1,02,102, 9.6%) | "FLAT 50% off making charges on all diamond designs"; "EXTRA 25% off on ₹1 lakh+ bill" in the text of 4 of the 5, not in any film |
| Catalogue 1617652059568448 | plain+gold-14kt+yellow-18kt+yellow | "Flat 15% off on Making Charges", 26 Nov to 27 Dec | 5.0% to 7.9%, median 5.0% (for example Music Notes Earring ₹5,323 to ₹4,958) | "15% off on making charges" on unstudded gold |
| Catalogue 2016240772378404 | 22kt+gold | "Flat 10% off on Making Charges", 26 Nov to 27 Dec | 1.6% to 1.9%, median 1.9% (for example Regent Ruby 22KT Gemstone Ring ₹26,825 to ₹26,382) | "FLAT 10% OFF on making" on 22KT |
| Video 2613292512500522 | silver+diamond | "Flat 20% on MRP", 25 Nov 2026 to 16 Dec 2026 | exactly 20.0% on all 20 (for example Glided 925 Silver Gold-Plated Earrings ₹6,100 to ₹4,880) | "Flat 20% OFF on Shaya Diamonds!" |

So the 20% on Shaya is a cut of the full price, while the 50%, 15% and 10% offers are cuts of the making charge only and work out to a small share of the price. No page states the making-charge share, so a buyer cannot see how the percentage becomes rupees before adding to the bag. The offer windows end between 16 and 27 Dec; none of the ten ads carries an end date, and no ad says the 20% ends on 16 Dec.

## Claims in the ads that the site does or does not back
- **"EXTRA 25% off on ₹1 lakh+ bill"** (ad text of 1140734635439378, 1075102452284633, 1242555411427878, 29717509097914887, headline "HALF + EXTRA 25%"): not found on the 50% page, the home page or the four listing pages read. No page data gives an extra 25% or a 1 lakh threshold (the only "lakh" text is a filter named "Gold Necklaces Under 1 Lakh"). The video end cards do not show it either. Treat it as unconfirmed on the site.
- **"In 18 saalon mein ..."** (1155292870530988): the home page says "CaratLane.com began in 2008", and the page data holds a Sep 2026 logo file named "18thbirthday". 2008 to 2026 is 18 years, so the claim is consistent. The same home text also says "after 13 glorious years", an older line left on the page.
- **"Under ₹25000"** (the grid video 1732945214833409 and 2174151403543223): the site holds pieces at that level (the cheapest across listings is ₹2,625), but only 3 of the first 20 pieces on the 50% page are priced below ₹25,000 at list (the 20 run from ₹14,639 to ₹16,36,072), against 20 of 20 on the unstudded and Shaya pages. The video names no piece, so no piece can be checked.
- **"A TATA Product"** (every ad and end card): the site's own text says CaratLane is "part of Titan Company" and describes a strategic investment by Titan; the title tag reads "CaratLane - A TATA Product". The site uses two wordings for the ownership line; the ads use only the Tata one.
- **"Shaya Diamonds"** (2613292512500522): the site's silver strip reads "Shaya Diamonds | Natural Diamonds set in 925 Silver". The film shows no diamond or Shaya name.

## Assurance and terms lines on the site
- Home strip: "15 Days Return (Online Only)", "Lifetime Exchange", "24/7 Support", "1 Year Warranty", "BIS Hallmark Certified".
- Listing meta text: "100% Certified Jewellery", "Try Best Jewellery @ Home", "Lifetime Exchange", "COD", "Free Shipping", "Money Back Policy". Header utilities: Try at Home, Treasure Chest "9+1" (a gold savings plan), Store Locator, eGold, Wishlist.
- The 50% page FAQ says the offer "is available on all diamond jewellery, including rings, bangles, and necklaces" and that "the discounted rate for making charges is reflected in the price at checkout". The page describes itself as a "limited period offer".
- None of the ads repeat the 15-day return, warranty or exchange lines; they carry only "*TCA".

## Products on the site and in the ten ads
| Line | On the site | In the 10 ads |
|---|---|---|
| Diamond jewellery (14 KT, 18 KT, 9 KT) | 10,652 designs under the 50% offer | 7 video ads (the Yami film, the phone carousel x2, the door teaser, the grid x2, the cat film) |
| Plain gold, 14 KT and 18 KT yellow | 1,130 designs | 1 catalogue ad |
| 22KT gold | 1,082 designs | 1 catalogue ad |
| Shaya silver diamond | 685 designs | 1 video ad |
Site only, in none of the ads: eGold, the Treasure Chest scheme, Try at Home appointments, gold rate pages, gifting pages.

## Re-read on 11 Dec 2026, for the 31-ad sample
The pull of 11 Dec added 21 image ads (31 in all, research/caratlane/concepts.md). Two of their landing pages were read again the same way (plain curl through the session proxy; HTTP 302 to the US host, India page read from the body):
- https://www.caratlane.com/jewellery/flat+50+percent+on+making+charges.html (landing of 20 of the 31 ads): the same first 20 pieces as on 10 Dec, 1.6% to 15.6% below list (median 6.5%), 3 of them under ₹25,000 at list; offer text "Flat 50% off on Making Charges", 26 Nov to 27 Dec. Still no extra 25% and no ₹1 lakh threshold anywhere in the page data (the only "1 Lakh" is the filter "Gold Necklaces Under 1 Lakh").
- https://www.caratlane.com/jewellery/latest+designs.html (landing of the gifting catalogue ad 1854161102385264, new): 230 designs; all of the first 20 pieces carry "Flat 50% off on Making Charges" (26 Nov to 27 Dec) and are 3.3% to 10.8% below list (median 6.4%); they run ₹23,247 to ₹2,55,074 at list, 1 under ₹25,000. All 20 are 14 KT gold with diamonds. The ad itself names no offer and no karat.

Not read: the home page (landing of 1721003099623947) was read on 10 Dec only; the second Facebook canvas page (landing of the Falak card 1492548969635075) and the Instagram profile (landing of the portrait carousel) were not fetched.

### Products on the site and in the 31 ads
| Line | On the site | In the 31 ads |
|---|---|---|
| Diamond jewellery, 50% off making charges | 10,652 designs | 22 (5 videos, 12 catalogue cards, 4 dynamic creative, 1 single image) |
| Brand and mood, no offer | (film, cat film, portrait; none opens a shop page) | 3 |
| Shaya silver diamond, 20% off MRP | 685 designs | 3 (1 video, 2 catalogue cards) |
| Plain gold, 14 KT and 18 KT, 15% off making | 1,130 designs | 1 catalogue card |
| 22KT gold, 10% off making | 1,082 designs | 1 catalogue card |
| Gold gemstone studs, gifting line, no offer in the ad | latest designs, 230 designs, all first 20 on the 50% offer | 1 catalogue card |

Site only, in none of the 31 ads: eGold, the Treasure Chest scheme, Try at Home appointments, gold rate pages, the 15-day return, lifetime exchange and 1-year warranty lines. None of the 31 ad texts mentions returns, exchange, warranty, hallmark or certification; 27 end on "*TCA".

## Re-read on 11 Dec 2026, for the new Dhruva ad (32 ads)
The pull added one catalogue ad, 4792251427728797, which lands on https://www.caratlane.com/jewellery/dhruva+by+caratlane.html (utm_campaign ACQ_Dhruva_MT). Read the same way as above (plain curl through the session proxy, HTTP 302 to the US host, India page read from the body):
- Page title "Dhruva By CaratLane - 73-Facet Diamond Jewellery Collection", 110 designs. The first 20 pieces are 14 KT and 18 KT diamond studs, rings, necklaces, bracelets and drop earrings; each carries the offer text "Flat 50% off on Making Charges", 26 Nov to 27 Dec 2026.
- Prices of the first 20: list ₹83,174 to ₹16,03,263; none under ₹25,000 and 19 of 20 at ₹1 lakh or more. Offer price against list: 1.1 to 3.8 percent below (median 1.75), against 1.6 to 15.6 percent (median 6.5) on the main 50% page. The size of the cut is small because making charges are a small share of a high-value piece.
- No "extra 25%" and no ₹1 lakh threshold appears anywhere in the page data, as on the other pages read. The ad text's "Extra 25% on bill value ₹1 lakh & above" is therefore unconfirmed here too.
- The ad's card shows small cluster studs on cream paper; the first piece on the page is "Sleek Trail 73 Cuts Diamond Stud Earrings" at ₹1,36,309 list, so the card is not a piece from the first 20 and the page's cheapest listed piece is about ₹83,000. The ad names no piece and no price.

## Re-read on 12 Dec 2026 (India time; 11 Dec 23:25 UTC), for the comparison rebuild on 32 ads
The two offer landings were read again the same way (plain curl through the session proxy, HTTP 302 to the US host, India page read from the `window.__PRELOADED_STATE__` data in the body):
- https://www.caratlane.com/jewellery/dhruva+by+caratlane.html (landing of 4792251427728797): the same first 20 pieces at the same list prices (₹83,174 to ₹16,03,263, none under ₹25,000), but every one now carries the offer text "Flat 100% off on Making Charges", valid 12 Dec 2026 00:00 to 27 Dec 2026. Offer price against list: 2.2 to 7.7 percent below (median 3.5), about twice the 11 Dec cut (1.1 to 3.8, median 1.75) under the 50% text.
- https://www.caratlane.com/jewellery/flat+50+percent+on+making+charges.html (landing of 20 of the 32 ads; the address still says 50 percent): all of the first 20 pieces carry "Flat 100% off on Making Charges", 12 to 27 Dec; list ₹14,513 to ₹16,33,034, 4 under ₹25,000; offer price 3.1 to 30.9 percent below list (median 13.1), against 1.6 to 15.6 (median 6.5) on 10 and 11 Dec.
- Neither page shows "extra 25%" or a ₹1 lakh threshold in any form.
So from 12 Dec the 23 ads that say "FLAT 50% off making charges" understate the offer on the pages they open, which now take all of the making charge off; the ads' extra 25% is still on no page read.

## Re-read on 13 Dec 2026 (09:36 UTC), for the comparison refresh on 156 against 32
The six landing pages of the 32 ads that carry an offer were read again the same way (plain curl through the session proxy; HTTP 302 to the US host, India page read from the body; first 20 pieces of each listing, sorted "Featured"):
- https://www.caratlane.com/jewellery/flat+50+percent+on+making+charges.html (landing of 20 ads): every one of the first 20 pieces still says "Flat 100% off on Making Charges", valid 12 Dec 2026 00:00 to 27 Dec 2026, but the page's own heading still reads "Flat 50% Off Making On Charges" and its FAQ still explains "flat 50% off on making charges". The first 20 are a different set from 12 Dec: list ₹20,870 to ₹16,04,241, 1 of them under ₹25,000; offer price 1.5% to 22.2% below list (median 12.6%), against 3.1% to 30.9% (median 13.1%) on 12 Dec and 1.6% to 15.6% (median 6.5%) under the 50% text on 10 and 11 Dec.
- https://www.caratlane.com/jewellery/dhruva+by+caratlane.html: 100% off making on all first 20, 12 to 27 Dec; list ₹83,236 to ₹16,04,241, none under ₹25,000; 2.2% to 7.7% below list (median 3.5), as on 12 Dec.
- https://www.caratlane.com/jewellery/latest+designs.html (landing of the gifting card): all first 20 now say "Flat 100% off on Making Charges" (50% on 11 Dec); 6.5% to 18.4% below list (median 11.7), list ₹23,108 to ₹2,53,552.
- https://www.caratlane.com/jewellery/silver+diamond.html: "Flat 20% on MRP", 25 Nov to 16 Dec, exactly 20.0% on all 20 (₹5,100 to ₹13,200 at list).
- https://www.caratlane.com/jewellery/plain+gold-14kt+yellow-18kt+yellow.html: "Flat 15% off on Making Charges", 26 Nov to 27 Dec; 3.9% to 8.0% below list (median 5.0).
- https://www.caratlane.com/jewellery/22kt+gold.html: "Flat 10% off on Making Charges", 26 Nov to 27 Dec; 1.6% to 1.9% below list.
- Still no "extra 25%" and no ₹1 lakh threshold in any page data (the only "1 Lakh" is the filter "Gold Necklaces Under 1 Lakh"). All 23 offer ads still say 50%.

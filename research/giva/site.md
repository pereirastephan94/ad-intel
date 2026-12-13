# GIVA: what the website sells

Fetched 10 Dec 2026 (one to five days after the newest sampled ads started). Plain `curl -sS -L -A "Mozilla/5.0"` through the session proxy, tags stripped in Python. www.giva.co is a script-built shop: the home page returns almost no text, but collection pages carry the first 20 pieces of each listing in the server-rendered page (name, material line, price, struck price and "% off"). Prices below are those 20 pieces as served on 10 Dec, during the BOSS (Bling Out Season) sale that the ads started on 5 to 7 Dec. Product names on some listings carry a person's name; they are not repeated here.

## Pages read
- https://www.giva.co/ (home: 13 KB, script only, no readable text)
- https://www.giva.co/sitemap.xml (index of product, page and collection sitemaps; not followed further)
- https://www.giva.co/collections/price-drop-bestsellers ("Price Drop: Bestsellers", 322 products; landing of 13 sampled ads)
- https://www.giva.co/collections/all-1 (4,633 products; landing of 18 ads)
- https://www.giva.co/collections/bling-out-season-sale ("Bling Out Season Sale", 3,506 products; landing of 4 ads on checkout.giva.co)
- https://www.giva.co/collections/black-friday-sale-silver-jewellery-2026 (title "Black Friday Jewellery Sale 2026 | Buy 2 Get 1 Free", 3,491 products; landing of 2 ads)
- https://www.giva.co/collections/gifts-for-her (388 products; landing of 13 ads on checkout.giva.co)
- https://www.giva.co/collections/gifts-for-him (273 products; landing of 6 ads)
- https://www.giva.co/collections/thalassa-collection (65 products; landing of 1 ad)
- https://www.giva.co/collections/silver-jewellery (3,436 products)
- https://www.giva.co/collections/giva-silver-hustle ("925 Silver Jewellery Under ₹2,000", 263 products)
- https://www.giva.co/collections/kids-collection (177 products)
- https://www.giva.co/collections/wedding-collection (3,293 products)
- https://www.giva.co/collections/lab-grown-diamonds (2,511 products, Heer by GIVA)
- https://www.giva.co/collections/heer-by-giva-heer-signature-collection (184 products)
- https://www.giva.co/collections/9kt-gold
- https://www.giva.co/collections/patakha-collection (read 13 Dec 2026, 200; title "Shop Diwali Pataka Jewellery Collection", 97 products; landing of 15 sampled ads)

## Pages not read (not guessed)
- https://www.giva.co/pages/heer-by-giva (landing of the Heer catalogue ad): 404 on www.giva.co. The lab-grown diamond collection was read instead.
- https://www.giva.co/pages/big-sparkle-day, /pages/gifts-for-her, /pages/franchise, /pages/about-us: 404.
- https://www.giva.co/pages/heer-by-giva was tried again on 13 Dec 2026: HTTP 404 (the link of 3 more Heer ads).
- giva.co without www (landing of 4 sale-page ads): refused by the session's network proxy on 13 Dec 2026; the same collection was read on www.giva.co.
- web.giva.co (the footer's franchise, about, shipping and handling, terms of service and store locator pages): refused by the session's network proxy, so the franchise terms, the store count, the warranty and the return terms were not read.
- `/collections/<handle>/products.json`: 404 for every handle tried.
- The Google Play app page (landing of 18 ads), instagram.com/giva.co, fb.me lead forms (the 4 franchise ads) and the Facebook page: not fetched.

## Products on the site, with the sampled ads that sell them
| product_key | Site claim, quoted | First 20 pieces on 10 Dec | Sampled ads |
|---|---|---|---|
| silver_everyday | "Certified 925 sterling silver, genuine silver, across every piece." (silver-jewellery FAQ) | ₹999 to ₹4,499, each 27% to 72% below its struck price, median 46% (all-1; the same 20 pieces open the silver, wedding, Black Friday and Bling Out pages) | 74 |
| price_drop | "Price Drop: Bestsellers" | ₹999 to ₹4,499, 36% to 72% below the struck price, median 44%; 7 of the 20 are more than 50% below | 14 |
| black_friday | page title "Black Friday Jewellery Sale 2026 &#124; Buy 2 Get 1 Free" | same 20 pieces as all-1 | 8 |
| bling_out | "Bling Out Season Sale" | same 20 pieces as all-1 | 4 |
| thalassa | "Thalassa Collection: Elegant Ocean Jewellery" | ₹1,499 to ₹4,499, 53% to 64% below the struck price, all 20 more than 50% | 4 |
| giva_men | "Gifts for Him" | ₹999 to ₹11,999, 28% to 49% below | 2 |
| heer_lab_diamond | "Prices Starting at ₹6,000"; "0% Making charges" under every listed piece; "We do not use base metals or plating on our diamond jewellery"; 9K, 14K or 18K gold | ₹5,126 to ₹21,000, 7% to 30% below the struck price, median 23.5% (a ₹5,126 nose pin sits under the "starting at ₹6,000" line) | 2 |
| pataka | "Shop Diwali Pataka Jewellery Collection"; page copy "Patakha Jewellery Collection ... inspired by firecrackers, Diwali mithai, and rangoli"; Metal filter 925 Silver (96 of 97), colour filter Gold 64, Silver 27, Rose Gold 5; 3 nose pins | ₹499 to ₹2,499, each 38% to 55% below the struck price, median 40% (a ₹499 gift box at 55% off, nose pins ₹799) | 15 |
| gift_set | Buy 2 Get 15% off (COMBO15): not found on the pages read | not read | 1 |
| franchise | "Franchise" in the menu; the page sits on web.giva.co, not read | not read | 4 |
| wrapped_card | none (a year-in-review card) | none | 1 |

Site only, in none of the 114 ads: 9KT gold jewellery without diamonds (first 20 ₹4,716 to ₹23,625), kids' jewellery (177 pieces from ₹499), GIVA gift cards and gift store, the "Smart Purchase Plan", "Gold Rate Today", and the app's "5% cashback on every order".

## Offer and trust lines on the site
- Banner on every page read: "New here? Flat 15% off with code NEW15". The site ties the code to new customers; 15 sampled ad texts tie it to ₹999 instead (concepts.md).
- Silver FAQ: "GIVA also offers a lifetime replating guarantee on select pieces". The ads say "Lifetime Plating" with no "select pieces" (43 of 114 ad texts, and the store-count end cards).
- Silver FAQ on returns: "GIVA has a hassle-free return and exchange policy ... Check GIVA's website for the latest policy details, including eligible timeframes and conditions." No number of days for silver on the pages read; Heer says "15-day return window".
- The word "warranty" appears on none of the pages read; 40 of 114 ad texts list a 6-month warranty.
- Star ratings beside every listed piece: the first 20 on the price-drop page show 4.85 to 4.89 stars on 1,679 to 5,178 reviews each. No sampled image ad shows a rating; one catalogue text (1919395042743834) says "the pieces GIVA customers rate highest" over a bare packshot.
- No store count and no customer count on the pages read (the ads say 270+, 350+, 400 or 400+ stores, and 20 lakh+ or 1 crore+ customers).
- Footer: app "8M+ Downloads | 4.4", BIS licence line, company INDIEJEWEL FASHIONS PRIVATE LIMITED, annual returns FY 2019-20 to 2024-25.

## How the ads differ from the site
- "UPTO 50% OFF" is printed on 14 price-drop and BOSS ads; 13 of them land on a page where 7 of the first 20 pieces are more than 50% below their struck price (up to 72%). The cap in the ad is lower than the page's own markdowns, and no ad or page says what the struck price is.
- Black Friday: the ads say "UPTO 30% OFF" from 25 Nov; on 10 Dec the Black Friday page title says "Buy 2 Get 1 Free" and the first 20 pieces show 27% to 72% below the struck price.
- "Lifetime Plating" in the ads against "lifetime replating guarantee on select pieces" on the site.
- Heer: the ads say "0 Making Charges" and "Up to 0 Making Charges"; the site prints "0% Making charges" under every lab-grown piece listed and starts the range at ₹6,000.
- Heer, re-read 12 Dec 2026 for five new Heer ads (1098069136144231, 1153798747306953, 1578773300145860, 2217443275835970, 4532349197038583): https://www.giva.co/collections/lab-grown-diamonds read again (200). The ads' "0% making charges on the entire collection" matches "0% Making charges" under the listed pieces, but the pieces on the page also show a struck price with a discount (17% and 20% on the two pieces read) beside it, which the ads never mention. "Hallmark": the page says "hallmarked 9K, 14K, and 18K gold", not "BIS Hallmark". "15 Day Easy Return" matches the "15-day return window". "Lifetime Exchange & Buyback": the page says "Lifetime exchange is also available" and gives no buyback line. "100% Certified Lab Diamonds": the page says certified diamonds with certification identical to mined stones; "100%" is not on it. "Little Luxuries collection" (ad text of 1098069136144231 and 1153798747306953) was not found on the page. The https://www.giva.co/pages/heer-by-giva landing page itself was not retried.
- Heer, read again 12 Dec 2026 (11 Dec 23:2x UTC) for the comparison rebuild: https://www.giva.co/collections/lab-grown-diamonds (200). All 20 listed pieces print "0% Making charges" beside a struck price and a "(N % off)" line: 6% to 30% off, median 23.5%. The page text says "hallmarked 9K, 14K, and 18K gold" and "Hallmarked Gold"; the only "BIS" on the page is the footer's licence number ("BIS : HM/C - ..."), not a "BIS Hallmark" claim. "Lifetime exchange is also available"; the word "buyback" is not on the page. "15-day return window" and "return within 15 days of delivery" match the ads' "Easy 15 Day Return". "100%" appears only as "100% real diamonds", not "100% Certified". "Little Luxuries" is not on the page. https://www.giva.co/pages/heer-by-giva, the address all five new Heer ads link to, returned 404 again.
- Pataka, read 13 Dec 2026 for 15 new ads (c96 to c108: 1121912830751983, 1143822138141325, 1148200074363316, 1152785920443824, 1419911140332017, 2274253730163143, 1450411809878355, 1451822506374280, 1466478501565617, 2231487944099272, 1662894485224520, 1664982091898403, 1756549232097092, 2004307690245069, 4683664245238719): https://www.giva.co/collections/patakha-collection (200) is titled "Shop Diwali Pataka Jewellery Collection" and shows 97 products, 96 of them 925 Silver, so the ads' "925 Sterling Silver" matches the page while the pieces on the cards are gold-toned or enamelled (the page's colour filter: Gold 64, Silver 27, Rose Gold 5). The first 20 pieces are ₹499 to ₹2,499, each 38% to 55% below a struck price (median 40%); none of this is on the cards, which show only "Flat 15% OFF above ₹999 | Code: NEW15". Pieces the ads name or show with a page match: a "Golden Rocket Ring" at ₹1,499 (struck ₹2,899, 48% off), a "Golden Matchstick Ring" at ₹1,299 (₹2,199, 41%), a "Rose Gold Chakri Twirl Studs" at ₹1,999 (₹3,299, 39%, a similar pair to the studs on three cards but not named by the ads) and three nose pins at ₹799 (₹1,299 to ₹1,499 struck). The ads never say "Diwali"; the page frames the range as firecracker, mithai and rangoli inspired. The banner on the page reads "New here? Flat 15% off with code NEW15", the same as the ad code; the ads tie it to ₹999 and above, the banner to new customers.
- Bling Out Season Sale, read again 13 Dec 2026 (200): 3,573 products; the first 20 pieces are ₹999 to ₹4,499, each 27% to 72% below a struck price (median 46%), the same 20 as on the silver pages. The four new gift-box cards (1829936744898440, 29586940857609998, 2073868107334724, 2242716256316533) print FLAT 15% OFF with NEW15 or FLAT 20% OFF with STEAL; the page banner shows only NEW15 and STEAL was not found on the page.
- Heer, read again 13 Dec 2026 for three new cards (1086023991082727, 2901340426909219, 4670564886510670): https://www.giva.co/collections/lab-grown-diamonds (200, 2,510 products). All 20 listed pieces print "0% Making charges" beside a struck price and "(N % off)": 6% to 30%, median 23.5%, pieces ₹5,117 to ₹20,970. It says "hallmarked 9K, 14K, and 18K gold" (not "BIS Hallmark"; the only "BIS" is the footer licence number), "15-Day Easy Returns" and "Lifetime exchange is also available - your Heer by GIVA piece retains its value for future upgrades", and no buyback line. It also says lab-grown diamonds "are not typically considered financial investments" and that gold itself "holds value well over time", which sits against the ads' "Lifetime Exchange & Buyback". "100%" appears only as "100% real diamonds"; "Little Luxuries" is not on the page. https://www.giva.co/pages/heer-by-giva, the link of all three, returned HTTP 404 again.
- Silver pages, read 13 Dec 2026: the silver FAQ says every piece carries a "925" hallmark stamp and that GIVA jewellery "complies with BIS (Bureau of Indian Standards) quality guidelines", with "a lifetime replating guarantee on select pieces" and no number of days for returns; the swap ads (1631421121636942, 2367507524103683) mention "Ultimate Jewellery Swap" and "GIVAExchangeFest" and neither word appears on the silver or sale pages read.
- Checked again 13 Dec 2026 (09:40 UTC) for the comparison refresh: https://www.giva.co/collections/patakha-collection (200, title "Shop Diwali Pataka Jewellery Collection", 97 products, Metal 925 Silver 96, Gold 64; first 20 at ₹499 to ₹2,499, 38% to 55% off, median 40%, four of them under ₹999: a ₹499 piece and three at ₹799), https://www.giva.co/collections/lab-grown-diamonds (200; 20 of 20 "0% Making charges", 6% to 30% off, ₹5,117 to ₹20,970; "hallmarked" 4 times, no "buyback"), https://www.giva.co/pages/heer-by-giva (404) and https://www.giva.co/collections/bling-out-season-sale (200; first 20 ₹999 to ₹4,499, 27% to 72% off; no "STEAL"). The findings above stand.

# DailyObjects: what the website sells

Fetched 3 Dec 2026 with curl through the session proxy (`curl -sS -L -A "Mozilla/5.0"`), tags stripped in Python. The site serves its listings and product pages as HTML, so no browser was needed. Prices are as served on 3 Dec 2026, 10 days after the sampled ads were pulled (23 Nov). Comparison: research/compare/mokobara-vs-dailyobjects/.

## Pages read (200 unless noted)
- https://www.dailyobjects.com/ (home: menu of Tech, Bags & Wallets, Work Essentials, Gifting, Collections; footer category list)
- https://www.dailyobjects.com/sitemap.xml (an index of seven sitemaps; not followed further)
- https://www.dailyobjects.com/backpacks/lp?f=cid~1201 (landing page of 3 bag ads: the Pivot pack-ups and the creator pack)
- https://www.dailyobjects.com/bags/cp?f=cid~1200 (landing page of 2 bag ads; a menu of bag types with no products in the served HTML)
- https://www.dailyobjects.com/pivot-taiga-backpack-basalt/dp?f=pid~BSLT-PVOT-TAIGA-BACKPACK
- https://www.dailyobjects.com/pivot-lunar-daypack-basalt/dp?f=pid~BSLT-PVT-LUNAR-DAYPACK
- https://www.dailyobjects.com/iphone-18/collection?f=cname~iphone-18,page~collection (landing page of 6 case ads; banners only in the served HTML)
- https://www.dailyobjects.com/collection?f=cname~stackecosystem,page~collection (landing page of 3 Stack ads)
- https://www.dailyobjects.com/wireless-charger/lp?f=cid~1809,type~powerbank (landing page of 4 Loop ads)
- https://www.dailyobjects.com/loop-qi2-certified-magsafe-compatible-aluminium-power-bank-10000-mah-titanium/dp?f=pid%7ETITNM-LOP-MAGSF-QI2-PWR-BNK-10000MH (landing page of 1 Loop ad)
- https://www.dailyobjects.com/desk-organisers/lp?f=cid~1702,deskType~desk-organisers and /slate-array-desk-organiser
- https://www.dailyobjects.com/collection?f=cname~nodeecosystem,page~collection
- https://www.dailyobjects.com/collection?f=designer~amrit-pal,page~studio and /collection?f=designer~kafeel-ji,hp_index~1,page~studio (the two artist-collection landing pages)
- https://www.dailyobjects.com/card-wallets/lp?f=cid~1302, /wallets-for-men/lp?f=cid~1305, /phone-wallets/lp?f=cid~1805, /tote-bags/lp?f=cid~1203 (served the crossbody list)
- https://www.dailyobjects.com/warranty-policy, /terms-of-use, /faqs

## Pages that failed (not guessed)
- https://www.dailyobjects.com/loop-qi2-certified-magsafe-compatible-aluminium-power-bank-10: "WE COULDN'T FIND THE PAGE" (a shortened URL typed by hand; the ad's full URL above loaded).
- The iPhone 18 collection and the bags category serve banners and menus only; their product grids are filled by script and were not read. Case prices below come from the Stack and artist pages.
- /wallets-for-men/lp served text with no product list; card wallets were read from /card-wallets/lp.
- /tote-bags/lp?f=cid~1203 served the crossbody list, so tote prices were not read.

## Products (product_key, headline claim quoted from the site, price on 3 Dec 2026)

| Key | Product | Headline claim (quoted) | Price (MRP) on 3 Dec | In the 30 sampled ads |
|---|---|---|---|---|
| bags | Backpacks (Pivot Taiga, Pivot Lunar Daypack, Pivot Meridian Convertible Briefpack, Field, Wing, Pedal), plus totes, crossbody, messenger and duffle bags in the menu | Taiga: "made from recycled nylon ripstop—Marine Weave—engineered from ocean waste", "Padded 14 inch Laptop Sleeve", "Trolley strap at the back to slide over suitcases", capacity "16.20 Litres". Backpacks page: "Pivot backpack for office and travel", "Carry-on travel backpack for week-long trips" | Pivot Taiga ₹4,499 (₹5,499); Pivot Lunar Daypack ₹3,999; Pivot Meridian Convertible Briefpack ₹6,999 (₹7,999); Field ₹3,499 (₹3,749); Pedal Daypack ₹1,799 (₹2,343) | 5 |
| phone_case | Stack phone cases and add-ons (case, clear, leatherette, signature, grip and stand, wallet stand, Flex Stand, lanyard) and iPhone 18 cases | Stack: "a modular system of phone accessories", "over a thousand combinations"; awards named as "Red Dot 2026, iF Design 2026, and European Product Design Award 2025" | Stack case for iPhone 17 ₹1,599 (₹1,799); Stack Leatherette for iPhone 18 Pro ₹2,499 (₹3,099); Stack Phone Wallet Stand ₹2,999 (₹3,499); Stack Flex Stand ₹999 (₹1,299) | 9 |
| power_bank | Loop Qi2-certified MagSafe-compatible aluminium power banks | "Loop Qi2-Certified MagSafe-Compatible Aluminium Power Bank" in 5,000, 10,000 and 20,000 mAh; 4.6/5 from 553 reviews on the 10,000 mAh page | 10,000 mAh ₹5,999 (₹8,499); 20,000 mAh ₹7,499 (₹9,999); 5,000 mAh ₹3,999 (₹6,999), sold out | 6 |
| desk_organiser | Array desk organiser; Note lamp-charger | Array: "Three trays, one compact footprint", "Available in three colourways: Ember, Sand, and Slate" | Array ₹4,999 | 4 |
| artist_case | Artist-collection MagSafe cases (Stride 3.0) | One collection page: "70-year-old artist", "seven expressions, three languages, all in the name of love!" | ₹1,499 each (iPhone 18 Pro) | 2 |
| node | Node modular wireless chargers | "Meet Node. Modular wireless power, wherever you need it."; a "Qi2.2 phone stand with 7800mAh built-in battery"; a disc with "Qi2.2 25W wireless charging" | not shown in the served HTML ("Configure Now") | 1 |
| gift_mix | Gifting menu (by occasion, relationship, persona, price band) | "CHRISTMAS GIFTING", "Gifts under 500" to "Gifts under 5000" | | 3 |

Site only, in none of the sampled ads: card wallets (Analog RFID MagSafe 5 Card Wallet ₹2,499 from ₹2,999; 7 Card Wallet with Money Clip ₹2,999 from ₹3,499), men's and women's wallets, tote, crossbody, messenger and duffle bags, laptop sleeves, watch bands, wireless chargers, cables and stationery.

## Results and scale claims on the site
- Stack's three design awards, named with years (above).
- Loop 10,000 mAh: 4.6/5 from 553 reviews; Pivot Lunar Daypack 4.6/5 from 9 reviews.
- "FEATURED IN" press block on the home page (logos only in the served HTML; not read).

## Terms and legal lines
- Product pages: "MRP Inclusive of all taxes"; "Free shipping on orders above ₹1199"; "₹99 extra charges for all Cash On Delivery orders".
- Returns (product page): "30-day return or replacement—no questions asked. Product ordered must be unused, in original condition, and in brand packaging." and "6-month replacement for manufacturing or functionality defects."
- Warranty policy: "a Limited Lifetime Warranty. The warranty is valid for upto six months from the date of purchase", with timelines that "may vary" by product.
- Seller: Firki Wholesale Pvt. Ltd.; the Pivot bags say "Designed and Made in India".

## How the ads differ from the site
- **No price in any ad**: every product page read shows a price and most show a struck MRP (Taiga ₹4,499 from ₹5,499); none of the 30 ads shows or says a price, and no ad mentions a sale.
- **Bag claims the ads leave out**: the Taiga and Lunar pages lead on recycled "Marine Weave" from ocean waste, a 14 inch laptop sleeve and a trolley strap. The two Pivot studio films show packing with no speech and only the product name on screen; "Marine Weave" and "Sustainable Bags" appear only as tag words in brackets at the foot of their ad text, and neither film shows the laptop sleeve, the trolley strap or a capacity. The creator pack-up says the bag fits his shoot kit and matches his outfit.
- **Design awards**: the Stack page names Red Dot 2026, iF Design 2026 and the European Product Design Award 2025; the one ad that mentions awards (a creator's Stack day) says only "international design awards", with no name or year on screen.
- **Loop sizes**: the site sells 5,000, 10,000 and 20,000 mAh (the 5,000 sold out on 3 Dec), so the creator test's three sizes match it; the ads that print "10000 mAh" show one of the three. The site's product name carries "Qi2-Certified" and "MagSafe-Compatible", which one ad text uses and the creator test turns into "true MagSafe".
- **Artist claims**: the "seven expressions" and "70 year-old artist" in one ad text are the collection page's own words; the ad itself shows two designs and no age.
- **Wallets**: the site sells RFID MagSafe card wallets and men's and women's wallets; no sampled ad sells a wallet on its own. The Stack wallet stand (a card holder that clips to the case) appears inside case and gift ads.
- **Warranty**: no ad states one; the site's policy says both "Limited Lifetime Warranty" and "valid for upto six months".

## Re-read on 10 and 11 Dec 2026 (for the 67-ad sample)
On 10 Dec the Taiga, Stack Clear, Loop, Puft Oversized Tote, watch-band and warranty pages were read again (figures recorded in research/compare/mokobara-vs-dailyobjects/products.json): Taiga ₹4,499 (₹5,499); Puft Oversized Tote ₹3,999 (₹5,799); the Stack Clear page says "6-month replacement for manufacturing or functionality defects" and "Free shipping on orders above ₹1199"; the Loop 10,000 mAh page says "1-year replacement" for defects and has no "India's 1st" line; Natural Link Steel band ₹7,999 (₹9,999).

On 11 Dec, with the same curl method, the landing pages of the seven new image ads that were not read before (200 each):
- https://www.dailyobjects.com/wireless-charger/lp?f=cid~1809,type~charging-stations (the Loft ad's page): four "Loft Charging Station 65W" colours (Clay, Mandarin, Charcoal, Forest), each ₹4,999 (₹5,999).
- https://www.dailyobjects.com/tote-bags/lp?f=cid~1204,type~idyll-tote (the Idyll ad's page): "Cardinal Love Idyll Tote Bag" ₹3,499 (₹4,699); Space Blue, Carbon Black and Slate Gray Idyll Tote ₹3,499 (₹4,499).
- https://www.dailyobjects.com/gifting (the corporate gifting ad's page): "CORPORATE GIFTING. We've simplified the modern art and science of Corporate Gifting by breaking down the ultimate gifting equation in equal parts-thought, function and experience", with "LEARN MORE"; no price, minimum order or steps on that page; gifts by persona and by budget (tech kit organisers ₹1,299 to ₹1,999).
- https://www.dailyobjects.com/iphone-18/collection?f=cname~iphone-18,page~collection (the Stack Leatherette carousels' page): banners only in the served HTML, as on 3 Dec.

Not read: the home page's product grid behind the two briefcase catalogue cards (they link to the home page, and the briefcases were not found among the products read).

### How the image ads differ from the site
- **No price on any image ad**: the Idyll Tote sells at ₹3,499 from ₹4,499 and the Loft at ₹4,999 from ₹5,999, yet neither image shows a price; the Idyll image has run 144 days with no ad text at all, only a page title as its headline.
- **Corporate gifting**: the ad text is the page's own first sentence; neither gives a price, a minimum order or a step.
- **Loft "Charge everything you need"**: the page sells a 65W charging station in four colours; the image shows one phone on one unit and no wattage.

## Re-check on 11 Dec 2026 (16 ads added by the puller)
Fetched 11 Dec 2026 with `curl -sS -L -A "Mozilla/5.0"`, tags stripped in Python. Pages read (200): the Apple watch-bands list (/watch-bands/apple/lp?f=b~apple,cid~1801), the Idyll tote list (/tote-bags/lp?f=cid~1204,type~idyll-tote), the charging-stations list (/wireless-charger/lp?f=cid~1809,type~charging-stations), the tech organisers list (/mobile-accessories-organisers/lp?f=cid~1703,type~tech) and the crossbody list (/crossbody-bags/lp?f=cid~1203_1811,type~pangea-crossbody). These are listing pages, so only names, prices and category text were read, not product pages. None of the 16 new ads shows or states a price; the figures below are site prices, for reference only.

| Ad claim or product | What the page shows (11 Dec) | Ads |
|---|---|---|
| Ellipse leather band, "leather and silicone", "breathable", "gender-fluid fit" | Ellipse Leather Apple Watch Band, ₹2,999 (MRP ₹3,799), in 38/40/41 mm and 42/44/45/46/49 mm and several colours; the list page does not repeat "breathable" or "gender-fluid" | 2200317523864578 (c65) |
| Link Steel band, "316L stainless steel", "tested for 3000 plus adjustments" | Link Steel Apple Watch Band, ₹7,999 (MRP ₹9,999), Natural and Noir. Category text: "316L stainless steel links for durability". The 3000-adjustment test is not on the list page | 1616192873303098 (c67) |
| Sand Pivot Orbit Fanny, "lightweight" | Sand Pivot Orbit Fanny ₹1,999 (MRP ₹2,599); no weight on the list page | 1572375814656028 (c66) |
| Vault tech organiser, "ripstop metal" | "Blue Ripstop Vault Tech Organiser" Small ₹1,499 (MRP ₹1,999), Medium ₹1,999 (₹2,499); also Royal Enfield X DO Vault, Small ₹1,799, Medium ₹2,299. The word "ripstop" is fabric, so "metal" in the ad is probably misheard | 1151320140575336 (c72) |
| Idyll tote, "water repellent", "durable" | Carbon Black Idyll Tote ₹3,499 (MRP ₹4,499); the list page makes no water claim. The bag is not named in the ad | 1134908429504092 (c78) |
| Loft "power strip", "4 devices at once" | Loft Charging Station 65W (Clay, Mandarin, Charcoal, Forest), ₹4,999 (MRP ₹5,999); no device count on the list page. The ad calls it a power strip | 2223798238516182 (c77), 1138848682392949 (re-run of c62) |

Not checked: the Node ads (c70, c71, c73, c79; "one power cable", "the lamp has its own battery", "USB-C port" are spoken or shown only), the Stack ecosystem ads (c69, c74, c75; "Fig and Lagoon" shades, "colour plates"), the green backpack (c68, not named) and the beige power bank (c76, not named). Earlier checks in this file (Node, Stack, Loop) still stand; their prices were read on 3 Dec.


## Re-read at the 83-ad build (11 Dec 2026, late)
Same curl method, two pages the comparison plan quotes (200 each): the Idyll tote list (/tote-bags/lp?f=cid~1204,type~idyll-tote) still shows Idyll Tote ₹3,499 (₹4,499) and the Cardinal Love Idyll Tote Bag ₹3,499 (₹4,699); the Pivot Taiga page (/pivot-taiga-backpack-basalt/dp?f=pid~BSLT-PVOT-TAIGA-BACKPACK) still shows ₹4,499 (₹5,499). No change from the earlier 11 Dec reads.

## Re-read at the 84-ad build (13 Dec 2026)
https://www.dailyobjects.com/gifting (200, curl) and https://www.dailyobjects.com/corporate-gifting (200). The gifting page still opens its "CORPORATE GIFTING" block with "We've simplified the modern art and science of Corporate Gifting by breaking down the ultimate gifting equation in equal parts-thought, function and experience ...", which is the ad text of c58 and its 12 December re-run (1188950933531303); the sentence has no price, minimum order or turnaround. The page lists curated bundles at ₹1,299 to ₹3,499 and the corporate page shows a corporatesales email address, "CO-BRANDING" and "CORPORATE PICKS" blocks and a customer quote about customisation; neither page states a minimum order. No ad shows or states a price, so there is nothing to mismatch.

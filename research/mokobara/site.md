# Mokobara: what the website sells

Fetched 3 Dec 2026. Plain curl through the session proxy (`curl -sS -L -A "Mozilla/5.0"`) got a 403 "Verifying your connection" challenge page on every URL, the sitemap included, so every page below was rendered in Playwright (Chromium 1243) through the same proxy, and the text read with `document.body.innerText`. The site is a Shopify store, so `/products/<handle>.js` (opened in the same browser) gave each product's variants, price and list price. Prices are as served on 3 Dec 2026, six days after Black Friday (27 Nov 2026) and 10 to 14 days after the sampled ads were pulled (20 to 25 Nov), so they are not the prices on the days the ads ran. Comparison: research/compare/mokobara-vs-dailyobjects/.

## Pages read (200 unless noted)
- https://mokobara.com/ (home: menu, bestsellers with prices, "The Toggle Series" banner, "Get caught in 24K" banner, store locator, footer links)
- https://mokobara.com/collections/bags-and-backpacks
- Backpacks: /collections/bags-and-backpacks/products/beetle-toggle-backpack, /collections/bags-and-backpacks/products/rogue-toggle-backpack, /products/boxer-studio-backpack, /products/the-hovercraft-backpack, /products/the-work-backpack-%E2%85%B1 (now titled "Marshal Terra Backpack"), /products/teleporter-toggle-backpack
- Totes and briefcase: /collections/explore-totes-handbags/products/the-astrid-tote, /collections/explore-totes-handbags/products/the-sunflower-tote, /collections/bags-and-backpacks/products/the-transit-briefcase
- Wallets: /products/stash-bifold, /products/stash-card-case, /products/24k-stash-card-sleeve, /products/stash-travel-bifold, /products/24k-stash-travel-wallet
- Luggage: /products/the-aisle-trunk-large, /collections/explore-aisle-luggage/products/the-aisle-trunk-set-of-2, /collections/explore-transit-luggage/products/the-transit-luggage-set-of-3, /products/the-transit-luggage-set-of-2, /products/the-transit-check-in-large-luggage
- Product JSON: /products/beetle-toggle-backpack.js, rogue-toggle-backpack.js, boxer-studio-backpack.js, the-hovercraft-backpack.js, the-transit-briefcase.js, the-sunflower-tote.js, the-astrid-tote.js, stash-bifold.js, stash-card-case.js, the-transit-luggage-set-of-3.js, the-aisle-trunk-set-of-2.js
- Terms: /pages/faq, /pages/30daytrial, /pages/ctrl-z-policy, /pages/terms, /policies/refund-policy, /pages/warranty (a claim form; no terms beyond the menu), /collections/clearance-sale-3-0

## Pages that failed (not guessed)
- Every URL by plain curl, including https://mokobara.com/sitemap.xml: 403 challenge page ("Your connection needs to be verified before you can proceed"). The sitemap was not read in the browser either, so no full product list was taken from it.
- https://mokobara.com/products/the-work-backpack-%E2%85%B1.js: no response in the browser (the HTML page for the same product loaded).
- https://mokobara.com/collections/wallets ("Slim Wallets"): loaded but listed "No products found"; wallet pages were read one by one instead.
- https://mokobara.com/collections/black-friday-sale: 404. This URL was a guess; the home page on 3 Dec links no Black Friday page and shows no Black Friday banner, so the sale page the ads sent people to could not be read.

## Products (product_key, headline claim quoted from the site, price on 3 Dec 2026)

| Key | Product | Headline claim (quoted) | Price (MRP) on 3 Dec | In the 31 sampled ads |
|---|---|---|---|---|
| bags | Backpacks, totes and briefcases: Beetle, Rogue, Boxer Studio, Hovercraft, Marshal Terra, Teleporter, Transit backpacks; Astrid and Sunflower totes; Transit Briefcase | Home: "The Toggle Series. Backpacks designed for the work-from-anywhere movement." Every bag page: "12 Months Warranty", "30 Day Return Policy", "Not 100% Sure? Order and try mokobara for 30 days. No strings attached." Beetle: "The most compact of our Togglers", "Expandable capacity of up to 5 litres", "Fits a 14'' Mac" | Beetle ₹8,999 (₹12,999); Rogue ₹9,999 (₹13,999); Boxer Studio ₹8,999 (₹12,999); Hovercraft ₹6,999 (₹10,999); Marshal Terra ₹12,999 (₹15,999); Teleporter ₹10,999 (₹14,999); Transit Briefcase ₹5,499 (₹8,999); Astrid ₹6,499 or ₹6,999 by colour (₹8,999); Sunflower ₹6,999 (₹10,999) | 11 (8 backpacks, 3 totes or briefcase) |
| wallet | Stash wallets in leather: Bifold, Card Case, Card Sleeve, Travel Wallet, each also in "24k Mokogram" colours | "Crafted with soft, natural-grain leather.", "RFID protected." (Bifold, Card Case), "12 Months Warranty". Home banner: "Get caught in 24K. A touch of luxury to your daily carry." | Stash Bifold ₹2,199 (₹2,999), 24k colours ₹2,499 (₹3,299); Stash Card Case ₹1,799 (₹2,999), 24k colours ₹1,999 (₹3,299); 24k Stash Card Sleeve ₹1,699 (₹2,499); Stash Travel Wallet ₹2,499 (₹3,999); 24k Stash Travel Wallet ₹2,699 (₹4,299) | 10 |
| luggage | Hard luggage: Aisle Trunk, Transit, Iconic, Access, Em ranges and sets | Transit: "3 Years Warranty", "one-push TSA-approved lock", "YKK Zippers". Aisle Set of 2: "1-YEAR AIRLINE DAMAGE COVER ₹499 Free with this luggage". Aisle Trunk Large: "Capacity: 105 liters"; Transit Check-in Large: "Capacity: 100 litres" | Transit Set of 3 ₹16,999 (₹38,999); Transit Check-in Large ₹7,999 (₹16,999); Aisle Trunk Large ₹6,799 (₹14,999); Aisle Trunk Set of 2 ₹10,999 (₹21,999) | 7 |
| sale_no_product | Whole-store sale | No Black Friday page or banner on 3 Dec; the menu shows "Clearance Sale" (Clearance Sale 3.0: Em Set of 2 ₹11,999 from ₹27,999, Astrid Tote V2 ₹4,599 from ₹8,999, Offshore Backpack ₹5,499 from ₹8,999) | | 3 |

Site only, in none of the sampled ads: slings and crossbodies, travel accessories (packing cubes, Moko Pin, the Moko Tracker at ₹2,499 from ₹4,999 "Via Apple's Find My or Google's Find Hub network"), gift cards, and the clearance range.

## Results and scale claims on the site
- "58 reasons to visit us IRL" over the store locator (58 stores; cities listed from Delhi NCR to Kozhikode).
- No customer count, rating total or ranking claim on the pages read.

## Terms and legal lines
- Prices: "MRP: ₹... Incl. of all taxes", with "PAY IN 4 ... 0% interest · snapmint".
- Warranty (FAQ): "6 year worry-free warranty on our Iconic Range, Access Range and Em Range", "3 year warranty on our Transit Range", "12 month worry-free warranty on our backpacks, briefcases and select totes"; it "covers the repair or replacement of any defective material or component, and not regular wear and tear".
- 30-day trial: the FAQ says "we offer a 30 day risk free return on all our products. All of it."; the trial page lists exclusions, among them "Wallets", personalised products, the Moko Tracker and purchases from marketplaces (Amazon, Flipkart, Myntra and others).
- CTRL+Z airline damage: "We replace your Moko, at zero charge, for any airport damage"; "automatically activated with every luggage purchase"; a PIR within 7 days; not for marketplace, multi-brand outlet or bulk purchases.
- Refunds: "10 to 12 working days"; returns "only with the original packaging along with the invoice copy".

## How the ads differ from the site
- **Black Friday prices against the prices on 3 Dec**: of the nine receipt ads (all under "up to 60% OFF"), three show the same sale price and MRP the site lists six days after Black Friday: Beetle ₹8,999 from ₹12,999, Rogue ₹9,999 from ₹13,999, Stash Card Case ₹1,799 from ₹2,999. The Beetle, Rogue and Boxer Studio product data hold one price for every colour, and the launch cards of 13 and 18 Nov show the same figures, so for these three bags the "Black Friday price" is the launch price and the price after the sale. The other receipts sat ₹200 to ₹2,000 under the 3 Dec price: Stash Bifold ₹1,999 (now ₹2,199), Transit Briefcase ₹4,499 (now ₹5,499), Sunflower Tote ₹5,999 (now ₹6,999), Transit Set of 3 ₹15,999 (now ₹16,999), Aisle Trunk Set of 2 ₹8,999 (now ₹10,999). The MRPs on every receipt match the site, so each receipt's cut (28.6 to 59.1 percent) is a cut from the MRP, not from the price the day before the sale.
- **"Up to 60%"**: no receipt reaches 60 percent; the luggage sets come within a point (59.0 and 59.1 percent). The two bag receipts are 28.6 and 30.8 percent.
- **24k wallet prices**: the 24k cards' ₹2,499 (Bifold) and ₹1,999 (Card Case) are the site's 24k colour prices; the receipts' ₹1,999 and ₹1,799 are the plain colours. So the two are different variants, as concepts.md suspected; no ad says so. The site lists 24k MRPs of ₹3,299, which no 24k card shows.
- **30-day trial**: the Terra card says "TRY IT FOR 30 DAYS" and every bag page carries the trial; the trial page excludes wallets, which no wallet ad mentions (none offers a trial either).
- **Airline damage cover**: the Transit large video says one year of free airline damage cover; the Aisle Set of 2 page shows "1-YEAR AIRLINE DAMAGE COVER ₹499 Free" and the CTRL+Z page covers every luggage purchase. The video's 3-year warranty matches the Transit range.
- **Terra price**: the catalogue card shows ₹9,499 struck from ₹16,999; the page (now "Marshal Terra Backpack") lists ₹12,999 from ₹15,999.
- **Capacities**: 105 L (Aisle Trunk large) and 100 L (Transit large) said in the voice reviews match the product pages. Beetle is 25 L, 30 L expanded; Rogue 32 L; Boxer Studio 22 L, 27 L expanded. The Beetle and Boxer Studio ad texts give 5 litres of expansion and the Astrid tote video 22 L; all three match the pages.

## Re-read on 11 Dec 2026 (for the 67-ad sample)
Same method (Playwright, Chromium 1243, through the session proxy): the home page, then each product's `/products/<handle>.js` fetched from inside the loaded page; for two old handles the HTML page was fetched to see where it redirects. Prices are as served on 11 Dec 2026, during the Holiday Sale, 5 to 30 days after the eight new ads started.

Pages read (200 unless noted): https://mokobara.com/ (top banner, repeated: "HOLIDAY SALE - UPTO 50% OFF", "LIVE NOW"; no Going Places banner); /products/the-astrid-tote.js, /products/the-astrid-tote-v2.js, /products/the-easy-going-tote.js, /products/the-bliss-tote.js, /products/the-sunflower-tote.js, /products/studio-crossbody.js, /products/24k-stash-bifold-wallet.js, /products/rogue-toggle-backpack.js, /products/the-belle-tote.js, /products/the-work-backpack.js; HTML of /products/the-astrid-tote-1 and /products/the-sunflower-tote-1 (the two handles the ads link to), /products/24k-stash-bifold-wallet, /products/the-work-backpack, /collections/clearance-sale-3-0.

Pages that failed (not guessed): /products/the-astrid-tote-1.js and /products/the-sunflower-tote-1.js returned 404 as product data, but their HTML pages redirect to /products/the-astrid-tote and /products/the-sunflower-tote, so the ads' links still open the product. /pages/going-places returned 404; this URL was a guess, so it shows only that no page sits at that address.

| Product (ad idea) | Claim quoted from the page | Price (MRP) on 11 Dec |
|---|---|---|
| Astrid Tote (c27, c36) | "Crafted with premium vegan leather", "Padded laptop sleeve which fits up to a 16” laptop", "Luggage sleeve which secures to any Mokobara luggage" | Oatmilk and Morning Affirmations ₹5,999, Grape Expectations ₹6,999 (sold out), all from ₹8,999: 33.3 and 22.2 percent off. Astrid Tote (V2) ₹4,599 (₹8,999), 48.9 percent |
| Easy Going Tote (c35) | "Crafted with water-resistant vegan leather on the exterior", "Laptop sleeve fits up to a 14\" laptop" | ₹5,999 or ₹6,499 by colour (₹11,999) |
| Bliss Tote (c41) | "Crafted with nylon and vegan leather trims", "Water resistant", laptop sleeve "fits up to a 15.6’’ laptop" | ₹6,799 (₹10,999); colours "Plot Twist", "Money Moves", "Old Money" |
| Sunflower Tote (c20, c37) | "The Sunflower Tote is water resistant", "Padded laptop sleeve that fits up to a 14” laptop", "Luggage sleeve" | ₹6,499 (₹10,999) |
| Studio Crossbody (c38) | "Crafted with Nylon & vegan leather trims", "Water resistant", "Capacity: 3 litres" | ₹4,999 (₹6,999) |
| Belle Tote (c22, c26, c28, c32) | "Crafted with premium vegan leather", "Fits a 16” MacBook or any laptop up to 36 cm in length", "Luggage sleeve secures to any Mokobara luggage", "Capacity: 18 litres" | Croquette Brown and Croquette Green ₹7,999, other colours ₹6,499 (all ₹9,999) |
| 24k Stash Bifold Wallet (c39) | "Crafted with soft, natural-grain leather.", "Carries up to 12 cards.", "RFID protected." | ₹2,499 (₹3,299) |
| Rogue Toggle Backpack (c21, c40) | "Fits up to a 16’’ Mac", "Bottle pocket", "Capacity: 32 litres" | ₹9,999 (₹13,999) |
| Work Backpack (c29) | "DESIGNED FOR #GOINGPLACES", "Crafted with water resistant Vegan Leather and Nylon fabric", "Has our signature luggage sleeve" | ₹8,199 (₹13,999), 41.4 percent |

### How the eight new ads differ from the site
- **Astrid Tote "Up to 50% off"**: the Astrid film's ad text, re-sent unchanged on 5 Dec (1461974075608543), says "Up to 50% off at the Going Places sale". On 3 Dec the Astrid sold at 22.2 to 27.8 percent off; on 11 Dec, under the Holiday Sale banner, at 22.2 or 33.3 percent. Only the separate clearance "Astrid Tote (V2)" comes near 50 (48.9 percent). The home page names the Holiday Sale, not Going Places.
- **Sunflower Tote captions**: the c37 video's "WATER RESISTANT" and luggage-sleeve captions match the page ("The Sunflower Tote is water resistant", "Luggage sleeve"); its text fields are unfilled placeholders, so the ad never names the tote outside its end card.
- **Bliss Tote**: the page exists (₹6,799 from ₹10,999); the ad's film shows no name, price or text on screen.
- **Rogue demo**: the film's two call-outs (luggage sleeve, bottle pocket) match the page; it shows no litres or laptop size, which the page states (32 litres, 16 inch Mac).
- **Easy Going Tote**: the ad text spells it "East Going Tote"; the page title is "Easy Going Tote".

## Re-read on 11 Dec 2026 (for the eight ads added to reach 75)
Same method (Playwright, Chromium 1243, through the session proxy): the rendered page text of five product pages named in the new ads' links. Prices are as served on 11 Dec 2026. Every page carries the header banner "HOLIDAY SALE - UPTO 50% OFF", "LIVE NOW" and a Moko Tracker add-on (₹2,499 from ₹4,999, "Via Apple's Find My or Google's Find Hub network").

Pages read (200): /products/the-aisle-trunk-check-in, /products/the-aisle-trunk-cabin, /products/the-aisle-trunk-large, /products/marshal-terra-backpack, /products/the-take-out-lunch-bag. The Moko Tracker and Stash Card Case cards were checked against the add-on strip and the earlier Stash Card Case row, not their own pages.

| Card (ad id) | Price on the card | Price (MRP) on the page, 11 Dec | Result |
|---|---|---|---|
| Aisle Trunk Check-in (1760153528862242) | ₹5,699, struck ₹12,999 | ₹5,699 (₹12,999) | match; 56.2 percent off under an "up to 50%" banner |
| Aisle Trunk Cabin (2424166721744661) | ₹5,299, struck ₹10,999 | ₹5,299 (₹10,999) | match; 51.8 percent |
| Aisle Trunk Large (1142979201693225) | ₹6,399, struck ₹14,999 | ₹6,399 (₹14,999) | match; the 3 Dec read gave ₹6,799, so it fell ₹400 during the sale; 57.3 percent |
| Marshal Terra Backpack (2227700437817055) | ₹12,699, struck ₹15,999 | ₹12,699 (₹15,999) | match; the 3 Dec read gave ₹12,999; 20.6 percent |
| Take-out Lunch Bag (1604519528026788) | ₹2,799, struck ₹4,999 | ₹2,799 (₹4,999) | match; 44.0 percent |
| Moko Tracker (29313180181671387) | ₹2,499, struck ₹4,999 | ₹2,499 (₹4,999) | match; 50.0 percent |
| Stash Card Case (1622639582486620) | ₹1,799, struck ₹2,999 | ₹1,799 (₹2,999) on 3 Dec | match to the earlier read |

### How the new ads differ from the site
- **Aisle Trunk link descriptions**: the Check-in ad says "Risk free trial included with extended warranty protection and keyless lock"; the page says "TSA-approved keyless lock", "3 Years Warranty" and "Try out your Mokobara for 30 days", with personalised products excluded from the trial. The Large ad's "TSA lock" and "30 days trial" also match. The Cabin ad's "German Makrolon Polycarbonate hard shell" and "8 silent-run wheels" match the page text. The "extended warranty" is the 3 years on the page.
- **Airline damage cover**: all three Aisle Trunk pages show "1-YEAR AIRLINE DAMAGE COVER, ₹499 Free with this luggage"; none of the three cards or link descriptions mentions it.
- **Marshal Terra**: the link description says "Airstrap technology uses a spring based system to absorb the weight of your carry"; the page says the same ("Airstrap technology uses a spring based system", 40 L, 16 inch laptop compartment, 12 Months Warranty). The card's 20.6 percent cut is the smallest of the 20 Holiday cards, yet it sits under the same "up to 50%" sticker.
- **Sale name**: the site banner reads Holiday Sale, up to 50%. The cards 29313180181671387 and 1604519528026788 carry ad text for Black Friday, up to 60%, so the ad text and the banner name different sales on the same pages.
- **Going Places sale**: the catalogue ad 1033935466087608 still says "Up to 50% off at the Going Places sale"; the banner on every page read names only the Holiday Sale.

## Added 12 Dec 2026: Jeanius pages for the 4 new ads
Fetched 12 Dec 2026 with curl through the session proxy: https://mokobara.com/products/transit-z-jeanius.js and https://mokobara.com/products/easy-going-tote-jeanius.js (both 200).
- Transit Z - Jeanius: ₹6,999 (₹10,999), one variant, in stock. "Crafted with reverse-coated nylon, and vegan leather trims", "Fits up to a 15.6'' laptop", "Cushioned microsuede lining", "2x water bottle/umbrella compartments", "Secret magnetic pocket for passport, boarding pass and cellphone", "Luggage sleeve secures to any Mokobara suitcase", 47 x 31 x 19 cm, 30 litres, 1.3 kg.
- Easy Going Tote - Jeanius: ₹6,999 (₹11,999), one variant, in stock. "Crafted with water-resistant vegan leather on the exterior", "Laptop sleeve fits up to a 14\" laptop", "iPad sleeve fits up to an 11\" iPad Pro", "Luggage sleeve", 30 x 42 x 14 cm.

### How the Jeanius ads differ from the site
- **Prices**: both cards match the pages (₹6999 from ₹10999 and from ₹11999), about 36 and 42 percent off. The headline's "Transit Z" belongs to the backpack page only; the tote cards carry it too.
- **Jeanius premium**: the Easy Going Tote lists at ₹5,999 or ₹6,499 in the colours read on 11 Dec; the Jeanius version is ₹6,999, so the denim-look finish costs more, with no ad saying so.
- **Material**: the ad copy says "classic, well stitched denim"; the pages describe reverse-coated nylon with vegan leather trims (backpack) and water-resistant vegan leather on the exterior (tote), not denim fabric. The pictures show a denim-look finish; "denim" is not a page claim.
- **Sale tags**: the four cards name no sale; the 12 Dec site banner still reads Holiday Sale, up to 50%, and the struck prices here are 36 and 42 percent.

## Re-read 12 Dec 2026 at build time (comparison rebuild on 79 ads)
Fetched 12 Dec 2026 with curl through the session proxy: /products/transit-z-jeanius.js, /products/easy-going-tote-jeanius.js, /products/the-easy-going-tote.js, /products/the-astrid-tote.js, /products/the-belle-tote.js and the home page (all 200). /products/the-beetle-toggle-backpack.js and /products/the-boxer-studio-backpack.js returned 404 (handles not found; those pages were read on 11 Dec under other handles).
- Jeanius pages unchanged from the morning read: Transit Z - Jeanius ₹6,999 (₹10,999), "Crafted with reverse-coated nylon, and vegan leather trims"; Easy Going Tote - Jeanius ₹6,999 (₹11,999), "Crafted with water-resistant vegan leather on the exterior". Neither page says denim.
- Easy Going Tote, other colours: ₹5,999 or ₹6,499, all from ₹11,999 (Grape Expectations sold out).
- Astrid Tote: ₹5,999 or ₹6,999 (MRP ₹8,999), 33.3 or 22.2 percent off, unchanged from 11 Dec.
- Belle Tote: ₹6,499 or ₹7,999 (MRP ₹9,999), unchanged.
- Home page banner: "HOLIDAY SALE - UPTO 50% OFF", with Holiday Sale Dec2026 collections for backpacks, totes, luggage, briefcases and accessories.

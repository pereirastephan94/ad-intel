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

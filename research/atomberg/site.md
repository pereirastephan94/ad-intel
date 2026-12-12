# Atomberg: what the website sells

Re-read 8 Dec 2026 for the 60-ad refresh (first read 23 Nov 2026, kept below where nothing changed). On 8 Dec plain curl got a Cloudflare challenge page (403, "Verifying your connection...") on every atomberg.com URL, so the pages were read with Playwright (Chromium) through the session proxy, `document.body.innerText` for visible text and `textContent` for the folded product details and FAQs. Each product's `/products/<handle>.js` gave its exact title, price and list price. Customer reviews on the pages name people; none of those names is used here. Comparison: research/compare/atomberg-vs-qubo/.

## Pages read on 8 Dec 2026 (all 200 in the browser)
- https://atomberg.com/ (home: menu, product tiles with prices)
- https://atomberg.com/smart-lock-sl-1 (the SL 1 page, landing page of both lock ads) and /products/atomberg-smart-lock-key-free-locks-care-free-lifestyle.js
- https://atomberg.com/products/intellon-waterpurifier (landing page of 7 Intellon ads; 3 more land on /intellon-waterpurifier, which redirects here) and its .js
- https://atomberg.com/atomberg-zenova-mixer-grinder-with-coarse-mode (redirects to the Zenova product page; landing page of 8 mixer ads) and /products/atomberg-zenova-mixer-grinder-with-coarse-mode.js
- https://atomberg.com/collections/mixer-grinder (landing page of the 8 December Zenova ads)
- https://atomberg.com/products/atomberg-zenova-fresh-juicer-mixer-grinder (landing page of one Zenova ad, 1698370861801140)
- https://atomberg.com/products/atomberg-velza and its .js (landing page of the 6 Velza ads)
- https://atomberg.com/products/atomberg-zephyr-nutri-blender and its .js (landing page of the 3 Zephyr ads)
- https://atomberg.com/collections/wall-fans (landing page of the 3 wall fan ads)
- https://atomberg.com/collections/pedestal-fans (landing page of 6 pedestal fan ads)
- https://atomberg.com/exhaust-fans (exhaust fan collection)
- https://atomberg.com/collections/atomberg-ceiling-fans
- https://atomberg.com/policies/refund-policy

Read on 23 Nov 2026 and not re-read: sitemap.xml and sitemap_products_1.xml (59 product pages), /collections/smart-locks, /renesa-table-fan, /policies/terms-of-service, /pages/about-us, and the .js files of the Aris Contour, Erica Signature, Renesa Halo, Renesa pedestal, Studio exhaust, Azhero and Cypheo Elite products.

## Pages that failed (not guessed)
- Every atomberg.com URL by plain curl on 8 Dec: Cloudflare challenge, 403. Read in the browser instead (above).
- https://www.atomberg.com/: refused by this session's proxy on 23 Nov (host not allowed); not tried again.
- The Amazon.in listing the one Intellon image ad links to (amazon.in/Atomberg-Intellon-Alkaliser-TDS-Based-Filtration/dp/B0F6CXR97M): not read.
- The two catalogue cards (1135439515769497, 1796193568156643) link to the home page, which names neither product; the blender set and the four-jar mixer on them were not matched to a product page.

## Products (product_key, headline claim quoted from the site, price on 8 Dec 2026)

| Key | Product | Headline claim (quoted) | Price (list) on 8 Dec | In the 60 sampled ads |
|---|---|---|---|---|
| smart_lock | SL 1 Smart Lock | "Atomberg SL 1 Smart Door Lock \| 6 Ways Unlocking \| Fingerprint \| PIN \| Remote OTP \| NFC Card \| Atomberg Home App (Data Stored in India) \| Key \| 5 Stainless Steel Bolt \| 2 Year Warranty" | ₹14,999 (₹25,000); "Starting from ₹1,667/Month" (₹1,250 on 23 Nov) | 2 |
| smart_lock (site only) | Azhero, Cypheo Elite | listed in the smart-locks collection (23 Nov) | ₹10,499; ₹29,999 (23 Nov) | 0 |
| water_purifier | Intellon Water Purifier | "Atomberg Intellon - India's 1st Adaptive Water Purifier* \| RO+UF+UV+Alkaliser \| ... \| TDS-Based Filtration \| ... \| 2 Year Warranty \| Lowest Cost of Ownership", "*For Home & Domestic Category" | ₹17,999 (₹27,999); ₹18,999 on 23 Nov | 11 |
| mixer_grinder | Zenova Mixer Grinder | "Unique Coarse Mode for Silbatta-like Texture \| Intelligent BLDC Motor \| Safety Features \| 4 Jars including Chopper \| Hands-Free Operation \| 2+1* Year Warranty" | ₹7,199 (₹11,999); ₹7,399 on 23 Nov; brass trims ₹7,799 | 17 |
| hand_blender | Velza ChopWiz Hand Blender | "2 Blending Modes \| 900W Peak Power \| One Of The Safest Hand Blenders* \| SS304 Blades \| Sleek & Ergonomic Design \| 3 Yr Warranty" | ₹2,699 with chopper (₹4,399); ₹2,299 without (₹3,699) | 6 |
| nutri_blender | Zephyr Nutri Blender | "Mixer-Grinder-Smoothie Maker \| 3 Blending Modes \| Powerful Motor \| One Of The Safest Nutri Blenders* \| 2 Blade Sets \| 2 Yrs Warranty" | ₹3,699 for 3 jars (₹6,699); ₹3,999 for 4 jars (₹7,199) | 3 |
| ceiling_fan | BLDC ceiling fans (Aris Contour, Renesa Halo, Erica Signature and others) | "Save Up to 65% on Electricity with Atomberg's BLDC Ceiling Fans"; three tiles say "saves up to ₹1,500 a year" | from ₹3,599 on the home page | 6 |
| pedestal_fan | Renesa Pedestal Fan | "Our BLDC pedestal fans consume up to 65% less energy compared to regular fans"; "35W BLDC motor, 1500 RPM speed, and remote control" | ₹3,799 (₹6,700); ₹3,699 on 23 Nov | 8 |
| wall_fan | Renesa Wall Fan | "BLDC wall fans provide higher savings as they can save anywhere from ₹400 [to] 1100 every summer" (the site's dash written as "to") | ₹3,799 (₹5,800); a second wall fan ₹4,499 | 3 |
| exhaust_fan | Studio, Studio +, Efficio, Efficio Orb | "Say goodbye to fumes and odours with our BLDC exhaust fans!" | ₹1,249 to ₹2,099 | 2 |
| catalogue_card | Blender set and four-jar mixer on two catalogue cards | product not named in the ads; no page matched | n/a | 2 |

Site only, in no sampled ad: table fans, a personal fan, the Althea cold press juicer, the Zenova Fresh juicer mixer grinder (one Zenova ad lands on its page, see below), the Zenova Flex blender, the Yulia (750W) and Tavi (600W) mixer grinders, the Izhar pedestal fan, jars, and the Azhero and Cypheo Elite locks.

## Results and scale claims on the site
- "25 Lakhs+ customers bought Atomberg fans" (fan collections) and "25 Lakhs+ customers bought Atomberg ceiling fans" (home). On 23 Nov a top banner also said "1 Cr + People Trust Atomberg Fans"; on 8 Dec the banner reads "Get Silbatta Texture with Mixer Grinder | Try Now".
- Ratings: Velza 4.3 (37), "300+ bought in past month"; Zephyr 4.3 (44), "400+ bought in past month"; both "Rated on Amazon & Flipkart". Renesa Pedestal 4.1 (27.3K), Renesa Wall 4.2 (11.3K).
- Intellon: "Up to ₹25,000 in 8 years"; other ROs "Can go up to ~₹30,000 [to] ₹35,000 over 8 years"; after warranty "you pay only ~Rs. 4,000 once in 2 years" in the worst case.

## Terms and legal lines
- Zenova: "3-year warranty on the product (including a 1-year additional warranty upon registration)"; FAQ: "a 2-year standard warranty. Register your product with Atomberg to get an additional 1 year". The page block says "2 + 1 Year Warranty".
- Velza: title "3 Yr Warranty"; block "2 + 1 Year Warranty", "3-year warranty on the product (including a 1-year additional warranty upon registration)".
- Zephyr: title "2 Yrs Warranty"; block "1+1 Year Warranty", "2-year warranty on the product (including a 1-year additional warranty upon registration)".
- Velza auto cut-off (FAQ): "Automatically switches back to Safety Mode if no blending mode is selected within 20 seconds of switching ON the power button". Zephyr (FAQ): "1-Minute Auto Cut-Off: Automatically stops the motor after 1 minute of continuous operation". Two different features under one name.
- Zenova motor: "The Zenova Mixer Grinder features a 550W Intelligent BLDC Motor that grinds every ingredient a mixer can" (mixer collection). No "1000W" line in the page text read; the "1000W*" line seen in the c32 videos' website capture is not in the text.
- Intellon: "Auto-detects input TDS and picks the ideal purification mode"; "Continuously monitors input TDS and automatically selects the right purification path (UF+UV for low TDS, RO+UV when required)"; "2-year no-cost warranty"; "No fixed AMC after warranty. Pay only when parts actually need replacement."; "No-questions-asked warranty on filters and parts (as per terms)".
- SL 1: "Free Installation" block; on 23 Nov "Free installation is available in select pincodes"; "Restricted access for 1 minute after 5 false PIN attempts"; AES256 app to cloud.
- "10 Days Return / No Questions Asked" on product pages; the refund policy still says Atomberg "does not accept the return of the product" except damaged or defective goods reported within 10 days.
- COD on orders up to ₹20,000. Price Match Guarantee against Amazon.in and Flipkart.

## How the ads differ from the site
- **Price**: no ad states a price in text or voice. Two Zenova ads (c35) show a phone order screen at ₹7,399, the site's price on 23 Nov; on 8 Dec the site lists ₹7,199.
- **Zenova warranty**: the c32 and c35 voices and the shared ad text say 3 years; the site says 3 years only with a 1-year extension on registration ("2+1*"), and the c32 videos' own website capture reads "2+1* Year Warranty". No ad says "on registration".
- **Zenova power**: the c35 and c36 ads say a 550 W BLDC motor, as the site does; the c32 videos show a website capture reading "Grinds every ingredient that a 1000W* mixer can", a line not in the page text read on 8 Dec.
- **Velza and Zephyr "auto cut-off"**: the Velza ads say 20 seconds and the Zephyr ads 1 minute. The site shows these are different features (the Velza returns to Safety Mode if no mode is chosen within 20 s of power on; the Zephyr stops after 1 minute of running). The ads give neither meaning.
- **Warranty labels**: Velza "3 Yr" and Zephyr "2 Yrs" in the titles each include one year added on registration; c42 says "3 year warranty" without that condition.
- **"One of the safest"**: the Velza and Zephyr titles carry an asterisk; the Velza image ad and caption say "One of the safest handblenders in the market" with none.
- **Wall fan saving**: the site says ₹400 to 1100 every summer for BLDC wall fans; the ads say up to ₹400 a summer or "almost 400 rupees per season". The pedestal fan's ₹400 still appears on no page read.
- **Intellon by TDS**: the site's title says "TDS-Based Filtration" and the page says it picks its mode from input TDS, which matches one ad's text ("based on your water's TDS", 1687402423176618) and contradicts the voice of 1393478602160610 ("TDS alone doesn't determine water quality").
- **Landing page**: 1698370861801140 sells the Zenova's safety features and lands on the Zenova Fresh juicer mixer grinder page, a different product.
- Earlier findings (23 Nov) still stand: SL 1 six ways in the text against four said in the film; no ad offers the lock's free installation or EMI; "India's 1st Adaptive" carries an asterisk only on the site; the Intellon's "Save up to ₹13,000*" is on no page read.

## Added 10 Dec 2026: the Althea page, now in the sample
Fetched 10 Dec 2026 with curl through the session proxy (the 8 Dec list above put the Althea under site only; three sampled ads now land on it).
- https://atomberg.com/products/althea-cold-press-juicer and its `.js`: "Atomberg Althea Cold Press Juicer", ₹14,999 (₹21,999), "40 RPM", 200 W, "2 + 1 Year Warranty" ("3-year warranty on the product (including a 1-year additional warranty upon registration)"), "Easy To Use & Clean". The FAQ says parts are "designed for quick rinsing"; no 30-second figure appears in the page text.

### How the new ads differ from the site
- **"15K"**: the c48 couple debate spending 15K on a juicer; the Althea lists at ₹14,999, so the figure matches its price, though the ad never says so.
- **"Clean in 30 seconds"**: in the voice of all three Althea ads (once "under 30 seconds"); not on the page read.
- **Watts**: the rishta and showroom ads (c49, c50) say the Zenova's motor is 550 W and that wattage is not what matters; the site lists the Zenova at 550 W, as on 8 Dec.

## Added 11 Dec 2026: pages read for the 29 new image ads
Fetched 11 Dec 2026 with curl through the session proxy (plain curl returned the pages this time, not the Cloudflare challenge of 8 Dec); text taken from the HTML, product data from each `/products/<handle>.js`.
- https://atomberg.com/products/althea-cold-press-juicer and its `.js`: "Atomberg Althea Cold Press Juicer", ₹14,999 (₹21,999), variants Midnight Black and Sunset Orange, "Flat ₹500 OFF" (code ALTHEA500), EMI from ₹1,667 a month, "COD Available", "2 + 1 Year Warranty" ("This product comes with a 2-year standard warranty. Register your product with Atomberg to get an additional 1 year ... for a total of 3 years"), "XL Hopper", "Intelli REV for Hands-Free Operation", "Easy To Use & Clean". No "free shipping" line.
- https://atomberg.com/products/intellon-waterpurifier and its `.js`: ₹18,999 (₹27,999) on 11 Dec (₹17,999 on 8 Dec); "2 Year Warranty", "Our 2-year No Service Cost warranty covers all filters, membranes, and electrical components ... and any service or technician visit charges for the first 2 years", "2-year comprehensive warranty on all parts and filters", "Join Live Demo" button; "12,000+ Intellon users in Hyderabad" and "6,000+ Intellon users in Pune" city blocks; no service-pincode count.
- https://atomberg.com/atomberg-ceiling-fans: "up to 65%" saving, "BEE 5-star motor", "saving up to ₹1,500 a year" on several tiles, BLDC fans "working flawlessly through voltage fluctuations or on inverter power"; no "3 times longer on an inverter".
- https://atomberg.com/smart-lock-sl-1 and https://atomberg.com/collections/smart-locks: SL 1 title "... 5 Stainless Steel Bolt | 2 Year Warranty (Black)", ₹14,999 (₹25,000); the collection page names "Manual deadbolt for extra safety" as a feature of some locks, not "5 deadbolts".
- https://atomberg.com/products/atomberg-zephyr-nutri-blender and its `.js`: ₹3,699 (₹6,699) for 3 jars, ₹3,999 for 4 jars; variants Midnight Black, Sand Grey, Cloud Blue; "1 + 1 Year Warranty"; the FAQ lists "1-Minute Auto Cut-Off", "Jar Lock Detection" and "No Auto-Restart" under "one of the safest Nutri blenders in the market"; jars "BPA-free Tritan, a durable and food-safe material".
- https://atomberg.com/mixer-grinder (redirects to /collections/mixer-grinder): each Zenova listing has a "Join Demo" button; the Zenova Red Wine lists ₹7,399 (₹11,999, "38% OFF", "9 months No Cost EMI"), the same as the product `.js`; on 8 Dec this file recorded ₹7,199, so the price moved or the two readings differ.

### How the new ads differ from the site
- **Althea**: the link description's "3-year warranty & free shipping" and "Midnight Black" sit under a card (1851882092899427, 1106418838551921) that shows a red-orange unit. The page gives 2 + 1 years (3 only after registration), shows no free shipping and offers a Sunset Orange variant. The price (₹14,999) and the ₹500 code are on no card.
- **Intellon "no AMC"**: the cards say "No AMC required, even after warranty" and "No AMC"; the site says "No fixed AMC after warranty. Pay only when parts actually need replacement", with a worst case of about ₹4,000 once in 2 years. "2-year all-inclusive warranty" is the card's wording; the site says "No Service Cost" and "comprehensive".
- **"12k pincodes"** (2571147786638285): no service-pincode count on the Intellon page; the figure on the page is 12,000+ Intellon users in Hyderabad.
- **Lock bolts**: "5 levels of security" (image), "5 deadbolts" (ad text, headline); the SL 1 title says "5 Stainless Steel Bolt". The landing page is the smart-locks collection, which does not say 5 deadbolts.
- **Ceiling-fan copy** (1700453278334466): "Runs 3 times longer on an inverter" and "Longer Blade Span" are not on the ceiling-fan page; "5-star rated" is the page's BEE 5-star motor rating.
- **Zephyr**: "One of the safest nutriblenders in the market" carries an asterisk in the site title and none on the card; the three safety features match the FAQ. The ad text and headline ("Durable Jars Made for Daily Use") match the Tritan jar line, but only one of the three Zephyr pictures is about jars.
- **Zenova**: "India's first BLDC Mixer Grinder" (ad text of 1098587432759678) is not in the page text read; the 550W BLDC motor, 4 jars and Coarse Mode lines match.
- **Prices in new ads**: none of the 29 states a price. Live prices on 11 Dec: Althea ₹14,999, Intellon ₹18,999, Zenova ₹7,399, Zephyr ₹3,699 (3 jars), SL 1 ₹14,999.

## Added 12 Dec 2026: pages read for the 8 new ads
Fetched 12 Dec 2026 with curl through the session proxy (200 on every page); text taken from the HTML, product data from `/products.json`.
- https://atomberg.com/exhaust-fans (collection) and https://atomberg.com/products/atomberg-studio-exhaust-fan-with-bldc-motor: title "Atomberg Studio Exhaust Fan 150mm (6 Inches) | BLDC Motor | 6.8W| Low Noise | 2000 RPM | ... | 2 Years Warranty"; 245 CMH; list ₹3,300 (gloss white, gloss black, brown) and ₹3,400 (matte black, brushed steel, dark wood, gold, rose gold), selling at ₹1,799 and ₹1,899. Collection prices: Efficio ₹1,499 (list ₹2,600), Studio+ ₹2,099 (₹3,800), Studio ₹1,799 (₹3,300), Efficio Orb ₹1,249 (₹1,900). Warranty on all four: "1 + 1 Year" (the second year after registration); the FAQ says "Atomberg products come with a 1+1-year warranty" and that quality fans run "around 55 dB".
- https://atomberg.com/atomberg-zenova-fresh-black (serves the Zenova Fresh product page, landing page of the two juicer ads) and `/products.json`: "Atomberg Zenova Fresh Juicer Mixer Grinder | Coarse Mode for Silbatta-like Texture | Intelligent BLDC Motor | ... | 4 Jars including Chopper & Juicer Jar | ... | 2+1* Year Warranty", ₹6,999 (list ₹10,999) in Misty Teal and Black, 550 W, rating 4.1 (8.9K), "Starting from ₹778/Month", a "Join Live Demo" button.

### How the 12 Dec ads differ from the site
- **Exhaust fan "6.8 W"** (1246300528558883): matches the Studio page title. The page says "Low Noise", not silent, and no ASMR, "Made in India" or LED-bulb line was found in the text read. The video shows a black fan and the end card a grey one; both finishes are sold. The earlier ad 1034510183027775 says 20 W for a different model.
- **Exhaust fan price**: no ad states one; the Studio sells at ₹1,799 to ₹1,899 on 12 Dec, against the ₹1,249 to ₹2,099 range of 8 Dec.
- **Exhaust fan warranty**: the page title says "2 Years" and the block says "1 + 1 Year", the second year on registration; no ad mentions warranty.
- **"No seeds crushed" and "No bitter aftertaste"** (1009041048203246, 973756478770684): not on the Zenova Fresh page text. The footnote limits them to citrus fruit in Coarse Mode, under 30 seconds, with pulp cleared before reuse; the page describes Coarse Mode only as "Silbatta-like Texture". The "Stainless steel filter" callout is not on the page either.
- **Zenova Fresh price**: ₹6,999 (₹10,999) on 12 Dec, ₹400 below the Zenova's ₹7,399 of 11 Dec. No ad states it. The ad text's "4 versatile jars" matches the page's 4 jars.
- **Velza video** (1133059369425087, 2026-11-12): the page (read 8 Dec) still gives a 20-second return to Safety Mode, not an auto cut-off; the ad is the earliest of the Velza video ads by almost a month.

### Re-read at build time, 12 Dec 2026 (Atomberg vs Qubo comparison on 114 ads)
- https://atomberg.com/products/atomberg-studio-exhaust-fan-with-bldc-motor.js and `/products.json`: Studio Exhaust Fan ₹1,799 (list ₹3,300) and ₹1,899 (list ₹3,400); Studio+ ₹2,099 and ₹2,249. Zenova Fresh Juicer Mixer Grinder ₹6,999 (list ₹10,999). Unchanged from the morning read.
- The Studio page's own description, in every finish, reads "6.8W| Low Noise | 2000 RPM". "Silent" and "silently" appear on the page only inside customer reviews and the review widget's machine summary ("Customers praised this exhaust fan for its silent operation ... (4-6 watts)"), not in Atomberg's own product text. The film 1246300528558883 says "super silent" and its ad text "silent operation".

## Added 12 Dec 2026 (evening): pages read for the 14 new ads (sixth batch)
Fetched with curl through the session proxy (200 on every page; plain curl worked, with no Cloudflare challenge this time); text taken from the HTML, prices from `/products.json` (read the same evening, all variants "available").
- https://atomberg.com/products/atomberg-zenova-flex-blender-mixer-grinder-1 (Zenova Flex, the product on screen in 2308124466642223): title "Zenova Flex Blender Mixer Grinder | Coarse Mode for Silbatta-like Texture | Intelligent BLDC Motor | 5 Jars including Chopper, Blend & Carry Jars | Safety Features | Hands-Free | 2+1* Year Warranty (Misty Teal)", ₹7,399 (list ₹11,999). Box contents list a Sip-N-Go Lid, an Easy Sip Lip Ring and a Spill-free Lid, as the voice does. "18,000 rpm" (heard as "api") was not found in the page text. The two ads link to the mixer-grinder collection, not to this page.
- https://atomberg.com/products/aris-contour-ceiling-fan (3073490532983047): ₹7,099 (list ₹12,300), 900 and 1200 mm; "Silent Operation", "noise levels of less than 50 dB", 41 W, "Inverter Compatible", app, Alexa and Google Home control, "Moonbeam Ring Light"; warranty "3 + 2 Year" (5 years including 2 on registration). The ad text's "silent motor operation, ambient ring light, and app/voice automation" matches these headings; the film gives no dB figure.
- https://atomberg.com/products/atomberg-renesa-prime-bldc-motor-3-blade-ceiling-fan (2915953265436745): Renesa Prime, Gloss Black, ₹3,949 with remote and ₹3,799 with regulator at 1200 mm (list ₹6,250 and ₹6,200); "Saves Up To ₹1500/Year"; "less than 58 dB"; "2 + 1 Year Warranty". The film's remote with Timer, LED and Sleep matches the remote variant.
- https://atomberg.com/products/atomberg-pedestal-fan-renesa-bldc-motor-energy-saving-pedestal-fan-400mm-with-remote-control (1032789716134333, 3634530953363676, 1629033565256962): "Silent BLDC Stand Fan | 6 Speeds | 35W | Remote with Oscillation, Timer, Sleep | 2 Years Warranty", Midnight Black and Snow White both ₹3,799 (list ₹6,700), "1 + 1 Year Warranty" (2 years including 1 on registration). The page text read has no "2x on inverter" line (the caption in the couple skit) and no 90 degree swing or 45 degree tilt figure; the phone screen in the videos shows ₹3629.
- https://atomberg.com/products/intellon-waterpurifier (1117724770706452, 1712781976519585, 852524144551597, 969111965558719): ₹18,999 (list ₹27,999), up from ₹17,999 on 8 Dec; title "4 Modes | TDS-Based Filtration | Smart IoT Enabled | 8L Tank Capacity | 2 Year Warranty"; the FAQ says below 300 mg/litre TDS the "Adaptive Flow Mode" purifies by UF and UV (not RO), as the Bengaluru film's card ("Uses RO + UV when TDS > 300") implies; the 2-year warranty "No Service Cost" covers filters, membranes, electrical parts and the first service visits.
- https://atomberg.com/products/atomberg-smart-lock-key-free-locks-care-free-lifestyle (2322825938550092): SL 1 ₹14,999 (list ₹25,000), Black and Rose Gold, unchanged from 11 Dec.

### How the 12 Dec (evening) ads differ from the site
- **Zenova Flex shown, Zenova mixer sold** (1470993575131521, 2132254627390386): the film's product is the Flex; the ad text's "no accidental spills, no auto-restarts" and Coarse Mode are Zenova mixer-grinder lines, and the Flex page lists Coarse Mode and safety features too, so the text is not wrong, only about a different page than the link.
- **Intellon price**: ₹18,999 on 12 Dec against ₹17,999 on 8 Dec; no ad states a price. The "2-year no-cost warranty. No AMC." line (2183846322173122) matches the page's "No Service Cost" wording for two years; the page's "no fixed AMC after warranty" line was read on 8 Dec.
- **Pedestal fan price and saving**: the couple-skit phone screen's ₹3629 is ₹170 below the site's ₹3,799 that evening; the "up to ₹400 every summer" end card has no source on the page text read.
- **"Inverter 2x" in the couple skit**: not on the pedestal page text read, so the claim has no page to check against; the page says "Silent" and "35W".
- **Ceiling fans**: Renesa Prime's "up to ₹1500/Year" matches the Malayalam skit's ad text; Aris Contour's "<50 dB" is the page's own figure for the "silent" line.

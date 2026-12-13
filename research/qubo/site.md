# Qubo: what the website sells

Fetched 23 Nov 2026 with curl through the session proxy (`curl -sS -L -A "Mozilla/5.0"`), tags stripped in Python. The site is a Shopify store, so each product's `/products/<handle>.js` gave its exact title, price and list price. Comparison: research/compare/atomberg-vs-qubo/.

## Pages read (200 unless noted)
- https://www.quboworld.com/ (home: menu of every product line, "Backed by the Hero Group" block, testimonials)
- https://www.quboworld.com/sitemap.xml and /sitemap_products_1.xml (152 product pages listed)
- https://www.quboworld.com/smart-locks (redirects to /collections/smart-door-locks; landing page of 11 lock ads)
- https://www.quboworld.com/products/smart-door-lock-select-black (landing page of 2 lock ads)
- https://www.quboworld.com/collections/smart-air-purifiers (landing page of 6 purifier ads)
- https://www.quboworld.com/products/q1000-smart-air-purifier (landing page of 2 purifier ads)
- https://www.quboworld.com/products/smart-video-doorbell-pro and /video-door-bell (redirects to /collections/video-doorbells)
- https://www.quboworld.com/smart-cameras (redirects to /collections/smart-security-cameras)
- https://www.quboworld.com/pages/security-bundles
- https://www.quboworld.com/collections/dashcams
- Product JSON: /products/smart-door-lock-select-black.js, smart-door-lock-essential-black.js, smart-door-lock-nova-black.js, ultra-wi-fi-smart-door-lock.js, smart-door-lock-optima.js, smart-door-lock-elite.js, smart-door-lock-prima.js, q1000-smart-air-purifier.js, q200-smart-air-purifier.js, smart-cam-360-3mp.js, smart-bullet-cam-pro-4mp.js, smart-video-doorbell-pro.js, dashcam-3k-f-r-starvis-2.js, dashcam-pro-2k-front-rear.js, dashcam-3-channel.js, ai-guard-pro.js
- https://www.quboworld.com/policies/refund-policy, /policies/terms-of-service

## Pages that failed (not guessed)
- https://www.quboworld.com/pages/about-us: 404.
- Home page counters ("Connected Devices", "App Downloads", "Homes Made Smarter", "Cars Made Safer") are filled in by a script; the served page shows "0+", so no figure was read.

## Products (product_key, headline claim quoted from the site, price on 23 Nov 2026)

| Key | Product | Headline claim (quoted) | Price (list) | In the 42 sampled ads |
|---|---|---|---|---|
| smart_lock | Smart door locks: Optima, Essential, Select, Nova, Ultra Wi-Fi (Elite and Prima listed without a page) | Collection: "Free Installation in 60+ cities", "Trusted by 1,00,000+ LOCK USERS", "Long Battery Life up to 1 Year"; seven ways listed: fingerprint, passcode, access card, mobile app, remote unlocking, one time guest access, mechanical key. Select: "7 Ways to Unlock \| Aluminium Alloy Build \| App Control \| Deadbolt Protection", "2 Year Warranty". Nova: "7 ways to unlock with deadbolt protection and 3-year warranty". Ultra Wi-Fi: "India's most advanced smart lock with inbuilt Wi-Fi, electric mortise, and 8 ways to unlock" | Optima ₹7,990 (₹17,990); Essential ₹9,490; Select ₹13,990 (₹22,990), 4.5 from 704 reviews; Nova ₹15,490; Ultra Wi-Fi ₹19,990 | 13 |
| security_camera | Smart security cameras (Smart Cam 360 3MP, Bullet Cam Pro 4MP and others) and the AI Guard plan | "Built to Protect, Not Just Record"; "India's Smartest Security Cameras"; AI Guard features carry "*Needs an active AI Guard plan. Applies to models manufactured post May 2026" | Smart Cam 360 3MP ₹2,890 (₹3,990); Bullet Cam Pro 4MP ₹3,990 (₹6,990); AI Guard Pro ₹1,490 | 10 |
| air_purifier | Smart air purifiers (Neo, Q200, R250, Q400, Q450, Q500, Q600, R700, Q1000, Q1000 Ultra) | Q1000: "smart air purifier with 1000 sq. ft. coverage area and 600 m3/h CADR", "1 Year Warranty". Q200: "200 sq. ft. coverage area and 150 m3/h CADR" | Q1000 ₹19,990 (₹29,990); Q200 ₹6,990 (₹12,990) | 9 |
| dashcam | Dashcams (Pro 2K F+R, Pro 3K F+R, 3-Channel Trio, 4K and others) | "Qubo - India's #1 Brand of Dashcams" on the collection, no source or year | Pro 2K F+R ₹6,990 (₹13,990); Pro 3K F+R ₹12,990 (₹21,990); 3-Channel Trio ₹10,990 (₹19,990) | 6 |
| video_doorbell | Smart Wi-Fi Video Doorbell Pro 2K | "2K resolution doorbell with instant video calls, person detection and remote app control"; doorbell collection: "Free Home Installation in 70+ cities"; "1 Year Warranty"; 4.5 (704 reviews) | ₹8,990 (₹14,990) | 3 |
| security_bundle | Security bundles (cameras, doorbell, AI Guard plan) | "Every bundle below already includes an" AI Guard plan; "Choose the number of cameras to see your savings with AI Guard" | not read per bundle | 1 |

Site only, in no sampled ad: smart bulbs and plugs, tyre pressure inflators and jump starters, car air purifiers, GPS trackers for bike, car and luggage, a bike cam, DashPlay in-car screens, magnetic power banks, a baby camera, a wireless door phone (InstaView) and combos of these.

## Results and scale claims on the site
- "Trusted by 1,00,000+ LOCK USERS" (lock collection).
- "Qubo - India's #1 Brand of Dashcams" (dashcam collection), no source.
- Select lock and Video Doorbell Pro: 4.5 from 704 reviews each, as served.
- Home: "Backed by the Hero Group", "Join us as we build India's biggest smart devices company" (an aim, not a claim of size).

## Terms and legal lines
- Refund policy: "we do not accept returns unless you have received a defective or incorrect product".
- Lock installation: free in "60+ cities" (lock collection, with a city list by state); doorbell installation free in "70+ cities" (doorbell collection).
- Warranties as listed: Select lock 2 years, Nova lock 3 years, Q1000 and Video Doorbell Pro 1 year.
- AI Guard features need a paid plan ("*Needs an active AI Guard plan"); AI Guard Pro ₹1,490.

## How the ads differ from the site
- **Lock warranty**: catalogue cards say "3 Years Warranty" (2 ads) and "2+ Years Warranty" (2 ads) for the same lock range; the site gives 2 years for the Select (the page two lock ads land on) and 3 years for the Nova.
- **Lock price**: the "Starting @ ₹7,990" card equals the Optima's price, the cheapest lock listed; its link description names the Select Black, which is ₹13,990.
- **Installation cities**: the doorbell ads' "Free installation in 70+ cities" matches the doorbell collection; the lock collection says 60+ cities. No lock ad names a city count.
- **"7 ways to unlock"**: the site lists the seven; the ads never list them.
- **Doorbell price**: one ad's link description says "lowest Price - INR 5990/-"; the product page lists ₹8,990 on 23 Nov. Prices may have moved since the ad started (22 Sep 2026), so this is a difference on 23 Nov, not an error proven.
- **Dashcam price**: one ad's text gives ₹6,490 as a "Limited-Time Deal" for the Pro 2K front and rear; the product page lists ₹6,990.
- **Q1000 price**: the ad says 19,900 aloud; the product page lists ₹19,990. Its "600 metre cube per hour" and "1000 sq ft" match the site.
- **AI Guard "free"**: one ad's voice says AI Guard is built in free in all Qubo cameras; the cameras page says its features need an active AI Guard plan, and AI Guard Pro is sold at ₹1,490.
- **"India's #1 brand of dashcams"**: the same unsourced line is on the dashcam collection and on all six dashcam ads.
- **Brand placeholder**: 11 catalogue ads show unfilled `{{product.brand}}` text and "by Hero Group" headlines; the site says Qubo is "Backed by the Hero Group".

## Added 10 Dec 2026: pages of the 13 new sampled ads
Fetched 10 Dec 2026 the same way (curl through the session proxy; Shopify `.js` for price and list price).
- https://www.quboworld.com/products/smart-heater-2000w and its `.js` (landing page of the 9 Sunny heater ads): "Smart Room Heater Sunny 2000W", ₹5,490 (MRP ₹11,990), "PTC Technology", "App Control", "Temperature Control", "Up to 200 Sq. Ft.", a 12-hour timer, heating modes and "Tip-over & Overheat Protection + Flame Retardant Body". No electricity-saving figure (no "30%") on the page.
- https://www.quboworld.com/products/smart-heater-1200w.js: "Room Heater Sunny 1200W", ₹2,990 (₹5,990). The video sells both models; the ads link only the 2000W.
- https://www.quboworld.com/products/q450-smart-air-purifier and `.js` (landing page of the c33 skit): "Smart Air Purifier Q450 for Home [Upto 450 SqFt]", ₹9,990 (₹19,990), "300 m3/h CADR", "1 Year" warranty.
- https://www.quboworld.com/products/q450-air-purifier-q450-filter-combo and `.js` (landing page of the c34 combo card): "Q450 Air Purifier & Q450 Filter Combo", "450 sq. ft. Coverage Area", "300 m3/h CADR"; the served page reads ₹11,389.60 (MRP ₹25,980) while the `.js` gives ₹9,990 (₹19,990), so no single combo price is recorded here. No "2 years" filter or warranty term on the page; the Q450 warranty reads "1 Year".

### How the new ads differ from the site
- **Q450 CADR**: the c33 skit says CADR 330 against a rival's 250; the Q450 page, which both c33 ads link to, says 300 m3/h. Its 10,000 matches the Q450's price (₹9,990) to the nearest thousand.
- **"2 Years" on the combo card**: the card and its ad text promise 2 years; the Q450 pages give a 1-year warranty and state no filter life in years.
- **Heater saving**: "about 30% less electricity" is in the video only; the heater page gives no saving figure.
- **Heater price**: no ad states one; the page lists ₹5,490 for the 2000W and ₹2,990 for the 1200W on 10 Dec.

## Added 11 Dec 2026: pages read for the 5 new image ads
Fetched 11 Dec 2026 with curl through the session proxy (text taken from the HTML; product data from the Shopify `.js`).
- https://www.quboworld.com/products/ultra-wi-fi-smart-door-lock and its `.js` (landing page of 2613032559162528): "Smart Door Lock Ultra Wi-Fi", ₹19,990 (₹35,990), "3 Year Warranty", "COD Available", "Free Delivery", "Free Installation", "No. of Bolts 5", "Ways to Unlock 8", inbuilt Wi-Fi, electric mortise.
- https://www.quboworld.com/video-door-bell (landing page of 2603090473538933 and 28995791390044388) and `/products/smart-video-doorbell-pro.js`: Smart Wi-Fi Video Doorbell Pro 2K, ₹8,990 (₹14,990); "Free Installation. 24x7 Support. Designed for Indian Homes.", "70+ Cities" with installation, "When the visitor rings the doorbell, you get a video call on your phone", a customer line "No tearing off your walls or damaging your walls". No "30 minutes" or "wiring" claim in the page text.
- https://www.quboworld.com/products/q450-air-purifier-q450-filter-combo and its `.js` (landing page of 1803739257598711 and 1012873784508088): `.js` ₹9,990 (₹19,990); True HEPA 13; filter life "Up to 9,000 Hrs"; "Warranty 1 Year".

### How the new ads differ from the site
- **"2 Years" on three combo cards**: the Q450 pages give a 1-year warranty and a filter life of up to 9,000 hours, which is about 375 days of non-stop running per filter, so the unit's filter plus the extra one could cover roughly two years (an inference; the page does not say it and the figure depends on fan speed). The card text does not define "covered for 2 years", and a reader may take it for a warranty, which the page gives as 1 year.
- **"Save up to ₹3,000 when you buy both"**: the combo's product data shows ₹9,990 against a list price of ₹19,990 (a ₹10,000 gap); no ₹3,000 base price is stated by the ad or the page.
- **Doorbell "in 30 minutes"**: not on the doorbell page; the page promises free installation in 70+ cities. "No Damage or Wiring" is echoed only by a customer line about walls.
- **Doorbell "Free Installation*"**: the asterisk has no terms on the card; the page says the offer applies in listed cities.
- **Ultra lock**: "free shipping, free installation, COD" match the page; "best price" has no figure (₹19,990 against ₹35,990 on 11 Dec). The headline says "Smart Door Locks by Hero Group"; the site says "Backed by the Hero Group".
- **Prices in new ads**: none of the five states a price. Live prices on 11 Dec: Ultra lock ₹19,990, doorbell ₹8,990, Q450 combo ₹9,990 (`.js`).

## Added 11 Dec 2026 for the comparison: lock pages read again
Fetched 11 Dec 2026 with curl through the session proxy, text taken from the HTML (customer names on the pages are not used here).
- https://www.quboworld.com/collections/smart-door-locks: "UNLOCK AS YOU LIKE": Fingerprint, Passcode, Access Card, Mobile App, Remote Unlocking, One Time Guest Access, Mechanical Key; "Permanent Access Ideal for family members"; "Timed Access Ideal for support staff. It allows access through passcode during specific time slots"; "Long Battery Life up to 1 Year"; "Complete Your Smart Entrance with Qubo Video Doorbell Pro/InstaView - so you can see, talk, and unlock from a single screen".
- https://www.quboworld.com/products/smart-door-lock-select-black: "Remote Unlock (Wi-Fi) Yes (with Qubo Video Doorbell Pro/ Wifi Gateway)"; battery "12+ months with 4xAA batteries"; in-app notifications for every unlock, low battery and multiple unsuccessful unlock events.
- Every page's top bar: "Qubo Smart Entrance: See, talk, and unlock your door from anywhere with one app."
- https://www.quboworld.com/pages/security-bundles: "Smart Entrance" is a menu item beside Security Bundles.

## Added 11 Dec 2026: pages read for the 12 ads added to reach 72
Rendered in Playwright (Chromium 1243) through the session proxy and read as page text (reviewer names are not used here). Pages: /products/dashcam-4g, /pages/security-bundles, /products/q450-smart-air-purifier, /collections/smart-heaters, /products/dashcam-pro-2k-front-rear. All five opened (200). Header bar on every page: "Qubo Rewards Days Sale is Live. Get Free Gift with Every Order* above Rs 6,000."

- https://www.quboworld.com/products/dashcam-4g ("Dashcam 4G Live"): ₹6,990 against an MRP of ₹15,990 ("56% OFF"); "Remote Live View | GPS Tracking | Smart Alerts | 4G Connectivity"; a subscription choice "With 1 year CloudPlay" or "With 3 years CloudPlay"; "1 Year Warranty". The spec table for this model reads "Resolution & FPS 1920*1080 30fps", "Pixel 2MP", "Wi-Fi 2.4GHz", with the GPS, SuperCap, speaker and mic rows blank in the text.
- https://www.quboworld.com/products/dashcam-pro-2k-front-rear: ₹6,990 against an MRP of ₹13,990 ("50% OFF"); "Dual Coverage (2K + 1080P)", "Built-In Supercapacitor"; spec "2K (2304 * 1296) 30fps (Front), 1080 P (Rear)", "3MP".
- https://www.quboworld.com/pages/security-bundles: "Qubo Smart Security Cameras are the first to be Government-Certified as highly secured & encrypted." A saving calculator that prices an SD card at Rs. 3,000 each over two years against AI Guard for two cameras at Rs. 4,100 for two years ("Saves you ~32%", "Save ₹1,900"); "Upto 28 days cloud storage". Three bundles, each with an AI Guard plan: Indoor Plus 3MP (4 cameras, AI Guard Elite 1 year) ₹13,066.50 from ₹18,450 (29% off); Home Max 3MP (camera, Video Doorbell Pro, AI Guard Pro 1 year) ₹12,701.50 from ₹20,470 (38% off); Indoor Duo 3MP (2 cameras, AI Guard Pro 1 year) ₹6,906.50 from ₹9,470 (27% off). The Outdoor tab reads "Bundles for this category will appear here."
- https://www.quboworld.com/products/q450-smart-air-purifier: ₹9,990 against an MRP of ₹19,990 ("50% OFF"); "450 sq. ft. Coverage Area", "300 m3/h CADR", "App & Voice Control", "Scheduler & Timer", "5 in 1", "True HEPA 13", pre-filter "Replaceable". The comparison table gives the Q400 330 m3/h and the Q450 300 m3/h. Smart Presence and AI Sense do not appear in the page text read.
- https://www.quboworld.com/collections/smart-heaters: "PTC heaters with smart control"; Sunny 2000W (Qubo app, voice and touch, up to 200 sq ft, 16A socket) and Sunny 1200W (handheld remote and touch, up to 120 sq ft, 6A socket); "Save up to 30% in electricity bills with smart temperature control"; "THE COOLEST FEATURE OF SUNNY 2000W: Smart Presence" (a reminder if the heater is still on when you leave, a reminder to switch on when you are about to reach home); "70° swing", "4 heating modes", "Flame-retardant body", "Tips over? It switches off. Overheats? It switches off.", "1-year warranty". No 12-hour timer appears in the text read.

### How the new ads differ from the site
- **4G dashcam resolution**: 2933754496992514's ad text says "Crisp 2K Resolution" and the video says 2K; the 4G Live page lists 1920*1080 at 2MP, which is 1080p. The 2K figure fits the Pro 2K model, not this one. The page does list 4G Connectivity, Remote Live View and GPS Tracking, and sells it with 1 or 3 years of CloudPlay, a subscription the video and ad text do not mention.
- **"India's 1st 4G Smart Dashcam"**: the page carries no "first" claim in the text read.
- **Dashcam Pro 2K price**: 1703514221352492 gives no price; the page lists ₹6,990 against ₹13,990 and states "2K + 1080P" and a supercapacitor, matching the video's 2K front and full HD rear.
- **"Up to 44% off"** on 2155095915090546's end card: the three bundles on the page are 27, 29 and 38 percent off; none reaches 44.
- **Five-camera bundle at 17,000 [?]**: no five-camera bundle is on the page; the largest listed has four cameras at ₹13,066.50.
- **SD card price**: the video says a 128 GB card now costs about 2,500; the page's calculator uses Rs. 3,000 per card. "Cloud Backup" at "just rupees 149" is not on the page, which calls the plan AI Guard (Pro, Elite) and shows a two-camera two-year price of Rs. 4,100.
- **Heater ad text and link**: the five ads of 11 Dec link to the heaters collection, which backs "70° swing", "4 heating modes", tip-over and overheat protection and the flame-retardant body; the 12-hour timer was not seen in the text read. The page says "Smart Presence" is a reminder, not an automatic switch.
- **New Smart Presence purifier ad**: 2418312845648219 lands on the Q450 page, which lists 300 m3/h and app and voice control, not Smart Presence or AI Sense. The Q400, not the Q450, is the 330 m3/h model, so the earlier "330 CADR" Q450 skit (1387116693404534) points at the wrong model.

## Added 12 Dec 2026: pages read for the 18 Rewards Days Sale ads
Fetched with curl through the session proxy and read as page text. Pages: /pages/store and the product pages for the R250, Q450, Q1000, Ultra Wi-Fi lock, Select Black, Essential Black, Dashcam Pro 4K, Dashcam Pro 3K STARVIS 2 and the Video Doorbell Pro (all 200). Header bar on every page: "Qubo Rewards Days Sale is Live. Get Free Gift with Every Order* above Rs 6,000. Shop Now". The text read carries no list of gifts or terms for the sale.

- R250: Rs. 6,990 against MRP Rs. 15,990 (56% off), 250 sq. ft., 150 m3/h CADR, App & Voice Control; the "True HEPA H13, 99.99%" in the ad's link description is not in the page text read.
- Q450: Rs. 9,990 (50% off), 450 sq. ft., 300 m3/h (read 11 Dec). Q1000: Rs. 19,990 against Rs. 29,990 (33% off), 1000 sq. ft., 600 m3/h CADR, 4.6 (424 reviews).
- Ultra Wi-Fi lock: Rs. 19,990 against Rs. 35,990 (44% off); "Wi-Fi Connectivity, Electric Mortise, App Control, Deadbolt Protection"; the ad's "8 ways to unlock" and "India's most advanced smart lock" are not in the page text read. Select Black: Rs. 13,990 against Rs. 22,990 (39% off), "7 Ways to Unlock". Essential Black: Rs. 9,490 against Rs. 19,990 (53% off), "7 Ways to Unlock", "12+ Months Battery Life".
- Dashcam Pro 4K 2026 [F+R]: Rs. 13,990 against Rs. 22,990 (39% off), "4K UHD+ Resolution", "Built-In Supercapacitor", "Up to 1TB Storage"; the link description's ADAS and night vision are not in the text read. Pro 3K STARVIS 2: Rs. 12,990 against Rs. 21,990 (41% off).
- Video Doorbell Pro 2K: Rs. 8,990 against Rs. 14,990 (40% off), "Instant Visitor Video Call", "AI Person Detection & Alerts", 4.5 (704 reviews). Pro 2K F+R and 4G Live prices are as read on 11 Dec (Rs. 6,990 each).

### How the new ads differ from the site
- **Gift floor**: the 18 ads say a free gift with every order; the header says "above Rs 6,000". Every product shown is above that (the lowest, the R250 and the 2K and 4G dashcams, are Rs. 6,990).
- **No price on any sale ad**, although the pages show a 33 to 56 per cent saving against MRP on each product pictured.
- **Select and Essential locks**: Rs. 13,990 and Rs. 9,490, so the earlier "Starting @ Rs 7,990" card (1011962618598558) is below both; the Optima price was noted on 23 Nov.


## Re-read 12 Dec 2026 at build time (comparison page)
Fetched with curl through the session proxy and read as page text: /pages/store and the eleven product pages the 18 sale ads land on (Dashcam Pro 3K STARVIS 2, 4G, Pro 4K, Pro 2K front and rear; Q1000, Q450, R250 (handle smart-air-purifier-r250-for-home-upto-250-sqft-white); Essential Black, Select Black, Ultra Wi-Fi lock; Video Doorbell Pro), all 200. Every page carries the header "Free Gift with Every Order* above Rs 6,000".
- Prices against MRP: Pro 3K Rs. 12,990 (41% off, MRP 21,990); 4G Rs. 6,990 (56% off, 15,990); Pro 4K Rs. 13,990 (39% off, 22,990); Pro 2K F+R Rs. 6,990 (50% off, 13,990); Q1000 Rs. 19,990 (33% off, 29,990); Q450 Rs. 9,990 (50% off, 19,990); R250 Rs. 6,990 (56% off, 15,990); Essential Rs. 9,490 (53% off, 19,990); Select Rs. 13,990 (39% off, 22,990); Ultra Wi-Fi Rs. 19,990 (44% off, 35,990); Video Doorbell Pro Rs. 8,990 (40% off, 14,990). So the pages the sale ads land on run from Rs. 6,990 to Rs. 19,990 at 33 to 56% off, and every product shown is above the Rs 6,000 floor.
- Another R250 handle (/products/r250-smart-air-purifier) shows Rs. 8,990 (44% off) against the same MRP; the sale ad's landing page shows Rs. 6,990.
- No ad states the Rs 6,000 floor, a price or a percentage (ad text and the words on each image, checked by script).

## Added 13 Dec 2026: pages read for the five ads added 13 Dec (heaters and the car purifier)
Fetched with curl through the session proxy and read as page text: /products/smart-heater-2000w, /products/smart-heater-1200w and /products/car-air-purifier-puro-max (all 200). Header bar on each: "Qubo Rewards Days Sale is Live. Get Free Gift with Every Order* above Rs 6,000."

- Sunny 2000W: Rs. 5,490 against MRP Rs. 11,990 (54% off). Specs: 2000W, 200 sq. ft., App Control, 4 heating modes, ~8.7A, 16A plug, 70° oscillation, Timer 12 Hours, "Tip-over & Overheat Protection + Flame Retardant Body", 1.6 kg. Compare table: the 2000W is controlled by app and the 1200W by a handheld remote; a Smart Presence row is listed but which model carries it is not readable in the text.
- Sunny 1200W: Rs. 2,990 against MRP Rs. 5,990 (50% off). Specs: 1200W, 120 sq. ft., Handheld Remote, 4 heating modes, ~5.2A, 6A plug, 70° oscillation, Timer 12 Hours, same safety line, 1.27 kg.
- Puro Max car purifier: Rs. 5,490 against MRP Rs. 10,990 (50% off); CADR 30 m³/h, 7 W, PM2.5 detection, "3 in 1" filters with True HEPA H13, filter life about 1000 hrs, 198 x 180 x 75 mm, 1 Year warranty, "Auto Mode with PM 2.5 Sensor", "Type-C USB cable". The smaller Puro is 15 m³/h at 2.5 W. The page notes that the reviews shown (4.x stars, 384 five-star of about 654) are shared across a product group and not its own.

### How the new ads differ from the site
- **Prices**: the ad text's "Now ₹5,490" (2000W) and "now ₹2,990" (1200W) match the pages; neither ad states the MRP or the 50 to 54 per cent saving, and no film shows a price.
- **Features in the ad text**: "70° swing", "4 heating modes", "12-hour timer", tip-over and overheat protection and the flame-retardant body are all on the pages. The 2000W page's own reviews include three that say "Wish it came with a timer setting", against its listed 12 hour timer.
- **Smart Presence**: the 54 s cut says the 2000W has it and gives a reminder; the page lists a Smart Presence row (the model column is not readable in the text) and earlier notes say the page treats it as a reminder.
- **Electricity**: the pages give no running-cost or saving figure; the 30% line (voice and ad text) has no source on the site, and the kWh screen in the 54 s cut gives 23.7 per cent.
- **Car purifier**: "30 m³/h CADR", "True HEPA H13", the PM2.5 auto mode and a Type-C connection are on the page. The ad text's "12V socket adapter in the box" and "mounts on the headrest" are not in the text read, which lists a Type-C USB cable only. The page's CADR for the car unit is one tenth of the Q450's 300 m³/h.
- **Gift floor**: the three pages carry the "above Rs 6,000" header; all three products clear it, and none of the new ads mentions the gift.

## Re-read 13 Dec 2026 for the Atomberg vs Qubo comparison build
Fetched again with curl through the session proxy on the build day: /products/smart-heater-2000w, /products/smart-heater-1200w and /products/car-air-purifier-puro-max (page text and each page's Shopify `.js` record, all 200).
- Prices unchanged from the write-up's read: Sunny 2000W Rs. 5,490 (MRP Rs. 11,990, 54% off), Sunny 1200W Rs. 2,990 (MRP Rs. 5,990, 50% off), Puro Max Rs. 5,490 (MRP Rs. 10,990, 50% off). So the ad text's "Now ₹5,490" and "now ₹2,990" match the pages.
- The Sunny 1200W page shows "Sold out" (its only variant is marked unavailable) on 13 Dec, while both 1200W ads, started 8 and 10 Dec, say "now ₹2,990. Shop now."
- The Puro Max page lists "30 m³/h CADR", "Auto Mode with PM 2.5 Sensor", "3-in-1 True HEPA H13 Filtration" and a "Type-C USB cable"; no 12V adapter in the text read. The page title calls it a "New Launch".
- The two heater pages carry no electricity-saving figure in their text; the 30% line sits on the heaters collection page only (read 11 Dec).
- The "above Rs 6,000" free-gift header is on all three pages.

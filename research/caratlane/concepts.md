# CaratLane: concepts

10 ads (8 video ads on 8 video assets, 2 image ads) fall into 8 concepts. Counts are ads in ads.json: each video ad counts 1 under its `video_asset` and each image ad counts 1 (both image ads are dynamic catalogue ads with 6 cards whose Library image is the first card; one of the video ads is a dynamic creative ad with 2 cards). A concept's count is the sum over its assets, and the counts add up to 10, the number of ads in ads.json (1 + 2 + 1 + 2 + 1 + 1 + 1 + 1). All 10 ads are written up (8 video ads and 2 image ads) and every one has a tags file carrying its concept id.

Rules: the same footage in another shape is one concept, so the phone-mock-up carousel in 9:16 and 16:9 is c02 and the nine-tile grid in 9:16 and square is c04; the ad text, headline, button and platforms differ between the pair members and do not split them. A new person, claim or layout is a new concept, so the two catalogue ads (c07, c08) are two ideas: they share a template and a campaign tag but carry different offers (15% and 10% off making charges) and different first-card pieces. Three ideas carry the same 50% making-charge offer in different films (c02, c03, c04), and a fourth (c06) carries a different offer (20% off Shaya), so the offer does not decide the concept. Most ideas run as a single ad: two (c02, c04) carry 2 each, six carry 1, so concentration is low, but all 8 film and card ideas are less than 14 days old.

| Concept | Short name | Row | Assets or library ids | Ads | Idea |
|---|---|---|---|---|---|
| CL-c01 | "Chosen by Yami": 18 years of moments more precious than diamonds | V2 | 1155292870530988 (1) | 1 | A soft-lit film of a woman in diamond jewellery with a Hinglish voiceover about 18 years and moments; the ad text names Yami and the end card says "Yami's Favourites Are Here, add them to your wishlist"; no offer or price; lands on a Facebook canvas page. |
| CL-c02 | "New designs just walked in. Make way!" phone carousel, flat 50% off making | V4 | 1164403229314723 (1), 1605355778010269 (1) | 2 | A silent phone mock-up sliding a strip of necklace, ear and ring photos, ending at 12 s on a card "FLAT 50% Off on making charges of all diamond designs"; one cut is 9:16 (Facebook and Instagram), the other 16:9 (Facebook only). |
| CL-c03 | Door-knock teaser | V2 | 1483805797038571 (1) | 1 | Six seconds of a hand with a bracelet knocking on a wood door, then the logo; no words, no offer in the film; the 50% making-charge and extra 25% offer is in the ad text. |
| CL-c04 | "Best of the Season for you, Under ₹25000" nine-tile grid | V4 | 1732945214833409 (1), 2174151403543223 (1) | 2 | A silent 3 x 3 grid of gold-tone pieces with a centre tile "Under ₹25000", then "Grab it now!" and the flat 50% off making charges badge; 9:16 and square cuts. |
| CL-c05 | "Her drip is louder than yours", the cat in jewellery | V2 | 2201266860469885 (1) | 1 | A joke film of a white cat in a necklace, ear piece and bracelet on a photo set with a crew, "approved by the feline council"; no offer; Instagram only, to the profile. |
| CL-c06 | "Running on coffee & Sparkles", Shaya silver rings | V2 | 2613292512500522 (1) | 1 | Top-down hands, a plum coffee cup and silver flower rings under a typed caption; the flat 20% off Shaya Diamonds offer is in the headline and ad text only. |
| CL-c07 | Unstudded gold, 15% off on making charges | I2 | statics 1617652059568448 (1) | 1 | A catalogue card of gold lattice earrings on green with no words; ad text offers 15% off making charges on unstudded gold. |
| CL-c08 | 22KT gold, flat 10% off on making | I2 | statics 2016240772378404 (1) | 1 | A catalogue card of a stone-edged gold bangle on a model's arm with no words; ad text offers flat 10% off making charges on 22KT. |

## Series and recurring devices

- **Flat 50% making-charge set**: 5 video ads on 3 ideas (c02, c03, c04): 1985191039531895 and 1075102452284633 (c02), 1140734635439378 (c03), 29717509097914887 and 1242555411427878 (c04). They started 2026-12-04 to 2026-12-09 (1 to 6 days at the pull), land on one page (flat+50+percent+on+making+charges) and carry the same badge "FLAT 50%* Off On Making Charges Of All Diamond Designs" in the four films that have an end card. Campaign tags split them into "Acq_" (1985191039531895, 1140734635439378, 29717509097914887) and "Rem_DecOfferCamp" (1075102452284633, 1242555411427878); "Acq" and "Rem" are read here as acquisition and remarketing, which the Library does not state.
- **"EXTRA 25% off on ₹1 lakh+ bill"**: in both the ad text and the headline of 4 of those 5 (1140734635439378, 1075102452284633, 1242555411427878, 29717509097914887; headlines "Making Charges? HALF + EXTRA 25%" or "Sparkle at half the making & EXTRA 25%"), all started 2026-12-08 or later; in none of the films and not on the site pages read (site.md).
- **Same film, two shapes**: c02 (9:16 and 16:9, different headlines: "Sparkle at half the making & EXTRA 25%" against "Making Charges? HALF!") and c04 (9:16 and square, same headline).
- **Silent films**: 7 of 8 videos have no speech: the two c02 files have no audio track and the other five (c03, c04 x2, c05, c06) carry music or room sound only. Only c01 has a voice.
- **No face**: in 7 of the 8 videos no face is shown (c02 x2 and c04 x2 show body parts in small tiles, c03 and c06 show hands, c05 shows a cat); c01 is the only film with a face, and its named person is tied to the picture only through the ad text.
- **Catalogue pair**: 1617652059568448 and 2016240772378404 carry the placeholder headline "{{product.name}}" and the same campaign tag "Acq_UnstuddedCamp"; the ad text names the piece family and the offer. The first card shown depends on the feed.
- **Brand line in the ad text**: "CaratLane - A TATA Product" is in the text of 5 ads (1617652059568448, 2016240772378404, 1136132985712913, 1780986442970547, 1985191039531895); every film ends on the logo and "A TATA PRODUCT" or carries it in a corner.
- **Terms mark**: "*TCA" ends the ad text of 8 of 10 ads; the other two (1136132985712913, 2116935985607297) carry no offer. None of the small print is shown on a card or page the pull could read.
- **Dates**: all 10 started 2026-11-25 to 2026-12-09, none older than 10 days at the pull; six started 2026-12-08 or later.
- **Languages**: 9 ads are English (7 videos with on-screen text only and 2 images) and 1 is Hinglish (c01). No regional-language ad.
- **Platforms and buttons**: 8 ads run on Facebook and Instagram, 1 on Facebook only (1985191039531895, c02) and 1 on Instagram only (2116935985607297, c05). Buttons: "Shop now" 9 and "Visit Instagram profile" 1. Landing hosts: caratlane.com 8 (listing pages, 4 distinct), fb.com canvas page 1, instagram.com 1.
- **People named**: no write-up ties a name to a face. The ad text of 1136132985712913 and its headline say "Yami" and the end card says "Yami's Favourites Are Here"; the film shows one woman, but no caption or lower-third ties the name to her. The cat film's studio crew are unlabelled.
- **Library page**: all 10 ads are on the page "CaratLane - A Tata Product"; the category is Jewelry/watches for all 10.

## Numbers that disagree across ads

- **Extra 25%**: 4 ad texts and the same 4 headlines promise "EXTRA 25%" on a bill of ₹1 lakh and above on top of the 50% making-charge cut; the films, the end cards and 1985191039531895 (started 2026-12-04, text without it) do not, and no page the pull read shows it (site.md).
- **The size of the "50%"**: the ads, headlines and end card all say 50% off, "HALF" or "half the making"; the offer is half of the making charge, not of the price. On 10 Dec the first 20 pieces on the offer page were priced 1.6 to 15.6 percent below list (median 6.5). The Shaya ad's 20% is a cut of the full price, so "20%" and "50%" are not the same kind of number and the ad text does not say so.
- **Offers across the ten ads**: 50% off making (5 ads, 4 of them also with an extra 25%), 20% on Shaya (1), 15% off making (1), 10% off making (1) and no offer (2), all started within 15 days. The two catalogue ads carry smaller percentages (15, 10) than the films (50), on the same making-charge basis.
- **"Under ₹25000"** on the nine-tile grid (1242555411427878, 29717509097914887): lands on the 50% diamond page where 3 of the first 20 pieces are under ₹25,000; the grid shows no price per piece.
- **Shaya film shows no Shaya, diamond or percentage**: 1780986442970547 sells "Shaya Diamonds at Flat 20% OFF" with a film of silver flower rings and a coffee cup; the offer is only in the headline and ad text.
- **"18 saalon"** (1155292870530988): consistent with the site's "began in 2008"; the same home page still reads "after 13 glorious years".
- **Same offer, three headlines**: "Making Charges? HALF!", "Making Charges? HALF + EXTRA 25%" and "Sparkle at half the making & EXTRA 25%" for one landing page.
- **Landing for a brand film**: 1136132985712913 lands on a Facebook canvas page, not a shop page; 2116935985607297 on the Instagram profile; the other 8 on caratlane.com listings.
- **Ownership line**: ads say "A TATA Product"; the site's own about text says "part of Titan Company".

## Products advertised

All 10 ads promote CaratLane jewellery (diamond, gold or silver diamond); the Yami and cat films name no product. 9 carry a "Shop now" button and 1 a "Visit Instagram profile" button.

| Product | Ads | Concepts |
|---|---|---|
| Diamond jewellery, flat 50% off making charges (offer on all diamond designs) | 5 | c02 (2), c03 (1), c04 (2) |
| Brand and mood, no offer in the film or text (Yami film, cat film) | 2 | c01 (1), c05 (1) |
| Shaya Diamonds in silver, flat 20% off | 1 | c06 (1) |
| Unstudded gold (14 KT and 18 KT), 15% off making | 1 | c07 (1) |
| 22KT gold, flat 10% off making | 1 | c08 (1) |

5 + 2 + 1 + 1 + 1 = 10, the number of ads in ads.json. No ad states a price for a piece; the only figures near a price are the "Under ₹25000" tile and the "₹1 lakh+" threshold in ad texts. No ad names a piece or a collection by name, and none carries a code.

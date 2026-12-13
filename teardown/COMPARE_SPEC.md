# Head-to-head comparison: page spec

One self-contained HTML page comparing the live Meta ads of two brands in the same category.
Readers are founders, CMOs and growth heads, and the performance content teams they brief. In one minute they must see what to do on Monday: one focus, what to start, what to stop or fix. Then: which ideas each brand leans on, how the two compare on the same product, and script directions the content team can brief from. Depth sits behind folds.

**Version 4 (20 Nov 2026), after the owner's review of Stable Money vs Wint Wealth failed the v3 page.** His points: one creative or series can carry a brand (Papa Explaining), so counting ads per row misleads; compare only the same product, checked against each brand's website, and summarise the rest separately; the page gave no clear action; and it gave the content team nothing to brief from. v4 answers each with a section and a rubric gate (RUBRIC.md v4). The v3 layout (verdict, moves, 7-row map on the first screen) still renders when `--focus-product` and `plan` are absent, for back compatibility.

Related files: `RUBRIC.md` (how a page is scored), `TAGGING.md` (per-ad tags), `compare/compute.py` and `compare/build.py` (the pipeline).

## Pipeline

```
research/<brand>/ads.json + tags + metrics + concepts.md     (per brand, from the teardown pipeline and TAGGING.md)
research/<brand>/site.md                                     (what the brand sells on its own website; written by hand, see below)
  -> compare/products.py A B research/compare/<pair>/products.json [--rules rules.json]
        drafts one product_key per ad from tags.product (edit by hand; add "labels" and "site")
  -> research/compare/<pair>/series.json                    (series and recurring scripts from concepts.md; optional,
        falls back to the "series" list in research/<brand>/extras.json)
  -> compare/compute.py A B research/compare/<pair>/comparison.json \
        --products products.json --focus-product <key|auto> --series series.json [--sample-rule "..."]
        (all counts, the focus-product map, the full-sample map as rows_all, workhorses, standouts)
  -> a person or model writes perspectives.json (verdict, plan, scripts, reads; rules below)
  -> compare/build.py comparison.json perspectives.json A B out_dir   (index.html, with a lint report)
```

For Stable Money vs Wint Wealth:
```
python3 teardown/compare/products.py research/stable-money research/wint-wealth research/compare/stable-money-vs-wint-wealth/products.json
python3 teardown/compare/compute.py research/stable-money research/wint-wealth research/compare/stable-money-vs-wint-wealth/comparison.json \
  --products research/compare/stable-money-vs-wint-wealth/products.json --focus-product bonds \
  --series research/compare/stable-money-vs-wint-wealth/series.json --sample-rule "<the run's sample rule>"
```
(`products.py` keeps an existing file's "labels" and "site" blocks and redrafts only "ads".)

`build.py` prints a lint report: banned performance words, "top" outside "top 30" or "top by", jargon, em and en dashes, verdict over 30 words; for a plan: one focus not on thin evidence, 2 to 3 start and 1 to 2 stop items, titles over 14 words, reasons over 40, first tests over 25 or missing, an evidence label that differs from its basis's rule, a basis or script reference that does not resolve; for scripts: 4 to 6 directions, each with persona, why, format, length, 2 or more openings, 5 or more beats, compliance and measures, a full script ending between 30 and 45 s, and a founder-led direction without a recommendation label. Quoted ad content is excluded from the word checks. (v3 move checks still run when a side has `moves` and no `plan`.)

## Sample rule (printed on the page)

Per brand, three Ad Library views, each sorted by the Library's "total impressions, high to low": all ads, video only, image only, about 30 each, overlapping. The sample is "the ads the Library ranks highest by impressions, with video and image each guaranteed a look".

Consequences:
- The video and image mix of the sample is our construction. Video rows are shares of the brand's sampled video ads; image rows are shares of its sampled image ads.
- The brand's real lean between video and image comes only from the "all ads" view (its top 30) and is shown as one line. This needs the crawler to record which view each ad came from (`sample_views` on the ad, see JSON below). If it is missing, the page says "not recorded" instead of guessing.
- Impressions are lifetime totals, so older ads are favoured. New ads that made the sample anyway are worth calling out (Now vs always).
- "Days live" is days so far for ads still running.

Medium: an ad is video if the Library says VIDEO or it carries a video asset; everything else (image, carousel, mixed-format ads without video) is image.

Untagged or `unclear` rows still count in the medium total N but in no row. The method section reports how many.

## The 7 rows

| id | Label (16 chars max) | Medium | Decision rule (first match wins, see TAGGING.md) |
|---|---|---|---|
| V1 | Person to camera | video | one person speaks to camera in at least 4 of 8 stills, first-person speech |
| V3 | Product or app demo | video | product or app in use fills the frame in at least 4 of 8 stills |
| V2 | Scene or story | video | people in at least 3 stills, not to camera |
| V4 | Text and motion | video | everything else |
| I1 | Offer-led | image | price, discount, cashback, rate or "free" is the largest text |
| I3 | Proof | image | quote, rating, reviews, press, comparison or list is the main element |
| I2 | Product or people | image | everything else |

Display order: V1, V2, V3, V4, I1, I2, I3.

Founder is never a row. One line sits under the map: "Founder says so on screen: Brand A 0, Brand B 5 (all Person to camera). Counted only where the ad itself says founder." Every founder mention elsewhere carries the same caveat.

## Status and evidence rules

Per row, per brand: n (ads), share (n / that brand's sampled ads of that medium), ideas (distinct concept_id), median days live, versions (sum of the Library's copies count), founder count.

- A brand is **present** in a row at 3 or more ads.
- **Only them / Only you**: one side present, the other not (2 ads or fewer; the cell still shows the count).
- **Them Nx / You Nx**: both present and the share ratio is 2 or more (N rounded down).
- **Even**: both present, ratio under 2.
- **Neither**: neither side present. (A 2 against 2 row reads Neither: 2 ads is too few to claim a lane.)

(Changed while building: round 2 said "the other has 1 ad or fewer" for Only, which left 2 against 5 undefined. Now any row with exactly one side present is Only.)

Evidence, judged on the side with more ads in the row:
- **strong**: 8 or more ads across 3 or more ideas.
- **thin**: under 4 ads, or 1 idea.
- **moderate**: everything else.

**Table stakes** are the Even rows. **Gaps** for a reader are rows where the rival is Only or leads (Nx). **Edges** are the reverse.

Re-checked after the first real comparison (Stable Money vs Wint Wealth, 19 Nov 2026). Video cells ran 0 to 16 ads on totals of 19 and 30, and the thresholds sorted them sensibly: the three strong rows (Person to camera, Scene or story, Product or people) each had 9 or more ads across 6 or more ideas; Text and motion at 3 ads across 2 ideas read thin, rightly. They broke on the image side, where one brand had 3 image ads in all: 2 of 3 (67%) shaded as the heaviest cell yet read Neither, and a 1 of 3 cell carried a "strong" gap because evidence is judged only on the side with more ads. Kept: present 3, lead 2x, strong 8 and 3, thin under 4 or 1 idea. Added: the small-base rule below (display now, compute.py to do).

## Page sections, in order

1. **First screen** (fixed layout below).
1b. **What they sell and what they say** (only when `extras` is present; see the JSON section).
2. **The map, row by row**: one fold per row with both brands' counts, ideas, versions, median days, founder count, and up to 2 evidence cards per side (still, opening line, days live, versions, Ad Library link). Card rule: the brand's ads in that row, one per idea, sorted by days live, then versions.
3. **Where you lead**: the reader's edge rows restated with their evidence (flips with the toggle).
4. **Table stakes**: the Even rows, "both of you do this, so differentiate inside it".
5. **Now vs always**: ads launched in the last 30 days that still made the sample, by row, per brand; launch month strip per brand (festive and sale timing).
6. **Hooks, offers and destination**: hook type for video and for image, offer type, angle, language, who is on screen, destination type, top campaign tags.
7. **Pacing**: per brand and per video row, medians over distinct videos (not ads): length, cuts per 10 seconds, words a minute, first cut.
8. **Standouts, frame by frame**: 2 per brand (rule below).
9. **Kept, gone, new** (planned): rendered only when a second snapshot exists (see below).
10. **Method and limits**: sample rule, snapshot date, denominators, unclear count, days-so-far caveat, versions caveat, founder rule, tag agreement.
11. **Appendix**: every ad of both brands with still, row, tags, days, versions, opening line, ad text, script, Library link.

### Standout rule
For each brand, take its two most distinctive rows: rows where it is present, ranked by its share minus the rival's share. In each row, take the idea whose lead ad has the most days live (ties broken by versions). Video rows are preferred when a brand has any video row present, so at least one standout is frame by frame. The rule is printed above the standouts.

(Changed while building: v1 said "the rows named in the moves". Moves are written after computing, so the rule now uses distinctiveness, which is computable and nearly always the same rows.)

### Kept, gone, new (planned)
Re-run the same sample 30 days later and pass the earlier comparison with `compute.py --previous old.json`. Per brand and per row: ads in both snapshots (kept), ads in the earlier one only (gone: stopped, or fell out of the top by impressions; the Library sample cannot tell which), ads in the later one only (new). The same by idea. The builder renders this section only when `rerun` is present.

## First screen (390 x 700)

Order, top to bottom:
1. Title line: "Brand A vs Brand B".
2. Sample line: "Meta ads in India, snapshot 19 Nov 2026. A 61 ads, B 74: the ones the Ad Library ranks highest by impressions. No spend or results are public."
3. Toggle: [I am Brand A] [I am Brand B]. Remembered per viewer; also set by `#A` or `#B` in the link.
4. Verdict.
5. Moves, 2 to 4, ranked, each with Effort and Evidence chips and a "See the ads" link that opens the row's fold (added while building: without it the moves had no tap-through, which fails the Evidence gate).
6. Top 30 line: "Top 30 overall: you 9 video, 21 image; they 20 video, 10 image." (When a medium has a small base, this line moves into that medium's small-base note inside the map.)
6b. What they sell line, when `extras.product_mix` is present.
7. Map: group header per medium ("VIDEO  you 31, them 34 sampled"), 7 rows, then the founder line.

Verdict and moves always fit on the first screen; the map starts on it and finishes within one swipe.

### Map row at 390 px
Usable width 358 px. Row height 44 px.
- Label column, 114 px: row name, 16 characters at most, 14 px semibold.
- Your cell, 84 px: share (4 characters at most, "41%"), 17 px bold; below it "14 ads, 63d" (11 characters at most), 12 px. Background shaded by share in 4 steps.
- Their cell, 84 px: the same. Your column is always on the left and flips with the toggle.
- Status column, 76 px: status (9 characters at most: Only them, Only you, Them 3x, You 4x, Even, Neither), and below it the evidence (strong, moderate, thin).
- The whole row is a tap target opening its fold.

### Worked dummy (I am Brand A)

```
Brand A vs Brand B
Meta ads in India, snapshot 19 Nov 2026. A 61 ads, B 74: the ones the Ad Library ranks
highest by impressions. No spend or results are public.
[ I am Brand A ]  [ I am Brand B ]

Brand B puts a person to camera in 14 of its 34 top videos; you have 2.
You lead on offer-led statics: 17 of your 30 top images against their 6 of 40.

1 Shoot 3 person-to-camera videos, one objection each. They run 14 of 34, across 5 ideas,
  median 63 days. First test: staff expert, phone, Hinglish, 30 s, on "is my money safe".
                                                         Effort Low   Evidence strong
2 Make proof statics: customer quotes and rating cards. They run 16 of 40 across 4 ideas;
  you run 1. First test: 3 quote cards on your best seller.  Effort Low  Evidence strong
3 Widen your offer statics: your 17 are 2 ideas. First test: add a cashback card and a
  deadline card beside your price card.                 Effort Low   Evidence moderate

Top 30 overall: you 9 video, 21 image; they 20 video, 10 image.

                    YOU            THEM           STATUS
VIDEO  you 31, them 34 sampled
Person to camera     6%  2 ads,18d  41% 14 ads,63d  Only them  strong
Scene or story      39% 12 ads,40d  24%  8 ads,35d  Even       moderate
Product or app demo 45% 14 ads,22d  29% 10 ads,30d  Even       strong
Text and motion     10%  3 ads,15d   6%  2 ads, 9d  Only you   thin
IMAGE  you 30, them 40 sampled
Offer-led           57% 17 ads,48d  15%  6 ads,20d  You 4x     moderate
Product or people   40% 12 ads,31d  45% 18 ads,55d  Even       strong
Proof                3%  1 ad, 12d  40% 16 ads,70d  Only them  strong

Founder says so on screen: you 0, them 5 (all Person to camera). Counted only where the ad itself says founder.
```

## Wording rules

### Verdict
- 30 words at most, one or two sentences.
- Exactly one gap (a row where the rival is Only or leads) and one edge (a row where the reader is Only or leads), each named by its row label.
- At least two "n of N" figures.
- Second person: "you", and the rival by name.
- No banned performance words (below).
- Must fail the swap test: false if another pair of brands is substituted.
- If there is no edge: "We found no row where you lead." Do not invent one.

### Move
- 2 to 4 moves, ranked.
- Each starts with a verb, names a row, cites the rival's n of N and idea count (or the reader's own, for an edge move), and gives one concrete first test (who, length, language, the claim).
- 35 words at most for the move text and 25 for the first test (build.py checks both), plus two labels: Effort (Low: phone shoot or template static; Medium: one shoot day or a designer week; High: agency production) and Evidence (the row's label).
- A thin row is never move 1.
- At least one move builds on an edge.

### Banned performance words
works, winning, winner, best-performing, top-performing, converts, effective, successful, profitable, ROI, ROAS, scaling. "Top" only as "top by Library impressions" or "top 30".

### Leader language (no jargon in visible text)
Say "versions" not DCO or copies, "idea" not concept or concept_id, "campaign tag" not UTM, "words a minute" not WPM, no "tercile", no "Entity ID".

## JSON

### Per ad, in research/<brand>/ads.json (already produced by the crawler)
`library_id, link, start_date, days_running, media_type, body, headline, link_description, cta, landing_url, copies, video_asset, extra`, plus optional `sample_views: {"all": rank, "video": rank, "image": rank}` (rank in each Library view it appeared in; needed for the top 30 line).

Tags: `videos/<asset>/tags.json` and `statics/<library_id>.tags.json`, shape in TAGGING.md.
Optional `tag_check.json` in the research folder: `{"n_checked": 14, "agreement": {"row": 0.86, "face": 0.79, "concept_id": 0.71}}`.

### comparison.json (written by compute.py)

```json
{
  "meta": {
    "snapshot_date": "2026-11-19", "country": "IN", "rules_version": "rows-v1",
    "sample_rule": "...",
    "brands": {
      "A": {"name": "Brand A", "dir": "research/brand-a", "n": 61, "n_video": 31, "n_image": 30,
            "unique_videos": 12, "unclear": {"video": 0, "image": 1},
            "top30_all": {"video": 9, "image": 21}},
      "B": {}
    },
    "tag_check": {"A": {"n_checked": 14, "agreement": {"row": 0.86}}, "B": null}
  },
  "rows": [
    {"id": "V1", "label": "Person to camera", "medium": "video",
     "A": {"n": 2, "share": 0.06, "ideas": 1, "median_days": 18, "versions": 3, "founder": 0, "ad_ids": ["..."]},
     "B": {"n": 14, "share": 0.41, "ideas": 5, "median_days": 63, "versions": 22, "founder": 5, "ad_ids": ["..."]},
     "status": "only_B", "lead": "B", "ratio": null, "evidence": "strong",
     "cards": {"A": ["ad_id"], "B": ["ad_id", "ad_id"]}}
  ],
  "table_stakes": ["V3", "I2"],
  "now": {"A": {"n": 3, "ad_ids": ["..."], "by_row": {"V3": 2}}, "B": {}},
  "launches": {"A": {"2026-09": 4, "2026-10": 9}, "B": {}},
  "breakdowns": {
    "hook": {"A": {"video": {"question": 9}, "image": {"offer": 14}}, "B": {}},
    "offer": {}, "angle": {}, "language": {}, "production": {}, "face": {},
    "destination": {"A": {"app": 40, "web": 21}, "B": {}},
    "deadline": {"A": 3, "B": 0},
    "campaign_tags": {"A": [["fd_rates_q3", 12]], "B": []}
  },
  "pacing": {"A": {"all": {"videos": 12, "duration_s": 28, "cuts_per_10s": 3.2, "wpm": 150, "first_cut_s": 1.8},
                   "by_row": {"V1": {}}}, "B": {}},
  "standouts": {"A": [{"ad_id": "...", "row": "V3", "idea": "A-c03", "why": "...",
                       "frames": [{"t": 0, "still": "videos/<asset>/still00_0s.jpg", "spoken": "..."}]}], "B": []},
  "ads": {"<library_id>": {"brand": "A", "medium": "video", "row": "V1", "tags": {}, "days": 63, "versions": 5,
                           "start_date": "...", "link": "...", "still": "videos/<asset>/still02_1s.jpg",
                           "hook_text": "...", "headline": "...", "body": "...", "cta": "...",
                           "destination": "app", "transcript": "...", "asset": "..."}},
  "rerun": null
}
```

(Changed while building: an `ads` block was added so the builder needs the research folders only for images; `copies` is shown as "versions".)

### perspectives.json (written by a person or model, merged by build.py)

```json
{
  "A": {"verdict": "Brand B puts a person to camera in 14 of its 34 top videos; you have 2. You lead on offer-led statics: 17 of your 30 top images against their 6 of 40.",
        "moves": [{"rank": 1, "row": "V1", "text": "Shoot 3 person-to-camera videos, one objection each. They run 14 of 34, across 5 ideas, median 63 days.",
                   "first_test": "Staff expert, phone, Hinglish, 30 s, on \"is my money safe\".",
                   "effort": "Low", "evidence": "strong"}],
        "now_read": "One line reading the reader's own and the rival's recent launches.",
        "india_read": ["Language: ...", "Timing: ...", "Destination: ..."]},
  "B": {}
}
```

`now_read` and `india_read` are optional; when missing the builder shows the numbers without a reading line (and rubric lines 10 and 14 score 1).

### Optional `extras` block (added after the first real comparison)

The 7-row map cannot show what each brand sells, its recurring series, or where its own ads disagree on figures. A founder wants all three near the top. When `perspectives.json` has a top-level `extras` key, `build.py` renders:
- one line on the first screen, just above the map: "What they sell, ads per product: you, ...; Rival, ...", with a link to the section below;
- a section "What they sell and what they say" straight after the first screen, before the row folds: product bars per brand, series and recurring lines per brand, and "Where their own ads disagree" (the reader's own ads first; flips with the toggle).

```json
"extras": {
  "source": "One line on how these were read (shown as the section lede).",
  "product_mix": {"A": {"items": [["Fixed deposits", 11], ["Bonds", 8]], "note": "optional line"}, "B": {}},
  "series": {"A": [{"name": "Papa Explaining", "ads": ["<library_id>"], "note": "what recurs"}], "B": []},
  "contradictions": {"A": [{"text": "Money invested: says 11,000 crore over its own 7,000 Cr+ end card.", "ads": ["<library_id>"]}], "B": []}
}
```

Rules: every key is optional. `ads` are library ids from comparison.json; each renders as an "ad 1, ad 2" link to the Ad Library (this is the tap-through for rubric line 3). Product counts must add up to the brand's sampled ads. Contradictions are figures that differ between ads of one brand or inside one ad (users, money invested, rate, tenure, minimum, payout schedule, exit), taken from the "Numbers that disagree across ads" list in `research/<brand>/concepts.md`, at most 5 per brand, each with the ads that show it. The wording rules (no banned words, no dashes, no jargon) apply; the lint covers the rendered text.

### Small bases (added after the first real comparison)
When either brand has fewer than 10 sampled ads of a medium (`SMALL_BASE` in build.py), that medium's map cells show counts ("2 of 3") instead of shares, are not shaded, and the group carries a note: "Small base ... shares say little about which kind of image ad each brand prefers", followed by the top 30 video and image split. Standout reasons use counts in the same case. A verdict or move must not rest on a share of a small base; say "its top 30 holds 3 images" instead. (To do in compute.py: cap evidence at moderate and use status "small base" when the other side's medium total is under 10.)

### Phone first screen (added after the first real comparison)
Three moves at the full word limits (35 + 25 words each) plus a 30-word verdict do not fit on 390 x 700. Under 720 px the first test sits behind a "First test" chip (one tap), and the move text, Effort, Evidence and "See the ads" stay visible. On wider screens the first test shows inline.

### Standout reason
The builder writes the reason from the rows, not from compute.py's `why`, so it never claims a lead the numbers do not show: "X is the brand's widest gap over Y (47% against 21%)" or, for a row where the brand trails, "X is the brand's other present row; here it trails Y (53% against 63%)". Frame strips drop stills inside the first 3 seconds that repeat the opening line, keeping the first and the one nearest 3 s.


## Version 4 additions

### Page order (v4, when a focus product is set)
1. **First screen**: header with sample and date, toggle, verdict, then the plan: Focus, Start, Stop or fix. Desktop right column, and on phones straight after the plan: "What they lean on" in brief (each brand's biggest series or idea, a still, its opening line, and the proxy caveat).
2. **What they lean on** (workhorses, below).
3. **<Product> against <product>**: the 7-row map restricted to the focus product, with small-base handling; a fold "All products together" holds the full-sample map as context.
4. The map, row by row (folds, focus product only).
5. **What each one sells**: a table per product of ads in the sample and the claim on each brand's site; then "What else each one advertises" (each other product with its ad count, ideas and the idea it leans on, with still and opening line) and "On the site but in none of the sampled ads".
6. **Scripts to brief** (per reader).
7. **Where their own ads disagree** (contradictions, from `extras`).
8. Where you lead and table stakes (focus product), Now vs always, Hooks and offers, Pacing (whole sample), Standouts, Method, Appendix.

### Workhorses: what they lean on
Unit: the idea (concept_id) and the series (a named set of ads from series.json or the brand's extras.json).
Leaning score, from public signals only: `ads using it + 0.5 x (versions - ads) + longest days live / 30 + 2 x (products or cities it is re-cut for - 1)`. Cities count only where tags carry `city`. The constants are `LEAN_DAYS` and `LEAN_RECUT` in compute.py and are printed on the page.
Per brand compute.py writes, for the whole sample, the focus product and each other product: the ideas ranked by score (top 5, each with ads, versions, longest days, products, lead ad), the series ranked the same way with their share of the sample, and concentration (ads carried by the top 1 and top 3 ideas, as n of N and share).
The page says, wherever leaning is shown: long life and many versions are the nearest public sign that a brand keeps paying for an idea, never that it performs.
Evidence for a plan item built on an idea or series: strong at 5 ads, or 120 days live with 2 ads; moderate at 2 ads or 90 days; thin otherwise.
Standouts (frame by frame) are now each brand's two highest-scoring video ideas in the focus product, so they are the workhorses, shown in full.

### Like for like by product
1. Read each brand's website and write `research/<brand>/site.md`: date fetched, URLs read, each product with its product_key, the headline rate or claim quoted exactly, other stated terms, scale claims, legal lines, and how the ads differ from the site. Pages that fail (404, server error, rendered only in the browser) are listed as such, never guessed.
2. `products.json` in the pair folder: `{"labels": {key: label}, "site": {"fetched": date, "A": [{"key", "claim", "url", "status"?}], "B": [...]}, "ads": {library_id: product_key}}`. `status` is `unclear` (signs of the product but not confirmed) or `registration_only`. Keys are normalised (bonds, fixed_deposit, recurring_deposit, fd_backed_card, mutual_funds, gold, or a category's own: gym_pass, diet_plan ...).
3. `--focus-product` restricts rows, table stakes and standouts to that key on both sides; `auto` takes the shared key with the most ads. If no key is shared (Cult.fit and Fitelo: gym passes against diet plans), there is no like-for-like map: say so in the verdict, and compare on the job the customer hires each for, or not at all.
4. Small bases: in the focus map a medium total under 10 on either side shows counts, not shares, caps evidence at moderate (now in compute.py), and a zero total shows "none, no image ads" instead of "0 of 0".

### perspectives.json, v4 schema
```json
{
  "A": {
    "verdict": "<= 30 words: names the product compared, one gap and one edge (a row, an idea or a series), two n of N figures",
    "plan": {
      "focus": {"title": "<= 14 words, imperative", "why": "<= 40 words, n of N", "basis": "series:A:Papa Explaining",
                "evidence": "strong", "effort": "Medium", "first_test": "<= 25 words", "script": 1},
      "start": [{"title": "...", "why": "...", "basis": "idea:B:WW-c10 | row:I2", "evidence": "...", "effort": "Low",
                 "first_test": "...", "script": 3}],
      "stop":  [{"title": "...", "why": "...", "basis": "contradictions:A | ads:<id>,<id>", "first_test": "..."}]
    },
    "workhorse_read": "one line reading both brands' leaning for this reader",
    "now_read": "...", "india_read": ["Language: ...", "Timing: ...", "Destination: ..."],
    "scripts": [{
      "title": "one line a head of marketing can say to the team",
      "label": "only for founder-led or untested directions: why it is a recommendation",
      "persona": "who it talks to, one line", "why": "evidence in this pair", "evidence_ads": ["<library_id>"],
      "format": "...", "length": "40 seconds", "language": "Hinglish",
      "openings": ["exact first line, Roman script where the evidence is Hinglish", "..."],
      "beats": [{"t": "0-3 s", "beat": "Hook", "note": "..."}],
      "script": [{"t": "0-3 s", "voice": "...", "screen": "..."}],
      "on_screen": "...", "end_card": "...", "compliance": ["..."], "measure": ["..."]
    }]
  },
  "B": {},
  "extras": {"source": "...", "contradictions": {"A": [{"text": "...", "ads": ["<library_id>"]}], "B": []}}
}
```
Basis kinds: `row:<id>` (focus map row; evidence must equal the row's), `idea:<brand>:<concept_id>` and `series:<brand>:<name>` (evidence by the workhorse rule above), `contradictions:<brand>` and `ads:<ids>` (shown as "In N ads", no strength label). `script` is the 1-based index of the reader's script direction the item links to.
Plan rules: Focus is the one thing, never on thin evidence; Start 2 to 3; Stop or fix 1 to 2 (contradicting figures, claims the site or the ads' own small print contradict). At least one item builds on the reader's edge or workhorse, and at least one answers the rival's workhorse.
Script rules: 4 to 6 directions per reader; each a full draft of 30 to 45 seconds. Use only facts the brand's own ads or site state; any figure that varies or is unknown is a placeholder ([your rate range], [your minimum], [tenure]). Founder-led directions carry a `label` saying they are a recommendation, since a founder counts only where an ad says so. Compliance notes name what this category's ads and sites show (for Indian fixed income: "up to" with every rate, tenure next to rate, minimum matching the app, no "guaranteed" or "assured", the risk disclaimer and broker strip, sale before maturity subject to a buyer, DICGC applies to bank FDs only). The page renders each direction as a fold with a "Copy this brief" button that copies a plain-text brief.
On phones the plan shows Focus with its reason and the titles and evidence chips of Start and Stop; each item's reason and first test open with one tap ("Why and test").

## Version 4.1 (20 Nov 2026): pairs that share no product, and unsorted samples
Added while building Cult.fit vs Fitelo (a gym and sports pass sold by city against remote weight-loss coaching and a device). All changes are generic; Stable Money vs Wint Wealth rebuilds unchanged with lint 0.

### No shared product
- `build.py` uses the v4 layout whenever `perspectives.json` has a `plan`, with or without `--focus-product`. With a plan and no focus product (or none shared, so `auto` finds none), the order is: first screen (plan; on phones the plan, then What they lean on), What they lean on, **The whole sample, side by side** (the full-sample map as the main map, under a plain "no shared product" lede), What each one sells, **What is comparable**, row folds, Scripts, Where their own ads disagree, then the usual context sections.
- The first screen carries one bold line under the sample line saying no product is shared (`extras.products_note`, else built from product counts) with a link to What each one sells.
- New optional keys in `perspectives.json` `extras`: `products_note` (one line, about 20 words), `map_note` (the lede of the whole-sample map), `comparable` = `{"title", "lede", "rows": [{"label", "A": {"text", "ads": [ids]}, "B": {...}}]}`. Rows are the things two different products can be compared on: offer mechanics, proof used, results claims against small print, concentration, where the button goes, deadlines and age. They render reader first and flip with the toggle; every cell links its ads.
- What each one sells: the lede says no product appears on both sides, and "What else each one advertises" becomes "What each one advertises, product by product". A site entry may carry `status: "not_read"` ("on the site, page not readable") for a product the site lists whose page did not load.
- The verdict still names the product compared; with none shared it opens "No product is shared." and takes its gap and edge from rows or series.

### Re-cuts by city or centre
`products.json` may carry `"cities": {library_id: "place named in the ad's text"}`. `compute.py` counts these places as re-cuts in the leaning score (tags are per video, so a city tag cannot tell the ads of one video apart); `products.py` keeps the block when it redrafts. Cards and series show "re-sent for N named places". The rule text says "product, city or centre".

### Unsorted samples
`compute.py --sample-order default` records that the Library views were taken in its own unsorted order (`impressions` is the default). The page then never says "top by impressions": the header uses `--sample-short` (for Cult.fit vs Fitelo: "the first the Library shows, in its default order, not by impressions"), the top 30 line reads "first 30 in the Library's all-ads view", and the Now and Method sections drop the impressions reasoning. `--name-a` and `--name-b` override a Library page name that is not the brand name (Cult.fit's page is "cult").

### Phone fixes found on this pair
- Lists of ad links wrapped as one unbreakable line (19 links ran the page to 674 px wide). Links now wrap between items, and grid columns may shrink (`.pair > * { min-width: 0 }`).
- The products table had five columns at 390 px; on phones each product now stacks as a labelled block.
- Plan chips and the phone verdict are a little smaller so that Stop or fix begins on the 390 x 700 first screen with three Start items.

## Version 4.2 (22 Nov 2026): Scaler School of Business vs Mesa
Small tool changes made while building this pair; the two earlier pairs rebuild with lint 0 and scrollWidth 390.
- `compute.py` `idea_names` also reads image-idea ids (`XX-s01`) from concepts.md, so image ideas show their headline instead of "Untitled idea".
- `build.py` `idea_name` drops quote marks only when the whole name is one quotation; a name such as `"By month 3 at SSB": day one` keeps both marks instead of losing the first.
- `build.py` uses `lowfirst` instead of `.lower()` on product labels mid-sentence, so acronyms survive ("full-time PGP", not "full-time pgp").
- Pairs of very different sample size (SSB 30, Mesa 249): say so in the sample rule and the header (`--sample-short`), and read shares, not counts. A programme (product) key may be set per ad from the landing page when one video is sent to two programmes (Mesa's c20 interview runs under Ascend and the full-time PGP).

## Version 4.3 (23 Nov 2026): Atomberg vs Qubo
Small tool changes made while building this pair. The three earlier pairs rebuild with lint 0 and scrollWidth 390: Stable Money vs Wint Wealth and SSB vs Mesa were recomputed (the new comparison.json equals the old one apart from the new keys and, for Stable Money, fields earlier versions already added: an empty `city` per ad and the default sample wording); Cult.fit vs Fitelo was rebuilt from its existing comparison.json without recomputing, because research/cult-fit has since grown to 60 ads and a recompute would change its checked figures.
- **Made against sent** (`compute.py` `creatives`): per brand, distinct videos (video assets) and distinct images (image files told apart by their bytes) against ads, video ads, image ads and the Library's versions. Qubo: 23 videos and 8 images behind 42 ads and 54 versions (four lock cards each run as two ads).
- **Start-date clusters** (`compute.py` `clusters`, `cluster_rule`): runs of 3 or more sampled ads (`CLUSTER_MIN`) whose start dates follow each other with gaps of 3 days or less (`CLUSTER_GAP`), each with its dates, products, busiest day and ads. Both render in Now vs always as "Ads against what was made, and when they started together" (`build.py` `creatives_and_clusters`), with at most 12 ad links per cluster and "and N more". A brand that starts ads every day (Mesa) forms one long cluster; the busiest day is then the useful figure.
- `build.py` renders `extras.comparable` on focus-product pages too (after What each one sells). Use it when the brief names a "shared" product that is not one: Atomberg's Intellon is a water purifier, Qubo's Q200 and Q1000 are air purifiers, so the map compares smart locks and the purifiers go in "What is comparable".
- `build.py`: a Stop or fix item's "In N ads" chip carries its effort when one is given ("In 2 ads, low effort"); before, effort showed only on items with an evidence label.
- `build.py`: the focus-map lede says "1 idea", not "1 ideas"; cluster dates carry the year (`fmt_span`), since a sample can span two years; product labels in the cluster list keep their capitals (no `lowfirst`, which lowercased "Ascend").

## 25 Nov 2026: Cult.fit vs Fitelo recomputed on the bigger sample
One small tool change; all four pairs rebuild with lint 0 and scrollWidth 390 (Stable Money vs Wint Wealth, SSB vs Mesa and Atomberg vs Qubo from their existing comparison.json).
- `build.py` `paired_chart`: a brand with no sampled ads of a medium shows "none" instead of "0 of 0" (Cult.fit has no image ads, so "How image ads open" printed "0 of 0" on every line). A longer label ("none sampled") pushed the page to 394 px at phone width; keep it short.
- Pair-local, not shared: `research/compare/cult-fit-vs-fitelo/written_up.py` builds a view of a brand folder holding only its written-up ads (tags present), with everything else linked back, because compute.py counts every ad in ads.json. Fitelo's ads.json grew to 58 on 23 Nov with 24 image ads that have no write-ups; the page uses its 34 written-up ads and says so in the sample rule and the map lede. `meta.brands.B.dir` in comparison.json therefore points at the scratchpad view; nothing on the page shows it.
- Known quirks left as they are: the workhorse block counts an ad with no write-up as its own idea ("60 ads, 13 ideas" for 12 ideas plus one unwritten ad; the plan text says so); the offer chart counts tags per video, so one break-up gag video tagged "free" counts 12 free offers where the ad text holds 11 (8 spoken free workouts, 3 trial headlines).

## 3 Dec 2026: Mokobara vs DailyObjects
One small tool change; all five pairs rebuild with lint 0 and scrollWidth 390 (the four earlier pairs from their existing comparison.json; a recompute of Atomberg vs Qubo and SSB vs Mesa to a scratch file gave the same standouts, and Stable Money vs Wint Wealth and Cult.fit vs Fitelo already show two video standouts per brand, which the change keeps).
- `compute.py` `standouts_lean` ranked only the five ideas listed under What they lean on (`WORKHORSES`), so a brand with one video idea in that list got an image idea as its second standout, labelled "second highest-scoring video idea" and drawn with no frames (Mokobara: its 200-day catalogue card in place of its Astrid tote review). `workhorses()` takes `limit=None`, and standouts rank every idea in scope, video first; the listed five are unchanged.
- Pair-local, not shared: the focus product is `bags` (backpacks, totes, briefcase): Mokobara 11 of 31 (its concepts.md table splits backpacks 8 and totes or briefcase 3; its text gives bags as 11), DailyObjects 5 of 30. Two Mokobara receipt ideas (c20, c21) span products, so they map to more than one key, as concepts.md says. Wallets are not shared: Mokobara's are leather wallets, DailyObjects' are Stack phone-case add-ons inside case and gift ads, so they go in "What is comparable".
- Map heading: build.py prints "<label> against <label>", so a long product label reads twice; keep the label short ("Bags").
- mokobara.com answers plain curl with a 403 challenge page; Playwright through the proxy loads it, and Shopify's `/products/<handle>.js` gives variant prices in the same browser.

## 3 Dec 2026: Cult.fit vs Fitelo on all 58 Fitelo ads
No shared tool change (compute.py, build.py and template.html untouched, so the other pairs need no rebuild). Pair-local only:
- `build.sh` no longer runs `written_up.py` (kept in the folder, unused): Fitelo's 24 image ads are written up, so compute.py reads research/fitelo directly (58 ads, 39 ideas). products.json redrafted with products.py (B: coaching 35, Body Map Review 15, scale 8, matching concepts.md); series.json gains Body Map Review at ₹199 (15), ₹1800 a month image set (5) and a scale series of 8.
- `face_note.py` (run after compute.py): FT-c31's tags say face `celebrity_named` because the image prints a celebrity's name; nothing says the man pictured is that person, and build.py would print "named celebrity" under On screen. It sets those two ads to `actor_model` in comparison.json only. A tool fix would be a face value for "a name is printed, the face is not identified".
- Left out of series.json: the man in a Fitelo polo on 14 image ads. As a series it spans three products and the leaning score counted that as re-cuts (+4), ranking a face above the Body Map set; it is named in the text instead.
- Known quirk: a plan item with an `ads:` basis links only its first ad ("Ad"); order the ids so the first holds the figure.

## 8 Dec 2026: Atomberg vs Qubo on 60 Atomberg ads
One small shared tool change; Stable Money vs Wint Wealth, Cult.fit vs Fitelo and SSB vs Mesa rebuild byte-identical from their existing comparison.json (built before and after the change to a scratch folder and compared). Mokobara vs DailyObjects was not rebuilt: another agent was refreshing it at the time, and the change does nothing unless the new keys are set.
- `build.py`: two optional meta keys for samples that mix Library orders: `order_note` (replaces "The sample follows the Library's default order, not impressions." under the launch chart) and `order_method` (replaces the method sentence on the default order). Absent keys keep the old text exactly. The page also sets `days_note` and `snapshot_note`, which the parallel Mokobara vs DailyObjects refresh added to build.py and commits with its own work.
- Pair-local, not shared: `first_view.py` (run after compute.py). The crawler records a view sorted by relevancy as `sample_views {"all": rank}`, the same key as the default all-ads view, so compute.py's "first 30 in the all-ads view" mixed ads from both. The script takes the first view's 30 ads (days live running to 20 Nov) for Atomberg's top 30 line and sets the three method lines. A crawler fix would record the sort in `sample_views` (for example `all@relevancy`).
- The pull did not read any view sorted by impressions: they sit in both crawl-state queues. Atomberg's relevancy view returned 30 new ads, all started 3 to 8 Dec; Qubo's returned none. Days live therefore run to two read dates, and the sample rule says so.
- Products: new keys `hand_blender`, `nutri_blender`, `wall_fan`, `catalogue_card` (two cards whose product is not named); counts match Atomberg's concepts.md table (60) and Qubo's (42); every idea maps to one key.

## 8 Dec 2026: Cult.fit vs Fitelo on 88 Fitelo ads
Two small shared changes in `build.py`, both backward compatible; Stable Money vs Wint Wealth, SSB vs Mesa, Atomberg vs Qubo and Mokobara vs DailyObjects were rebuilt to a scratch folder with the old and new build.py from their committed comparison.json: lint 0 and scrollWidth 390 for all; the only differences are "1 day" where pages printed "1 days".
- Optional meta keys `snapshot_note` (replaces "Ads live on that day only." in Method) and `days_note` (replaces "ads still running are counted to the snapshot date."). They were added by this refresh, not by Mokobara vs DailyObjects as the Atomberg note above says; Atomberg vs Qubo already sets them. Absent keys keep the old text exactly.
- `plural()` for days live, so a 1-day ad reads "1 day live", not "1 days live" (cards, workhorse lines, standouts, appendix).
- Pair-local, not shared: `fix_meta.py` (run after compute.py and face_note.py) sets Fitelo's top 30 line from its 19 Nov default-order all-ads view only (the 3 Dec relevance view is also recorded as `sample_views.all`, the same quirk Atomberg vs Qubo met), and sets `snapshot_note`, `days_note`, `order_note` and `order_method` for three pull dates and two Library orders. compute.py runs with `--snapshot 2026-12-03` (Fitelo's last pull); Cult.fit was last pulled on 20 Nov and the page says so.
- products: Fitelo's keys now follow the seven rows of its concepts.md products table (body_map_review 25, coaching_cashback 22, plans_per_month 13, smart_scale 10, coaching_no_offer 9, plans_30_off 6, plans_money_back 3; FT-c04 spans two, as concepts.md has it). Splitting coaching by offer lets FT-c04 and the named-customer series score one re-cut each.
- series: Body Map Review grows to 25 ads and is now Fitelo's highest-scoring series (29.9, above customer stories at 28.7); new: ₹60 a day end card (8), 100% money back (3), dietitian to camera (3, named in the text only by role). `check_figures.py` (46 checks) added to the pair folder.

## 11 Dec 2026: Mokobara vs DailyObjects on 67 against 67
No shared tool change (compute.py, build.py and template.html untouched, so the other pairs need no rebuild). Pair-local only:
- `post_compute.py` gains two GIVA vs CaratLane fixes: (5) silent films' machine transcripts are blanked (DailyObjects' 32 silent ads from its concepts.md list, Mokobara's 21 silent video assets), with their standout frame lines and words a minute; the shipped 10 Dec page printed "What exactly did we have today?" under the silent Taiga pack-up's frames and an invented Hinglish ad as the Array film's script. (6) Names beside faces: the artists named in DailyObjects' artist-collection ad texts, handles and product lines, a misheard name in one transcript and the first name inside a creator's discount code are shown as [name] (link URLs untouched).
- `post_compute.py` (4) now covers DailyObjects' two briefcase catalogue cards as well as Mokobara's, and `fix_page.py` shows the literal "{{product.name}}" and "{{product.brand}}" fields in the collapsed Ad text panels as "[unfilled product-name field]" and "[unfilled brand field]", so a search of the page for "{{" comes back empty (the 10 Dec page had 7).
- products: new key `charging_station` (DailyObjects' Loft image ad); `crossbody` added to bags and `bifold` to wallets; counts match both concepts.md tables (Mokobara 33 bags, 15 wallets, 13 luggage, 3 accessories, 3 sale; DailyObjects 17 Stack and cases, 13 artist cases, 14 bags, 9 Loop, 5 organisers, 4 gifting, 3 Node, 1 strap, 1 charging station).
- series: Going Places 6 (the Astrid film re-sent on 5 Dec), catalogue placeholders 7 (a Sunflower Tote video), iPhone 18 case set 9 (two Stack Leatherette carousels); new: DailyObjects' briefcase catalogue cards (2).
- Websites re-read on 11 Dec (Mokobara's Astrid, Easy Going, Bliss, Sunflower, Belle, Studio Crossbody, 24k Bifold, Rogue and Work Backpack data; DailyObjects' Loft, Idyll and gifting pages), appended to each site.md. Two Mokobara ad links use old handles (the-astrid-tote-1, the-sunflower-tote-1) whose product data returns 404 but whose pages redirect to the product.

## 11 Dec 2026: Cult.fit vs Fitelo on 118 Fitelo ads
No shared tool change (compute.py, build.py and template.html untouched, so the other pairs need no rebuild). Pair-local only:
- Sample: Fitelo's 30 newest ads come from a keyword search ("your", relevance order, 11 Dec), recorded as `sample_views.keyword`, so `fix_meta.py`'s first-30 line is unaffected; the sample rule names the six empty keyword retries. Snapshot 11 Dec; Cult.fit still last pulled 20 Nov (its now window holds 10 ads, said in the reading line).
- products: `product_rules.json` gains "1800 rupees a month", "60 rupees a day", "5,00,000" and "prize" so the four new non-scale videos match concepts.md's table (scale 34, Body Map 25, cashback or prize 24, ₹60 or ₹1800 16, no offer 9, 30% off 7, money back 3).
- series: "Smart scale at ₹949 or ₹999" (34, the highest-scoring series), "One scale script, many presenters" (16, inside it), "Lose up to 5 kg by New Year" card (2); customer stories 21, cheques 18, ₹60 a day card 9.
- `face_note.py` covers four more "celebrity_named" tags (two c31 copies, c65, and the c74 video, set to presenter).
- `make_redacted.py` (new): blurred copies of 29 Fitelo stills that print a name beside a face, in `redacted/`; `post_compute.py` (4) points every ad still and standout frame at them.
- `post_compute.py` (5): video scripts and standout frame lines from each breakdown's timed Roman-script reading (67 videos; 31 machine transcripts mixed Devanagari or Urdu script); silent films (now 13 assets, adding c47, c48, c72, c73, c83) stay blank; CF-c10's one spoken line is shown only from 15 s, where breakdown.md places it. "[celebrity name]" and "[named person]" become [name]; the dietitian's name and the link description's name join the name list.
- `check_figures.py` rewritten for 118 ads (91 checks, including every perspectives id against comparison.json and a scan of the built page for names, non-Latin script, dashes and template tokens).

## 11 Dec 2026: Mokobara vs DailyObjects on 75 against 67
No shared tool change (compute.py, build.py and template.html untouched, so the other pairs need no rebuild). Pair-local only:
- Sample: Mokobara grows from 67 to 75 with 8 image ads from a meme view sorted by impressions, high to low (11 Dec; it gave 15, 8 new): seven Holiday Sale cards started 3 to 8 Dec and a green backpack catalogue card started 6 Aug whose ad text still names the Going Places sale. The views now return 75 ads against the header's about 73, so the sample rule says what the views returned and drops the "about 6 unseen" line. `post_compute.py` (2) expects 16 ads pulled on 11 Dec.
- products: `product_rules.json` gains "tracker" (accessories) and "lunch bag" (bags); counts match concepts.md (bags 36, luggage 16, wallets 16, accessories 4, sale 3). products.json site claims add the 11 Dec Aisle Trunk, Marshal Terra, lunch bag and Moko Tracker prices.
- series: Holiday Sale cards 21 (20 cards; seven luggage cards, eight ads, cut 51.8 to 58.2 percent under UP TO 50% OFF, three of them new; five carry Black Friday ad text); Going Places 7 and catalogue placeholders 8 (the green card joins both).
- `post_compute.py` (7, new): six video ads' machine transcripts in Devanagari, Urdu or Japanese script (Mokobara's 24k shoot riff; DailyObjects' Loop test and its re-list, a Stack review, the artist film, the cat-shrine gift scene) were printed in the appendix as scripts on the 10 and 11 Dec pages. They now come from each breakdown's timed Roman reading, as the Stable Money vs Wint Wealth and Cult.fit vs Fitelo rebuilds do; two character names captioned in the gift scene join the [name] list.
- `check_figures.py`: 127 checks, adding the Holiday cut table for the 7 new cards, their site match, the over-50 list, and a scan of the built page for template tokens, dashes, names, non-Latin script and banned words outside the brands' own text.


## 11 Dec 2026: Atomberg vs Qubo on 106 against 72
No shared tool change (compute.py, build.py and template.html untouched, so the other pairs need no rebuild). Pair-local only:
- Sample: Qubo grows from 60 to 72 with 12 ads from its video view sorted by impressions, highest first (read 11 Dec; it showed 30 of about 70, 18 already held): three new videos (c40 Pro 2K install, c41 SD card prices and bundles, c42 4G dashcam service-centre film) and nine ads on written-up videos (five heater ads of 11 Dec, two road clips, a Q450 skit ad, a smoke-demo ad to the Q450 page). The crawler records the view as `sample_views.video`, the key of the 20 Nov default-order video view, and marks only ads that had no video rank, so of the 18 already held only 3 carry the new rank; the sample rule says so. Qubo's Library total is now about 110.
- products: counts match Qubo's concepts.md (purifiers 16, locks 14, heaters 14, dashcams 11, cameras 10, doorbells 5, bundles 2); the 12 new ids added to products.json by products.py, AT-c77's hand mapping kept. Site claims updated from site.md's 11 Dec reads: bundles at 27, 29 and 38% off, the 4G Live's 1920*1080 and CloudPlay, the Q400 as the 330 m3/h model, the heaters collection's "Save up to 30%".
- series: the dashcam rank line covers all 11 dashcam ads (now Qubo's second-highest series); purifier winter push 8. The heater test (14 ads, 27 versions) is now Qubo's third-highest idea by score.
- `post_compute.py` (5, new here): 16 Qubo and 47 Atomberg machine transcripts (77 ads) mixed Devanagari or Urdu script and the 60-ad page printed them as scripts; scripts and standout frame lines now come from each breakdown's timed Roman reading, with three hand fixes for cells mixing a caption and a stage direction (and a bleeped brand). Silent films gain QB-c18, QB-c25 and QB-c26 (text over clips, no voice); AT-c24's Tamil cut joins the unreadable set. Opening lines lose write-up notes in brackets ("[English caption; Hinglish line unclear]"); a guessed word becomes "word [?]".
- Plan: Qubo's second Stop or fix now rests on the 4G dashcam ad (2K said and written; the page lists 1920*1080 and sells it with CloudPlay, never named in the ad) and the SD card film ("Up to 44% off" against 27, 29 and 38% on the bundles page). Contradictions swap three older Qubo items (heater saving, doorbell 30 minutes, AI Guard free) for the 4G dashcam, the SD card film (1,200 said, ₹995 drawn) and the Q450's 330 CADR (the Q400's figure). The heater contradiction was dropped because the heaters collection now states "up to 30%".
- `check_figures.py`: 132 checks on 72 ads, adding the new Qubo facts against the ads and site.md, the heater ranks in the impressions view and a scan for non-Latin script.

## 11 Dec 2026: Cult.fit vs Fitelo on 138 Fitelo ads (second pass)
No shared tool change (compute.py, build.py and template.html untouched, so the other pairs need no rebuild). Pair-local only:
- Sample: Fitelo grows from 118 to 138 with a keyword search for "the" in the default order (11 Dec; 23 ads, 20 new: 15 on 10 new videos and 1 new image, 5 on older videos; started 14 Oct to 11 Dec), recorded as `sample_views.keyword` like the "your" search, so `fix_meta.py`'s first-30 line is unchanged. The sample rule and the method lines say 80 of 138 come from the three newest views.
- `fix_products.py` (new, run after products.py): two customer videos tag "cashback; plans from ₹1800 a month" and the rules match the plan price first; concepts.md puts both under cashback, so the script moves them and asserts Fitelo's seven product counts against concepts.md (scale 36, Body Map 28, cashback or prize 30, ₹60 or ₹1800 20, no offer 12, 30% off 7, money back 5).
- series: the scale set becomes "Smart scale at ₹949, ₹960 or ₹999" (36); customer stories 25 (now Fitelo's second-highest series, above Body Map at 28 ads), cheques 22, ₹60 card 10, dietitian 4, money back 5 (a customer's voice joins the skit and voiceover), New Year card 6; new: scale "version 2.0" (2), customer story with cheque photo and staff call (4), one Body Map text on three creatives (3).
- `make_redacted.py`: four more stills blurred (33 in all): c89's lower-third, the payees on c90's and c93's cheques with c90's lower-third, and the name on the coat and desk plate in c91's doctor film.
- `post_compute.py` (5): reading cells that are notes ("[unclear; ...]") are skipped, a closing bracket left by a note is dropped, a faint line with three or more [?] (or under three words with one) is dropped instead of printed ("Aur baa[?] ... bhi [?]; [?] function mein [?]"), "[Name]" is kept as [name], and FT-c86's half-heard opener is replaced by its captions. Four new names join the [name] list.
- `check_figures.py`: 121 checks on 138 ads, including the December scale price split (₹949 on 20, ₹999 on 7, ₹960 on 1), the recomputed series ranking, the new results and money-back lines, and that every blurred still (and no original) is embedded in the page, matched by rendering the originals at the builder's widths.

## 11 Dec 2026: Cult.fit vs Fitelo on 149 Fitelo ads (third pass)
No shared tool change (compute.py, build.py and template.html untouched, so the other pairs need no rebuild). Pair-local only:
- Sample: Fitelo grows from 138 to 149 with a keyword search for "and" in the default order (late 11 Dec UTC; 30 of about 72, 11 new, all video: 8 ads on 8 new videos, 3 on older videos, started 19 Oct to 9 Dec), recorded as `sample_views.keyword`; 91 of 149 now come from the four newest views. Cult.fit's all-ads view in the relevance order was tried on 11 Dec and came back empty; the sample rule says so.
- products: `fix_products.py` also moves FT-c103 (a refund and 10X cheque story with a ₹1800 card) to cashback; counts match concepts.md (scale 36, cashback or prize 34, Body Map 30, ₹60 or ₹1800 24, no offer 13, 30% off 7, money back 5).
- series: Body Map 30 (a 62-second white-coat video, a costume skit), customer stories 26 and cheques 23 (a self-described doctor's body-fat story), ₹60 card 12, dietitian 5, New Year card 7, Body Map text on five creatives; new: narrator story over photos, 25 days (2) and presenter, customer, pointing man (4). The ranking moved again: Body Map (34.9) is back above the cheques (34.3).
- `face_note.py`: FT-c96's "celebrity_named" face tag comes from a name in the ad text; set to presenter.
- `make_redacted.py`: 35 stills (two added: the payee handwritten on FT-c103's cheque and mirrored lettering on FT-c98's coat that may be a name). `post_compute.py`: three first names in ad texts and the cheque's payee join the [name] list; reading cells "No speech detected" are skipped; "[unclear]" inside a line becomes "..." instead of a stray full stop; a space left before a comma or full stop by a dropped note is closed up.
- The map note said Fitelo had 46 image ads (it has 47); fixed.
- Fitelo's "Refund policy" link redirects to its terms page ("No Refunds", 40% non-refundable fee), added to site.md; the money-back contradiction and a Stop or fix now quote it.
- `check_figures.py`: 147 checks on 149 ads, adding the 25-day results against the small print, the refund and 10X cheque ad, the 100% cashback voice over ad text with no offer, the 62-second Body Map video, the costume skit, one product key per idea, empty silent-film transcripts and no reading notes on the page.

## 12 Dec 2026: GIVA vs CaratLane on 130 against 32
No shared tool change (compute.py, build.py and template.html untouched, so the other pairs need no rebuild). Pair-local only:
- Sample: GIVA grows from 114 to 130 (its 115th ad from the image view sorted by most impressions, 10 from the image-and-meme view sorted lowest first, and 5 Heer image cards from a keyword search, read 12 Dec India time); CaratLane from 31 to 32 (a Dhruva catalogue ad from its all-ads view sorted lowest first, the first time that view returned ads). All ads are written up, so `build.sh` reads the brand folders directly (`written_up.py` kept, unused). GIVA's all-ads view sorted by most impressions returned 30 ads already held and the crawler recorded no ranks for them; the sample rule says so. CaratLane's lowest-first all-ads ranks are not used as a first-30 line (`post_compute.py` sets its `top30_all` to none).
- products: Heer 7 (c88 to c92 added), price drop 17, silver 82; CaratLane's 50% making 23 (c28). series: NEW15 is built from the ad texts plus the 6 card-only ads (55 of 130, 37 ideas); price drop 14 (now GIVA's second-highest series); new: "Heer, 0 making charges" (7).
- `post_compute.py` (7, new here): scripts and standout frame lines from each breakdown's timed Roman reading; three GIVA machine transcripts mixed Devanagari, Cyrillic, Greek, Japanese and Chinese script and the rest heard GIVA as "Jeeva". Lines with two or more [?] are dropped; "[name?]" shows as [name]. Silent films now cover GV-c22, c57, c61, c78, c79 and CaratLane's 7 (whose readings are on-screen text, not speech). "{{product.brand}}" in six ad text panels shows as "[unfilled brand field]"; a first name inside a campaign tag shows as [name].
- Sites re-read 12 Dec: GIVA's Heer page (0% making beside 6% to 30% off a struck price; "hallmarked" gold, not "BIS Hallmark"; no buyback); CaratLane's offer and Dhruva pages now say "Flat 100% off on Making Charges" (12 to 27 Dec) while 23 ads say 50%. The CaratLane plan's Stop or fix and scripts say "[offer on the page]" instead of a fixed 50%.
- `check_figures.py`: 89 checks on 130 against 32, including the new Heer and 100% facts, a page scan for "{{", names, non-Latin script, dashes and banned words, and blank scripts on all 22 silent video ads.

## 11 Dec 2026: Mokobara vs DailyObjects on 75 against 83
No shared tool change (compute.py, build.py and template.html untouched, so the other pairs need no rebuild). Pair-local only:
- Sample: DailyObjects grows from 67 to 83: its all-ads view sorted by impressions, high to low, returned ads for the first time late on 11 Dec (UTC; 29 of about 70, 15 new videos started 21 Aug to 7 Dec, c65 to c79), and its meme view in default order a re-run of the Loft carousel. The crawler records the impressions ranks as `sample_views.all` (1 to 29, every ad ranked), the key Mokobara's 22 Nov default view uses, so build.py's "First 30 in the Library's default order" line would have mixed two orders; `fix_page.py` rewrites both readers' lines to name each brand's view and date (DailyObjects 24 video, 5 image, one of them the dynamic-creative ad). The sample rule recounts every empty view from crawl-state's log. The impressions view ranks two bag image ads first (a navy briefcase catalogue card and the Idyll Tote image), both with no price.
- products: `product_rules.json` gains `tech_organiser` ("vault", "tech organiser") and "fanny" under bags; counts match concepts.md (phone cases 20, bags 17, artist cases 13, Loop page 10, Node 7, organisers 5, gifting 4, watch bands 3, Loft 3, Vault 1). products.json site claims add the 11 Dec Ellipse, Link Steel, Orbit Fanny, Idyll, Loft and Vault prices.
- series: Node 7 (four new films, four lines), Apple Watch bands 3, Loft 3 (new); Stack 10 and iPhone 18 set 10 by landing page; the Pivot note now says oldest bag videos.
- `post_compute.py`: silent films gain the 8 new silent videos (40 of 74; two carry a sung track, one a single word in Chinese script); the six new English videos with a voice and the Hinglish Link Steel film take their breakdown's reading (13 in all), the Link Steel script opens with a note that its [?] half is doubtful and its opening line keeps its [?]; the Node creator's captioned name and its mishearing join the [name] list; (8, new) the still of DO-c70 points at a blurred copy made by `make_redacted.py` (new, one still).
- Site: the Idyll list and the Taiga page re-read at build time, prices unchanged (site.md).
- `check_figures.py`: 149 checks on 75 against 83, adding every fact the brief handed down (11 of 15 creator-style, Node 7 with four lines, 8 silent, 5 unnamed on screen, no DailyObjects price, c22 without a creative), the impressions-view ranks, the nine unnamed bag ads, the Loft contradiction, the doubtful Hinglish reading, and a render check that the c70 original is embedded at no builder width.

## 12 Dec 2026: Atomberg vs Qubo on 106 against 90
No shared tool change (compute.py, build.py and template.html untouched, so the other pairs need no rebuild). Pair-local only:
- Sample: Qubo grows from 72 to 90 with 18 image ads from its image-and-meme view in the relevancy order (read 12 Dec; 30 of about 36, 12 already held): all one Rewards Days Sale template (11 to 14 Dec, a free gift with every order), started 11 Dec, c43 to c57. The crawler records them as `sample_views.meme` 1 to 18, the key and ranks of the 11 Dec view sorted by impressions; `make_persp.py` `meme()` and `check_figures.py` leave the 18 out of the impressions ranks. Snapshot 12 Dec; the sample rule, first_view.py's method lines and the header say which ads came from which view.
- products: `product_rules.json` gains `sale_all_lines` ("four product lines", first) for the all-lines card c43; counts match Qubo's concepts.md (purifiers 21, locks 19, dashcams 17, heaters 14, cameras 10, doorbells 6, bundles 2, all-lines card 1); AT-c77's hand mapping kept. Site claims add the 12 Dec lock, purifier and dashcam prices and the store header "Free Gift with Every Order* above Rs 6,000" (site.md re-read of the eleven landing pages at build time).
- series: new "Rewards Days Sale, Winter Edition (11 to 14 Dec)" (18 ads, 15 ideas), now Qubo's second-highest series (26.0) between the lock catalogue cards (32.2) and the dashcam rank line (18.1), whose note now says all 11 dashcam videos.
- Plan: Atomberg's third Start answers the sale with a dated SL 1 offer card (basis the sale series); Qubo's second Stop or fix is the sale's gift terms (all 18 say every order, the site says above Rs 6,000; which gift varies; no price on any), and the 4G dashcam and SD card items merge into one contradiction. Lock counts move from 14 to 19, image from 18 to 36, the Qubo now window to 47 from 16 Nov.
- `check_figures.py`: 148 checks on 106 against 90, adding the sale card facts (5 single cards name no gift, 10 name a charger or power bank, 3 carousels say either; no price, percentage or floor in text or image words), the 12 Dec landing-page prices in site.md, every perspectives id against comparison.json, and a scan of the built page for template tokens, Indic script and names.

## 12 Dec 2026: Cult.fit vs Fitelo on 166 Fitelo ads (fourth pass)
No shared tool change (compute.py, build.py and template.html untouched, so the other pairs need no rebuild). Pair-local only:
- Sample: Fitelo grows from 149 to 166 with two searches for "and" among its video ads on 12 Dec (UTC): the default order gave 30 of about 70 with 1 new (a third ad on an older video), the relevance order 30 of about 70 with 16 new (11 ads on 11 new videos, c104 to c114, and 5 more on older videos; started 9 to 11 Dec). All 17 are recorded as `sample_views.keyword`; 108 of 166 now come from the six newest views. Cult.fit's crawl-state now reports about 1,356 live ads (the all-ads view sorted by fewest impressions, which returned none); with the video view in the relevance order, three tries since 11 Dec came back empty. The sample rule, the header (`--sample-short`), `fix_meta.py`'s snapshot note, the map note and both now lines say Cult.fit's 60 are about 4% of that count. Snapshot 12 Dec.
- products: `fix_products.py` also moves c104, c105 and c110 (a spoken "win up to 5 lakh" with a ₹60 card) to cashback; counts match concepts.md (cashback or prize 44, scale 37, Body Map 30, ₹60 or ₹1800 27, no offer 14, 30% off 7, money back 7).
- series: customer stories 32 (three prize-card stories and three more ads on older videos) now score above the scale (44.8 against 43.3), cheques 28 above Body Map; scale 37, version 2.0 3 (the ₹960 "80% off" video), ₹60 card 16, money back 7 (a presenter with cash, a third ad on the customer video), cheque photo and call 5; new: "Grey-haired man asks, a customer answers" (5) and "I never trusted the ads" opener (2). Fitelo's Focus moved from the scale openers to story openers (the scale test is now a Start item, with the scale series as its basis).
- `make_redacted.py`: 38 stills (three added: lower-thirds naming the Mumbai and Guntur customers, and a caption naming a public figure beside the ₹960 scale presenter). `post_compute.py`: two first names in ad texts, a surname and the two public figures named in the ₹960 video (with the machine's misspellings) join the [name] list; "[celebrity name]" in a reading shows as [name]; (6, new) 101 scripts holding [?] open with "(Doubtful reading: [?] marks a word that could not be made out.)" and the method says what [?] means.
- Sites re-read 12 Dec: Cult.fit's 24-month ELITE prices unchanged in all 36 pack pages; PRO and TRANSFORM PLUS offers changed (no ad names either). Fitelo's home page and terms unchanged ("No Refunds", no guarantee of results, 40% fee); its scale store, where the ₹960 ad lands, was refused by the proxy, so the ₹960 price was not checked (said on the page).
- `check_figures.py`: 179 checks on 166 ads, adding the 17 new ads and their views, the Cult.fit Library count, the series ranking, ₹960 against 80% and 72%, the money-back ad with no terms against the terms, the three cashback figures in one video, the Mumbai man's two totals (both doubtful readings), the distrust openers, the ₹60 and ₹1800 cards on 6 of 11 new videos, the doubtful-reading label, and a page scan for the sample limit and for zero catalogue placeholders.

## 12 Dec 2026: Stable Money vs Wint Wealth on 63 against 60

No shared tool change (compute.py, build.py and template.html untouched, so no other pair needs a rebuild). Wint Wealth grew from 30 to 60 ads: 30 videos from its video-only view in relevancy order (read 12 Dec), all started 9 to 11 Dec, 29 on seven new ideas (WW-c23 to c29) and one on the sofa-couple film. Pair-local changes:
- `sample_rule.txt`: four read days, both relevancy views, every empty view since 19 Nov, and about 15% of each brand's live ads (also in the header through `--sample-short`). `build.sh`: snapshot 12 Dec.
- `product_rules.json`: the 6-ad director skit names no product; bonds are Wint Wealth's only product, so it counts under bonds (said in the product note).
- `make_series.py`: Wint Wealth's series recounted (second income 20 ads in 7 ideas, now its highest-scoring series; "only 10%" 18; sell any time 18) plus two new: the Rs 10,000 script in two presenters (10) and the outdoor selfie with two openers (7).
- `post_compute.py`: reading cells that are notes become "[speech not recovered]" and a first-pass read-out disclaimer becomes the bracketed note; scripts, opening lines and frame lines holding [?] are labelled doubtful (93 scripts); the 11 new videos have no metrics.json, so they are left out of every timing figure and the method and pacing notes say 13 of 24 Wint Wealth videos are measured; method lines for three read dates.
- `fix_page.py`: wording for three read dates and both relevancy views, the pacing note on unmeasured videos; the "India's top FD rates" site label is gone (the 12 Dec site says "highest").
- Plan: Wint Wealth's Focus moves from "a second presenter for the Rs 10,000 script" (done on 9 Dec) to a third take with one bond on screen and the money-back line said with its risk; its second Stop puts the buyer rule beside the "Sell Anytime" button on 23 December ads. Contradictions added: Sell Anytime and No lock-in against the buyer print, money back against "not guaranteed" in one frame, secured against not risk-free, Rs 10,000 in 22 video ads against Rs 1,000 on the site. Stable Money's plan keeps its Focus; counts about Wint Wealth move to 60.
- Sites re-read 12 Dec: Stable Money's home page now "Earn Up to 8.70%" and "India's highest FD rates"; RD, card and bonds pages unchanged. Wint Wealth's 12 Dec read (in its site.md) still says "Start with just ₹1,000" and "Sell anytime" with the buyer line.
- `check_figures.py`: 247 checks on 63 against 60, adding the identical stills of the four twin ideas, the 23 end cards and 15 No lock-in texts, the secured and not risk-free lines, the banner frame, the 22 Rs 10,000 voices, the shared script lines, the 13 of 24 measured videos and the doubtful labels.

## 12 Dec 2026: Mokobara vs DailyObjects on 79 against 83
No shared tool change (compute.py, build.py and template.html untouched, so the other pairs need no rebuild). Pair-local only:
- Sample: Mokobara grows from 75 to 79 with a keyword search for "tech" in the Library's default order (12 Dec UTC; 7 ads, 4 new): the Jeanius launch cards c43 (Transit Z backpack) and c44 (Easy Going Tote), two ads on each of two files, started 11 Dec, recorded as `sample_views.keyword` 4 to 7, so post_compute.py's first-30 line is unchanged. The sample rule now counts six empty keyword searches before it (it said two) and six more ads than the header's about 73; the header (`--sample-short`), the snapshot (12 Dec) and fix_page.py's method and now lines say which ads came from the keyword view (Mokobara 35 of 79 in the default order).
- products: no rule change; counts match Mokobara's concepts.md (bags 40, wallets 16, luggage 16, accessories 4, sale 3). The bags site claim adds the 12 Dec Jeanius prices and material lines.
- series: new "Jeanius denim launch cards" (4 ads, 2 ideas, score 5.0, fourth in bags); the series ranking above it is unchanged (Holiday 27.8, catalogue placeholders 16.2).
- Plan and text: Mokobara's priced bag ads 16 of 40 (was 12 of 36) in both verdicts; 44 of 79 priced, 43 of 79 name a sale, 65 of 79 in the now window, 46 image ads, 39 images and 94 versions. A contradiction on the Jeanius headline (the Transit Z named over two tote cards) and its "denim" text against the pages' nylon and vegan leather replaces the receipts item; two compliance lines added. The 36% and 42% cuts match the site and name no sale (comparable rows).
- Sites re-read 12 Dec: both Jeanius pages, the Easy Going Tote in other colours, Astrid and Belle (unchanged) and the home banner (still Holiday Sale, up to 50%), appended to site.md.
- `check_figures.py`: 162 checks, adding the Jeanius dates, view ranks, files, prices on the image and the site, cuts, shared headline, denim against nylon and vegan leather, no sale name, the 43 sale-naming ads, and the priced-idea list (now with c43 and c44).

## 12 Dec 2026: Atomberg vs Qubo on 114 against 90
No shared tool change (compute.py, build.py and template.html untouched, so no other pair needs a rebuild). Atomberg grew from 106 to 114 ads (write-up 7dac118) through a keyword search for "you" in the default order (read 12 Dec; 23 shown, 15 already held), recorded as `sample_views.keyword`, so `first_view.py`'s first-30 line is unchanged. Pair-local changes:
- `sample_rule.txt` and the header: five read days, the keyword view, and every empty Atomberg view recounted from crawl-state's log (image-only in relevancy and both impressions orders 3 tries each, video lowest first 2, image-and-meme default 1 and relevancy 3), so about 194 unseen. `first_view.py`: method lines for the keyword ads.
- products: counts match concepts.md (Zenova 32 with the two Zenova Fresh juice cards, Intellon 32, Velza 7, exhaust 3); products.py redrafted AT-c77 to exhaust fan and the hand mapping to ceiling fan was restored. Site claims add the 12 Dec Studio exhaust page (6.8W, "Low Noise", ₹1,799 to ₹1,899) and the Zenova Fresh at ₹6,999.
- series: Velza set 7 (a second ad on the gift video started 12 Nov, a month before the 7 Dec start the earlier build used), No AMC cards 9 (a third statue card); new: exhaust fan voiceover films (2) and Zenova Fresh juice cards (2). Ranking unchanged at the top (saving line, AMC cards, technician films).
- `post_compute.py` (6, new here): scripts, opening lines and standout frame lines holding [?] are labelled doubtful (108 scripts), ported from the Stable Money and Cult.fit rebuilds; placeholder count 32.
- Plan: counts about Atomberg move to 114, 75 video, 39 image, 79 ideas, the now window to 55 from 12 Nov; "7 of your 10 longest-running" became "8 of your 11 ads live 183 days or more" (a three-way tie at 183 days). Contradictions fold in the exhaust film (black fan, grey end card; "super silent" against the page's "Low Noise"); the fan card moves into the fan savings item. The price row adds the Zenova Fresh and Studio site prices, which no ad states.
- `check_figures.py`: 169 checks, adding the 8 new ads, their view, the tier list level with the Nani review at 4 ads, the Velza dates, the exhaust film and juice card facts against site.md, no price in any Atomberg ad, doubtful labels, and page scans for old counts and dashes.

## 12 Dec 2026: Stable Money vs Wint Wealth on 92 against 60
No shared tool change (compute.py, build.py and template.html untouched, so no other pair needs a rebuild). Stable Money grew from 63 to 92 ads (write-up 3230b3f): 29 image ads (24 pictures, 19 new ideas SM-c42 to c60 and three more ads on c22 and c24) from its image-and-meme view in the Library's default order (read 12 Dec; 30 shown of about 65, one already held), recorded as `sample_views.meme`, so post_compute.py's first-30 line is unchanged. None sells bonds, so the bonds map is unchanged. Pair-local changes:
- `sample_rule.txt` and the header (`--sample-short`, shortened so that Stop or fix still begins on both readers' 390 x 700 first screens): the third Stable Money order, about 22% of its live ads, six empty Stable Money views since 11 Dec (one more than the 63-ad rule, image ads by lowest impressions) and two more empty Wint Wealth views (video by lowest impressions, image in default order); "its 3 image ads" became "all image ads".
- products: counts match concepts.md (card 33, FDs 25, RD 23, bonds 11); the 29 ids added by products.py, no rule change. Site claims: the card page's benefits picture (8 lounge visits, ₹4,000 off a visa with no partner named, 0 forex), the RD page's "Coming soon" beside Shivalik's 8.50%, no standard and senior split on the home page.
- series: RD as the SIP of FDs 16 (the "RD. The SIP your FD wished for" picture, 3 ads, joins it; still Stable Money's highest-scoring series), new: gold and wallet look for FDs (5) and card set against other cards (6).
- `make_redacted.py` (new): three card pictures print a sample cardholder name beside a woman's face; blurred copies in `redacted/`, used by post_compute.py (4). `post_compute.py` (3) now blanks 25 catalogue fields; (9, new) the two Papa ads whose ad text is in Devanagari are shown in Roman letters, marked as the ad's own words, and comparison.json must hold no Devanagari or Urdu script; method lines for the third read.
- `fix_page.py`: the now, launch and method lines name the default-order image view; a third quoted label, "Top FD rates in India".
- Plan: Stable Money keeps its Focus; its first Start now says it runs 32 image ads, none for bonds; its first Stop or fix covers 24 of 92 ads (15 films and 9 image ads in 8 pictures) whose small print calls the 8.50% a Senior Citizen rate, led by the "Top FD rates in India" picture beside "Standard 8.00%". Contradictions add the card claims ("The only free credit card", "100% approval" on 12 of 33 card ads, "No CIBIL check needed" in 4 texts, 10 against 8 lounge visits), the DICGC "per depositor" pictures and the RD 8.50% the site lists as "Coming soon". The card is named as Stable Money's largest product (33 of 92) and as one Wint Wealth does not sell; it is not compared. Wint Wealth's plan is unchanged apart from Stable Money's counts.
- Sites re-read at build time (12 Dec): Stable Money's home (8.70%, "India's highest FD rates"), RD, card (with its benefits picture) and bonds pages; Wint Wealth's home page, unchanged.
- `check_figures.py`: 297 checks, adding the meme view, the 29 ads' dates, products and pictures, the Senior Citizen pictures, the "Top FD rates" picture, every card claim against the pictures, texts and site.md, the series ranking, the transliterated ad text, the blurred copies (rendered at the builder's widths) and a scan of the built page for template tokens, non-Latin script, dashes, names and stale 63-ad counts.

## 12 Dec 2026: Cult.fit vs Fitelo on 90 Cult.fit ads
No shared tool change (compute.py, build.py and template.html untouched, so no other pair needs a rebuild). Cult.fit grew from 60 to 90 ads (write-up 25fb82b: 31 ads written up, the 30 new ones and 1891868971786839 from its ad text only; 18 ideas): its image-only view in the relevance order on 12 Dec gave the first 30 of about 121, all new and all video, started 8 to 12 Dec, recorded under the same `sample_views.image` key as the 19 Nov default-order image view (ranks 1 to 30 twice; no first-30 line uses them). Pair-local changes:
- `sample_rule.txt`, the header (`--sample-short`) and `fix_meta.py`: Cult.fit's three pull dates, the relevance-ordered view, four empty tries since 11 Dec (one more than the 60-ad rule: video-only sorted by fewest impressions), and 90 of about 1,356 live ads, about 7% (was 60, about 4%); snapshot, days and order notes for both brands' 12 Dec pulls.
- products: `product_rules.json` gains `centre_launch` (the Viman Nagar tour; its text says "elite trainers", so the rule comes first) and `cultpass_pro`; counts match concepts.md (ELITE 55, no pass named 10, PLAY 21, PRO 2, centre launch 1, not seen 1). `cities` adds the ten December centres. Site claims: the ₹860 rise on every 24-month ELITE pack read, the Chennai and Mumbai packs, the PRO offer, PLAY and PRO prices and the new centres as unreadable.
- series: Power Up Sale, one card per pass (25 ads; now Cult.fit's highest-scoring series, 44.6, above the many-formats films, 34.9), a fitness-spot headline over a centre name (9), Request A Callback over a price card (9); the break-up gag grows to 8 with its square cut. The ad headline "... Top Fitness Spot!" is described, not quoted, in notes and plan text so the lint's "top" rule holds.
- `post_compute.py`: the 13 silent December videos (CF-c13 to c18) join the silent set; their breakdown readings are on-screen text and stay blank (26 silent assets in all).
- `fix_page.py` (new for this pair): the pacing note says the 14 December videos could not be fetched, so their cuts, tempo and music are not measured, and one September video was never captured: Cult.fit's timing figures cover 22 of its 37 videos.
- Plan: Cult.fit keeps its Focus and Starts (counts to 90); its Stop or fix items become the December card's ₹1,099 to ₹1,727 by city (Bengaluru, Chennai and Mumbai equal the 24-month packs divided by 24; Thane's ₹1,233* matches no pack read) and "lowest-ever prices" on four ads while the packs rose ₹860. "Film the centre each ad names" stays as a contradiction. Contradictions add the same-card prices, the site match, the lowest claims and four sales under five names; the free-trial item was dropped to stay at five. Fitelo's plan is unchanged apart from Cult.fit's counts.
- New Cult.fit stills: every still of the 14 December videos was gridded; none prints a name beside a face (the square gag cut shows a shop sign), so the blurred set stays at 38, all Fitelo.
- `check_figures.py`: 222 checks, adding the 30 new ads against 5306cfb, the view and empty tries, ideas and series counts, the c13 price split, the pack arithmetic and the ₹860 rise in site.md, the lowest claims, the PRO prices, the lead-form and priced counts, language, now window, launches, unmeasured videos and the 7% sample limit on the first screen.

## 12 Dec 2026: SSB vs Mesa on 60 against 249
No shared tool change (compute.py, build.py and template.html untouched, so no other pair needs a rebuild). SSB grew from 30 to 60 ads (write-up 05477f8: 30 ads started 5 to 10 Dec from its video-only view in the relevance order, read 12 Dec; 22 ideas on 28 videos). Mesa is unchanged (249, read 18 and 19 Nov). Pair-local changes, porting the fixes the other rebuilds found:
- `sample_rule.txt`, the header (`--sample-short`) and post_compute's method lines: two SSB read days and Library orders, the three empty all-ads views of 11 and 12 Dec, and that SSB's November ads stop their days live at 20 Nov. Snapshot 12 Dec.
- `fix_products.py` (new): SSB's four info-session films (c18 to c21) set to `info_session` (56 PGP, 4 sessions, as concepts.md has it); Mesa's untagged image placed by landing page; site claims from the 12 Dec reads, including Mesa's PGP page now giving no seat count (175 on 19 Nov) and "Round 1 closes 20 Dec".
- `make_series.py`: SSB series recounted for 60 ads (MBA openers 17, same footage 20, named companies 18, 50 lakh 15 by a search of the readings, closing line 11, early bird 8) plus three new: Hinglish films (9), recruitment calls built on 100 (8), info-session promotions (4).
- `post_compute.py` (new for this pair): recent ads by days live on the read day; scripts and standout frame lines from the breakdowns' timed readings (27 SSB videos; the machine heard "50 lakh copies"), note rows dropped or bracketed, the silent caption film (2680567339104781) blank with no words a minute, the hand-built Hinglish script (1469731695268560) labelled as such, doubtful readings labelled; names in Mesa ad texts and transcripts as [name]; seven "celebrity_named" face tags shown as presenter.
- `make_redacted.py` (new): 29 blurred stills that printed a name beside a face (SSB's timeline-film name pill, its funding-clip name card, a caption naming a quoted man; Mesa's two lower-thirds, a frame's name labels and 15 image ads naming graduates, a co-founder or a guest). The 22 Nov page blurred none of them.
- `fix_page.py` (new): Mesa's "{{site_source_name}}" tracking field, if printed, shows as [source].
- Plan: the old SSB verdict ("Mesa puts a person to camera in 34 of 67; you 7 of 30") is gone: SSB now runs 21 of 56 and the row is Even. SSB's gap is image ads (Mesa 26 of 93), its edge the Hinglish films (9 of 56). The Focus stays on sourced outcomes but now says SSB states a hike in 8 of 56 as 3.2x or 320%; a new Stop or fix covers the 1 November date (8 ads), 100 seats against 150, the unsourced 4% and 320%. A sixth SSB script dates the info sessions. Mesa's Focus drops the 175 seats the site no longer states.
- `check_figures.py` (new): 84 checks, including every figure the brief handed down (3.2x in 8, 320% in 3, 4% in 6, 100 in 8, 1 November on 8, entrance test, "this Thursday" in 3 ads, not 4), the site lines, the series and product counts, perspectives ids, and page scans for template tokens, names, dashes, non-Latin script, stale 30-ad counts and unblurred stills.

## 12 Dec 2026 (evening): Atomberg vs Qubo on 128 against 90
No shared tool change (compute.py, build.py and template.html untouched, so no other pair needs a rebuild). Atomberg grew from 114 to 128 ads (write-up 2561994): a keyword search for "your" among video ads in the default order (read 12 Dec; 30 shown of about 149, 16 already held) gave 12 new videos in 11 ideas (AT-c80 to c90) and a second ad on a technician film (AT-c11), started 2 Jun to 1 Dec, recorded as `sample_views.keyword`, so `first_view.py`'s first-30 line is unchanged. Qubo is unchanged (90). Pair-local changes:
- `sample_rule.txt`, the header and `first_view.py`'s method lines: the "your" video search, the empty "your" search among all ads, 22 keyword-search ads read 12 Dec, about 180 Atomberg ads unseen.
- products: AT-c77's hand mapping restored again after products.py; counts match concepts.md (Intellon 37, Zenova 35 with the Flex blender video, ceiling 11, pedestal 11, lock 5). Site claims add the evening reads of 12 Dec: Zenova Flex ₹7,399, Aris Contour ₹7,099 (under 50 dB), Renesa Prime ₹3,949 with remote, the pedestal fan ₹3,799 in both colours with no 2x inverter line, the Intellon ₹18,999 (₹17,999 on 8 Dec) and its FAQ's 300 TDS split.
- series: saving line 15 (the three monsoon pedestal films), technician films 6, regional demo set 6 (a Malayalam film), ₹1,500 ceiling fans 5; new: the monsoon skit cut two ways (2) and one filter cutaway across three Intellon videos (4). The top three series are unchanged.
- `post_compute.py`: AT-c88 and AT-c90 (speech lost) show "(No script: the speech could not be read.)" and open on their headline (their tags had no opening line, so compute.py fell back to machine text); AT-c82 and AT-c86 are scripted from burned-in English captions and AT-c83 in part, each labelled; all of these (and the older AT-c24 cuts) are left out of the words a minute medians; "[name]" is no longer turned into "name [?]"; 13 opening lines take their reading's [?] and the doubtful label; the channel handle in AT-c90's tag field joins the [name] list.
- `make_redacted.py` (new for this pair): AT-c90's still with the watermark handle beside a man's face blurred; `post_compute.py` points the ad at it.
- Plan: AT-c85, a second lock film, made "your only lock film", "no lock ad is a sketch" and "no lock ad has a character" false and moved the lock map's Scene or story row to Even (3 against 3). Atomberg's verdict edge is now its 3 Hinglish lock films; its second Stop or fix asks for one Intellon warranty wording (two cards and three films say it four ways); its sixth script adds a Malayalam cut. Atomberg's second standout is now the Chabi lock film (frame by frame) instead of the lock card. Contradictions: lock ways (four, three, six), Intellon upkeep and warranty wordings, the unspoken 300 TDS card against "TDS alone does not decide", the Zenova Flex under mixer-grinder text, and fans (₹3629 on a phone against ₹3,799, a white fan with a black end card, the exhaust film). Qubo's plan is unchanged apart from Atomberg's counts.
- `check_figures.py`: 200 checks, adding the 14 ads, their view, ideas, products, languages and dates, the no-script and caption labels, the monsoon cuts and ₹3629, the Flex, white fan, 300 TDS card, warranty wordings and site prices against site.md, the new series, the Chabi film, the Even row, the blurred still and page scans for the handle and machine text.
- Scored 47 of 48 (line 13 at 1: no hand tag check).

## 13 Dec 2026: Stable Money vs Wint Wealth on 100 against 60
No shared tool change (compute.py, build.py and template.html untouched, so no other pair needs a rebuild). Stable Money grew from 92 to 100 ads (write-up cee56ba): 8 videos (SM-c61 to c68; 6 FD, 2 RD; started 13 Oct to 27 Nov) from its all-ads view sorted by lowest impressions, fewest first (read 13 Dec; 30 shown, 22 already held; the same view returned none on 11 Dec). The crawler recorded it under `sample_views.all` again (and gave 3 earlier image ads an `all` rank), so post_compute.py's first-30 line stays on the ads read 20 Nov. Wint Wealth is unchanged (60). None of the new films sells bonds, so the bonds map is unchanged. Pair-local changes:
- `sample_rule.txt` and the header: five read days, the lowest-impressions view and that it lists the ads Stable Money shows least, four more empty Stable Money views on 12 Dec (image-and-meme by relevancy, highest and lowest impressions; all ads in default order) and five more empty Wint Wealth views (image by relevancy and lowest impressions, image-and-meme in default order and by relevancy on 12 Dec, by highest impressions on 13 Dec); 100 of about 418, about 24%.
- products: counts match concepts.md (card 33, FDs 31, RD 25, bonds 11), the 8 ids added by products.py; site claims re-read 13 Dec (8.70% "India's highest", Shivalik "Coming soon" four times, rate locked, no booking time or "30-40%").
- series: "Compare FD rates before you book" (SM-c20, c63, c64, c68; 4 ads, four presenters, no shared lines). The ranking is unchanged.
- `post_compute.py` (10, new): the 5 s RD card (1435550015445157) is silent: no script, no frame lines, out of the words a minute medians (the software's 246 a minute counted nothing heard); a reading cell "[unclear; ...]" (SM-c62) becomes "[speech not recovered]"; "Raj" joins the [name] list; SM-c66's four opening stills point at blurred copies; recent ads 42; method lines for the 13 Dec read.
- `make_redacted.py`: SM-c66 opens on a viewer's comment card printing a first name and town beside the presenter's face (0.5 to 3 s); the name line is blurred in four stills. Every still of the eight new films was gridded; no other prints a name beside a face (SM-c68's map label in Devanagari is inside the picture, not page text).
- `fix_page.py`: snapshot and method wording for four read dates and the lowest-impressions view; a quoted label marker for the skit's "India's Top RD Rates"; only the markers the plan uses are required.
- Plan: Stable Money keeps its verdict, Focus and Starts (counts to 100). Its first Stop or fix becomes "Say one FD rate, and who gets it": two films call 8.3% India's highest, four say 8.5%, the site 8.70%, and 30 of 100 ads (21 films, 9 image ads) carry a Senior Citizen 8.50% in the small print; it links the first 8.3% film first. The withdraw fix counts the Diwali-sale skit (seven RD films). Contradictions: a new FD-ceiling item (8.3% against 8.5% against 8.70%, "30-40% zyada return" against 42 to 70%, "Last 2 Years" over about 11 months), the skit's Shivalik 8.50% listed as "Coming soon" added to the rate labels, and the deposit-cover item folded into the bonds item to stay at five. India read: Stable Money speaks Hinglish in 66 of 68 videos (one English voice-over, one silent card); 37 ads started 13 Oct to 5 Nov and only the 3 Nov skit names the Diwali sale. Wint Wealth's plan is unchanged apart from Stable Money's counts.
- `check_figures.py`: 340 checks, adding the 13 Dec view and the empty views of both brands, the eight ids, dates and products, the voices' ceilings, the chart dates, the skit's small print and the site's "Coming soon", 30-40% against 42 to 70%, the silent card, the Diwali count, the compare series, the 30 Senior Citizen ads and the blurred comment card.
- Scored 47 of 48 (line 13 at 1: no hand tag check).

## 13 Dec 2026 (later): Cult.fit vs Fitelo on 174 against 175
No shared tool change (compute.py, build.py and template.html untouched, so no other pair needs a rebuild). Cult.fit grew from 150 to 174 ads (write-up 8579da8; the 150-ad build, 118c31b, had no section here): 24 video ads from its video-only view sorted by fewest impressions, fewest first (read 13 Dec; 30 shown of about 937; empty on 12 Dec), recorded under `sample_views.video`, the key of the 20 Nov default-order video view (no first-30 line reads it). 22 started 26 Nov and 2 on 9 Dec. 11 sit on four videos already written up (break-up gag +2, trek montage +5, workout picker +3, confession +1); 13 sit on 12 videos the write-up could not download, so they are written up from the ad record only, "video not seen" (CF-c38 to c42; c42 groups eight Delhi-region centre videos on identical ad text alone and may split once frames exist). Fitelo is unchanged (175). Pair-local changes:
- `sample_rule.txt`, the header and `fix_meta.py`: the fewest-impressions view and that its ads carry no sign of weight ("never by most impressions" in the header), two reads on 13 Dec, 174 of about 1,356 live ads, about 13%; the 12 unseen videos left out of every figure that needs frames, a script or timing.
- products: `product_rules.json` gains `centre_card` (8), `brand_video` (2) and `sports_membership` (1) ahead of the pass keys, and "cult yoga" under no pass named; counts match concepts.md (ELITE 74, no pass named 17, PLAY 34, PRO 11). Site claims for the three new keys and the ELITE line from the later 13 Dec read (packs unchanged at their 25 Nov prices; Indirapuram's centre page ₹27,890 for 24 months against ₹33,050 on the Delhi NCR pack page).
- series: the break-up gag grows to 10, many formats to 23 (53 versions), the place-first headline to 21 with the eight centre cards. That series now scores second (44.1, above Year End 42.5) only because of the eight unseen cards (without them it is the 150-ad build's 13 ads and 34 versions); the page says so wherever it is shown.
- `post_compute.py` step 8: the 13 unseen ads show no still and no script (the puller's earlier pass had left stills and a machine transcript in each folder, never looked at: one transcript is a single Chinese character), have no row, no metrics and are never a standout; their idea names say "(video not seen)", and CF-c42's name, which quoted the "Top" headline, is described.
- `fix_page.py`: pacing note 22 of 63 Cult.fit videos measured; empty still tiles say "Video not seen"; a QTOPSPOTQ marker prints the centre cards' headline as quoted ad words (class q), as Stable Money's label markers do; the lint runs on the final page.
- Plan: both keep their Focus, Starts and Stops (counts to 174: person to camera 15 of 145, scene 36 of 145, Transform in none of 174, "none of the 90 December ads seen shows a member"). Cult.fit's contradictions fold the "lowest" claims into the site item and add the eight centre cards (the ranking headline for three Noida and three Ghaziabad centres, "we'll call you" over a Download button, two 24-month prices for one region) and the free swim with no limit (into the offers item). The small-wins pair (first link with campaign tags, reach and frequency; the only Audience Network placement) is in the now read and the destination row. Two Cult.fit compliance lines added (call-back text needs a call-back form; a free offer states its limit).
- `check_figures.py`: 293 checks, adding the 24 ads against 118c31b, the view, the not-seen set (no still, script, row, metrics or standout; no still or machine text of theirs on the page; no CJK script), c42's places, text and button, the free swim and site, the utm and Audience Network pair, the pack and Indirapuram prices, the series ranking with and without c42, and the quoted headline marker.
- Scored 47 of 48 (line 13 at 1: no hand tag check).

## 13 Dec 2026 (refresh): Cult.fit vs Fitelo on 174 against 175, the 12 late videos seen
No shared tool change (compute.py, build.py and template.html untouched, so no other pair needs a rebuild). No new ads: bde57fb rewrote the write-ups of Cult.fit's 12 videos first seen on 13 Dec (13 ads) from the stills and transcripts the puller had left (captions checked, [?] for doubtful words, silent films given no machine text) and split the eight Delhi centre cards into three cuts of one presenter script and one set of gym footage (CF-c42 Noida 3, c43 Ghaziabad and Gurugram 4, c44 Faridabad 1; 44 ideas). There is still no video file, so no metrics. Pair-local changes:
- `sample_rule.txt`, `fix_page.py` and `build.sh`: the 12 videos count in rows, stills, opening lines and scripts; only their timing is left out (13 ads, 12 videos; 22 of 63 Cult.fit videos measured, unchanged). Only the September ad whose video was never captured still shows a "Video not seen" tile.
- `product_rules.json`: the rewritten tags say "Cult centre card" and "Cult group classes", so `centre_card` gains "cult centre card" and the no-pass key "cult group classes"; products.json is unchanged ad for ad. Labels drop "(video not seen)". `cities` gains the eight centres, since the frames show one film re-sent per centre.
- series: the eight centre cards are their own creative, so they leave "Fitness-spot headline" (now 13 ads: sale cards, the gag's square cut, the wordless stills) and form "Delhi centre cards, one presenter script in three cuts" (8 ads, 8 named centres, 22.57). The headline set falls from second (44.07 with the cards) to fourth (35.6) behind Power Up (59.13), Year End (42.53) and class variety (42.43). Grouped as one series on the headline alone, the cards would have held it second.
- `post_compute.py` step 8 rewritten: the 13 late ads keep their stills, rows and readings (asserted: no "Kull", no "(machine: ...)" note, no CJK); the silent pool montage (c39) and class card (c40) join the silent set, since their "readings" are on-screen text; a reading note "(machine: ...)" is stripped; the centre cards' opening lines take the reading's [?] ("same same [?]", "a little same [?]"). Rows move: person to camera 15 to 17 of 145 (the small-wins pair), scene or story 36 to 47 of 145 (12 ideas).
- Plan: both verdicts take 17 and 47 of 145; Cult.fit's Focus says none of its 92 December ads names a member (no December ad is unseen now). Contradictions: the centre cards ask three ways (call, Download, an end card "Visit the centers for Best Offer" with no figure) over one presenter script and one set of gym footage; the swim film shows only swimming and ends on "Buy now"; the Pune yoga video offers free sessions in its voice only. The member-led script notes the "VN" mark on that video's last frame; the centre tour script cites the eight cards. Compliance: one ask per centre card, and a free offer said in the voice goes on the card.
- `check_figures.py`: 312 checks, adding the late ads' rows, stills, readings and silent pair, the split series and the recomputed ranking, the three asks, one presenter script after the opening line, the swim end card, the voice-only free sessions, the VN mark and the [?] opening lines.
- Every still of the 12 videos was gridded: no name beside a face (wall posters and tee prints only); the 41 blurred Fitelo stills stay blurred.
- Scored 47 of 48 (line 13 at 1: no hand tag check).

## 13 Dec 2026 (refresh): Stable Money vs Wint Wealth on 100 against 83
No shared tool change (compute.py, build.py and template.html untouched, so no other pair needs a rebuild). Wint Wealth grew from 60 to 83 ads (write-up 8db15a7): 23 image ads (16 distinct images and 7 byte-identical repeats; WW-c30 to c40 and six more on c15, c16, c22; started 15 May and 16 Sep to 24 Oct) from its image-and-meme view sorted by lowest impressions, fewest first (read 13 Dec; 30 shown, 7 already held, all 7 from the 19 Nov all-ads view sorted by most impressions, ranks 2 to 27). Every Wint Wealth image ad is dynamic creative with 3 or 4 cards and only the first card was saved. Stable Money is unchanged (100). Pair-local changes:
- `sample_rule.txt`, the header (`--sample-short`: about 24% and 21%): the view, that its ads carry no sign of weight, that the 7 it held were ranked high by impressions (so neither order reads as weight for these image ads), the first-card limit, 34 image ads on 27 distinct first cards, no image ad after 24 Oct; 183 ads written up.
- products: counts match concepts.md (bonds 83); the bonds site claim now gives both minimums (title ₹1,000, FAQ ₹10,000).
- series (`make_series.py`): the nine-ad Monthly Interest set becomes "Image card family, one template" (all 34 image ads, 21 ideas) and "Earn Fixed Returns cards" (c31, 5) is added. The family scores first (50.57), above second income (28.47), only through the 23 new cards: without them it scores 14.47. The Sell Anytime table card (c40) stays out of the sell series, as in concepts.md; its 212 days would have lifted that series from fourth to second on one card.
- `post_compute.py` (11, new): 33 placeholder ads (9 Wint Wealth); every Wint Wealth image idea name ends "(first card only)"; method, days and order lines for the 13 Dec image view. No new card has a face or a name (all 23 gridded); none is recent.
- `fix_page.py`: the first-card note under both image map groups and the small-base note, on the three bonds image rows, the image creatives line and the image opener chart; every Wint Wealth image card in the appendix says it is the first of 3 or 4 cards; now, launch and method lines for the 13 Dec view.
- Plan: both verdicts now count 34 of 83 Wint Wealth image cards (first cards only). Wint Wealth's Focus stays on second income, now stated as its highest-scoring film series with the reason the image family's rank does not hold; Stable Money's first Start answers the 11% card template (11 of Wint Wealth's 30 ads ranked highest by impressions on 19 Nov are image cards). "The longest-running bond ad in either sample" (Papa, 200 days) and "your longest-running ad" (the creator, 193) became film claims, since the Sell Anytime table card has run 212 days. Wint Wealth's Stop or fix items count 23 Monthly cards (19 on 3-month bonds) and 24 Sell Anytime ads (23 films and the table card) with 40 No lock-in texts. Contradictions: Sell Anytime adds the table card; guarantee wording adds the stone card's dropped "not guaranteed or assured" sentence (the 22 other new cards keep it); the minimum item says the site disagrees with itself (title ₹1,000, FAQ ₹10,000; 22 films and 7 cards say ₹10,000); a bond item sets the Navi Bond at 6 months and AA- against 3 months and A on 30 of 32 Navi cards, and 11.75% on a 14-month A- Midland Bond. Image claims are set beside Stable Money's 32 image ads only where fair (27 of 34 against 14 of 32 lead on a rate; each keeps the condition in small print: one named bond, or a Senior Citizen rate on 9), never rate against rate.
- `check_figures.py`: 373 checks, adding the view and its 7 held ads, ids, dates, DCO cards, 27 distinct first cards, the foot lines, the table card, 11.75%, the stone card, the 23 Monthly cards, 7 Rs 10,000 cards, the FAQ against the title, the family's rank with and without the 23, Stable Money's 14 rate cards, and a page scan for 83-ad counts and the first-card caveat.
- Scored 47 of 48 (line 13 at 1: no hand tag check).

## 13 Dec 2026 (refresh): Stable Money vs Wint Wealth on 100 against 94
No shared tool change (compute.py, build.py and template.html untouched, so no other pair needs a rebuild). Wint Wealth grew from 83 to 94 ads (write-up 4e1af33): 11 video ads started 12 Dec from its all-ads view sorted by relevancy (read 13 Dec; 30 shown, 19 already held, all 9 to 11 Dec videos; the crawler records it under the same `all` key as the 19 Nov impressions view, so the first-30 line stays on ads read 20 Nov). Ten join older films (the sofa couple c11 four, c23 to c29 one each); one, 1621029136006836, is a split-screen re-edit of the man's Rs 10,000 take (c23) with no video file. Stable Money is unchanged (100). Pair-local changes:
- `sample_rule.txt`, the header (about 24% and 23%): the relevancy view of 13 Dec and what it added; 194 ads written up.
- products: bonds 105 (94 Wint Wealth); the bonds site claim now says the page data's bond list shows two A-rated 11% Navi Finserv bonds with 49 days and 5 months left (none 22 months) and names the broker "Wint Securities Private Limited (Formerly known as Fourdegreewater Services Private Limited)". site.md gains a 13 Dec check of both facts and an eye count of the broker name on every distinct first card.
- series: second income 20 to 26, the Rs 10,000 script 10 to 11, "only 10%" 18 to 24, sell any time 18 to 21, outdoor selfie 7 to 9. Ranking rechecked: the image family still scores first (50.57) only through the 23 fewest-impressions cards (14.47 without); second income stays the highest-scoring film series (38.97, "only 10%" 37.47). Film standouts moved to the director skit (WW-c29, 7 ads) and the sofa couple (WW-c11, 6).
- `post_compute.py` (12, new): recent 42; 12 of 25 Wint Wealth videos unmeasured (13 measured); method lines for the view. `make_redacted.py`: the director skit's 9.1 s one-word caption ("abhi") is blurred, since it could read as a name beside two faces; the sofa couple's duplicate end-card frame is dropped.
- Plan: Wint Wealth's inherited Focus ("one bond on screen") was half done by the re-edit, which names a 22-month bond only in a foot strip under "No lock-in"; the Focus now asks for the tenure said aloud. Counts move to 41 December films, 29 Sell Anytime cards, 44 No lock-in texts, 26 films saying Rs 10,000, video language 47 Hinglish and 13 English. Contradictions: the money-back line now also without a banner (the re-edit); a bond item adds the 22-month Navi Finserv strip against the site's list and the old broker name in every film strip read and 24 image cards against the site and 10 image cards (8 distinct first cards).
- `check_figures.py`: 432 checks, adding the view, the 11 ids, the 22-month strip, the broker names, site.md lines, the series ranking, the standouts and the blurred caption.
- Scored 47 of 48 (line 13 at 1: no hand tag check).

## 13 Dec 2026 (refresh): GIVA vs CaratLane on 156 against 32
No shared tool change (compute.py, build.py and template.html untouched, so no other pair needs a rebuild). GIVA grew from 130 to 156 ads (write-up 1381d77): 26 image ads (GV-c93 to c113; 113 ideas) from a keyword search for "you" among image-and-meme ads in the default order (read 13 Dec; 29 shown, 3 already held): 15 Pataka cards on 13 ideas, 4 BOSS gift-box cards (one photo, NEW15 or STEAL), 3 Heer cards, 2 jewellery swap carousels (card 1 of 6 saved) and 2 repeat-wear cards. CaratLane is unchanged (32). Pair-local changes:
- `sample_rule.txt`, `build.sh`, `post_compute.py` and `fix_page.py`: seven read days to 13 Dec, two keyword searches, sixteen other keyword searches empty or already held, about 193 GIVA ads unseen (156 of about 349, about 45%).
- products: `pataka` (15) and `jewellery_swap` (2) added; Heer 10, Bling Out 8, silver 84; site claims for Pataka (a page titled "Shop Diwali Pataka Jewellery Collection", ₹499 to ₹2,499, 38% to 55% below a struck price), Heer (13 Dec), the sale page (no STEAL), and CaratLane's offer pages (13 Dec: every piece still 100% off making while the offer page's heading and FAQ still say 50%; 1.5% to 22.2% below list, 1 of the first 20 under ₹25,000). `fetched` must stay one ISO date (build.py parses it).
- series: NEW15 73 of 156 (52 ideas; 67 texts: 18 first order, 36 ₹999+, 13 nothing), BOSS 18 (now second, 20.27), "Pataka cards" 15 (fifth, 15.83), Heer 10; the price-drop note's end date is 24 Nov, not 23.
- Plan: GIVA's third Start becomes "Print Pataka's page prices on its cards" (a new sixth script); the getting-ready Start leaves the plan (its script stays). Stop items count all 10 Heer texts (BIS Hallmark and buyback; 9 open a 404) and 67 NEW15 texts with the gift-box photo's two minimums. Contradictions: Pataka added (Diwali page, cards 10 and 16 days after Diwali, silver text over gold-toned pieces, no price, 4 of the first 20 under the ₹999 floor), the up-to-50% item dropped to stay at five. CaratLane's Focus, Stop and scripts use the 13 Dec figures.
- `check_figures.py`: 100 checks, adding the Pataka set, the gift-box minimums, the swap carousel, all ten Heer texts, the 404 and the "not typically considered financial investments" line, the 13 Dec CaratLane read, the series ranking and the image and language counts.
- Every new still was looked at: no name beside a face. Scored 47 of 48 (line 13 at 1: no hand tag check).

## 13 Dec 2026: Atomberg vs Qubo on 128 against 95
No shared tool change (compute.py, build.py and template.html untouched, so no other pair needs a rebuild). Qubo grew from 90 to 95 ads (write-up 2a1aa59): 5 ads from a keyword search for "your" among all ads in the default order (read 13 Dec; 30 shown of about 67, 25 already held; recorded as `sample_views.keyword`, so no first-30 line reads it), started 5 to 11 Dec: a 54 s cut of the Sunny heater test (joins QB-c32, now 16 ads on two cuts, 30 versions), a fifteenth ad on the long heater video, a "3 reasons not to buy" film for the Sunny 1200W run as 2 ads (QB-c58) and a Puro Max car purifier film (QB-c59, speech lost, captions only). The three new videos have stills and a reading but no file, so no metrics. Atomberg is unchanged (128). Pair-local changes:
- `sample_rule.txt`, the header and `first_view.py`: six read days, the 13 Dec keyword view, Qubo's empty views recounted from the log (all-ads by impressions highest first 3 tries, not 2; video relevancy 3; image-only 10 in default order and 3 in each sort; image-and-meme lowest first 3; "you" 1), the image-and-meme view in default order that showed 30 already held (not empty), five Atomberg keyword views tried empty after its last ads; 95 of about 110; the 3 unmeasured videos named.
- `--snapshot 2026-12-13`: the now window starts 13 Nov, so Atomberg's is 56 (one Velza ad of 12 Nov out) and Qubo's 52 from 16 Nov.
- products: the redraft again moved AT-c77 to the exhaust fan; restored. Counts match concepts.md (Qubo air purifiers 22 with the car unit, heaters 18). Site claims re-read 13 Dec: heaters ₹5,490 and ₹2,990 (the 1200W page shows Sold out), Puro Max ₹5,490 and 30 m³/h; the car purifier leaves the site-only line. research/qubo/site.md gains a 13 Dec re-read section.
- series: QB-c58 joins the Don't buy lists (6 ads on four products), now level third with the dashcam rank line (18.13). concepts.md's "Sunny heater ads" (c32 and c58) is a product grouping over two devices and stays out of series.json.
- `post_compute.py` step 9: NOT_MEASURED (no metrics.json, out of every timing median), CAPTION_ONLY for the car film (its machine text is noise in Tamil, Korean and Chinese; the script is its captions, labelled; it opens on its headline), "[garbled]" read as "..." (the 128-ad page printed "garbled [?]" twice from Atomberg readings), and asserts for no CJK or Korean text.
- `now_lede.py` also states the measured videos in the Pacing lede (Atomberg 79 of 79, Qubo 28 of 31).
- Plan: Qubo's heater test is now its highest-scoring idea (23.17, above the 605-day lock card). Qubo's second Stop or fix becomes the heater saving (the 54 s cut's screen gives 16.00 against 20.96 kWh, 23.7%, under a spoken and written 30%; the 1200W film says 30% with no test); the sale-terms fix, with one sale day left, stays in the contradictions. Qubo's contradictions: a heater-saving item (with the 10 h 29 min blower runtime against "over an hour", the 1200W text's tip-over reason against the spoken bill, Sold out against "now ₹2,990"), lock and combo warranties merged, the car film's "30 CADR" with no unit joined to the Q450's 330 CADR. Focus and the other items keep their shape with Qubo's counts at 95 (Don't buy 6 ads on four products; heater test 16 of 95 in 30 versions). Compliance adds the saving rule.
- `check_figures.py`: 223 checks, adding the 13 Dec view, ids, ranks and dates, the empty-view recount, the 3 unmeasured videos and 28 of 31, the kWh screen, 23.7% and the runtime, the 1200W film's 30% and texts, heater prices and Sold out against site.md, the car film's captions and headline, the CJK scan, and page scans for 95, the caption label, "garbled [?]" and the pacing note.
- Every still of the three new videos was gridded: no name beside a face.
- Scored 47 of 48 (line 13 at 1: no hand tag check).

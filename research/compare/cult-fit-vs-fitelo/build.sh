set -e
cd /home/user/ad-intel
P=research/compare/cult-fit-vs-fitelo
S=/tmp/claude-0/-home-user-ad-intel/a4bcc5c6-4d1a-5676-b1b0-2dff902eac6b/scratchpad
SR="$(cat $P/sample_rule.txt)"
# Cult.fit 174 ads (12 Dec: 30 December videos from its image-only view and 30 ads, 29 of them image, from its images-and-memes view; 13 Dec: 30 Year End cards from its all-ads view, all in the relevance order; later on 13 Dec: 24 video ads from its video-only view sorted by fewest impressions, 13 of them on 12 videos with no file, written up from stills and readings in bde57fb; all written up). Fitelo: all 175 ads, all written up (12 Dec 2026, fifth pass: 9 from a search for "for" among video ads). Snapshot = Cult.fit's last pull (13 Dec); fix_meta.py records the per-brand pull dates.
python3 teardown/compare/products.py research/cult-fit research/fitelo $P/products.json --rules $P/product_rules.json
python3 $P/fix_products.py $P/products.json
python3 teardown/compare/compute.py research/cult-fit research/fitelo $P/comparison.json --products $P/products.json --series $P/series.json --snapshot 2026-12-13 --sample-order default --sample-rule "$SR" --sample-short "the first the Library shows, never by most impressions, pulled 19 Nov to 13 Dec; Cult.fit's 174 are about 13% of its 1,356 or so live ads" --name-a "Cult.fit" --name-b "Fitelo"
python3 $P/face_note.py $P/comparison.json
python3 $P/fix_meta.py $P/comparison.json
python3 $P/make_redacted.py
python3 $P/post_compute.py $P/comparison.json
python3 $P/make_persp.py $P/perspectives.json
python3 teardown/compare/build.py $P/comparison.json $P/perspectives.json research/cult-fit research/fitelo $S/pages/cult-fit-vs-fitelo
python3 $P/fix_page.py $S/pages/cult-fit-vs-fitelo/index.html

set -e
cd /home/user/ad-intel
P=research/compare/cult-fit-vs-fitelo
S=/tmp/claude-0/-home-user-ad-intel/a4bcc5c6-4d1a-5676-b1b0-2dff902eac6b/scratchpad
SR="$(cat $P/sample_rule.txt)"
# Cult.fit 90 ads (12 Dec: 30 December videos from its image-only view in the relevance order, all written up). Fitelo: all 166 ads, all written up (12 Dec 2026, fourth pass). Snapshot = both brands' last pull (12 Dec); fix_meta.py records the per-brand pull dates.
python3 teardown/compare/products.py research/cult-fit research/fitelo $P/products.json --rules $P/product_rules.json
python3 $P/fix_products.py $P/products.json
python3 teardown/compare/compute.py research/cult-fit research/fitelo $P/comparison.json --products $P/products.json --series $P/series.json --snapshot 2026-12-12 --sample-order default --sample-rule "$SR" --sample-short "the first the Library shows in its own orders, not by impressions, pulled 19 Nov to 12 Dec; Cult.fit's 90 are about 7% of its 1,356 or so live ads" --name-a "Cult.fit" --name-b "Fitelo"
python3 $P/face_note.py $P/comparison.json
python3 $P/fix_meta.py $P/comparison.json
python3 $P/make_redacted.py
python3 $P/post_compute.py $P/comparison.json
python3 $P/make_persp.py $P/perspectives.json
python3 teardown/compare/build.py $P/comparison.json $P/perspectives.json research/cult-fit research/fitelo $S/pages/cult-fit-vs-fitelo
python3 $P/fix_page.py $S/pages/cult-fit-vs-fitelo/index.html

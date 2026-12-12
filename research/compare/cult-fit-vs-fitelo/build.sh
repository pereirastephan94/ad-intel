set -e
cd /home/user/ad-intel
P=research/compare/cult-fit-vs-fitelo
S=/tmp/claude-0/-home-user-ad-intel/a4bcc5c6-4d1a-5676-b1b0-2dff902eac6b/scratchpad
SR="$(cat $P/sample_rule.txt)"
# Fitelo: all 166 ads, all written up (12 Dec 2026, fourth pass: two searches for "and" among video ads added 17). Snapshot = Fitelo's last pull (12 Dec); fix_meta.py records the per-brand pull dates.
python3 teardown/compare/products.py research/cult-fit research/fitelo $P/products.json --rules $P/product_rules.json
python3 $P/fix_products.py $P/products.json
python3 teardown/compare/compute.py research/cult-fit research/fitelo $P/comparison.json --products $P/products.json --series $P/series.json --snapshot 2026-12-12 --sample-order default --sample-rule "$SR" --sample-short "the first the Library shows in its own order, not by impressions; Cult.fit's 60 (of about 1,356 live) pulled 19 to 20 Nov, Fitelo's 166 pulled 19 Nov to 12 Dec" --name-a "Cult.fit" --name-b "Fitelo"
python3 $P/face_note.py $P/comparison.json
python3 $P/fix_meta.py $P/comparison.json
python3 $P/make_redacted.py
python3 $P/post_compute.py $P/comparison.json
python3 $P/make_persp.py $P/perspectives.json
python3 teardown/compare/build.py $P/comparison.json $P/perspectives.json research/cult-fit research/fitelo $S/pages/cult-fit-vs-fitelo

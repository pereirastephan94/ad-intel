set -e
cd /home/user/ad-intel
P=research/compare/mokobara-vs-dailyobjects
OUT=/tmp/claude-0/-home-user-ad-intel/a4bcc5c6-4d1a-5676-b1b0-2dff902eac6b/scratchpad/pages/mokobara-vs-dailyobjects
SR="$(cat $P/sample_rule.txt)"
python3 teardown/compare/products.py research/mokobara research/dailyobjects $P/products.json --rules $P/product_rules.json
python3 $P/make_series.py $P/series.json > /dev/null
python3 teardown/compare/compute.py research/mokobara research/dailyobjects $P/comparison.json --products $P/products.json --series $P/series.json --focus-product bags --snapshot 2026-12-12 --sample-order default --sample-rule "$SR" --sample-short "Mokobara's first 30 in the Library's default order (22 Nov) plus views sorted by impressions (8 and 11 Dec) and a keyword search (12 Dec); DailyObjects' first 30 in default order (23 Nov) plus views sorted by relevancy (10 and 11 Dec) and by impressions (11 Dec)" --name-a "Mokobara" --name-b "DailyObjects"
python3 $P/post_compute.py $P/comparison.json
python3 $P/make_persp.py $P/perspectives.json
python3 teardown/compare/build.py $P/comparison.json $P/perspectives.json research/mokobara research/dailyobjects $OUT
python3 $P/fix_page.py $OUT/index.html

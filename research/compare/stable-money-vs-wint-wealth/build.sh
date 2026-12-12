set -e
cd /home/user/ad-intel
P=research/compare/stable-money-vs-wint-wealth
OUT=/tmp/claude-0/-home-user-ad-intel/a4bcc5c6-4d1a-5676-b1b0-2dff902eac6b/scratchpad/pages/stable-money-vs-wint-wealth
SR="$(cat $P/sample_rule.txt)"
python3 teardown/compare/products.py research/stable-money research/wint-wealth $P/products.json --rules $P/product_rules.json
python3 $P/make_series.py $P/series.json > /dev/null
python3 teardown/compare/compute.py research/stable-money research/wint-wealth $P/comparison.json --products $P/products.json --series $P/series.json --focus-product bonds --snapshot 2026-12-12 --sample-order impressions --sample-rule "$SR" --sample-short "Library views by impressions (19 Nov), by relevancy (December videos, 11 and 12 Dec) and in default order (Stable Money's image ads, 12 Dec); about 22% and 15% of live ads" --name-a "Stable Money" --name-b "Wint Wealth"
python3 $P/make_redacted.py
python3 $P/post_compute.py $P/comparison.json
python3 $P/make_persp.py $P/perspectives.json
python3 teardown/compare/build.py $P/comparison.json $P/perspectives.json research/stable-money research/wint-wealth $OUT
python3 $P/fix_page.py $OUT/index.html

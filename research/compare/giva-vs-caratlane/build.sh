set -e
cd /home/user/ad-intel
P=research/compare/giva-vs-caratlane
OUT=/tmp/claude-0/-home-user-ad-intel/a4bcc5c6-4d1a-5676-b1b0-2dff902eac6b/scratchpad/pages/giva-vs-caratlane
SR="$(cat $P/sample_rule.txt)"
python3 $P/make_products.py $P/products.json
python3 $P/make_series.py $P/series.json > /dev/null
python3 teardown/compare/compute.py research/giva research/caratlane $P/comparison.json --products $P/products.json --series $P/series.json --snapshot 2026-12-10 --sample-order default --sample-rule "$SR" --sample-short "GIVA's 114 of about 349 live ads against CaratLane's 10 of about 14, read in several Library orders, mostly not by impressions" --name-a "GIVA" --name-b "CaratLane"
python3 $P/post_compute.py $P/comparison.json
python3 $P/make_persp.py $P/perspectives.json
python3 teardown/compare/build.py $P/comparison.json $P/perspectives.json research/giva research/caratlane $OUT
python3 $P/fix_page.py $OUT/index.html

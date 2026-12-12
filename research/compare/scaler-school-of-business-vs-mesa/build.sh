set -e
cd /home/user/ad-intel
P=research/compare/scaler-school-of-business-vs-mesa
OUT=/tmp/claude-0/-home-user-ad-intel/a4bcc5c6-4d1a-5676-b1b0-2dff902eac6b/scratchpad/pages/scaler-school-of-business-vs-mesa
SR="$(cat $P/sample_rule.txt)"
# 12 Dec 2026: SSB 60 ads (30 read 20 Nov, 30 read 12 Dec), Mesa 249 (read 18 and 19 Nov, unchanged). Snapshot = SSB's last pull.
python3 teardown/compare/products.py research/scaler-school-of-business research/mesa $P/products.json --rules $P/product_rules.json
python3 $P/fix_products.py $P/products.json
python3 $P/make_series.py $P/series.json > /dev/null
python3 teardown/compare/compute.py research/scaler-school-of-business research/mesa $P/comparison.json --products $P/products.json --series $P/series.json --focus-product pgp_fulltime --snapshot 2026-12-12 --sample-order default --sample-rule "$SR" --sample-short "SSB's 60 read 20 Nov and 12 Dec, Mesa's 249 of about 320 read 18 to 19 Nov, many views, not ranked by impressions" --name-a "SSB" --name-b "Mesa"
python3 $P/make_redacted.py
python3 $P/post_compute.py $P/comparison.json
python3 $P/make_persp.py $P/perspectives.json
python3 teardown/compare/build.py $P/comparison.json $P/perspectives.json research/scaler-school-of-business research/mesa $OUT
python3 $P/fix_page.py $OUT/index.html
python3 $P/check_figures.py $OUT/index.html

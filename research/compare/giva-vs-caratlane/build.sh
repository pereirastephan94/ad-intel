set -e
cd /home/user/ad-intel
P=research/compare/giva-vs-caratlane
S=/tmp/claude-0/-home-user-ad-intel/a4bcc5c6-4d1a-5676-b1b0-2dff902eac6b/scratchpad
OUT=$S/pages/giva-vs-caratlane
SR="$(cat $P/sample_rule.txt)"
# All 130 GIVA and 32 CaratLane ads are written up (12 Dec 2026), so compute.py reads the brand folders directly
# (written_up.py is kept in the folder, unused).
python3 $P/make_products.py $P/products.json
python3 $P/make_series.py $P/series.json > /dev/null
python3 teardown/compare/compute.py research/giva research/caratlane $P/comparison.json --products $P/products.json --series $P/series.json --snapshot 2026-12-12 --sample-order default --sample-rule "$SR" --sample-short "GIVA's 130 written-up ads of about 349 live against CaratLane's 32, read in several Library orders, mostly not by impressions" --name-a "GIVA" --name-b "CaratLane"
python3 $P/post_compute.py $P/comparison.json
python3 $P/make_persp.py $P/perspectives.json
python3 teardown/compare/build.py $P/comparison.json $P/perspectives.json research/giva research/caratlane $OUT
python3 $P/fix_page.py $OUT/index.html
cp $OUT/index.html deliverables/giva-vs-caratlane.html

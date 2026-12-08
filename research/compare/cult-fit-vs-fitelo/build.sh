set -e
cd /home/user/ad-intel
P=research/compare/cult-fit-vs-fitelo
S=/tmp/claude-0/-home-user-ad-intel/a4bcc5c6-4d1a-5676-b1b0-2dff902eac6b/scratchpad
SR="$(cat $P/sample_rule.txt)"
# Fitelo: all 58 ads, all written up since 3 Dec 2026 (the written_up.py filter is no longer used)
python3 teardown/compare/compute.py research/cult-fit research/fitelo $P/comparison.json --products $P/products.json --series $P/series.json --sample-order default --sample-rule "$SR" --sample-short "the first the Library shows, in its default order, not by impressions" --name-a "Cult.fit" --name-b "Fitelo"
python3 $P/face_note.py $P/comparison.json
python3 $P/make_persp.py $P/perspectives.json
python3 teardown/compare/build.py $P/comparison.json $P/perspectives.json research/cult-fit research/fitelo $S/pages/cult-fit-vs-fitelo

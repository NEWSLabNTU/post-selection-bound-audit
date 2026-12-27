# The comparisons of the fourth review once every part is there. Run from the folder it lies in. Usage: finish.sh <folder for the results>
. prog/env.sh; O=$1; R=../../review_tk/r4_states
cat two_W_0.jsonl two_W_1.jsonl two_W_2.jsonl > two_W.jsonl; cat live/two_W_0.jsonl live/two_W_1.jsonl > live/two_W.jsonl
$PY prog/join.py base.jsonl $R/full/base_W.jsonl tail_W_0.jsonl tail_W_1.jsonl base_W.jsonl | tee $O/joined.txt; grep -q 'missing 0' $O/joined.txt || exit 1
wc -l two_W.jsonl $R/full/base_V.jsonl base_W.jsonl live/base_V.jsonl live/base_W.jsonl live/two_W.jsonl | sed 's/^/lines /' > $O/lines.txt
$PY prog/compare.py A base.jsonl $R/full/base_V.jsonl base_W.jsonl > $O/closing_two_versions.txt 2>&1 &
$PY prog/compare.py B two.jsonl base_W.jsonl two_W.jsonl > $O/closing_with_the_two.txt 2>&1 &
$PY prog/sort_B.py two.jsonl base_W.jsonl two_W.jsonl > $O/closing_with_the_two_sorted.txt 2>&1 &
wait
$PY prog/compare_live.py A live/plan/base.jsonl live/base_V.jsonl live/base_W.jsonl > $O/live_two_versions.txt 2>&1 &
$PY prog/compare_live.py B live/plan/two.jsonl live/base_W.jsonl live/two_W.jsonl > $O/live_with_the_two.txt 2>&1 &
wait
head -n 6 $O/*.txt | cut -c1-300

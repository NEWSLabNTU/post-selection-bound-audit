nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
W=/home/thsxw/cl829_mtr_scoring/site_20261225
cd $W/chain
for r in join_r1_good join_r2_good join_r2_partial; do
 d=$(find . -maxdepth 4 -type d -name $r | head -1); echo "== $r $d"
 ls -la $d | head -20
 grep -o '"descriptive_fields": *{[^}]*}' $d/SCORES.json | cut -c1-900
 echo "RESULTS lines with the word: $(grep -c endpoint $d/RESULTS.json)"
 grep -n -o '.\{0,140\}endpoint.\{0,140\}' $d/RESULTS.json | head -8
 sha256sum $d/RESULTS.json $d/SCORES.json
done
echo C46_END

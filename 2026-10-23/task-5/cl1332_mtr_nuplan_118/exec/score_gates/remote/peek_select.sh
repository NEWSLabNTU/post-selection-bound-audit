nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
P=/home/thsxw/mtr_eval_118_20261212/prod_r1
R=$(find /home/thsxw/mtr_eval_118_20261212 -maxdepth 8 -type d -path "*models/mtr" 2>/dev/null | head -1)
[ -n "$R" ] || R=$(/home/thsxw/cl820/cl823/venv/bin/python -c "import json;print(json.load(open('$P/score_gates_r2/local_r1/job_s07.json')).get('source_dir',''))")
echo "SRC $R"
grep -rn "topk\|argsort\|\.sort(\|argmax\|argmin\|knn_batch" $R --include=*.py | grep -v "^.*:.*#" | cut -c1-230 | sed "s#$R/##"
echo; F=$(grep -rl "def apply_dynamic_map_collection" $R --include=*.py | head -1); sed -n "$(grep -n 'def apply_dynamic_map_collection' $F | cut -d: -f1),+38p" $F
F=$(grep -rl "def apply_local_attn" $R --include=*.py | head -1); sed -n "$(grep -n 'def apply_local_attn' $F | cut -d: -f1),+45p" $F
echo PEEK_END

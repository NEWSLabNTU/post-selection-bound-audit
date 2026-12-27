nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv
date '+%F %T %z'
R=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
for w in waiter_s06 waiter_s06_r2 waiter_s06_x; do echo "== $w"; ls -l --time-style=full-iso $R/$w; done
wc $R/waiter_s06_r2/decisions.jsonl; head -n 2 $R/waiter_s06_r2/decisions.jsonl
echo "BEGIN"; cut -c1-260 $R/waiter_s06_r2/decisions.jsonl | gzip -9 | base64 -w 0; echo; echo "END"

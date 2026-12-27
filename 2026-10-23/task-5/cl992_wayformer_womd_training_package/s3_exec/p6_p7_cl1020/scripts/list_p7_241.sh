nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv
date '+%F %T %z'
W=/mnt/evo/thsxw/womd_eval/wf_p7_cl1020
ls -la --time-style=full-iso $W $W/RELEASE $W/sets
for d in $W/waiter_* $W/handover_*; do [ -d $d ] && { echo "== $d"; ls $d; tail -n 2 $d/events.jsonl 2>/dev/null; }; done
grep -h '"release"' $W/waiter_*.json
df -B1 $W

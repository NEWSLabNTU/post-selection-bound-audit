set -eu
date -Is
cd /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
for f in waiter_s08_later/console_10_positive.txt;do grep -n ' rows ' "$f" |tail -4 |cut -c1-122; done
ls -1 |grep -E '^(waiter|s0[678]_rearm)'
for d in waiter_s0* s08_rearm_chain;do
if test -f "$d/events.jsonl";then echo "$d";grep -E '"kind": "(segment_end|end|done|stopped|failed)"' "$d/events.jsonl" |cut -c1-190;fi
if test -f "$d/EXIT.json";then echo "EXIT $d"; head -c 380 "$d/EXIT.json"; echo;fi;done
tail -2 /home/thsxw/cl1286_mtr06_gpu0/run.log
date -Is

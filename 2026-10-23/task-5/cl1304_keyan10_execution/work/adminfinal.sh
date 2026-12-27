date -Is
nvidia-smi --query-gpu=index,uuid,name,memory.free,memory.used,utilization.gpu --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
free -b
df -B1 /home /mnt/evo
cd /home/thsxw/cl1286_mtr06_gpu0 || exit 1
grep -nE '^(ENTER_C|C_PROGRESS|C_END|C_VERIFIED|INTERRUPTED|STOP )' run.log
tail -n 2 run.log
if test -f EXIT.txt; then cat EXIT.txt; fi
cd /mnt/evo/thsxw/womd_eval/wf_p7_cl1020 || exit 1
for d in waiter_s06_x waiter_s06_later waiter_s07 waiter_s07_main waiter_s07_later waiter_s08 waiter_s08_main waiter_s08_later s08_rearm_chain; do
 echo "$d"
 if test -f "$d/EXIT.json";then echo EXIT ; head -c 400 "$d/EXIT.json"; echo;fi
 for s in "$d"/console_*.txt;do
 if test -f "$s";then grep -HnE '^SEALED [a-f0-9]{64}$' "$s" | tail -1;fi
 done
done
date -Is

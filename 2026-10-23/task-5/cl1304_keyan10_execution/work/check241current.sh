date -Is
nvidia-smi --query-gpu=index,uuid,name,memory.free,memory.used,utilization.gpu --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
free -b
df -B1 /home /mnt/evo
ls -ld /home/thsxw /mnt/evo/thsxw
ps -o pid,comm,rss,nlwp -p 3892119,3314291,1111210,3037699
cd /home/thsxw/cl1286_mtr06_gpu0 || exit 1
grep -nE '^(ENTER_C|C_PROGRESS (1 |[0-9]*00 |[0-9]*50 )|C_END|C_VERIFIED|INTERRUPTED|STOP )' run.log
tail -n 5 run.log
if test -f EXIT.txt; then cat EXIT.txt; fi
cd /mnt/evo/thsxw/womd_eval/wf_p7_cl1020 || exit 1
for d in waiter_s08_later s08_rearm_chain; do
echo "$d"; tail -n 3 "$d/events.jsonl" | cut -c1-350
if test -f "$d/EXIT.json"; then cat "$d/EXIT.json";fi
done
for file in waiter_s08_later/console_10_positive.txt;do if test -f "$file";then grep -n ' rows ' "$file" | tail -4 | cut -c1-126;fi;done
date -Is

# read-only: CPU use of the nuPlan fit process over 60 s, card use, machine load; and the state of my input gates
nvidia-smi -i 1 --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi -i 1 --query-compute-apps=pid,used_memory --format=csv,noheader
P=3628197
[ -e /proc/$P/stat ] || { echo "FIT GONE"; exit 0; }
nproc; uptime
t() { awk '{print $14+$15}' /proc/$P/stat; }
A=$(t); for i in 1 2 3 4 5 6 7 8 9 10 11 12; do nvidia-smi -i 1 --query-gpu=utilization.gpu,utilization.memory,clocks.sm --format=csv,noheader; sleep 5; done; B=$(t)
echo "FIT_CPU_TICKS_PER_60S $((B-A))"
ls /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/sets
wc -l /mnt/evo/thsxw/womd_eval/wf_p7_cl1020/sets/input_gates/WINDOWS.jsonl 2>/dev/null
date '+%F %T %z'

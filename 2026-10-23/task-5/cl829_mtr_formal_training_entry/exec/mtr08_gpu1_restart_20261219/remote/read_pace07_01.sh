nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# Read-only: pace of seed 07 over 45 s, load of its disk over the same time, and what the two waiting programs have read and used so far.
O=$(ls /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261007-a0001/runs/*/step_log_rank0.jsonl)
D=$(basename $(df --output=source /tmp3 | tail -n 1)); D=${D%%[0-9]*}
one() { echo "$(date +%s.%N | cut -c1-14) $(tail -n 1 $O | cut -c1-60) | $(grep -w $D /proc/diskstats)"; }
date -Is
one; sleep 15; one; sleep 15; one; sleep 15; one
nvidia-smi --query-compute-apps=pid,gpu_uuid,used_memory,process_name --format=csv,noheader
for p in 596099 596100; do echo "pid $p $(ps -o etimes=,cputimes=,nlwp= -p $p) $(grep -E '^read_bytes|^write_bytes' /proc/$p/io | tr '\n' ' ')"; done
ps -eo user:12,pid,pcpu,etimes,args --sort=-pcpu | head -n 14 | cut -c1-170
date -Is
echo READ_PACE07_DONE

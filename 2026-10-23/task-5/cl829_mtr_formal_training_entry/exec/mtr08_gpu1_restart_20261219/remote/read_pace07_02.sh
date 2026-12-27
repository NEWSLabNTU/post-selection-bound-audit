nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# Read-only: who reads seed 07's disk.  Reads of the training's own processes against all reads of the disk over 40 s, page cache, and other users' big processes.
O=$(ls /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261007-a0001/runs/*/step_log_rank0.jsonl)
P=$(pgrep -f "train_entry.py --mode train")
own() { t=0; for p in $P; do v=$(awk '/^read_bytes/ {print $2}' /proc/$p/io 2>/dev/null); t=$((t + ${v:-0})); done; echo $t; }
disk() { awk '$3=="sdc" {print $6*512, $4, $13}' /proc/diskstats; }
row() { tail -n 1 $O | cut -c1-48; }
date -Is; grep -E "^(MemAvailable|Cached|Dirty|Writeback):" /proc/meminfo | tr '\n' ' '; echo
echo "start $(date +%s) own $(own) disk $(disk) $(row)"; sleep 20
echo "mid   $(date +%s) own $(own) disk $(disk) $(row)"; sleep 20
echo "end   $(date +%s) own $(own) disk $(disk) $(row)"
df --output=source,target /home /tmp3 | tail -n 2
ps -eo user:12,pid,stat,pcpu,rss,etimes,args --sort=-rss | grep -v "^thsxw" | head -n 8 | cut -c1-150
echo "== in disk wait"; ps -eo user:12,pid,stat,etimes,args | awk '$3 ~ /^D/' | cut -c1-150 | head -n 20
date -Is
echo READ_PACE07_02_DONE

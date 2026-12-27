set -eu
cd /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
date -Is
ps --ppid 2288322,2855142 -o pid,ppid,stat,etime,time,pcpu,comm
f=$(ls -t runs/N1_20261006_*/timing.jsonl|head -1)
stat -c '%n %y %s' "$f"
grep -c window_setup "$f" || :
nvidia-smi --query-gpu=uuid,memory.free,utilization.gpu --format=csv
nvidia-smi --query-compute-apps=pid,used_memory --format=csv
date -Is

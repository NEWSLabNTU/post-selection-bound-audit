set -eu
date -Is
hostname
nvidia-smi -i 1 --query-gpu=index,name,uuid,driver_version,mig.mode.current,mig.mode.pending,memory.total,memory.used,memory.free,utilization.gpu --format=csv
nvidia-smi -i 1 --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
for pid in $(nvidia-smi -i 1 --query-compute-apps=pid --format=csv,noheader,nounits); do
 if test "$(ps -p "$pid" -o uid= | tr -d ' ')" = "$(id -u)"; then
  ps -p "$pid" -o pid,etime,comm
  if grep -aqF 'cl829-mtr-nuplan-s20261007' "/proc/$pid/cmdline"; then echo 'our MTR nuPlan 07'; fi
 fi
done
date -Is

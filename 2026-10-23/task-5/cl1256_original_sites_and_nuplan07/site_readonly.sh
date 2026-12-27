set -eu
date -Is
uname -m
nvidia-smi --query-gpu=index,name,uuid,driver_version,memory.total,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
getconf _NPROCESSORS_ONLN
grep -E '^Mem(Total|Available):' /proc/meminfo
for d in /home /tmp /mnt/p5plus /mnt/wd /tmp3; do
  if test -d "$d"; then df -PB1 "$d" | tail -1; fi
done
for d in /tmp3/thsxw_mtr_formal/nuplan_142_inputs /tmp3/thsxw_cl722_mtr_trial_20261128/src/unitraj /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261007-a0001; do
  if test -d "$d"; then echo "directory $d"; else echo "unconfirmed $d"; fi
done
date -Is

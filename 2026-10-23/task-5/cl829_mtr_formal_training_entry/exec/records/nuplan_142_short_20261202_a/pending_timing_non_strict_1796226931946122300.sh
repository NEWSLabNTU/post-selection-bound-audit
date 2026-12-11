cd /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/timing_non_strict || exit 1
for f in control/requests/*.ready; do test -f "$f" || continue; printf '%s ' "$f"; cat "$f"; done
date -Is; vmstat 1 2; nvidia-smi --query-gpu=index,uuid,utilization.gpu,memory.used --format=csv; nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv; ps -u thsxw -o pid,comm,pcpu,pmem --sort=-pcpu | head -12

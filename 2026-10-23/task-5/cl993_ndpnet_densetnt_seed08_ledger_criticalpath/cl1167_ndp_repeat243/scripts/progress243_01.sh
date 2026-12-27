nvidia-smi --query-gpu=memory.used,memory.free,utilization.gpu --format=csv,noheader
date -Is; cat /proc/loadavg; J=/mnt/disk1/thsxw/cl1167_ndpnet_repeat243; tail -8 $J/job.log | cut -c1-700; for d in $J/runs/*/; do echo "$d $(grep -c window_setup $d/timing.jsonl 2>/dev/null)"; done; nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv,noheader; tmux ls

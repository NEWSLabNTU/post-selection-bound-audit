# read-only: start times of the processes on GPU0 now (my default-allocator arm ran there from 19:26:17 to 19:28:29 and left 165 MiB free at the lowest reading)
nvidia-smi -i 0 --query-gpu=memory.used,memory.free --format=csv,noheader
date '+%F %T %z'
nvidia-smi -i 0 --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r q m; do echo "$(ps -o pid=,user:20=,lstart=,etimes= -p $q) $m $(tr '\0' ' ' < /proc/$q/cmdline 2>/dev/null | cut -c1-260)"; done

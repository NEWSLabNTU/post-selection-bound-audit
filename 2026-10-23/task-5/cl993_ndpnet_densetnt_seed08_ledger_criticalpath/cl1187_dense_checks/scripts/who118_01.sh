nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# Read only: all busy processes of the host, by any user, over five seconds; memory bandwidth cannot be read without root.
date -Is; nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader; top -b -d 5 -n 2 -w 200 | awk '/^top -/{n++} n==2' | head -34 | cut -c1-150; vmstat 2 3 | tail -2; cat /proc/pressure/cpu /proc/pressure/memory /proc/pressure/io

date -Iseconds; uptime
nvidia-smi --query-gpu=index,utilization.gpu,memory.used --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader); do stat -c "%U pid=$p" /proc/$p 2>/dev/null || echo "gone pid=$p"; done

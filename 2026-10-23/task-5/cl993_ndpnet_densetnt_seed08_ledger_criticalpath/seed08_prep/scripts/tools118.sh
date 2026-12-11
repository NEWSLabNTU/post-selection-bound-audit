nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# Read-only: confirm on 118 the commands and behaviours the deploy and the waiter rely on (check discipline v4 F).
echo "=== time $(date --iso-8601=seconds)"
for c in bash setsid nohup base64 sha256sum python3 nvidia-smi; do printf '%s ' "$c"; command -v "$c" || echo MISSING; done
setsid --version 2>&1 | head -1
echo "=== proc mount options (hidepid)"; grep -E '^proc /proc ' /proc/mounts
echo "=== logind KillUserProcesses"; grep -h -E '^\s*KillUserProcesses' /etc/systemd/logind.conf /etc/systemd/logind.conf.d/*.conf 2>/dev/null || echo "not set in logind.conf (default)"
echo "=== nvidia-smi compute-apps format"; nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
echo "=== nvidia-smi index,uuid format"; nvidia-smi --query-gpu=index,uuid --format=csv,noheader
echo "=== start ticks field of the NDPNet 06/07 runner (pid 1528575) and its parent"; ps -o pid,ppid,sess,pgid,lstart,args -p 1528575 | cut -c1-200

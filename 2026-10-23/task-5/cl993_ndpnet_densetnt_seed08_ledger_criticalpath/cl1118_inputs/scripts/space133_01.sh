nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CL1118 D-5, only reads: free space now and one minute later, and the compute processes on the card (owner, start, command name).
set -eu
echo "NOW $(date -Is)"; df -B1 / /mnt/p5plus
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader | while IFS=, read -r p m; do echo "GPU_PROC $p $m $(ps -o user=,lstart=,comm= -p "$p" || true)"; done
sleep 60
echo "NOW $(date -Is)"; df -B1 / /mnt/p5plus
df -i / | tail -1

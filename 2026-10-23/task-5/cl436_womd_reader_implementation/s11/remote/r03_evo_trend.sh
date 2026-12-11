nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
echo "== disk schedulers"
for b in sdb nvme1n1; do echo "$b $(cat /sys/block/$b/queue/scheduler)"; done
echo "== free space, three readings a minute apart"
for i in 1 2 3; do echo "$(date -Ins) evo $(df -B1 --output=avail /mnt/evo | tail -1) home $(df -B1 --output=avail /home | tail -1) mem $(grep MemAvailable /proc/meminfo)"; sleep 60; done

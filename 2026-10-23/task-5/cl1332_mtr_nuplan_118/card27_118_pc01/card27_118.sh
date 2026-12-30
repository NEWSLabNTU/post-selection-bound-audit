nvidia-smi --query-gpu=index,name,memory.used,memory.free,memory.total,utilization.gpu --format=csv || exit $?
LC_ALL=C df -B1 --output=target,avail,iavail /home/thsxw /mnt/renegade

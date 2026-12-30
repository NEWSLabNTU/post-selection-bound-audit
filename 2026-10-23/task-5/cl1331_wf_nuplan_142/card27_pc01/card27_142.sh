nvidia-smi -i 0 --query-gpu=index,name,memory.used,utilization.gpu --format=csv || exit $?
LC_ALL=C df -B1 --output=avail,iavail /tmp3

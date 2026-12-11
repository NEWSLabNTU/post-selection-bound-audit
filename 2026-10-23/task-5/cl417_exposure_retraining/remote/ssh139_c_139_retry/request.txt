nvidia-smi
echo "=== host/time"; date -Iseconds; hostname; uptime
nvidia-smi --query-gpu=index,pci.bus_id,memory.used,memory.total,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_bus_id,pid,used_memory,process_name --format=csv,noheader | while IFS=, read bus pid mem name; do pid=$(echo $pid); echo "$bus|$pid|$mem|$name|owner=$(stat -c %U /proc/$pid 2>/dev/null || echo unknown)|etime=$(ps -o etime= -p $pid 2>/dev/null)"; done
H=/mnt/wd/thsxw/unitraj_av2_v1/data/h5_trainorder
ls $H 2>&1 | head -25
(cd $H 2>/dev/null && sha256sum */file_list.pkl) 2>&1 | head -25
df -B1 /mnt/wd /home / 2>&1
ls /mnt/wd/thsxw/unitraj_av2_v1/data/h5 2>&1 | head -30
nproc; free -g | head -2
date -Iseconds

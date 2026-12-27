set -eu
date -Is
hostname
nvidia-smi -L
nvidia-smi --query-gpu=index,name,uuid,pci.bus_id,driver_version,mig.mode.current,mig.mode.pending,memory.total,memory.free,utilization.gpu --format=csv
nvidia-smi mig -i 0 -lgi
nvidia-smi mig -i 0 -lci
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
df -B1 / /tmp3 /tmp2 /home
lsblk -o NAME,TYPE,ROTA,MAJ:MIN,MOUNTPOINT | grep -E '(/$| /tmp[23]| /home|disk )' | head -22
tmux list-sessions -F '#S' | grep -iE 'mtr|07|08' || :
ps -u "$(id -u)" -o pid,ppid,etime,stat,comm,args |grep -E '[m]tr0708|[t]rain_mtr|[t]hsxw_mtr_formal'|cut -c1-245|head -12
date -Is

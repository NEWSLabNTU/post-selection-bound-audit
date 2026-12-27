nvidia-smi --query-gpu=index,uuid,name,memory.used,utilization.gpu --format=csv,noheader
# CL1076, read-only on 118: cards, processes on them, disks, the 12-11 folder and the new folder name. Writes nothing.
echo "NOW $(date -Is) HOST $(hostname)"
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory,process_name --format=csv,noheader
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader | sort -u); do ps -o pid=,user=,etimes=,args= -p "$p" | cut -c1-260; done
tmux ls 2>&1 | head -20
df -B1 --output=target,avail / /home /mnt/renegade
free -b | head -2; cat /proc/loadavg
ls -la --time-style=full-iso /home/thsxw/dense_x118_20261211
ls -la /home/thsxw/dense_x118_20261211/code /home/thsxw/dense_x118_20261211/entry /home/thsxw/dense_x118_20261211/sources /home/thsxw/dense_x118_20261211/sources/densetnt/formal
ls -ld /home/thsxw/dense_s0pre118_20261213 2>&1
sha256sum /home/thsxw/dense_x118_20261211/entry/* 2>/dev/null

nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
echo "$(date -Iseconds) evo_bytes=$(df -B1 --output=avail /mnt/evo | tail -1 | tr -d ' ') $(grep MemAvailable /proc/meminfo)"
cd /home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s03 && du -sb . && ps -u thsxw -o pid,args | grep cl1005_multiobj | grep -v grep | cut -c1-150; echo "own processes listed above"

nvidia-smi
date -Is
hostname
nvidia-smi --query-gpu=index,uuid,name,driver_version,memory.total,memory.used,memory.free --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv
ps -u "$(id -u)" -o pid,ppid,etime,comm,args --no-headers | awk 'tolower($0) ~ /densetnt|dense_n1zero|n1zero|zero118/ && $4!="awk" {print substr($0,1,300)}' | head -30
df -PB1 -x tmpfs -x devtmpfs -x squashfs
for d in /home/thsxw /home/thsxw/cl1134_wf_xhost; do
 if [ -d "$d" ]; then df -PB1 "$d"; if [ -w "$d" ]; then echo "writable $d"; else echo "not writable $d"; fi; else echo "absent $d"; fi
done
for exe in python3 python; do
 if command -v "$exe"; then "$exe" -IBS -c 'import sys; print(sys.executable,sys.version)'; fi
done
date -Is

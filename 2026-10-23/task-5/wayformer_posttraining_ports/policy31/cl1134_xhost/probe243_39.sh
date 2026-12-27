nvidia-smi
date -Is
hostname
nvidia-smi --query-gpu=index,uuid,name,driver_version,memory.total,memory.used,memory.free --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv
df -PB1 /home/thsxw /mnt/disk1/thsxw
for d in /home/thsxw/cl1116_wf_xhost /mnt/disk1/thsxw/cl1134_wf_xhost; do
 stat -c '%A %U %n' "$(dirname "$d")"
 if test -e "$d"; then stat -c '%F %A %U %n' "$d"; else echo "absent $d"; fi
done
ps -u "$(id -u)" -o pid,ppid,etime,comm,args --no-headers | awk 'tolower($0) ~ /ndpnet|ndp.*08/ && $4!="awk"{print substr($0,1,320)}' | head -20
command -v python3; python3 -IBS -V
uname -m; getconf GNU_LIBC_VERSION
date -Is

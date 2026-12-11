set -euo pipefail
nvidia-smi -L
date -Ins
nvidia-smi --query-gpu=index,uuid,name,pci.bus_id,memory.total,memory.used --format=csv,noheader,nounits
processes=$(nvidia-smi --query-compute-apps=gpu_uuid,pid,used_gpu_memory --format=csv,noheader,nounits)
printf 'SUPP04_COMPUTE_APPS\n%s\n' "$processes"
while IFS=, read -r gpu pid used; do
    pid=${pid//[[:space:]]/}
    if [[ "$pid" =~ ^[0-9]+$ ]]; then
        ps -p "$pid" -o pid=,user=,comm= || true
    fi
done <<< "$processes"
printf 'SUPP04_MOUNT_BEGIN\n'
timeout 15s findmnt --list --json --bytes -o TARGET,SOURCE,FSTYPE,MAJ:MIN,SIZE,AVAIL
printf 'SUPP04_BLOCK_BEGIN\n'
timeout 15s lsblk --json --bytes --list -o NAME,PATH,TYPE,PKNAME,MAJ:MIN,ROTA,SIZE
printf 'SUPP04_WOMD_MOUNT\n'
findmnt -n -T /mnt/evo/thsxw/womd_train/converted_v2 -b -o TARGET,SOURCE,FSTYPE,SIZE,AVAIL
for path in /mnt/evo/thsxw/womd_train/converted_v2/00008 /mnt/evo/thsxw/womd_train/cache_v2 /home/thsxw/cl417_evo_relocated/womd_train/cache_v2/training-00008; do
    if [[ -e "$path" ]]; then stat --format='SUPP04_WOMD_PATH %n %F %s %u' "$path"; fi
done
ip -4 route get 10.2.15.142

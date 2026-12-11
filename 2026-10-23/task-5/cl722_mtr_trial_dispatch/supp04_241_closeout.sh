set -euo pipefail
nvidia-smi -L
cd /home/thsxw/cl722_supp04_20261129
date -Ins
printf 'SUPP04_WOMD_PRODUCT_DIGESTS\n'
timeout 180s nice -n 19 ionice -c 2 -n 7 sha256sum womd_shard_00008/0.h5 womd_shard_00008/file_list.pkl
printf 'SUPP04_241_FINAL_GPU\n'
nvidia-smi --query-gpu=index,uuid,memory.total,memory.used --format=csv,noheader,nounits
apps=$(nvidia-smi --query-compute-apps=gpu_uuid,pid,used_gpu_memory --format=csv,noheader,nounits)
printf 'SUPP04_241_FINAL_GPU_APPS\n%s\n' "$apps"
for p in $(printf '%s\n' "$apps" | awk -F, '{print $2}' | tr -d ' '); do
    ps -p "$p" -o pid=,user:28=,etimes=,comm= || true
done
printf 'SUPP04_241_FINAL_GPU_END\n'
date -Ins

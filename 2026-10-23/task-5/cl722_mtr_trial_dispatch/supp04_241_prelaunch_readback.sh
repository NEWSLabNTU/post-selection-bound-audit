set -euo pipefail
nvidia-smi -L
date -Ins
nvidia-smi --query-gpu=index,uuid,memory.total,memory.used --format=csv,noheader,nounits
apps=$(nvidia-smi --query-compute-apps=gpu_uuid,pid,used_gpu_memory --format=csv,noheader,nounits)
printf 'SUPP04_241_LIVE_APPS\n%s\n' "$apps"
for p in $(printf '%s\n' "$apps" | awk -F, '{print $2}' | tr -d ' '); do
    ps -p "$p" -o pid=,user:28=,comm= || true
done
printf 'SUPP04_241_FREE_APPS_END\n'
cd /home/thsxw/cl722_supp04_20261129
for path in /home/thsxw/cl722_supp04_20261129/direct_io_random16g.bin /mnt/toshiba/allen0814/cl722_supp04_20261129/direct_io_random16g.bin; do
    if [[ -f "$path" ]]; then stat -c 'SUPP04_SYNTHETIC_PROGRESS %n %s %y' "$path"; fi
done
printf 'SUPP04_241_BUILD_KEY_LINES_BEGIN\n'
rg -n 'def process_data_chunk|create_group|sample_id|data_to_store|scenario_id.*obj|dataset_name.*scenario' src/unitraj/datasets/base_dataset.py | head -n 36
date -Ins

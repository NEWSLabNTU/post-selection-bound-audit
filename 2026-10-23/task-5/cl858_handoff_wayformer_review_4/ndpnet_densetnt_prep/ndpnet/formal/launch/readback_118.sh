set -eu
R=/home/thsxw/ndpnet_womd_prep_20261202
OUT="$R/formal_06_07"
C=/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final
STORE=/mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store
date --iso-8601=seconds
hostname
nvidia-smi --query-gpu=index,uuid,name,memory.total,memory.used,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_gpu_memory --format=csv,noheader
ps -u "$(id -u)" -o pid,ppid,stat,comm,args | awk '/ndpnet/ && !/awk/ {print}'
if test -e "$OUT"; then
    echo "RUN_ROOT_EXISTS $OUT"
    ls -la "$OUT"
else
    echo "RUN_ROOT_ABSENT $OUT"
fi
sha256sum "$R/ndpnet/formal/train_womd.py" "$R/full_build_receipt.json" "$C/membership.jsonl" "$C/order_20261006.jsonl" "$C/order_20261007.jsonl"
df -B1 "$STORE" "$R"
ls "$STORE"/training-*.sqlite | wc -l

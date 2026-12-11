set -eu
R=/home/thsxw/ndpnet_womd_prep_20261202
N=/home/thsxw/labdrive_home
D="$N/ndpnet_densetnt_womd_train_20261202/training"
C=/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202
STORE=/mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store
cd "$R"
export TMPDIR="$R/tmp" XDG_CACHE_HOME="$R/cache" TORCH_HOME="$R/cache/torch" MPLCONFIGDIR="$R/cache/mpl" PYTHONPATH="$R/deps" PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=""
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
nvidia-smi --query-gpu=index,uuid,memory.free --format=csv,noheader
df -B1 "$STORE"
getconf _NPROCESSORS_ONLN
for m in membership order_20261006 order_20261007 order_20261008; do
    test -r "$C/final/$m.jsonl"
    stat --printf='cohort_bytes %s %n\n' "$C/final/$m.jsonl"
done
if test -f "$C/final/selection.json"; then stat --printf='cohort_bytes %s %n\n' "$C/final/selection.json"; fi
stat --printf='%s\n' "$C"/shards/*.json | awk '{b+=$1} END {print "shard_selection_files", NR, "bytes", b}'
PY=/home/thsxw/cl820/cl823/venv/bin/python
"$PY" -u "$R/ndpnet/formal/build_training_set.py" "$D" "$D/SHA256SUMS_RAW_TRAIN.txt" "$C" "$R/densetnt/executor/records/scenario_descriptor_set.pb" "$STORE" "$R/full_build_receipt.json" --workers 4
cat "$R/full_build_receipt.json"


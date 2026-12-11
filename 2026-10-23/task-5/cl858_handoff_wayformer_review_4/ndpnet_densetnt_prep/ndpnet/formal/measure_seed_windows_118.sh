set -eu
R=/home/thsxw/ndpnet_womd_prep_20261202
C=/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final
STORE=/mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store
OUT="$R/memory_two_windows"
PY=/home/thsxw/cl820/cl823/venv/bin/python
cd "$R"
export TMPDIR="$R/tmp" XDG_CACHE_HOME="$R/cache" TORCH_HOME="$R/cache/torch" MPLCONFIGDIR="$R/cache/mpl" PYTHONPATH="$R/deps" PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export CUDA_VISIBLE_DEVICES=GPU-24d17003-cd42-7adc-fa80-2da689e6f151
test -s "$R/full_build_receipt.json"
nvidia-smi --query-gpu=uuid,name,memory.total,memory.free --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_gpu_memory --format=csv,noheader
mkdir "$OUT"
"$PY" -u "$R/ndpnet/formal/select_memory_windows.py" "$STORE" "$C" "$OUT/windows.json"
for window in prefix heavy; do
    for seed in 20261006 20261007 20261008; do
        start=0
        if test "$window" = heavy; then
            start=$("$PY" -c 'import json,sys; print(json.load(open(sys.argv[1]))[sys.argv[2]]["first_row"])' "$OUT/windows.json" "$seed")
        fi
        sha256sum "$C/order_${seed}.jsonl"
        echo "BEGIN_SEED $seed $window $start"
        "$PY" -u "$R/ndpnet/formal/train_womd.py" "$STORE" "$C" "$seed" "$OUT/$window/$seed" --batch-size 8 --accumulate 4 --workers 2 --accelerator gpu --measure-four-updates --measure-start-row "$start"
        cat "$OUT/$window/$seed/training_config.json"
    done
done

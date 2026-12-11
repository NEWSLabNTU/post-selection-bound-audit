set -eu
R=/home/thsxw/ndpnet_womd_prep_20261202
C=/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final
STORE=/mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store
cd "$R"
export TMPDIR="$R/tmp" XDG_CACHE_HOME="$R/cache" TORCH_HOME="$R/cache/torch" MPLCONFIGDIR="$R/cache/mpl" PYTHONPATH="$R/deps" PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export CUDA_VISIBLE_DEVICES=GPU-24d17003-cd42-7adc-fa80-2da689e6f151
PY=/home/thsxw/cl820/cl823/venv/bin/python
test -s "$R/full_build_receipt.json"
nvidia-smi --query-gpu=uuid,name,memory.total,memory.free --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_gpu_memory --format=csv,noheader
for seed in 20261006 20261007 20261008; do
    sha256sum "$C/order_${seed}.jsonl"
    echo "BEGIN_SEED $seed"
    "$PY" -u "$R/ndpnet/formal/train_womd.py" "$STORE" "$C" "$seed" "$R/memory_four_updates/$seed" --batch-size 8 --accumulate 4 --workers 2 --accelerator gpu --measure-four-updates
    cat "$R/memory_four_updates/$seed/training_config.json"
done

set -eu
R=/home/thsxw/ndpnet_womd_prep_20261202
C=/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final
STORE=/mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store
export TMPDIR="$R/tmp" XDG_CACHE_HOME="$R/cache" TORCH_HOME="$R/cache/torch" MPLCONFIGDIR="$R/cache/mpl" PYTHONPATH="$R/deps" PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export CUDA_VISIBLE_DEVICES=GPU-24d17003-cd42-7adc-fa80-2da689e6f151
cd "$R"
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_gpu_memory --format=csv,noheader
PY=/home/thsxw/cl820/cl823/venv/bin/python
"$PY" -u "$R/ndpnet/formal/train_womd.py" "$STORE" "$C" 20261006 "$R/memory_fit_end_06" --batch-size 8 --accumulate 4 --workers 2 --accelerator gpu --measure-four-updates
cat "$R/memory_fit_end_06/gpu_memory.jsonl"

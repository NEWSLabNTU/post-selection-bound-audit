set -eu
R=/home/thsxw/ndpnet_womd_prep_20261202
N=/home/thsxw/labdrive_home
C=/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202
cd "$R"
export TMPDIR="$R/tmp" XDG_CACHE_HOME="$R/cache" TORCH_HOME="$R/cache/torch" MPLCONFIGDIR="$R/cache/mpl" PYTHONPATH="$R/deps" PYTHONDONTWRITEBYTECODE=1
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_gpu_memory --format=csv,noheader
export CUDA_VISIBLE_DEVICES=GPU-24d17003-cd42-7adc-fa80-2da689e6f151
PY=/home/thsxw/cl820/cl823/venv/bin/python
"$PY" "$R/ndpnet/formal/measure_storage.py" "$N/ndpnet_womd_prep_20261202/store" /mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store "$N/ndpnet_densetnt_womd_train_20261202/membership_v1/order_20261006.jsonl" "$C/shards/00008.json" "$R/storage_00008_clean" --reuse-copy


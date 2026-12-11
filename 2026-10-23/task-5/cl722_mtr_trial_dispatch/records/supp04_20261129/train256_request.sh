set -euo pipefail
set -C
umask 077
nvidia-smi -L
date -Ins
cd /home/thsxw/cl722_supp04_20261129
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export TMPDIR="$PWD/tmp" XDG_CACHE_HOME="$PWD/cache" XDG_CONFIG_HOME="$PWD/cache" MPLCONFIGDIR="$PWD/cache"
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True CUDA_CACHE_DISABLE=1
export PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet
timeout -k 15s 1200s /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B supp04_gpu_guard_241.py 256 '{"0.h5":{"bytes":426300738,"sha256":"bcb026f6226227cddd135092cc66ae3dcaf176bb45b9f4cc61b3e4f50114e2f8"},"file_list.pkl":{"bytes":706866,"sha256":"f3ef008b1b0f48c9badf42ed1460cff2c93f42f66d71671c37541fc84f840756"}}'
date -Ins

set -euo pipefail
nvidia-smi -L
date -Ins
cd /home/thsxw/cl722_supp04_20261129
printf '%s  %s\n' 41450d3f662fdb12cc4dbcbf9945da53f6f9c4697e05eb1b7ae5dddb62b78c16 supp04_womd_shard_241.py | sha256sum -c -
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export TMPDIR="$PWD/tmp" XDG_CACHE_HOME="$PWD/cache" MPLCONFIGDIR="$PWD/cache"
export PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet
timeout 1800s nice -n 15 ionice -c 2 -n 7 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B supp04_womd_shard_241.py
date -Ins

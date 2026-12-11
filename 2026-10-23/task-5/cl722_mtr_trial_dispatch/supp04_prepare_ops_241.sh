set -euo pipefail
umask 077
nvidia-smi -L
date -Ins
task=/home/thsxw/cl722_supp04_20261129
deployed=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
python=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export TMPDIR="$task/tmp" XDG_CACHE_HOME="$task/cache" XDG_CONFIG_HOME="$task/cache"
export MPLCONFIGDIR="$task/cache" TORCH_EXTENSIONS_DIR="$task/cache" CUDA_CACHE_DISABLE=1
export CUDA_VISIBLE_DEVICES='' CUDA_HOME=/usr/local/cuda-12.8 TORCH_CUDA_ARCH_LIST=12.0
export PYTHONDONTWRITEBYTECODE=1 MAX_JOBS=2
export PATH="$CUDA_HOME/bin:$PATH"
test -x "$CUDA_HOME/bin/nvcc"
cd "$task"
set -C
mkdir -m 700 src

manifest() (
    cd "$1"
    { printf '%s\0' setup.py; find unitraj -type f \( -name '*.py' -o -name '*.yaml' -o -name '*.yml' \
        -o -name '*.json' -o -name '*.toml' -o -name '*.cfg' -o -name '*.ini' -o -name '*.cu' \
        -o -name '*.cuh' -o -name '*.h' -o -name '*.cpp' -o -name '*.pkl' \) -print0; } |
        LC_ALL=C sort -z | xargs -0 sha256sum
)

printf '%s  %s\n' 9860bcbbf344d173a0f8ec3d7e8bb9f3455620720c728d28c31901a69514084b "$deployed/unitraj/models/mtr/MTR.py" | sha256sum -c -
manifest "$deployed" > source_deployed.sha256
cp -a -- "$deployed/setup.py" "$deployed/unitraj" src/
manifest "$task/src" > source_copied_before.sha256
cmp -- source_deployed.sha256 source_copied_before.sha256
printf 'SUPP04_SOURCE_COMPARE_PRE '; wc -l < source_deployed.sha256
cd src
timeout -k 15s 900s nice -n 19 ionice -c 2 -n 7 "$python" -B setup.py build_ext --inplace --force
cd "$task"
manifest "$task/src" > source_copied_after.sha256
cmp -- source_deployed.sha256 source_copied_after.sha256
printf 'SUPP04_SOURCE_COMPARE_POST '; wc -l < source_deployed.sha256
"$python" -B - "$task/src" <<'PY'
import hashlib
import importlib.util
import sys
from pathlib import Path

import torch

root = Path(sys.argv[1]) / 'unitraj/models/mtr/ops'
for name in ('knn', 'attention'):
    extension = name + '_cuda'
    paths = list((root / name).glob(extension + '*.so'))
    if len(paths) != 1:
        raise RuntimeError(f'{name}: compiled extension count={len(paths)}')
    path = paths[0]
    spec = importlib.util.spec_from_file_location(extension, path)
    operator = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(operator)
    print('SUPP04_OP', name, 'IMPORTED', path, 'sha256', hashlib.sha256(path.read_bytes()).hexdigest(), 'torch', torch.__version__)
PY
date -Ins
printf 'SUPP04_OPS_PREPARED\n'

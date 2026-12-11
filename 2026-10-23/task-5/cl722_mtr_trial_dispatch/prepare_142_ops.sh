nvidia-smi
set -eu
umask 077
task=/tmp3/thsxw_cl722_mtr_trial_20261128
deployed=/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch
date -Ins
df -B1 --output=target,size,used,avail /tmp3
test -f "$deployed/setup.py"
test -d "$deployed/unitraj/models/mtr/ops"
test -x /usr/local/cuda-12.8/bin/nvcc
mkdir -- "$task"
cd "$task"
mkdir -- src tmp cache
set -C
cat > prepare_ops_job.sh <<'JOB'
#!/usr/bin/env bash
set -euo pipefail
umask 077
task=/tmp3/thsxw_cl722_mtr_trial_20261128
deployed=/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch
python=/home/thsxw/cl464/venv310/bin/python
export TMPDIR="$task/tmp" XDG_CACHE_HOME="$task/cache" XDG_CONFIG_HOME="$task/cache"
export MPLCONFIGDIR="$task/cache" TORCH_EXTENSIONS_DIR="$task/cache" CUDA_CACHE_DISABLE=1
export CUDA_VISIBLE_DEVICES='' CUDA_HOME=/usr/local/cuda-12.8 TORCH_CUDA_ARCH_LIST=8.0
export PYTHONDONTWRITEBYTECODE=1 MAX_JOBS=2
export PATH="$CUDA_HOME/bin:$PATH"
cd "$task"

manifest() (
    cd "$1"
    { printf '%s\0' setup.py; find unitraj -type f \( -name '*.py' -o -name '*.yaml' -o -name '*.yml' \
        -o -name '*.json' -o -name '*.toml' -o -name '*.cfg' -o -name '*.ini' -o -name '*.cu' \
        -o -name '*.cuh' -o -name '*.h' -o -name '*.cpp' -o -name '*.pkl' \) -print0; } |
        LC_ALL=C sort -z | xargs -0 sha256sum
)

date -Ins
printf 'NICE '; ps -p "$$" -o ni=
printf 'IO '; ionice -p "$$"
manifest "$deployed" > source_deployed.sha256
cp -a -- "$deployed/setup.py" "$deployed/unitraj" src/
manifest "$task/src" > source_copied_before.sha256
cmp -- source_deployed.sha256 source_copied_before.sha256
printf 'SOURCE_COMPARE_PRE entries='; wc -l < source_deployed.sha256
cd src
"$python" -B setup.py build_ext --inplace
cd "$task"
manifest "$task/src" > source_copied_after.sha256
cmp -- source_deployed.sha256 source_copied_after.sha256
printf 'SOURCE_COMPARE_POST entries='; wc -l < source_deployed.sha256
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
    print('OP', name, 'IMPORTED', path, 'sha256', hashlib.sha256(path.read_bytes()).hexdigest(), 'torch', torch.__version__)
PY
date -Ins
printf 'OPS_PREPARED\n'
JOB

cat > prepare_ops_runner.sh <<'RUNNER'
#!/usr/bin/env bash
set -u
umask 077
cd /tmp3/thsxw_cl722_mtr_trial_20261128
timeout -k 15s 900s nice -n 19 ionice -c 2 -n 7 bash ./prepare_ops_job.sh
rc=$?
set -C
printf '%s rc=%s\n' "$(date -Ins)" "$rc" > prepare_ops_terminal.txt
exit "$rc"
RUNNER

nohup setsid bash ./prepare_ops_runner.sh </dev/null > prepare_ops.log 2>&1 &
printf '%s\n' "$!" > prepare_ops_launch_pid.txt
printf 'OPS_LAUNCH_REQUESTED launcher_pid=%s task=%s\n' "$!" "$task"
date -Ins

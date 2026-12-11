"""Stage the proposed history/map evaluator request locally for reviewer disposition."""

import hashlib
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = '/home/thsxw/cl722_supp06_20261129'
OUT = HERE / 'records/supp06_20261129'


def main():
    path = HERE / 'supp06_womd_eval_history_241.py'
    raw = path.read_bytes()
    compile(raw, path.name, 'exec')
    label = 'SUPP06_WOMD_HISTORY_SOURCE'
    if not raw.endswith(b'\n') or b'\r' in raw or label.encode() in raw:
        raise ValueError('Proposed evaluator source needs exact LF heredoc bytes')
    sha = hashlib.sha256(raw).hexdigest()
    body = f'''set -euo pipefail
nvidia-smi -L
date -Ins
umask 077
cd {ROOT}
set -C
test ! -e eval_history_map
printf '%s  %s\\n' 9c12bbdbb28e006afd42755215b92f2ec3dc4f346a4a6ad904674fef1f24a90f build_bindings.json \\
  88bea1269e51b378a5b682eee1ac7d8e31f49080ec1523d693baa826356f86f6 mtr_build.py \\
  34a330c11b44fe0aa6279fa4d50a17c66808534b6aeca6d582731eb573724475 supp06_pack_training.py | sha256sum -c -
cat > {path.name} <<'{label}'
'''.encode() + raw + f'''{label}
printf '%s  %s\\n' {sha} {path.name} | sha256sum -c -
mkdir -m 700 eval_runtime eval_runtime/tmp eval_runtime/cache
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export TMPDIR="$PWD/eval_runtime/tmp" XDG_CACHE_HOME="$PWD/eval_runtime/cache" MPLCONFIGDIR="$PWD/eval_runtime/cache" XDG_CONFIG_HOME="$PWD/eval_runtime/cache"
export PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet
ulimit -v 16777216
setsid nohup timeout 12h ionice -c3 nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B {path.name} > eval_runtime/build.log 2>&1 < /dev/null &
printf '%s\\n' "$!" > eval_runtime/build.pid
printf 'SUPP06_EVAL_LAUNCH_REQUESTED %s\\n' "$!"
date -Ins
'''.encode()
    dest = OUT / 'womd_eval_history_candidate_241.sh'
    with dest.open('xb') as f:
        f.write(body)
    print('SUPP06_EVAL_CANDIDATE_ONLY', sha, hashlib.sha256(body).hexdigest(), dest)


if __name__ == '__main__':
    main()

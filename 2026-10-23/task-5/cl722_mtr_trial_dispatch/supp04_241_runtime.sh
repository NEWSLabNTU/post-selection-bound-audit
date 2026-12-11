set -euo pipefail
nvidia-smi -L
date -Ins
C=/home/thsxw/unitraj_formal/code/task_CL129_formal_s20261008/configs/formal-s20261008-v1.json
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
timeout 20s "$P" -B - "$C" <<'PY'
import hashlib, json, shutil, sys
from pathlib import Path
import h5py
import torch

c = Path(sys.argv[1])
assert hashlib.sha256(c.read_bytes()).hexdigest() == '27b0ff96ce106289c77d9bd3433bc6f5c7142ae6538a5293e74cecc1c73d8791'
v = {k: r['value'] for k, r in json.loads(c.read_bytes())['fields'].items()}
src = Path(v['unitraj_root'])
selected = ('unitraj/datasets/base_dataset.py', 'unitraj/datasets/MTR_dataset.py', 'unitraj/models/mtr/MTR.py',
            'unitraj/ops/knn/setup.py', 'unitraj/ops/attention/setup.py')
evidence = {p: hashlib.sha256((src / p).read_bytes()).hexdigest() if (src / p).is_file() else 'absent' for p in selected}
print('SUPP04_241_ENV', json.dumps({'python': sys.executable, 'torch': torch.__version__, 'cuda_version': torch.version.cuda,
      'h5py': h5py.__version__, 'source_root': str(src), 'source_digests': evidence, 'nvcc': shutil.which('nvcc')}, sort_keys=True))
PY
if [[ -x /usr/local/cuda/bin/nvcc ]]; then /usr/local/cuda/bin/nvcc --version; fi
date -Ins

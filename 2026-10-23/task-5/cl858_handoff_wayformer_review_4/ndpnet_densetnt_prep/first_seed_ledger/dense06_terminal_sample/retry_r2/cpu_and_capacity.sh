set -eu
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
export TMPDIR="$W/runtime" PYTHONDONTWRITEBYTECODE=1
if test ! -d "$W/runtime/dense06_np1264"; then
 "$W/venv/bin/python" -m pip install numpy==1.26.4 --target "$W/runtime/dense06_np1264" --no-deps --only-binary=:all: --no-cache-dir
fi
(
export CUDA_VISIBLE_DEVICES= PYTHONPATH="$W/runtime/dense06_np1264" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 XDG_CACHE_HOME="$W/runtime" MPLCONFIGDIR="$W/runtime" TORCH_HOME="$W/runtime"
cd "$W/entry"
"$W/venv/bin/python" -B - <<'PY'
import sys,json,hashlib,datetime
from pathlib import Path
import numpy as np
from numpy._core.multiarray import _reconstruct
import torch
w=Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203')
assert np.__version__=='1.26.4' and str(w/'runtime/dense06_np1264') in np.__file__
print('NUMPY',np.__version__,np.__file__,flush=True)
sys.path.insert(0,str(w/'sources/densetnt/formal'))
import womd_dense,scenario_to_m2i,utils_cython
p=w/'checkpoints/densetnt/20261006/last.pt';r=json.loads((p.parent/'formal_20261006.complete.json').read_text());h=hashlib.sha256(p.read_bytes()).hexdigest()
assert h==r['checkpoint_sha256']=='3483cbf8639bfbacfd0acde5fe226f5d241a386bb371cdb0ea5c3004bc0a97ce'
s=torch.load(p,map_location='cpu',weights_only=False)
assert s['epoch']==r['epoch']==30 and s['run']==r['run']
assert s['run']==dict(seed=20261006,order_sha256='0ac5dd553f093291dc618f186bba06f6e3b7b1b9e0f6a9992a285342bead653d',members=387903,batch_size=16,updates_per_epoch=24244)
assert s['model'] and r['exit_code']==0
print('CPU_LOAD_PASS',json.dumps(dict(time=datetime.datetime.now().astimezone().isoformat(),sha256=h,epoch=s['epoch'],run=s['run'],tensors=len(s['model']))),flush=True)
PY
)
date -Is
nvidia-smi --query-gpu=uuid,name,memory.total,memory.free,memory.used,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader

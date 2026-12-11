set -eu
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
python3 -B - <<'PY'
from pathlib import Path
import difflib
w=Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203');p=w/'entry/predict_ledger_r4.py';s=p.read_text()
t=s.replace("Path('/home/thsxw/ndpnet_womd_prep_20261202')",f"Path('{w}/sources')").replace("Path('/home/thsxw/ndpnet_densetnt_dense_linux_20261202/run03')",f"Path('{w}/sources')")
(w/'entry/predict_ledger_133.py').write_text(t)
print(''.join(difflib.unified_diff(s.splitlines(True),t.splitlines(True),fromfile='r4',tofile='133')))
PY
cat > "$W/entry/run_ledger_133.sh" <<'SH'
#!/bin/bash
set -eu
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
MODEL=$1; SEED=$2; DEVICE=${3:-cuda:0}
case "$MODEL" in densetnt) NAME=last.pt;; ndpnet) NAME=epoch32.ckpt;; *) exit 2;; esac
case "$SEED" in 20261006|20261007) ;; *) exit 2;; esac
export TMPDIR="$W/runtime" XDG_CACHE_HOME="$W/runtime" XDG_CONFIG_HOME="$W/runtime" MPLCONFIGDIR="$W/runtime" TORCH_HOME="$W/runtime" CUDA_CACHE_PATH="$W/runtime"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd "$W/entry"
exec "$W/venv/bin/python" -B predict_ledger_133.py --model "$MODEL" --seed "$SEED" --checkpoint "$W/checkpoints/$MODEL/$SEED/$NAME" --inputs "$W/native_v1" --output "$W/ledger_${MODEL}_${SEED}" --device "$DEVICE"
SH
cat > "$W/entry/import_branch.py" <<'PY'
import sys,hashlib,json,importlib
from pathlib import Path
import torch
import predict_ledger_133,shared_actions,registered_pool,womd_roster
w=Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203')
print('RUNTIME',sys.executable,sys.version,torch.__version__,torch.version.cuda,flush=True)
from google.protobuf import descriptor_pb2,descriptor_pool,message_factory
raw=(w/'entry/scenario_descriptor_set.pb').read_bytes(); print('DESCRIPTOR',hashlib.sha256(raw).hexdigest(),flush=True)
branch=sys.argv[1]
if branch=='densetnt':
 sys.path.insert(0,str(w/'sources/densetnt/formal'))
 import womd_dense,scenario_to_m2i,utils_cython
 print('CYTHON',utils_cython.__file__,hashlib.sha256(Path(utils_cython.__file__).read_bytes()).hexdigest(),flush=True)
else:
 sys.path.insert(0,str(w/'sources/ndpnet/formal'))
 import womd_data,train_womd,torch_geometric
 from womd_data import native_scene,target_graph,SingleSceneFeatures,load_scenario
 from train_womd import build_model,center_prediction
 from torch_geometric.data import Batch
print('IMPORT_PASS',branch,flush=True)
PY

set -euo pipefail
nvidia-smi -L
date -Ins
cd /tmp3/thsxw_cl722_mtr_trial_20261128
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
timeout 26s /home/thsxw/cl464/venv310/bin/python -B - <<'PY'
import hashlib
import json
import pickle
import subprocess
from pathlib import Path

from trial_formal_config import formal_fields
from trial_guard import active_wayformer, read_bound

wayformer = active_wayformer()
print('CL722_FORMAL_RUN', json.dumps(wayformer, sort_keys=True), flush=True)
if wayformer['pid'] != 1040823:
    raise SystemExit('Formal Wayformer PID changed from the mount readback')
formal = Path(wayformer['config'])
if formal.parent != Path('/tmp3/thsxw_wf/formal_v3_2/configs'):
    raise SystemExit('Unexpected formal configuration path')
fields = formal_fields(formal, wayformer['config_sha256'])
target = lambda path: subprocess.check_output(['findmnt', '-n', '-T', str(path), '-o', 'TARGET'], text=True).strip()
roots = fields['train_roots']
print('CL722_FORMAL_CONFIG_TRAIN_ROOTS', json.dumps({'count': len(roots), 'mounts': sorted({target(x['h5_dir']) for x in roots})}))
for key in ('run_root', 'output_dir', 'run_dir', 'out_dir'):
    if isinstance(fields.get(key), str) and fields[key].startswith('/'):
        print('CL722_FORMAL_OUTPUT_MOUNT', key, target(fields[key]))

plan = read_bound(Path('trial_input_plan.json'), 'b4d7746b16f46fa8a164b593b9c5ed7d8b87d816f68464e2f0376625a0cd9acc')
print('CL722_FORMAL_TIMING_MOUNT', target(plan['wayformer_timing_path']))
raw = Path('file_list.pkl').read_bytes()
expected = plan['products']['MTR']['file_list.pkl']['expected_sha256']
actual = hashlib.sha256(raw).hexdigest()
if actual != expected:
    raise SystemExit('Batch 0001 manifest does not match the bound digest')
table = pickle.loads(raw)
if not isinstance(table, dict):
    raise SystemExit('Batch 0001 manifest is not a map')
basenames = sorted({Path(entry['h5_path']).name for entry in table.values()})
if basenames != ['0.h5']:
    raise SystemExit('Unexpected HDF5 basename in MTR manifest')
print('CL722_MTR_BATCH_0001_MANIFEST', json.dumps({'count': len(table), 'sha256': actual, 'h5_basenames': basenames}))
PY
printf 'CL722_TASK_LARGE_FILES_BEGIN\n'
timeout 10s find . -xdev -maxdepth 4 -type f -size +32M -printf '%s %P\n' | sort -nr
date -Ins

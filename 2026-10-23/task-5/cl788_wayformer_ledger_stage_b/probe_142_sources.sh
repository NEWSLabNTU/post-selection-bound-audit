#!/usr/bin/env bash
set -eu
nvidia-smi -L
exec /usr/bin/python3 -I -S -B - <<'CL788_PY'
import datetime
import hashlib
import json
from pathlib import Path

root = Path('/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch')
config_root = Path('/home/thsxw/wf_train/configs')
names = (
    'unitraj/models/wayformer/wayformer.py',
    'unitraj/models/wayformer/wayformer_utils.py',
    'unitraj/models/base_model/base_model.py',
    'unitraj/utils/visualization.py',
    'unitraj/datasets/wayformer_dataset.py',
    'unitraj/datasets/base_dataset.py',
    'unitraj/datasets/common_utils.py',
    'unitraj/datasets/types.py',
    'unitraj/configs/config.yaml',
    'unitraj/configs/method/wayformer.yaml',
)
print('OBSERVED', datetime.datetime.now().astimezone().isoformat())
for name in names:
    path = root / name
    if path.resolve() != path or not path.is_file():
        print('MISSING_SOURCE', path)
        continue
    raw = path.read_bytes()
    print('SOURCE', path, hashlib.sha256(raw).hexdigest())
    for line in raw.decode().splitlines():
        if line.startswith(('import ', 'from ', 'past_len:', 'future_len:')):
            print('DEPENDENCY', name, line)

for seed in (20261006, 20261007):
    path = config_root / ('formal-s%d-v1.json' % seed)
    if path.resolve() != path or not path.is_file():
        print('MISSING_CONFIG', path)
        continue
    raw = path.read_bytes()
    config = json.loads(raw)
    selected = ('unitraj_root', 'upstream_config_yaml', 'method_yaml', 'bound_source_sha256')
    print('TRAIN_CONFIG', path, hashlib.sha256(raw).hexdigest(),
          json.dumps({key: config[key] for key in selected if key in config}, sort_keys=True))

state_path = Path('/tmp3/thsxw_wf/formal_v3_2/daemon_state.json')
state = json.loads(state_path.read_bytes())
status = state.get('runs', {}).get('formal-s20261008-v1', {})
keys = ('state', 'result', 'started', 'ended', 'card')
print('SEED_08_DAEMON', json.dumps({key: status[key] for key in keys if key in status}, sort_keys=True))
p = Path('/tmp3/thsxw_wf/train/formal-s20261008-v1/RUN_LINEAGE.jsonl')
if p.is_file():
    before = p.stat()
    lines = [line for line in p.read_bytes().splitlines() if line.strip()]
    after = p.stat()
    if lines and (before.st_size, before.st_mtime_ns) == (after.st_size, after.st_mtime_ns):
        last = json.loads(lines[-1])
        keys = ('epoch', 'epoch_completed', 'event', 'checkpoint_path', 'checkpoint_sha256', 'sha256')
        print('SEED_08_LINEAGE', len(lines), json.dumps({k: last[k] for k in keys if k in last}, sort_keys=True))
CL788_PY

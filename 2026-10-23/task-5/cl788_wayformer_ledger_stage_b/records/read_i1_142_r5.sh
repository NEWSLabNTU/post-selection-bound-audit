#!/usr/bin/env bash
set -eu
nvidia-smi -L
exec /usr/bin/python3 -I -S -B - <<'CL788_PY'
from datetime import datetime
from hashlib import sha256
from pathlib import Path

root = Path('/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch')
model = root / 'unitraj/models/wayformer/wayformer.py'
base = root / 'unitraj/datasets/base_dataset.py'
def bound(path, expected):
    data = path.read_bytes()
    got = sha256(data).hexdigest()
    print(f'I1_SHA {path} observed={got} expected={expected}')
    if got != expected:
        raise ValueError(f'bound source moved: {path}')
    return data

print('I1_OBSERVED', datetime.now().astimezone().isoformat())
bound(model, '98c0ea8b7ce3e047e4cc6bfe225947e2e435fa9a3dbc4886e03eb0cdaf46f873')
lines = bound(base, 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3').decode('utf-8').splitlines()
start = next(i for i, line in enumerate(lines) if 'object_dist_to_center = np.linalg.norm' in line)
for i in range(start-1, min(len(lines), start+14)):
    if 'future' not in lines[i] and 'center_gt' not in lines[i]:
        print(f'I1_SOURCE {base}:{i+1} {lines[i]}')
CL788_PY

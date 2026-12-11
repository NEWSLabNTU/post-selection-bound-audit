#!/usr/bin/env bash
set -eu
nvidia-smi -L >/dev/null
date -Iseconds
exec /usr/bin/python3 -I -S -B - <<'CL784_PY'
import hashlib
from pathlib import Path

root = Path('/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch').resolve()
files = {
    'unitraj/models/wayformer/wayformer.py': [(1, 265)],
    'unitraj/configs/method/wayformer.yaml': [(1, 150)],
    'unitraj/datasets/wayformer_dataset.py': [(1, 170)],
}
for name, ranges in files.items():
    target = (root / name).resolve()
    if not target.is_relative_to(root):
        raise ValueError('code path escaped recorded root')
    raw = target.read_bytes()
    lines = raw.decode('utf-8').splitlines()
    print('FILE', target, 'SHA256', hashlib.sha256(raw).hexdigest(), 'LINES', len(lines))
    for first, last in ranges:
        for idx in range(first, min(last, len(lines)) + 1):
            print(f'{idx}: {lines[idx-1]}')
CL784_PY

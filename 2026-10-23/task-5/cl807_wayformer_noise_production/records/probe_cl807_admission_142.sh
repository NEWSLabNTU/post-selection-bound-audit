#!/usr/bin/env bash
set -eu
nvidia-smi -L
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
df -B1 /tmp3 /home
exec /usr/bin/python3 -I -S -B - <<'CL807_PY'
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')
SEED = ROOT / 'seed_20261006'
CACHE = ROOT.parent / 'full01_20261130_s05/full/receive'
WF = Path('/tmp3/thsxw_wf')

def emit(title, value):
    print(title, json.dumps(value, sort_keys=True), flush=True)

def read(path):
    return json.loads(path.read_bytes())

def bind(path, expected):
    with path.open('rb') as handle:
        h = sha256()
        for chunk in iter(lambda: handle.read(1048576), b''):
            h.update(chunk)
    got = h.hexdigest()
    emit('CL807_IDENTITY', dict(path=str(path), observed=got, expected=expected, bytes=path.stat().st_size))
    if got != expected:
        raise ValueError(f'identity differs for {path}')

emit('CL807_CLOCK', datetime.now().astimezone().isoformat(timespec='seconds'))
bind(SEED/'formal/HEADER.json', '147e91e16a8f9c088a6388e3d7c236513ba743dfbffdc497620aa2707d294d7b')
bind(SEED/'formal/COMPLETE.json', '8897c29c25f65c56a68738b93ce7ed019e4a31204dc30271bf2cc2613033267a')
bind(SEED/'final_checkpoint.json', '1e5c598bd2827c0b1d2df6df92536ae9cbbbfdf8ccfa906ac300f537bfa76f54')
bind(CACHE/'INDEX.json', '7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d')
marker = read(SEED/'formal/COMPLETE.json')
emit('CL807_FORMAL', dict(marker=marker, index_bytes=(SEED/'formal/INDEX.json').stat().st_size))
train = read(WF/'formal_v3_2/daemon_state.json')['runs']['formal-s20261008-v1']
emit('CL807_TRAINER', {key: train[key] for key in ('state', 'pid', 'gpu', 'epoch') if key in train})

for seed in (20261006, 20261007, 20261008):
    work = ROOT/f'seed_{seed}'
    r7 = work/'certificate_r7_a01'
    statuses = {}
    for folder, filenames in ((work, ('initial.terminal.json', 'serial.terminal.json', 'DELIVERY.json')),
                              (r7, ('parallel.terminal.json', 'CERTIFICATE_RESULT.json', 'SERIAL_AUDIT.json'))):
        for filename in filenames:
            path = folder/filename
            if path.is_file():
                data = read(path)
                statuses[filename] = {k: data[k] for k in ('status', 'time', 'state', 'reason', 'method') if k in data}
    emit('CL807_CERTIFICATE', dict(seed=seed, status=statuses, formal_ready=(work/'formal/COMPLETE.json').is_file(),
                                  r7_present=r7.is_dir()))
emit('CL807_ADMISSION_PROBE_DONE', True)
CL807_PY

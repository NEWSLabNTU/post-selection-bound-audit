nvidia-smi
set -eu
date -Ins
hostname
id -un
/usr/bin/nice -n 19 /usr/bin/ionice -c 3 /usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
import hashlib
import json
import os
import statistics

def log(name, **fields):
    print(name, json.dumps(fields, sort_keys=True), flush=True)

root = Path('/tmp3/thsxw_wf')
state = json.loads((root / 'formal_v3_2/daemon_state.json').read_bytes())
def summary(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in ('pid', 'child_pid', 'train_pid', 'trainer_pid', 'seed', 'state', 'status') and isinstance(v, (int, str)):
                live = isinstance(v, int) and 'pid' in k and Path('/proc', str(v)).is_dir()
                log('TRAIN_STATE', key=k, value=v, pid_present=live)
            elif isinstance(v, (list, dict)):
                summary(v)
    if isinstance(obj, list):
        for v in obj:
            summary(v)
summary(state)
timing = root / 'train/formal-s20261008-v1/runs/38af0583069d4375a18e7f356c61f25f/timing_rank0.jsonl'
with timing.open('rb') as f:
    f.seek(max(0,timing.stat().st_size-32768))
    rows = [json.loads(s) for s in f.read().splitlines(keepends=True)[1:] if s.endswith(b'\n')]
last = rows[-60:]
log('GUARD', rows=len(last), epoch=last[-1]['epoch'], batch=last[-1]['batch_idx'],
    latest_median_s=statistics.median(r['batch_s'] for r in last), timing_mtime=timing.stat().st_mtime)
full = root / 'cl788/full02_20261130_r6/seed_20261006'
paired = root / 'cl788/rehearsal01_20261130_r4/rehearsal'
for name, path, expected in [
    ('formal', full/'formal', None),
    ('partial', full/'certificate_r7_a01/ledger', None),
    ('paired_formal', paired/'formal', 'b2fe50015f1cbdbb0fb3beb1d3188bd3d4478476f2b307399dca508d49b34ebb'),
    ('paired_certificate', paired/'certificate', '5a2ef077902182696c7946da886d517f9cc0b94ccb06085c98b6e276a415d749')]:
    if path.resolve() != path or not path.is_dir():
        raise ValueError('expected ledger directory: '+str(path))
    total = count = 0
    for dirname, dirs, names in os.walk(path, followlinks=False):
        for item in names:
            p = Path(dirname)/item
            if not p.is_symlink() and p.is_file():
                total += p.stat().st_size
                count += 1
    log('LEDGER', role=name, path=str(path), files=count, logical_bytes=total)
    if expected:
        index = path/'INDEX.json'
        if index.resolve() != index:
            raise ValueError('unexpected index location')
        data = index.read_bytes()
        observed = hashlib.sha256(data).hexdigest()
        log('PAIR_INDEX', role=name, expected=expected, observed=observed)
        if observed != expected:
            raise ValueError('paired index binding differs')
        for row in json.loads(data)['windows']:
            shard = path / (row['window_id']+'.npz')
            log('PAIR_SHARD', role=name, basename=shard.name, present=shard.is_file(),
                bytes=shard.stat().st_size)
PY

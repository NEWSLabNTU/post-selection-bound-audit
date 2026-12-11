nvidia-smi --query-gpu=index,pci.bus_id,memory.free --format=csv,noheader,nounits </dev/null || exit "$?"
set -eu
test "$(id -u)" = 1000090
exec /usr/bin/timeout 40s env CUDA_VISIBLE_DEVICES= /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY'
from datetime import datetime, timedelta, timezone
from pathlib import Path
import hashlib
import json
import os

base = Path('/mnt/disk1/thsxw/unitraj_av2_v1')
train = base / 'data/h5_trainorder'
job = base / 'code/task_CL107_formal_v3/job_payload.json'
frozen = base / 'code/task_CL107_formal_v3/frozen/frozen_roots.json'
output_parent = Path('/mnt/disk1/thsxw/cl417_exposure')
target = output_parent / 'cl799_train_20261130_01'


def report(label, value):
    print(label, json.dumps(value, sort_keys=True), flush=True)


def pinned(path, expected):
    if path.resolve(strict=True) != path or not path.is_file():
        raise ValueError(f'not a canonical input: {path}')
    data = path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    report('PIN', {'path': str(path), 'observed': digest, 'expected': expected})
    if digest != expected:
        raise ValueError(f'input binding differs: {path}')
    return json.loads(data)


report('HOST', {'time': datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds'),
                'hostname': os.uname().nodename, 'uid': os.getuid()})
roots = pinned(job, '384d90ef237ee84729d2ea2f7c5faf86c9f1e8ebf4cbd5774e6e93cd7f8e5363')['roots']
frozen_records = pinned(frozen, '8eeb9cdb413f206086e7b5a681dd414cc342c02ffc466cc01e44a1aab8beb668')['roots']
if isinstance(roots, dict):
    roots = list(roots.values())
by_id = {r['root_id']: r for r in frozen_records}
if set(by_id) != {r['root_id'] for r in roots}:
    raise ValueError('registered root inventory differs')
for r in roots:
    meta = by_id[r['root_id']]
    h5_root = Path(r['h5_dir'])
    h5 = h5_root / '0.h5'
    if (h5_root.parent != train or h5_root.name != r['root_id'] or h5.resolve(strict=True) != h5 or
            r['acceptance_state'] != 'COMMITTED' or any(r[k] != meta[k] for k in ('artifact_sha256','file_list_sha256'))):
        raise ValueError(f'unbound enrolled training input: {r["root_id"]}')
    report('TRAIN_ROOT', {'id': r['root_id'], 'h5_bytes': h5.stat().st_size,
                         'job_fields': sorted(r), 'frozen_fields': sorted(meta),
                         'job_staging_meta': {k: v for k, v in r.items()
                                              if 'provenance' in k or 'config' in k or 'writer' in k},
                         'frozen_staging_meta': {k: v for k, v in meta.items()
                                                 if 'provenance' in k or 'config' in k or 'writer' in k}})
if output_parent.resolve(strict=True) != output_parent or not output_parent.is_dir():
    raise ValueError('CL799 output parent is not canonical')
space = os.statvfs(output_parent)
report('VOLUME', {'parent': str(output_parent), 'target': str(target), 'exists': os.path.lexists(target),
                  'writable': os.access(output_parent, os.W_OK), 'available_bytes': space.f_bavail * space.f_frsize,
                  'available_inodes': space.f_favail, 'device': output_parent.stat().st_dev,
                  'training_device': train.stat().st_dev})
print('SITE243_READONLY_COMPLETE', flush=True)
PY

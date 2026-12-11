nvidia-smi --query-gpu=index,pci.bus_id,memory.free --format=csv,noheader,nounits </dev/null || exit "$?"
set -eu
test "$(hostname -s)" = newslab-server243
test "$(id -u)" = 1000090
exec /usr/bin/timeout 35s python3 -I -B -S - <<'PY'
from pathlib import Path
import hashlib
import json
import os

base = Path('/mnt/disk1/thsxw/unitraj_av2_v1')
job = base / 'code/task_CL107_formal_v3/job_payload.json'
root = Path('/mnt/disk1/thsxw/cl417_exposure/cl799_train_20261130_01')
plan = root / 'r4_selection.json'
plan_sha = '7ecb0d8b1e11deaed6df4588999a73ecaadef1f1942fcd8af114847e0e2cf97e'


def read_pinned(path, expected):
    if path.resolve(strict=True) != path or not path.is_file():
        raise ValueError(f'not canonical: {path}')
    raw = path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != expected:
        raise ValueError(f'identity differs: {path}')
    return json.loads(raw)


def emit(label, obj):
    print(label, json.dumps(obj, sort_keys=True), flush=True)


config = read_pinned(job, '384d90ef237ee84729d2ea2f7c5faf86c9f1e8ebf4cbd5774e6e93cd7f8e5363')
plans = read_pinned(plan, plan_sha)
roots = config['roots']
if isinstance(roots, dict):
    roots = list(roots.values())
if {r['root_id'] for r in roots} != set(plans['manifest_pins']):
    raise ValueError('root inventory differs')
emit('TRAIN_JOB_FIELDS', sorted(config))
fields = ('root_id', 'h5_dir', 'train_data_path', 'token', 'key_pattern', 'basis_kind', 'basis', 'repack',
          'content_sha_label', 'file_list_sha_label', 'provenance_sha256')
for r in roots[:2]:
    emit('ROOT_AUTHORITY', {key: r.get(key) for key in fields})
    emit('R4_MANIFEST_AUTHORITY', plans['manifest_pins'][r['root_id']])
for parent in (Path('/home/thsxw'), Path('/mnt/disk1/thsxw/cl417_exposure')):
    v = os.statvfs(parent)
    emit('DISK', {'path': str(parent), 'device': parent.stat().st_dev,
                   'available_bytes': v.f_frsize*v.f_bavail, 'writable': os.access(parent, os.W_OK)})
print('CACHE_AUTHORITY_METADATA_COMPLETE', flush=True)
PY

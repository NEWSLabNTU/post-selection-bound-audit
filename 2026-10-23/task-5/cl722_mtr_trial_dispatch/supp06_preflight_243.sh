set -euo pipefail
nvidia-smi -L
date -Ins
df -B1 --output=source,size,avail,target /mnt/disk1
printf 'SUPP06_NEW_ROOT_243 %s\n' /mnt/disk1/thsxw/cl722_supp06_20261129
test ! -e /mnt/disk1/thsxw/cl722_supp06_20261129
grep -E '^(MemAvailable|SwapFree):' /proc/meminfo
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
nice -n 19 ionice -c3 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'PY'
import hashlib, json, os
from pathlib import Path

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

wf = Path('/mnt/disk1/thsxw/cl447_wayformer_h5')
path = wf / 'inputs/wf_config_v4.json'
source = path.read_bytes()
assert digest(source) == 'b3b631b777baa5f71b4013b5123d6e414e4d0af1fb8966ef687f1f0409c901a0'
config = json.loads(source)
assert len(config['batches']) == 20
schema = {'recording_id', 'actual_anchor_timestamp_us', 'scenario_id', 'export_name', 'path', 'sha256'}
for batch in config['batches']:
    label = batch['batch_id']
    files = {}
    for kind in ('scene_manifest', 'dataset_mapping'):
        item = batch[kind]
        p = Path(item['path'])
        sha = digest(p.read_bytes()) if p.is_file() else None
        files[kind] = {'path': str(p), 'expected': item['sha256'], 'observed': sha}
    refs = []
    for suffix in ('', '-a2', '-a3'):
        item = wf / 'h5' / (label + '-wayformer-full' + suffix) / 'file_list.pkl'
        if item.is_file():
            refs.append({'path': str(item), 'sha256': digest(item.read_bytes())})
    present = 0
    rows = []
    shape = False
    if files['scene_manifest']['observed'] == files['scene_manifest']['expected']:
        doc = json.loads(Path(files['scene_manifest']['path']).read_bytes())
        rows = doc['scenes']
        shape = doc['batch_id'] == label and all(set(row) == schema for row in rows)
        for key in rows:
            if Path(key['path']).is_file():
                present += 1
    print('SUPP06_NUPLAN_SOURCE', json.dumps({'batch': label, 'scene_root': batch['scenario_root'], 'scenes': len(rows),
          'manifest_schema': shape, 'present_scenes': present, 'files': files, 'wf_refs': refs}, sort_keys=True), flush=True)
for tag, path in [('pilot_entry', '/mnt/disk1/thsxw/cl680_mtr_pilot/code/mtr_build.py'),
                  ('mtr_config', '/mnt/disk1/thsxw/cl680_mtr_pilot/inputs/mtr_read_config.json'),
                  ('nuplan_0001_manifest', '/mnt/disk1/thsxw/cl722_supp04_20261129/lzf768/file_list.pkl')]:
    p = Path(path)
    print('SUPP06_FILE', tag, path, digest(p.read_bytes()) if p.is_file() else None, flush=True)
for path in ['/mnt/disk1/thsxw/cl680_mtr_pilot/a/out/0.h5', '/mnt/disk1/thsxw/cl722_supp04_20261129/lzf768/0.h5']:
    p = Path(path)
    print('SUPP06_PRIOR_PRODUCT', path, p.stat().st_size if p.is_file() else None, flush=True)
PY
date -Ins

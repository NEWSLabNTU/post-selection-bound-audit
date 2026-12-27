"""Resolve one installed MTR config on 142 without a GPU and without starting anything (from parse_a0002.py of seed 06).
usage: venv python -B parse_142.py --kind train|segment --entry DIR --config FILE --sha256 H [--make-archive]"""
import argparse
import hashlib
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--kind', choices=('train', 'segment'), required=True)
ap.add_argument('--entry', type=Path, required=True)
ap.add_argument('--config', type=Path, required=True)
ap.add_argument('--sha256', required=True)
ap.add_argument('--make-archive', action='store_true')
a = ap.parse_args()


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def verify(b):
    if sha(b['path']) != b['sha256']:
        raise ValueError('Binding differs: ' + b['path'])


if sha(a.config) != a.sha256:
    raise ValueError('config digest differs')
doc = json.loads(a.config.read_bytes())
fields = {k: x['value'] for k, x in doc['fields'].items()}
for name, digest in fields['entry_code_sha256'].items():
    verify({'path': str(a.entry / name), 'sha256': digest})
sys.path.insert(0, str(a.entry))
import entry_config
import entry_ledger
import mtr_runtime

values = entry_config.resolve({k: v for k, v in doc.items() if k != 'mtr'}, a.kind)
entry_config.check_flow(values, a.kind, a.kind)
values['mtr'] = mtr_runtime.check_options(values, doc['mtr'], a.kind, {})
if a.kind == 'train':
    entry_ledger.load_formal_application(values)
for key in ('anchors', 'order'):
    verify(doc['mtr'][key])
for key in ('frozen_root_record', 'frozen_h_manifest', 'method_yaml', 'upstream_config_yaml'):
    verify(fields[key])
if a.kind == 'segment':
    verify(fields['segment']['sample_indices_file'])
for base, bindings in [(Path(fields['unitraj_root']), fields['bound_source_sha256']), (Path(fields['site_pth_bindings']['purelib']), fields['bound_import_sha256'])]:
    for name, digest in bindings.items():
        verify({'path': str(base / name), 'sha256': digest})
for row in fields['train_roots']:
    if not all((Path(row['h5_dir']) / n).is_file() for n in ('0.h5', 'file_list.pkl')):
        raise ValueError(row['root_id'])
root = Path('/tmp3/thsxw_mtr_formal')
free = shutil.disk_usage(root).free
if Path(fields['output_dir']).exists() or free < fields['local_budget']['quota_bytes'] + fields['local_budget']['free_floor_bytes']:
    raise ValueError('Attempt root already exists or reservation exceeds free space')
rep = doc['mtr']['replica']
mount_id = mtr_runtime.mount_identity(rep['mount'])
archive = Path(rep['path'])
if a.make_archive:
    archive.mkdir(exist_ok=True, parents=True)
if archive.resolve(strict=True) != archive or not archive.is_relative_to(Path(rep['mount']['path'])) or archive.stat().st_dev == root.stat().st_dev:
    raise ValueError('Archive path')
if any(archive.iterdir()):
    raise ValueError('Archive not empty')
with tempfile.NamedTemporaryFile(dir=archive, prefix='.cl829-write-', delete=True) as h:
    marker = os.urandom(64)
    h.write(marker)
    h.flush()
    os.fsync(h.fileno())
    if Path(h.name).read_bytes() != marker:
        raise ValueError('NAS readback differs')
if mount_id != mtr_runtime.mount_identity(rep['mount']):
    raise ValueError('Mount changed')
print('PARSED ' + json.dumps(dict(kind=a.kind, seed=values['seed'], run_identity=values['run_identity'], config_sha256=a.sha256, output_dir=fields['output_dir'],
                                  device=fields['required_process_env']['CUDA_VISIBLE_DEVICES'], bus=fields['gpu_bus_id'], archive=str(archive), roots=len(fields['train_roots']),
                                  rows=sum(r['h_count'] for r in fields['train_roots']), deterministic=values['deterministic'], purpose=doc['mtr']['purpose'],
                                  reference_backward=doc['mtr']['reference_backward'], entry_files=len(fields['entry_code_sha256']), free_bytes=free), sort_keys=True))

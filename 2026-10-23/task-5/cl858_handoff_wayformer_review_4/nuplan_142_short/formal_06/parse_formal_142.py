"""Resolve the installed 06 formal configuration on 142 before runtime initialization."""
import hashlib
import json
from pathlib import Path
import shutil
import sys

root = Path('/tmp3/thsxw_mtr_formal')
entry = root / 'nuplan_short_20261202_a/entry'
control = root / 'control/cl829-mtr-nuplan-s20261006'
config = control / 'MTR_NUPLAN_S20261006_CANDIDATE.json'
doc = json.loads(config.read_bytes())
fields = {k: x['value'] for k, x in doc['fields'].items()}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify(binding):
    if sha(Path(binding['path'])) != binding['sha256']:
        raise ValueError('Binding differs: ' + binding['path'])


for name, digest in fields['entry_code_sha256'].items():
    verify({'path': str(entry / name), 'sha256': digest})
sys.path.insert(0, str(entry))
import entry_config
import entry_ledger
import mtr_runtime

values = entry_config.resolve({k: v for k, v in doc.items() if k != 'mtr'}, 'train')
entry_config.check_flow(values, 'train', 'train')
values['mtr'] = mtr_runtime.check_options(values, doc['mtr'], 'train', {})
entry_ledger.load_formal_application(values)
for key in ('anchors', 'order'):
    verify(doc['mtr'][key])
for key in ('frozen_root_record', 'frozen_h_manifest', 'method_yaml', 'upstream_config_yaml'):
    verify(fields[key])
for base, bindings in [(Path(fields['unitraj_root']), fields['bound_source_sha256']),
                       (Path(fields['site_pth_bindings']['purelib']), fields['bound_import_sha256'])]:
    for name, digest in bindings.items():
        verify({'path': str(base / name), 'sha256': digest})
for row in fields['train_roots']:
    if not all((Path(row['h5_dir']) / name).is_file() for name in ('0.h5', 'file_list.pkl')):
        raise ValueError(row['root_id'])
free = shutil.disk_usage(root).free
if Path(fields['output_dir']).exists() or free < fields['local_budget']['quota_bytes'] + fields['local_budget']['free_floor_bytes']:
    raise ValueError('Attempt root already exists or reservation exceeds free space')
print(json.dumps(dict(status='parsed', seed=values['seed'], run_identity=values['run_identity'],
    config_sha256=sha(config), free_bytes=free, roots=len(fields['train_roots']),
    rows=sum(r['h_count'] for r in fields['train_roots']), application=values['formal_run_application'],
    receiver=doc['mtr']['replica']['receiver_ready'], registration=doc['mtr']['registration'],
    budget=values['local_budget'], interpreter=sys.executable, output_root=fields['output_dir'])))

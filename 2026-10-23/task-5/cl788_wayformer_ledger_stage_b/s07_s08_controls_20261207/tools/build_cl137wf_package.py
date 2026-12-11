"""Build the CL137 port package (cl137wf_s07.py + seed 07 control package files, byte for byte) and its plan request."""
from pathlib import Path
from hashlib import sha256
import json

T5 = Path(__file__).resolve().parents[3]
BASE = T5 / 'cl788_wayformer_ledger_stage_b/s07_s08_controls_20261207'
W = BASE / 'cl137wf'
S07 = BASE / 's07'
SUPP01 = T5 / 'cl807_wayformer_noise_production/SUPPLEMENT_01_CL807_S07_S08_GATES_LABEL_FREE_CONTROLS.md'
ROOT = '/tmp3/thsxw_wf/cl788/cl137wf_s07_20261207_01'


def sha(p):
    return sha256(Path(p).read_bytes()).hexdigest()


def load(p):
    return json.loads(Path(p).read_bytes())


m07 = load(S07 / 'PACKAGE_MANIFEST.json')
files = {'cl137wf_s07.py': W / 'cl137wf_s07.py'}
files.update({k: S07 / 'package' / k for k in m07 if k != 'controls_s07.py'})
P = W / 'package'
P.mkdir()
hashes = {}
for name, src in sorted(files.items()):
    t = P / name
    t.parent.mkdir(exist_ok=True)
    with t.open('xb') as f:
        f.write(src.read_bytes())
    hashes[name] = sha(t)
    if name != 'cl137wf_s07.py' and hashes[name] != m07[name]:
        raise ValueError('copied package file differs from the seed 07 manifest: ' + name)
r07 = load(S07 / 'EXECUTION_REQUEST.json')
dl = load(T5 / 'cl788_wayformer_ledger_stage_b/records/S07_DELIVERY_20261206.json')['artefacts']
step1 = load(BASE / 'records/STEP1_SUMMARY.json')
if not step1['all_files_match'] or not step1['speed']['all_R_equal_31L']:
    raise ValueError('step 1 summary is not clean')
formal = str(Path(dl['formal_index']['path']).parent).replace('\\', '/')
request = dict(schema='cl137wf-s07-inplace-v1', work=ROOT, seed=20261007, package_files=hashes,
               cache=r07['cache'], preflight=r07['preflight'], speed=r07['speed'],
               ledger=dict(path=formal, index_sha256=dl['formal_index']['sha256'], header_sha256=dl['formal_header']['sha256']),
               model_bindings=dict(path=ROOT + '/package/PRODUCTION_BINDINGS.json', sha256=hashes['PRODUCTION_BINDINGS.json']),
               original_control=dict(path=dl['model_check']['path'], sha256=dl['model_check']['sha256']),
               expected_windows=step1['speed']['speed_windows'], expected_replacements=step1['speed']['total_R'],
               batch_size=128, tolerance_m=1e-3, minimum_free_bytes=r07['minimum_free_bytes'],
               authorization=dict(dispatch=SUPP01.name, sha256=sha(SUPP01)))
if formal != '/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/formal':
    raise ValueError('formal ledger path is not the seed 07 formal folder')
with (W / 'PLAN_REQUEST.json').open('x', encoding='utf-8') as f:
    json.dump(request, f, sort_keys=True, indent=2, ensure_ascii=False)
    f.write('\n')
with (W / 'PACKAGE_MANIFEST.json').open('x', encoding='utf-8') as f:
    json.dump(hashes, f, sort_keys=True, indent=2)
    f.write('\n')
print(json.dumps(dict(files=hashes, plan_request_sha256=sha(W / 'PLAN_REQUEST.json'), expected_replacements=request['expected_replacements']), sort_keys=True))

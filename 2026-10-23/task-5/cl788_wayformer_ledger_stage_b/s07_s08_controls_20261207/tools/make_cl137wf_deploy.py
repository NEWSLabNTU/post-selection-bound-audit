"""Materialize the hashed CL137 port package on 142 and run its CPU-only plan mode (same form as seed 06's deployment)."""
from pathlib import Path
from hashlib import sha256
import base64, json

T5 = Path(__file__).resolve().parents[3]
W = T5 / 'cl788_wayformer_ledger_stage_b/s07_s08_controls_20261207/cl137wf'
ROOT = '/tmp3/thsxw_wf/cl788/cl137wf_s07_20261207_01'
manifest = json.loads((W / 'PACKAGE_MANIFEST.json').read_bytes())
payload = []
for name, wanted in manifest.items():
    raw = (W / 'package' / name).read_bytes()
    if sha256(raw).hexdigest() != wanted:
        raise ValueError(name)
    payload.append(dict(name='package/' + name, sha256=wanted, data=base64.b64encode(raw).decode()))
raw = (W / 'PLAN_REQUEST.json').read_bytes()
req = sha256(raw).hexdigest()
payload.append(dict(name='PLAN_REQUEST.json', sha256=req, data=base64.b64encode(raw).decode()))
body = '''#!/usr/bin/env bash
set -eu
umask 077
nvidia-smi -L
/usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from hashlib import sha256
import base64,json,os
root=Path('ROOTDIR')
payload=PAYLOAD
root.mkdir()
for row in payload:
    p=root/row['name'];p.parent.mkdir(parents=True,exist_ok=True)
    raw=base64.b64decode(row['data'])
    if sha256(raw).hexdigest()!=row['sha256']:raise ValueError('deployment payload differs')
    with p.open('xb') as f:f.write(raw);f.flush();os.fsync(f.fileno())
    if sha256(p.read_bytes()).hexdigest()!=row['sha256']:raise ValueError('landed bytes differ')
print('CL137WF_PACKAGE_DEPLOYED',json.dumps(dict(root=str(root),files=[dict(path=x['name'],sha256=x['sha256']) for x in payload]),sort_keys=True),flush=True)
PY
export CUDA_VISIBLE_DEVICES=''
export PYTHONDONTWRITEBYTECODE=1
export PYTHONHASHSEED=20261007
export PYTHONPATH=ROOTDIR/package:/home/thsxw/cl464/src/MetaDrive:/home/thsxw/cl464/src/ScenarioNet
exec /home/thsxw/cl464/venv310/bin/python -B ROOTDIR/package/cl137wf_s07.py plan --config ROOTDIR/PLAN_REQUEST.json --config-sha REQSHA
'''.replace('PAYLOAD', repr(payload)).replace('ROOTDIR', ROOT).replace('REQSHA', req)
with (W / 'deploy_plan_142.sh').open('x', encoding='utf-8', newline='\n') as f:
    f.write(body)
print('deployment_sha256', sha256((W / 'deploy_plan_142.sh').read_bytes()).hexdigest(), 'plan_request_sha256', req)

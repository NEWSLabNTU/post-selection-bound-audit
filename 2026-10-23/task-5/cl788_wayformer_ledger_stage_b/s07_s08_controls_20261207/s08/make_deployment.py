"""Materialize the already hashed package and prepare its input record, CPU only."""
from pathlib import Path
from hashlib import sha256
import base64,json
D=Path(__file__).parent
manifest=json.loads((D/'PACKAGE_MANIFEST.json').read_text());payload=[]
for name,wanted in manifest.items():
    raw=(D/'package'/name).read_bytes()
    if sha256(raw).hexdigest()!=wanted:raise ValueError(name)
    payload.append(dict(name='package/'+name,sha256=wanted,data=base64.b64encode(raw).decode()))
raw=(D/'PREPARE_REQUEST.json').read_bytes();wanted='40a21d97b84feb2e94d059ab295e77f1c3e7a9cb466ae35b536e16eb4eed4a25'
if sha256(raw).hexdigest()!=wanted:raise ValueError('request changed')
payload.append(dict(name='PREPARE_REQUEST.json',sha256=wanted,data=base64.b64encode(raw).decode()))
body='''#!/usr/bin/env bash
set -eu
umask 077
nvidia-smi -L
/usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from hashlib import sha256
import base64,json,os
root=Path('/tmp3/thsxw_wf/cl788/controls_s08_20261207_01')
payload=PAYLOAD
root.mkdir()
for row in payload:
    p=root/row['name'];p.parent.mkdir(exist_ok=True)
    raw=base64.b64decode(row['data'])
    if sha256(raw).hexdigest()!=row['sha256']:raise ValueError('deployment payload differs')
    with p.open('xb') as f:f.write(raw);f.flush();os.fsync(f.fileno())
    if sha256(p.read_bytes()).hexdigest()!=row['sha256']:raise ValueError('landed bytes differ')
print('S08_CONTROL_PACKAGE_DEPLOYED',json.dumps(dict(root=str(root),files=[dict(path=x['name'],sha256=x['sha256']) for x in payload]),sort_keys=True),flush=True)
PY
export CUDA_VISIBLE_DEVICES=''
export PYTHONDONTWRITEBYTECODE=1
export PYTHONHASHSEED=20261008
export PYTHONPATH=/tmp3/thsxw_wf/cl788/controls_s08_20261207_01/package:/home/thsxw/cl464/src/MetaDrive:/home/thsxw/cl464/src/ScenarioNet
exec /home/thsxw/cl464/venv310/bin/python -B /tmp3/thsxw_wf/cl788/controls_s08_20261207_01/package/controls_s08.py prepare --config /tmp3/thsxw_wf/cl788/controls_s08_20261207_01/PREPARE_REQUEST.json --config-sha 40a21d97b84feb2e94d059ab295e77f1c3e7a9cb466ae35b536e16eb4eed4a25
'''.replace('PAYLOAD',repr(payload))
with (D/'deploy_prepare_142.sh').open('x',encoding='utf-8',newline='\n') as f:f.write(body)
print('deployment_sha256',sha256((D/'deploy_prepare_142.sh').read_bytes()).hexdigest())

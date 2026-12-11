"""Bind exact execution request and foreground parent; no polling or inference."""
from pathlib import Path
from hashlib import sha256
import base64,json
D=Path(__file__).parent;rows=[]
for name,want in [('EXECUTION_REQUEST.json','79e6372a5d3555e471d8bbabc20023f40e876ccd0f3ae488eff4f45e2e19636f'),('run_controls_parent.py','90e8c7e3f2f9cd6f52e358f7fbc2eab7aedb1fd35f1ab5e23982652492740878')]:
    raw=(D/name).read_bytes()
    if sha256(raw).hexdigest()!=want:raise ValueError(name)
    rows.append(dict(name=name,sha256=want,data=base64.b64encode(raw).decode()))
body='''#!/usr/bin/env bash
set -eu
umask 077
nvidia-smi -L
/usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from hashlib import sha256
import base64,json,os
root=Path('/tmp3/thsxw_wf/cl788/controls_s08_20261207_01')
rows=ROWS
for row in rows:
    data=base64.b64decode(row['data'])
    if sha256(data).hexdigest()!=row['sha256']:raise ValueError('execution payload differs')
    with (root/row['name']).open('xb') as f:f.write(data);f.flush();os.fsync(f.fileno())
    if sha256((root/row['name']).read_bytes()).hexdigest()!=row['sha256']:raise ValueError('execution landing differs')
print('S08_CONTROL_EXECUTION_DEPLOYED',json.dumps([dict(name=x['name'],sha256=x['sha256']) for x in rows]),flush=True)
PY
exec /home/thsxw/cl464/venv310/bin/python -u -B /tmp3/thsxw_wf/cl788/controls_s08_20261207_01/run_controls_parent.py --request-sha 79e6372a5d3555e471d8bbabc20023f40e876ccd0f3ae488eff4f45e2e19636f --parent-sha 90e8c7e3f2f9cd6f52e358f7fbc2eab7aedb1fd35f1ab5e23982652492740878
'''.replace('ROWS',repr(rows))
with (D/'launch_controls_142.sh').open('x',encoding='utf-8',newline='\n') as f:f.write(body)
print('launch_script_sha256',sha256((D/'launch_controls_142.sh').read_bytes()).hexdigest())

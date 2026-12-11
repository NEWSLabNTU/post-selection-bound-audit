"""Bind exact execution request and foreground parent; no polling or inference."""
from pathlib import Path
from hashlib import sha256
import base64,json
D=Path(__file__).parent;rows=[]
for name,want in [('EXECUTION_REQUEST.json','30ba2a71dfa001126ee32eb69c0dfe358d039d6ea30e1e89d5dab2f65adf2747'),('run_controls_parent.py','7083205f5d5af8f84dd7d3c1cc4218c2e3c79f5447e82fb21e7ac0ac1e93c35b')]:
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
root=Path('/tmp3/thsxw_wf/cl788/controls_s06_20261205_01')
rows=ROWS
for row in rows:
    data=base64.b64decode(row['data'])
    if sha256(data).hexdigest()!=row['sha256']:raise ValueError('execution payload differs')
    with (root/row['name']).open('xb') as f:f.write(data);f.flush();os.fsync(f.fileno())
    if sha256((root/row['name']).read_bytes()).hexdigest()!=row['sha256']:raise ValueError('execution landing differs')
print('S06_CONTROL_EXECUTION_DEPLOYED',json.dumps([dict(name=x['name'],sha256=x['sha256']) for x in rows]),flush=True)
PY
exec /home/thsxw/cl464/venv310/bin/python -u -B /tmp3/thsxw_wf/cl788/controls_s06_20261205_01/run_controls_parent.py --request-sha 30ba2a71dfa001126ee32eb69c0dfe358d039d6ea30e1e89d5dab2f65adf2747 --parent-sha 7083205f5d5af8f84dd7d3c1cc4218c2e3c79f5447e82fb21e7ac0ac1e93c35b
'''.replace('ROWS',repr(rows))
with (D/'launch_controls_142.sh').open('x',encoding='utf-8',newline='\n') as f:f.write(body)
print('launch_script_sha256',sha256((D/'launch_controls_142.sh').read_bytes()).hexdigest())

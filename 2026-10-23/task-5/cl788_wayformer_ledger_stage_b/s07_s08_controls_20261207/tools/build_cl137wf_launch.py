"""Bind the read-back plan into RUN_REQUEST.json and write the port's foreground GPU launch script (form of seed 06's)."""
from pathlib import Path
from hashlib import sha256
import base64, json

T5 = Path(__file__).resolve().parents[3]
BASE = T5 / 'cl788_wayformer_ledger_stage_b/s07_s08_controls_20261207'
W = BASE / 'cl137wf'
ROOT = '/tmp3/thsxw_wf/cl788/cl137wf_s07_20261207_01'


def sha(p):
    return sha256(Path(p).read_bytes()).hexdigest()


raw = (BASE / 'records/DEPLOY_PLAN_CL137WF_RAW.txt').read_text(encoding='utf-8')
events = [json.loads(x.split(' ', 1)[1]) for x in raw.splitlines() if x.startswith('CL137WF_PLANNED ')]
if len(events) != 1:
    raise ValueError('exactly one plan event required')
plan_path = W / 'records/plan_01/PLAN.json'
plan = json.loads(plan_path.read_bytes())
req = json.loads((W / 'PLAN_REQUEST.json').read_bytes())
if (events[0]['plan']['sha256'] != sha(plan_path) or plan['config_sha256'] != sha(W / 'PLAN_REQUEST.json')
        or plan['total_replacements'] != req['expected_replacements'] or len(plan['windows']) != req['expected_windows']
        or plan['ledger_index_sha256'] != req['ledger']['index_sha256']):
    raise ValueError('read-back plan differs from the plan event or the request')
run = dict(req, plan_sha256=sha(plan_path), plan_request_sha256=sha(W / 'PLAN_REQUEST.json'))
with (W / 'RUN_REQUEST.json').open('x', encoding='utf-8') as f:
    json.dump(run, f, sort_keys=True, indent=2, ensure_ascii=False)
    f.write('\n')
rows = []
for name in ('RUN_REQUEST.json', 'run_cl137wf_parent.py'):
    data = (W / name).read_bytes()
    rows.append(dict(name=name, sha256=sha256(data).hexdigest(), data=base64.b64encode(data).decode()))
body = '''#!/usr/bin/env bash
set -eu
umask 077
nvidia-smi -L
/usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from hashlib import sha256
import base64,json,os
root=Path('ROOTDIR')
rows=ROWS
for row in rows:
    data=base64.b64decode(row['data'])
    if sha256(data).hexdigest()!=row['sha256']:raise ValueError('execution payload differs')
    with (root/row['name']).open('xb') as f:f.write(data);f.flush();os.fsync(f.fileno())
    if sha256((root/row['name']).read_bytes()).hexdigest()!=row['sha256']:raise ValueError('execution landing differs')
print('CL137WF_EXECUTION_DEPLOYED',json.dumps([dict(name=x['name'],sha256=x['sha256']) for x in rows]),flush=True)
PY
exec /home/thsxw/cl464/venv310/bin/python -u -B ROOTDIR/run_cl137wf_parent.py --request-sha REQSHA --parent-sha PARENTSHA
'''.replace('ROWS', repr(rows)).replace('ROOTDIR', ROOT).replace('REQSHA', rows[0]['sha256']).replace('PARENTSHA', rows[1]['sha256'])
with (W / 'launch_cl137wf_142.sh').open('x', encoding='utf-8', newline='\n') as f:
    f.write(body)
print(json.dumps(dict(run_request_sha256=rows[0]['sha256'], parent_sha256=rows[1]['sha256'], plan_sha256=run['plan_sha256'],
                      launch_sha256=sha(W / 'launch_cl137wf_142.sh')), sort_keys=True))

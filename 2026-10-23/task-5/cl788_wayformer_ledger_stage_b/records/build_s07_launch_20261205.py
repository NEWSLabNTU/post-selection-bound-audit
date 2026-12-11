"""Package exact local authorized bytes into one exclusive seed-07 deployment."""
from pathlib import Path
from hashlib import sha256
import base64,json

root=Path(__file__).resolve().parents[2]
task=root/'cl788_wayformer_ledger_stage_b'
specs=[('records/run_s07_missing_20261205.py','run_s07_missing_20261205.py','bd12392ae6bfbaf6afcd9f1ac74197d35b50921646a17798502abb30447ba47d'),
 ('DISPATCH_S07_MISSING_LEDGERS_20261205.md','DISPATCH_S07_MISSING_LEDGERS_20261205.md','91b2d7f9970ca6a14b56473f41d4a74470490bd850c257db89510b8bd156aaa1'),
 ('SUPPLEMENT_08_CL788_GPU1_RELEASED_TO_MTR.md','SUPPLEMENT_08_CL788_GPU1_RELEASED_TO_MTR.md','6599480d0cf9cb57d3336569cde1068130e496dfca9cac655035773ff089d685')]
payload=[]
for source,dest,want in specs:
    raw=(task/source).read_bytes()
    if sha256(raw).hexdigest()!=want:raise ValueError('local bytes differ: '+source)
    payload.append(dict(name=dest,sha256=want,data=base64.b64encode(raw).decode()))
p=root/'cl858_handoff_wayformer_review_4/wayformer_posttraining/PAIR_INPUT_BINDINGS.json';raw=p.read_bytes()
want='c0d18ea83d2421f579cf30f270bf1137475fe74cdc74a61592b22d7d6170bdcb'
if sha256(raw).hexdigest()!=want:raise ValueError('pair binding differs')
payload.append(dict(name='PAIR_INPUT_BINDINGS.json',sha256=want,data=base64.b64encode(raw).decode()))
body=r'''#!/usr/bin/env bash
set -eu
umask 077
nvidia-smi -L
nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader
df -B1 /tmp3
exec /usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from hashlib import sha256
import base64,json,os,subprocess
root=Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6');work=root/'seed_20261007'
sources={root/'bundle/run_full_ledger02.py':'af9c4aa2d19e32ee067dc50833e553f60f18f8bcfed8510a089c15e898da9b6a',
 root/'bundle_r7/run_full_ledger02_r7.py':'6815a2d805df3abd6d968bf29cfe462153d1fda2974ee7d213cdd011f6f7501d',
 root/'coordinate_full02.py':'237d592108b0317edeec2b768e895b8c46062726567ba118974888782650f518'}
for p,want in sources.items():
    if sha256(p.read_bytes()).hexdigest()!=want:raise ValueError('installed caller differs: '+str(p))
payload=PAYLOAD
for row in payload:
    if sha256(base64.b64decode(row['data'])).hexdigest()!=row['sha256']:raise ValueError('deployment payload differs')
work.mkdir()
for row in payload:
    p=work/row['name']
    with p.open('xb') as f:f.write(base64.b64decode(row['data']));f.flush();os.fsync(f.fileno())
    if sha256(p.read_bytes()).hexdigest()!=row['sha256']:raise ValueError('landed payload differs')
print('CL788_S07_EXACT_DEPLOYMENT',json.dumps(dict(directory=str(work),files=[dict(name=r['name'],sha256=r['sha256']) for r in payload]),sort_keys=True),flush=True)
command=['/home/thsxw/cl464/venv310/bin/python','-B',str(work/'run_s07_missing_20261205.py'),'launch','--self-sha','bd12392ae6bfbaf6afcd9f1ac74197d35b50921646a17798502abb30447ba47d']
subprocess.run(command,check=True,stdin=subprocess.DEVNULL)
PY
'''
body=body.replace('PAYLOAD',repr(payload))
out=task/'records/deploy_launch_s07_missing_20261205_01_142.sh'
with out.open('x',encoding='utf-8',newline='\n') as f:f.write(body)
print(json.dumps(dict(output=str(out),sha256=sha256(out.read_bytes()).hexdigest(),payload=[dict(name=r['name'],sha256=r['sha256']) for r in payload]),sort_keys=True))

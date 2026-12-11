"""Encode exact local authority/evidence/controller bytes for scoped deployment."""
from pathlib import Path
import base64
import hashlib
import json

T5=Path(__file__).resolve().parents[2]
TASK=T5/'cl788_wayformer_ledger_stage_b'
REMOTE='/tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_01'
files={
 'continuation.json':TASK/'CONTINUATION_S07_S08_20261206_01.json',
 'continue_s07_disposition_s08_certificate_20261206_01.py':TASK/'records/continue_s07_disposition_s08_certificate_20261206_01.py',
 'owner.json':TASK/'OWNER_S07_INCLUDE_20261206.json',
 'decision.json':TASK/'S07_PACKING_DISPOSITION_20261206.json',
 'investigation.json':TASK/'records/S07_PACKING_INVESTIGATION_20261206_01.json',
 'coordinator_review.md':TASK/'COORDINATOR_REVIEW_S07_PACKING_20261206.md',
 's08_authorization.md':TASK/'OWNER_AUTHORIZATION_S08_SEGMENTED_20261205.md',
}
configuration_sha='c05ffc7e915bcdb3683148de09d2b1f155123557f349c309abbe281f1f163102'
payload={name:dict(sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
 data=base64.b64encode(path.read_bytes()).decode()) for name,path in files.items()}
assert payload['continuation.json']['sha256']==configuration_sha
cfg=json.loads(files['continuation.json'].read_bytes())
assert cfg['controller_sha256']==payload['continue_s07_disposition_s08_certificate_20261206_01.py']['sha256']
for ref in cfg['payloads'].values():assert payload[Path(ref['path']).name]['sha256']==ref['sha256']
code='''#!/usr/bin/env bash
set -eu
CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 /home/thsxw/cl464/venv310/bin/python -I -B - <<'PY'
from pathlib import Path
from hashlib import sha256
import base64,json,os,subprocess
ROOT=Path(REMOTE_PATH)
payload=json.loads(PAYLOAD_LITERAL)
for name,row in payload.items():
    if Path(name).name!=name or sha256(base64.b64decode(row['data'])).hexdigest()!=row['sha256']:
        raise ValueError('deployment payload differs')
ROOT.mkdir()
for name,row in payload.items():
    with (ROOT/name).open('xb') as f:
        f.write(base64.b64decode(row['data']));f.flush();os.fsync(f.fileno())
    if sha256((ROOT/name).read_bytes()).hexdigest()!=row['sha256']:raise ValueError('deployed readback differs')
print('CL788_CONTINUATION_DEPLOYED',json.dumps(dict(directory=str(ROOT),files={k:v['sha256'] for k,v in payload.items()}),sort_keys=True),flush=True)
env=dict(os.environ,CUDA_VISIBLE_DEVICES='',PYTHONDONTWRITEBYTECODE='1')
script=ROOT/'continue_s07_disposition_s08_certificate_20261206_01.py'
for mode in ('adjudicate','launch08'):
    command=['/home/thsxw/cl464/venv310/bin/python','-B',str(script),mode,'--configuration-sha',CONFIGURATION_SHA]
    result=subprocess.run(command,env=env,stdin=subprocess.DEVNULL)
    print('CL788_CONTINUATION_SUBMISSION_STEP',json.dumps(dict(mode=mode,rc=result.returncode)),flush=True)
    if result.returncode:raise SystemExit(result.returncode)
PY
'''
code=code.replace('REMOTE_PATH',repr(REMOTE)).replace('PAYLOAD_LITERAL',repr(json.dumps(payload,sort_keys=True))).replace('CONFIGURATION_SHA',repr(configuration_sha))
out=TASK/'records/deploy_s07_disposition_s08_continue_20261206_01_142.sh'
with out.open('x',encoding='utf-8',newline='\n') as f:f.write(code)
print(str(out),hashlib.sha256(out.read_bytes()).hexdigest())

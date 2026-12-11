"""Verify exact current governing bytes against their adjacent PASS receipts."""
from hashlib import sha256
from pathlib import Path
import json

task=Path(__file__).resolve().parents[1]
names=['DISPATCH_CL807_WAYFORMER_NOISE_BUILD_AND_REHEARSAL_r4.md',
 'SUPPLEMENT_01_CL807_r4_DATA_VOLUME.md','SUPPLEMENT_02_CL807_r4_SFTP_DEPLOY.md',
 'SUPPLEMENT_03_CL807_r4_SCOPE_AND_RESUME.md','SUPPLEMENT_04_CL807_r4_RESTART_AFTER_THIRD_SEED.md',
 'RULING_CL807_STAGE_ORDER_20261130.md','RULING_CL807_STAGE_ORDER_20261130_ADDENDUM_01.md',
 'ACCEPTANCE_PLAN_CL807_R4_20261130.md']
for name in names:
    p=task/name
    digest=sha256(p.read_bytes()).hexdigest()
    q=p.with_name('CLAIMS_'+p.stem+'.txt')
    lines=q.read_text(encoding='utf-8-sig').splitlines()
    ok=lines[-1]=='RESULT: PASS' and 'draft sha256 after fill: '+digest in lines
    print('CL807_AUTHORITY',json.dumps(dict(file=name,sha256=digest,receipt=q.name,observed=ok,expected=True)))
    if not ok:raise ValueError('governing receipt differs: '+name)
print('CL807_FINAL_AUTHORITY_PASS files=8')

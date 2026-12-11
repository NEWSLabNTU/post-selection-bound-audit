set -eu
umask 077
r=/home/thsxw/cl812_s06_rehearsal_01
d="$r/dec05_pair_01"
mkdir -p "$d"
cd "$d"
test ! -e production_B10.json
echo eyJiaW5kaW5nIjp7ImNhY2hlX3NoYTI1NiI6IjdmNWJhMGM0ZjM5MTMxMmI4NjJlMzRlNTNhODg1ZTlkNzA3ZTdhODJlZmU2YjEwMzhiZGU4YTI2MTllYmQ5MGQiLCJjaGVja3BvaW50X3NoYTI1NiI6ImFlZTFiMzFjZTMwMmRkYzljMTA0MzdjZTZlMjAyODIyNmIyM2Q4YmRkY2Q5ZWY5ZjY2ZGI5ZTM1MDRmMzA1NmYiLCJjb2RlX3NoYTI1NiI6ImNmMTljMTk2YjY4YzQxNTIxZDAzN2MxOWFiYWE1ZjcxOTgyZmY3NTY4NjBlMTAyMTVmZTc1Nzc2MWVjMWM4YmYiLCJmb3JtYWxfc2hhMjU2IjoiMDAxMDE0MmRmNTA4ODExOTU5YmIyZDBmMzExMThjZTNiYmNkZmNkNjJlNmM2NDNiZDJhMjNlMGVmNTFhZmY5NSIsImlucHV0X3dpbmRvd19zZXRfc2hhMjU2IjoiZWNhMDA1ZjlkNmZkOWI5MjljZmUyNzBiYjFmNmE3MzE5YTI5MzE0YWM0ODQyYjRlZTQxNzFlZWQ4NDQ4ZTNhNiIsInNlZWQiOjIwMjYxMDA2fSwiZXZpZGVuY2UiOnsiaW5mb3JtYXRpdmUiOjEyODAwLCJvcmRlcl9zaGEyNTYiOiJmMjQ1MDQ5MTVjN2UzMTY5MzdhNDFkN2M5NDUwYTZjNzRkZTNkOWFkMGMxNmFjZDkwNmM3N2Y0NWQyYWQzOWQ2IiwicmF3X3NoYTI1NiI6IjZmZGJmYzRiZGRlNDNiZDg1MWM1NDFiNTFiYmY3MmRiMDI0ODA3YmRiNmIzYTM4ZDU3NzJjNGRjZWI3NTlkYWMifSwiZ2F0ZSI6IkIxMCIsInNjb3BlIjoicHJvZHVjdGlvbiIsInN0YXR1cyI6InBhc3MiLCJ3aW5kb3dfc2V0X3NoYTI1NiI6ImVjYTAwNWY5ZDZmZDliOTI5Y2ZlMjcwYmIxZjZhNzMxOWEyOTMxNGFjNDg0MmI0ZWU0MTcxZWVkODQ0OGUzYTYifQo= | base64 -d > production_B10.json
echo 'a4f2445a014dd2e0f3e2fb6b3d795eb9a64f1bbfbc11eb04af6cd5534c948886  production_B10.json' | sha256sum -c -
test ! -e production_RANK.json
echo eyJiaW5kaW5nIjp7ImNhY2hlX3NoYTI1NiI6IjdmNWJhMGM0ZjM5MTMxMmI4NjJlMzRlNTNhODg1ZTlkNzA3ZTdhODJlZmU2YjEwMzhiZGU4YTI2MTllYmQ5MGQiLCJjaGVja3BvaW50X3NoYTI1NiI6ImFlZTFiMzFjZTMwMmRkYzljMTA0MzdjZTZlMjAyODIyNmIyM2Q4YmRkY2Q5ZWY5ZjY2ZGI5ZTM1MDRmMzA1NmYiLCJjb2RlX3NoYTI1NiI6ImNmMTljMTk2YjY4YzQxNTIxZDAzN2MxOWFiYWE1ZjcxOTgyZmY3NTY4NjBlMTAyMTVmZTc1Nzc2MWVjMWM4YmYiLCJmb3JtYWxfc2hhMjU2IjoiMDAxMDE0MmRmNTA4ODExOTU5YmIyZDBmMzExMThjZTNiYmNkZmNkNjJlNmM2NDNiZDJhMjNlMGVmNTFhZmY5NSIsImlucHV0X3dpbmRvd19zZXRfc2hhMjU2IjoiZWNhMDA1ZjlkNmZkOWI5MjljZmUyNzBiYjFmNmE3MzE5YTI5MzE0YWM0ODQyYjRlZTQxNzFlZWQ4NDQ4ZTNhNiIsInNlZWQiOjIwMjYxMDA2fSwiZXZpZGVuY2UiOnsiRCI6NzU1NzQsIlIiOjI0ODQ2ODEsIlMwIjoyOTE1fSwiZ2F0ZSI6IlJBTksiLCJzY29wZSI6InByb2R1Y3Rpb24iLCJzdGF0dXMiOiJwYXNzIiwid2luZG93X3NldF9zaGEyNTYiOiJlY2EwMDVmOWQ2ZmQ5YjkyOWNmZTI3MGJiMWY2YTczMTlhMjkzMTRhYzQ4NDJiNGVlNDE3MWVlZDg0NDhlM2E2In0K | base64 -d > production_RANK.json
echo 'bed878e8b237d03083577d8aa277e9342cb7fd808422adde9b9cc98a4a4b9a67  production_RANK.json' | sha256sum -c -
test ! -e fixture.py
cat > fixture.py <<'CL812'
"""Executed on 241 with the unchanged CL812 bundle on PYTHONPATH."""
from copy import deepcopy
from rehearse import BUNDLE, ROOT, F3_INPUTS, FORMAL_SHA, ref, read, new, invoke, stamp_input
from preconditions import ledger_from
from f3_inputs import load_sources
import h5py
import numpy as np
import sys

inputs = ROOT/'dec05_pair_01'
run = inputs/'run'
prod = ROOT.parent/'cl812_s06_production_01'
if sys.argv[1]=='fixture':
    run.mkdir(mode=0o700)
    formal=dict(path=str(ROOT/'ledgers/formal'),sha256=FORMAL_SHA)
    ledger=ledger_from(formal,'formal')
    groups=ref(prod/'groups.json')
    assert groups['sha256']=='9fad0f6727af72800210fe1d81eac018b80124a301096d5979bea52abd4add8c'
    names=read(groups['path'])
    assert len(names)==len(ledger.windows)==2915
    _,_,_,matched,_=load_sources(read(F3_INPUTS))
    with h5py.File(run/'synthetic.h5','x') as h:
        for row in ledger.windows:
            gt=np.zeros((60,4),dtype=np.float32)
            if row['key']['recording_id'] in matched:
                t,p,top=ledger.read_predictions(row)
                gt[:,:2]=t[0,top[0],:,:2]
            group=h.create_group(names[row['window_id']])
            group.create_dataset('center_gt_trajs',data=gt)
            group.create_dataset('center_gt_trajs_mask',data=np.ones(60,dtype=bool))
    (run/'ACCESS_LOG.md').write_bytes((BUNDLE/'log-format.md').read_bytes())
    reg=new(run/'registration.json',dict(split='synthetic',seed=20261006,purpose='December 5 full pair'))
    unlocks={k:new(run/(k+'.unlock.json'),dict(registration_sha256=reg['sha256'],registration_path=reg['path'],
             purpose=k,phrase='DEV-UNBLIND:'+k+':'+reg['sha256'],constructed=True)) for k in ('minimum_usability_gate','scoring')}
    cfg=dict(formal=formal,run_root=str(run),split='synthetic',groups=groups,unlocks=unlocks,
             h5_path=str(run/'synthetic.h5'),h5_sha256=ref(run/'synthetic.h5')['sha256'],log=str(run/'ACCESS_LOG.md'),
             f3_inputs=ref(F3_INPUTS),rehearsal_list=False,cache='/home/thsxw/cl788/full01_20261130_s05/full/cache',
             receipts={k:ref(inputs/('production_'+k+'.json')) for k in ('RANK','B10')})
    invoke(run,'A1','a1',stamp_input(deepcopy(cfg),run,'A1'))
    cfg['a1']=ref(run/'A1.primary/A1.json')
    assert cfg['a1']['sha256']==ref(prod/'A1.primary/A1.json')['sha256']=='5b9acfa2865f6d51fc5ab2d7dbf5bf7414d25fe34c6a5f71f9d1c004612279c9'
    cfg['identities_sha256']=read(cfg['a1']['path'])['identities_sha256']
    invoke(run,'F3','f3',stamp_input(deepcopy(cfg),run,'F3'))
    cfg['receipts']['F3']=ref(run/'F3.primary/F3.json')
    assert read(cfg['receipts']['F3']['path'])['passed'] is True
    new(run/'base.json',cfg)
else:
    cfg=read(run/'base.json')
    cfg.update(certificate=dict(path=str(inputs/'ledger'),sha256='f695e7267eb4c7720dbfd97dc10a0a4c5b301213e4539f47d09ad240732d2d09'),
               packing=ref(inputs/'compare/RECEIPT.json'))
    cfg['receipts']['disposition']=ref(inputs/'access_check.json')
    invoke(run,'score','score',stamp_input(cfg,run,'score'))

CL812
export PYTHONPATH="$r/candidate_01:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code"
export CUDA_VISIBLE_DEVICES="" PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
exec nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -Bu fixture.py fixture

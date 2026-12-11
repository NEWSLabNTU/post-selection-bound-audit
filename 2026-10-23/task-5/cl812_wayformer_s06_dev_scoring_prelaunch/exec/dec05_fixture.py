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

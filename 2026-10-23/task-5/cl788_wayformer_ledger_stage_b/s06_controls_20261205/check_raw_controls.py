"""Independently recompute batch coordinate extrema and verify T3 raw-file equality."""
from pathlib import Path
import argparse,json
import numpy as np
p=argparse.ArgumentParser();p.add_argument('directory');p.add_argument('index');p.add_argument('output');a=p.parse_args();D=Path(a.directory)
inv=json.loads(Path(a.index).read_text());hashes={r['path'].split('/controls_s06_20261205_01/',1)[1]:r['sha256'] for r in inv}
def load(n):
    with np.load(D/'batch'/n,allow_pickle=False) as f:return {k:f[k].copy() for k in f.files}
alone=load('alone.npz');maximum=0.;flips=0;per={}
for name in ('first','last','middle_reversed'):
    other=load(name+'.npz')
    delta=alone['trajectory'][:,:,:30,:2].astype(np.float64)-other['trajectory'][:,:,:30,:2].astype(np.float64)
    value=float((1000*np.linalg.norm(delta,axis=-1)).max());maximum=max(maximum,value)
    changes=np.flatnonzero(alone['top1']!=other['top1']);flips+=len(changes)
    for i in changes:
        probs=alone['probability'][i].astype(np.float64);q=other['probability'][i].astype(np.float64)
        margin=np.sort(probs)[-1]-np.sort(probs)[-2]
        if margin>2*np.max(np.abs(probs-q)):raise ValueError('unreachable raw Top-1 change')
    per[name]=dict(max_xy_mm=value,top1_changes=len(changes))
receipt=json.loads((D/'batch/CHANGED_BATCH_RECEIPT.json').read_text())
if abs(maximum-receipt['max_xy_mm'])>1e-12 or flips!=receipt['top1_flips']:raise ValueError('raw batch results differ from receipt')
t3hashes={arm:{name:hashes['t3/'+arm+'/'+name+'.npz'] for name in ('R0','R0prime','P1','P2','P3')} for arm in ('A','B')}
if any(len(set(v.values()))!=1 for v in t3hashes.values()):raise ValueError('T3 raw output file digests differ')
out=dict(result='PASS',independent_raw_max_xy_mm=maximum,top1_flips=flips,layouts=per,T3_all_five_files_identical_by_arm=t3hashes)
with Path(a.output).open('x',encoding='utf-8') as f:json.dump(out,f,sort_keys=True,indent=2);f.write('\n')
print(json.dumps(out,sort_keys=True))

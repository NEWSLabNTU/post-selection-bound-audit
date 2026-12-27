#!/bin/bash
set -eu
export CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 12 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY'
import csv,json,hashlib,math,sys
from pathlib import Path
from collections import Counter
import numpy as np
C=Path('/home/thsxw/cl131/formal_s20261007/cache_v2')
F=Path('/home/thsxw/cl131/policy_pipeline_v1_0/features/eval_windows.csv')
W=Path('/mnt/evo/thsxw/cl436_a_dev35_02/inputs/census/stage0/windows.jsonl')
sha=lambda x:hashlib.sha256(x).hexdigest()
header=sha((C/'HEADER.json').read_bytes())
assert header=='b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002',header
wsha=hashlib.sha256()
sc=set()
types=Counter()
for raw in W.open('rb'):
    wsha.update(raw)
    z=json.loads(raw)
    assert z['scenario_id'] not in sc
    sc.add(z['scenario_id'])
    obs=z['context']+z['outside']
    assert len(obs)==z['N'] and len(z['outside'])==z['L'] and len(z['context'])==z['context_occupancy']
    ids={str(o['track_id']) for o in obs}
    assert str(z['sdc_id']) not in ids and len(ids)==len(obs)
    for o in obs:
        ty=o['object_type']
        valid=o['current_valid']
        d=o['current_distance']
        assert type(valid)==bool and ((not valid and d is None) or (valid and math.isfinite(d) and d>=0))
        types[ty]+=1
assert wsha.hexdigest()=='968ef87069c6d46ab80eb243a2455bc9d039feb2e36bc44fff555be407f15bac'
assert types['VEHICLE']>0
print('STRUCTURE',len(sc),sorted(types),wsha.hexdigest(),flush=True)
index=C/'WINDOWS.jsonl'
rows=[json.loads(l) for l in index.open()]
ev=list(csv.DictReader(F.open()))
ref={e['window_id']:e for e in ev}
assert len(rows)==len(ev)==len(ref)==2915 and set(ref)==set(r['window_id'] for r in rows)
print('DEV',sys.version.split()[0],np.__version__,header,sha(index.read_bytes()),sha(F.read_bytes()),Counter(r['status'] for r in rows),flush=True)
def part(r,k,suf):
    p=C/r[k+'_file']
    assert p.parent==C/'w' and p.suffix==suf and not p.is_symlink()
    return p
out=[]
for r in rows:
    wid=r['window_id']
    e=ref[wid]
    b=part(r,'meta','.json').read_bytes()
    assert sha(b)==r['meta_sha256']
    m=json.loads(b)
    assert all(str(m[k])==e[k] for k in ['window_id','vehicle_day','recording_id','L_w','N_w'])
    assert r['status']=='cached'
    ids=m['slot_ids']+m['cand_ids']
    keep=[i for i,x in enumerate(ids) if x is not None]
    assert ids[0]==m['sdc_id'] and len(keep)==len(set(ids[i] for i in keep))==1+int(e['N_w'])
    assert len(m['cand_ids'])==int(e['L_w'])
    with np.load(part(r,'npz','.npz'),allow_pickle=False) as f:
        X=np.concatenate([f[v+'obj_trajs'][:,20,:9] for v in ('s0_','cand_')])
        V=np.concatenate([f[v+'obj_trajs_mask'][:,20] for v in ('s0_','cand_')]).astype(bool)
    assert len(ids)==len(X)==len(V) and V[0] and np.isfinite(X[V]).all()
    assert np.isin(X[V,6],[0,1]).all()
    dist=np.linalg.norm(X[:,:2].astype(float)-X[0,:2],axis=1)
    K=sum(int(V[i] and X[i,6]==1 and dist[i]<=30) for i in keep[1:])
    speed=float(e['ego_speed_t0_mps'])
    assert math.isfinite(speed) and speed>=0
    out.append([wid,e['vehicle_day'],e['recording_id'],e['city_stratum'],int(e['L_w']),speed,K])
for a in sorted(out):print(json.dumps(a,ensure_ascii=True,separators=(',',':')))
ks=sorted(a[-1] for a in out)
print('CUTS',len(out),ks[(len(out)-1)//3],ks[(2*len(out)-1)//3])
PY

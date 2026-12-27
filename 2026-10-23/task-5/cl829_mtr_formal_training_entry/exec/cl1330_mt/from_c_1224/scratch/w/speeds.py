import sys, numpy as np
from pathlib import Path
sys.path[:0]=sys.argv[2:4]
root=Path(sys.argv[1])
from fit29 import cache_build, independent
v=[];f=[];L=[]
for i in range(60):
    z=np.load(root/('native/%d.npz'%i))
    import json
    a=json.loads(str(z['about']))
    v.append(cache_build.ego_features(dict(obj_trajs=z['s0_obj_trajs'],obj_trajs_mask=z['s0_obj_trajs_mask']))['ego_speed_t0_mps']); f.append(independent.fold(a['stage']['scenario_id'])); L.append(len(a['outs']))
v,f,L=map(np.array,(v,f,L))
tier=np.where(v<9,0,np.where(v<16,1,2))
for t in range(3): print(t,(tier==t).sum(), 'replaceable by fold', [int(((tier==t)&(L>0)&(f==k)).sum()) for k in range(5)], 'max', v[tier==t].max() if (tier==t).any() else None)

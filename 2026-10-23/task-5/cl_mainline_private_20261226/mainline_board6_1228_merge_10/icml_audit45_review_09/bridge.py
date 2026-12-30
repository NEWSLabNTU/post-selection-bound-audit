"""Same median and same menu. Change the evaluation law, not the forecasts.
A fixed-parameter illustration for the exact ranking-versus-direct comparison, separate from any tuning or primary claim.
Also check a free F1 identity across all binary gate combinations in paired multi-frame examples.
python -B -u bridge.py"""
from math import dist,fsum,sqrt
import numpy as np,sys
print(sys.version,'numpy',np.__version__)
m=(4,0); candidates=[(5,0),(4,.8)]
point=min(candidates,key=lambda d:dist(d,m))
T=[(x,0) for x in [3,4,5] for _ in range(67)]
risk=lambda d,t:fsum(dist(d,z) for z in t)/len(t)
q=min(candidates,key=lambda d:risk(d,T))
print('expected Q=(5,0), M=(4,0.8) observed',q,point)
assert q==(5,0) and point==(4,.8)
for target in [T,[(5,0)]]:
    r,s,t=[risk(d,target) for d in [q,point,m]]
    got=[s-r,t-s,t-r]
    e=(2*sqrt(1.64)+.8)/3
    ex=[e-1,2/3-e,-1/3] if len(target)>1 else [sqrt(1.64),1-sqrt(1.64),1]
    print('target count',len(target),'ranking, nearest minus center gain, same-gate Q minus center gain: expected',ex,'observed',got)
    assert max(abs(a-b) for a,b in zip(ex,got))<1.e-13
    assert abs(got[0]+got[1]-got[2])<1.e-13
rng=np.random.default_rng(19012011)
y,q,mnear,med,direct=rng.normal(size=(5,2048,6,2))
L=lambda v:np.hypot(v[...,0],v[...,1]).mean(axis=1)
G=lambda v:L(y)-L(y-v)
for a in [0,1]:
    for b in [0,1]:
        full=G(a*q)-G(b*direct)
        accounting=a*(G(q)-G(mnear))+a*(G(mnear)-G(med))+(a*G(med)-b*G(direct))
        err=abs(full-accounting).max()
        print('gates',a,b,'expected 2048 examples and max gap <1e-12; observed',len(full),err)
        assert err<1.e-12
print('Synthetic only. The two estimated policies are not fitted here, and their performance is not inferred.')
"""Synthetic identities and support-only calculations. Reproduce with python -IB cl_mainline_reproducibility_20261220/theory.py."""
from pathlib import Path
import itertools, json
import numpy as np
import math
import hashlib
def eq(a,b):np.testing.assert_allclose(a,b,rtol=0,atol=1.e-10)
def out(k,*v):print(k,*[f'{s:.9f}' for s in v])
base=Path(__file__).resolve().parents[1]
b=(base/'cl989_keyan3_dispatch_womd_open_readings/exec/POST_READ_STDOUT.txt').read_bytes()
print('post aggregate',hashlib.sha256(b).hexdigest())
p=json.loads(b.decode('utf-8-sig').splitlines()[-1])
def sizes(key):
    ids=sorted(p['seeds'])
    h=np.array([p['seeds'][j][key]['support'] for j in ids])
    u=p['pool'][key]['support']
    tmin=max(0,h.sum()-2*u)
    tmax=min(h.min(),(h.sum()-u)//2)
    pair=h.sum()-u+np.array([tmin,tmax])
    out('event '+key+' total,union,all3-range,pair-sum-range, other included, iid fixed sizes in 4972',h.sum(),u,tmin,tmax,*pair,*(pair/h.sum()),sum(h[i]*h[j] for i in range(3) for j in range(i))/4972)
    return h,pair
a,paira=sizes('A')
g,pairg=sizes('G')
nullhi=max(g/a)**2*paira.max()
out('G paired intersection loose-independent ceiling given A, minimum enrichment',nullhi,pairg[0]/nullhi)
# No upper bound on sign agreement from Pearson correlation alone, even with marginal point summaries.
# A six-row (two triples with cyclic relabeling) mini witness. Cancel ties with half.
def transfer(x):
    return -np.mean([((x[:,i]<0)+.5*(x[:,i]==0))*x[:,j] for i in range(x.shape[1]) for j in range(x.shape[1]) if i!=j])
mini=[]
for r in [((-6,-1,3),(1,1,2)),((-6,1,1),(-1,2,3))]:
    d=np.array([np.roll(y,k) for y in r for k in range(3)])
    mini.append(d)
    out('toy transfer, sign agree, mean, negative part, common oracle',transfer(d),np.mean([d[:,j]*d[:,(j+1)%3]>0 for j in range(3)]),d.mean(),np.maximum(-d,0).mean(),np.maximum(-d.mean(1),0).mean())
eq(mini[0].sum(1),mini[1].sum(1));eq(np.sort(mini[0],axis=0),np.sort(mini[1],axis=0))
eq(np.cov(mini[0].T),np.cov(mini[1].T))
# For all integer samples on this grid, cross transfer <= common oracle minus a selection cost.
for k in [2,3,4,5]:
    grid=np.array(list(itertools.product((-3.,-1.,0,1.,3.),repeat=k)))
    loss=np.maximum(-grid,0).mean(1)
    mix=np.maximum(-grid.mean(1),0)
    calls=(grid<0)+.5*(grid==0)
    v=-(calls.sum(1)*grid.sum(1)-(calls*grid).sum(1))/(k*(k-1))
    eq((loss+(k-1)*v)/k,-calls.mean(1)*grid.mean(1))
    assert np.all((loss+(k-1)*v)/k<=mix+1.e-12)
    if k==3:
        # Decomposition of cross-regret for 3 seeds: uniform random different ordered pair.
        regret=np.mean([abs(grid[:,j])*abs(calls[:,j]-calls[:,i]) for i in range(3) for j in range(3) if j!=i],axis=0)
        eq(regret,loss-v)
        out('cross if common share=.20 or if nonnegative transfer, required common share',(.2*3-1)/2,1/3)
# H+/H- general proof with identical one-frame marginal distributions
for hp,hm in [(1.,0.),(1.,1.),(63.899,45.371),(75.106,51.398)]:
    r=6*hp-2*hm;c=8*hp-4*hm
    y=r*np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
    eq(y.mean(0),0)
    h=[]
    for x in [y,-y]:
        net=(abs(x)-abs(x-c)).mean(1)
        h.append(np.maximum(net,0).mean())
        assert net.mean()<=1.e-10
    eq(h,[hp,hm])
    out('illustration: h+,h-,r,c',*h,r,c)
# Fixed abscissa in shrinkage can beat both parents despite affine lower bound zero.
out('single frame |residual|=1, delta=-2: full,half,chord',1-abs(1-2),1-abs(1-1),.5*(1-abs(1-2)))
# Projection geometry: zero convention in registration; one-sided directional derivative differs
rng=np.random.default_rng(205)
e=rng.normal(size=(8000,2));e[:700]=0
b=rng.normal(size=e.shape)
r=np.linalg.norm(e,axis=1);v=np.linalg.norm(b,axis=1)
ip=(e*b).sum(1)/np.where(r>0,r,1.)
D=lambda t:r-np.linalg.norm(e+b*t,axis=1)
for t in [-1.,-.1,0,.2,.9,1.]:
    z=abs(t)*v
    g=-t*ip
    R=np.where(r>0,np.minimum(z*z/(2*np.where(r>0,r,1.)),2*z),2*z)
    assert np.all((g-R<=D(t)+1.e-11)&(D(t)<=g+1.e-11))
    right=-ip-(r==0)*v
    left=-ip+(r==0)*v
    assert np.all(D(t)<=t*(right if t>0 else left)+1.e-11)
out('at zero with unit step: g, D(1), right derivative, left derivative',0,-1,-1,1)
# shape factor: ties and missing fields not treated as events
out('effective raw sd / L needed for share 40 pct at b=0,.02,.13',*[math.sqrt((1-a*a)/.4) for a in [0,.02,.13]])
print('OK synthetic identities, support counts only')

"""Separate 30011 normal vs empirical calculation on the already specified synthetic cell."""
import hashlib
from pathlib import Path
import numpy as np
p9=Path(r'cl_mainline_private_20261226\cl_dg_1227\chain_and_floor_check.py').resolve()
src=p9.read_bytes()
print('r9 code',hashlib.sha256(src).hexdigest(),'expected','38f5b1ee65a246c3a77e23c1fc46f7707253a38d72e28aa2afb2f4366a2de86c')
assert hashlib.sha256(src).hexdigest()=='38f5b1ee65a246c3a77e23c1fc46f7707253a38d72e28aa2afb2f4366a2de86c'
src=src.decode('utf8').splitlines()
g={'__file__':str(p9),'__name__':'__main__'}
# Same functions and cell setup. Capture actual weight vectors instead of only values.
exec('\n'.join(src[8:27]+src[65:73]+['    return n,F,w,start,tune,err,V,pool,low60']),g)
t0=g['time'].time()
n,F,w,b,tune,err,V,pool,low60=g['cellrun'](30011,.20,'signal',60)
x=[np.r_[0,0,0,0,1.]]*2
starts=[w,b,x]+pool[:40]
allw=[w,b,x]+pool
print('n,F,starts,normal-list (expected 3247,6,43,+.0180)',n,F,len(starts),low60)
des=[]
for i,s in enumerate(starts):
    des.append(g['descent'](err,tune,V,s,n))
    if i+1 in (13,43):print('lowest normal formula after starts',i+1,min(z[0] for z in des),'expected first 13 approx -.0066')
a=np.column_stack([err(y)-V for y in allw+[z[1] for z in des]])
normal=a.mean(axis=0)-1.96*a.std(axis=0)/np.sqrt(n)
j=63+np.argmin(normal[63:])
print('selected via normal',j,'gain',a[:,j].mean(),'normal',normal[j])
for seed in [30011,20261227,270812]:
    rnd=np.random.default_rng(seed)
    y=rnd.multinomial(n,np.full(n,1/n),size=2000)@a/n
    lo=np.quantile(y,.025,axis=0)
    print('seed',seed,'fixed .025 paired: list excluding xV',lo[np.r_[0:2,3:63]].min(),'43 starts min',lo[:43].min(),'normal choice',lo[j],'all starts and results min',lo.min(),'most adverse fixed witness index',lo.argmin(),'prop27 endpoint <= every start?',lo[j]<=lo[:43].min())
print('synthetic only; first stream includes original 40 draws, two comparison streams independent; no lower bound for family established')
print('seconds',g['time'].time()-t0)
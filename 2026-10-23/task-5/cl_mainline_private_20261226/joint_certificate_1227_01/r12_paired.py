"""Independent audit on frozen synthetic columns. No model, no site or label. Version 12 code lines 11-51 used verbatim for checking."""
import sys,math,hashlib
from pathlib import Path
from fractions import Fraction as F
import numpy as np
p=Path(r'cl_mainline_private_20261226\cl_dg_1227\raw_column_bound_check.py').resolve()
raw=p.read_bytes(); dd=hashlib.sha256(raw).hexdigest()
print('r12 expected/seen','18ec31e76ad098b7abdba5dd3d5f852a0bc8800a48d2dcbc6e001acdcf337967',dd)
assert dd=='18ec31e76ad098b7abdba5dd3d5f852a0bc8800a48d2dcbc6e001acdcf337967'
ns={'__file__':str(p)}
exec('\n'.join(raw.decode('utf8').splitlines()[10:51]),ns)
fit,certify,old,width,move=[ns[k] for k in ['fit','certify','floor_of','width','move']]
print("Frozen stored-column case with actual replication, no compression. Same 100 scenes, folds, speed groups, 30 frames, three equal seeds. No precision changes. R12 functions imported without edits.")
n=100
G=np.ones((n,30,2));G[:,:,1]=0;G[:,20:,0]+=2.**-52
B=3*G; U=B.copy();U[:,20:,0]+=1/32
V=0.
fold=np.arange(n)%5; speed=(np.arange(n)//5)%2
draw=np.random.default_rng(270011).multinomial(n,np.ones(n)/n,2000)
wts=[0,1,2,3,4]; coefs=[3]*5
print("support counts per speed/fold",np.bincount(5*speed+fold).tolist(),"base weights",coefs)
print("exact exponent difference",F(float(B[0,-1,0]))-3*F(float(G[0,-1,0])))
print("old-ray exact witness per supported type ->",[(F(float(B[0,k,0]))*(2**47+1)-F(float(G[0,k,0]))*(3*2**47))-F(float(U[0,k,0])) for k in (0,-1)])
lo=np.zeros(2000);hi=np.zeros(2000);ll0=np.zeros(2000)
for k in [0,1]:
    cg=G[speed==k].reshape(-1,2)
    b=B[speed==k].reshape(-1,2);u=U[speed==k].reshape(-1,2)
    full=np.stack([cg,b],1)
    cg=cg[:,None,:]
    w,pr=fit(u,cg)
    piece=certify(u,cg,w)
    print('speed, point w, nominal interval after removal, undeleted floor',k,w,piece['low'],pr,certify(u,full,np.array([3.,0.]),(1,))['low'])
    for jj,c in enumerate(draw):
        nk=c[speed==k].sum()
        ct=np.repeat(c[speed==k],30)
        local,up=fit(u,cg,w=w,c=ct)
        lo[jj]+=nk/n*certify(u,cg,local,c=ct)['low']
        hi[jj]+=nk/n*up
        ll0[jj]+=nk/n*certify(u,full,np.array([3.,0.]),(1,),ct)['low']
print('with stored column: verified optimum 0, observed raw floors min/max & positive count',ll0.min(),ll0.max(),np.sum(ll0>0))
print('after r12:44 removal: count, nominal q.025 bound, max gap and cases over .001',np.sum(lo>0),np.quantile(lo,.025),max(hi-lo),np.sum((hi-lo)>.001))
print('If mixture IS defined exactly by 3*g (no first rounding), the reduced result is instead consistent with the correct different problem. That optimum:',float((F(1,32)+F(1,2**52))/3))
print('Held fixed S displacement = U and loss V=0. Base 3G, best signed G under exact ADE given 2/3 of frame weight at 3. Conditional example only, no confirmation about formation of production arms.')
print('size of delivered 9 x 100 x 4 synthetic check vs 7 x 100 x 600 x 4 reported grid',9*100*4,7*100*600*4)
print("End")
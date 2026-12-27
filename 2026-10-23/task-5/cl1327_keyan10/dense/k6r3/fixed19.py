"""Inside E9 only. All coordinates below are local metres. No refit inside cross."""
import numpy as np
from math import fsum,hypot
from .k6_method18 import Response

def check(v):
    if not v: raise ValueError('K6 identity/numeric mismatch')

def same(a,b):
    check(np.shape(a)==np.shape(b) and np.allclose(a,b,rtol=0,atol=1e-6)
          and np.isfinite(a).all() and np.isfinite(b).all())

def _local_pair(raw, index):
    # One sealed window, independent first maximum and top check for each row.
    rows=raw.bank.get(raw.index)
    def local(i):
        data=rows[i]
        top=max(range(6),key=data[360:366].__getitem__)
        check(top==data[366])
        return (data[:360].reshape(6,30,2)[top]-raw.origin)@raw.rot
    return local(0),local(index)

class Capture:
    def __init__(self,seed,lookup):
        self.seed,self.lookup,self.fixed=seed,lookup,{}
    def __call__(self,view,D,result,scenes,actions,targets):
        check(view not in self.fixed and len(scenes)==len(actions)==len(targets)==5858)
        y=np.stack(targets)
        rt=D['Rout'].copy()
        corr=D['c6_out'].copy()
        act=result.acted['S|F0']
        nact=result.acted['N6|F0']
        check(np.array_equal(nact,D['act6']) and not np.any(corr[~nact]))
        check(y.shape==rt.shape==corr.shape==(5858,30,2))
        delta=np.zeros_like(rt)
        oracle=np.empty((len(rt),3,30,2))
        support=[]
        for i,(row,a) in enumerate(zip(scenes,actions)):
            w=row['id']
            support.append((w,row['fold'],row['index'],row['lexical']))
            j=int(result.s_choice[i])
            rr=np.flatnonzero(a['kind']==2)
            check(-1<=j<len(rr) and (j>=0)==bool(act[i]))
            raw=self.lookup[w]
            ix=[k for k,key in enumerate(row['actions']) if key[0]=='R']
            check(len(rr)==len(ix))
            if j>=0:
                delta[i]=a['Y'][rr[j]]-a['Y'][0]
                check(ix[j]==rr[j] and row['actions'][ix[j]]==list(raw.keys[ix[j]]))
            # Second calculation independently takes the original top from six scores.
            if j>=0:
                z,u=_local_pair(raw,ix[j])
            else:
                z=raw.local(0)
                u=z
            ce=y[i]+rt[i]
            oracle[i]=ce,ce-corr[i],ce+(u-z)
        w4=result.totals['N6|F0']-result.baseline
        w2=result.totals['S|F0']-result.totals['N6|F0']
        self.fixed[view]=Fixed((self.seed,view,tuple(support)),y,rt,corr,delta,oracle,
                               np.column_stack((w4,w2)),int(act.sum()))

class Fixed:
    def __init__(self,key,y,r,c,d,other,diag,acted):
        self.key,self.y,self.r,self.c,self.d,self.other,self.diag,self.acted=key,y,r,c,d,other,diag,acted
        for a in (y,r,c,d,other,diag): a.setflags(write=False)
    def evaluate(self,target):
        err=self.r+(self.y-target)
        def ade(x): return 1000*np.linalg.norm(x,axis=2).mean(1)
        ce,n,s=ade(err),ade(err-self.c),ade(err+self.d)
        gain=np.column_stack((ce-n,n-s))
        alt=[]
        for arms,y in zip(self.other,target):
            a,b,c=[fsum(hypot(x-u,z-v) for (x,z),(u,v) in zip(path,y))*1000/30 for path in arms]
            alt.append((a-b,b-c))
        same(gain,alt)
        same(gain.mean(0),[fsum(a)/len(alt) for a in zip(*alt)])
        return gain

def cross(bg,plant):
    check(bg.key==plant.key)
    g00=bg.evaluate(bg.y)
    same(g00,bg.diag)
    if bg is plant: g11=g01=g10=g00
    else:
        g01=bg.evaluate(plant.y)
        g10=plant.evaluate(bg.y)
        g11=plant.evaluate(plant.y)
        same(g11,plant.diag)
    return np.stack([plant.diag,bg.diag,g11,g10,g01,g00],axis=-1)

def reduce_cells(arrays):
    # Average seeds first, never change the registered support.
    a=np.mean(arrays,axis=0)
    check(a.shape==(5858,2,6))
    v=a.mean(0)
    same(v[:,0],v[:,2]);same(v[:,1],v[:,5])
    return {k:Response(*map(float,x)) for k,x in zip(('W4','W2'),v)}

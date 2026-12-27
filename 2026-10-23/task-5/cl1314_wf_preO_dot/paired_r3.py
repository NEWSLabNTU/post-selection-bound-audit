"""Within approved scope only. Hold no truth, trajectories, residuals or decisions across workers."""
import numpy as np
from math import fsum
from types import SimpleNamespace as NS
from .eligibility_and_descriptive import descriptive_s0,descriptive_table
def need(x):
    if not x:raise ValueError("hold pair")
class Scalars:
    def __init__(self,native,ids,eps):
        self.native,self.ids,self.eps=native,tuple(ids),eps
        self.data=[];self.side=[];self.metric_rows=[];self.annotated=0;self.descriptive=None
    def view(self,seq):
        for i,(m,f,y,cv) in enumerate(seq):
            keys=tuple(m.physical)
            need(self.ids[i]==m.sid and len(set(keys))==len(keys))
            o=self.native.decode('WF',m.slots,m.outs,keys,f)
            quant=self.native.losses(o,y)
            loss=quant.J
            self.metric_rows.append(descriptive_s0(o,y,quant,self.eps))
            self.annotated+=int(m.has_annotation)
            # Observation-only read, per-mode temporary never crosses the worker.
            ade=1000*np.linalg.norm(o.q-np.asarray(y,dtype=float),axis=-1).mean(axis=-1)
            need(ade.shape==(len(keys),6) and np.isfinite(ade).all())
            pw=np.array([fsum(v) for v in (ade*o.p)])
            mn=ade.min(1)
            need(np.array_equal(mn,quant.minimum) and np.allclose(pw,quant.weighted,rtol=0,atol=1e-9))
            need(np.array_equal(loss,ade[np.arange(len(keys)),o.win]))
            self.side.append((m.sid,len(keys),pw,mn,o.win.copy(),float(loss[0]),float(pw[0]),float(mn[0])))
            ref=np.asarray([1000*fsum(np.hypot(*(q-y).T))/30 for q in o.Y])
            need(np.allclose(loss,ref,atol=self.eps,rtol=0))
            self.data.append((m.sid,tuple(m.slots),tuple(m.outs),keys,loss.copy()))
            yield m,f,y,cv
    def finish(self,passed):
        need(type(passed)==bool and len(self.data)==len(self.ids))
        self.descriptive=descriptive_table(self.metric_rows,self.annotated)
        self.metric_rows.clear()
        data,self.data=self.data,None
        return (data,self.side) if passed else None

def ordinary(m,target,donor,idx,eps):
    # Caller binds two distinct passing seeds, same support and independent worker receipts.
    need(target.seed!=donor.seed and all(x.seed in m.three.SEEDS and x.passed is True for x in (target,donor)))
    need(target.ids==donor.ids and len(target.ids)==len(set(target.ids))==len(target.rows)==len(donor.rows))
    n=len(target.ids)
    m.core.independent.compare_indices(idx,n)
    def winner(row,kind):
        sid,slots,outs,k,J=row
        need(list(k)==m.core.native.menu(slots,outs))
        need(len(k)==len(J) and np.isfinite(J).all() and min(J)>=0)
        if not outs:return 0
        candidates=(i for i,x in enumerate(k) if x[0]==kind)
        j=min(candidates,key=lambda i:(-(J[0]-J[i]),k[i][1],(k[i][4] or '').encode()),default=0)
        return j if J[0]-J[j]>0 else 0
    rows=[]
    for sid,a,b in zip(target.ids,target.rows,donor.rows):
        need(a[:4]==b[:4] and a[0]==sid)
        J=a[-1]
        r=[]
        for kind in (2,1):
            j=winner(a,kind)
            k=winner(b,kind)
            r.extend([J[0]-J[j],J[0]-J[k]])
        rows.append(r)
    x=np.asarray(rows)
    need(x.shape==(n,4) and np.isfinite(x).all())
    H,D,h,d=(fsum(z)/n for z in x.T)
    need(H>0 and h>=0 and (h>0 or d<=0))
    # Preserve scene multiplicity for the exact #10 cross-check, ratios are point-only for #7.
    def run(a):
        den,num=a[:,:2].sum(axis=0)
        return num/den if den else np.nan
    prefix=np.asarray([run(x[r]) for r in idx[:2000]])
    return NS(source=donor.seed,target=target.seed,swap=D/H,deletion=d/h if h else None,prefix=prefix)

"""Native six, raw xy, mm. A descriptive failure never changes a gate or refits."""
from math import fsum, isfinite
import numpy as np
from .item7 import need,SEEDS
COLUMNS=('minADE6_mm','Top1_FDE_mm','minFDE6_mm')
ARMS=('S0','S_ADE_native')
def mean(rows):
    need(len(rows)>0)
    return [fsum(float(r[j]) for r in rows)/len(rows) for j in range(3)]

class Describe:
    def __init__(self,ids,eps):
        self.ids,self.eps=ids,eps
        self.rows=[]
        self.issue=None
    def observe(self,m,f,y,o,quant):
        if self.issue:return
        try:
            need(self.ids[len(self.rows)]==m.sid)
            n=len(m.physical)
            ix=np.array([0]+[j for j,k in enumerate(m.physical) if k[0]==2],dtype=np.int64)
            end=1000*np.linalg.norm(o.q[:,:,29]-y[29],axis=2)
            a=np.column_stack((quant.minimum,quant.last,end.min(axis=1)))
            # Independent calculation on the same incoming floats, no second source.
            r=np.asarray(f['trajectory'][:,:,:30,:2],dtype='f8')
            e=np.hypot(r[:,:,:,0]-y[:,0],r[:,:,:,1]-y[:,1])*1000
            win=np.argmax(f['probability'],axis=1)
            b=np.stack((e.sum(axis=2).min(axis=1)/30,e[np.arange(n),win,29],
                        np.minimum.reduce(e[:,:,29],axis=1)),axis=1)
            need(np.array_equal(win,o.win) and np.isfinite(b).all())
            need(np.allclose(a,b,rtol=0,atol=self.eps))
            self.rows.append(a[ix])
        except (ValueError,IndexError,TypeError,KeyError,AttributeError,ArithmeticError):
            self.issue='native_check'
            self.rows.clear()
    def finish(self,result):
        try:
            if not result.gate['pass']:return {'status':'failed_gate'}
            if self.issue:return {'status':self.issue}
            need(len(self.rows)==len(self.ids)==5858)
            act=result.fit.acted['S|F0']
            choices=result.fit.s_choice
            need(len(choices)==len(act)==5858)
            chosen=[]
            for a,on,j in zip(self.rows,act,choices):
                # pick_dhat returns position in the swap subarray, not the physical axis.
                need(isinstance(j,(int,np.integer)))
                need(0<=j<len(a)-1 if on else j==-1)
                chosen.append(a[int(j)+1])
            empty=sum(len(a)==1 for a in self.rows)
            abstain=sum(len(a)>1 and not on for a,on in zip(self.rows,act))
            return dict(status='ok',S0=mean([a[0] for a in self.rows]),S_ADE_native=mean(chosen),
                        support=[int(empty),int(abstain),int(sum(bool(on) for on in act))])
        except (ValueError,IndexError,TypeError,KeyError,AttributeError,ArithmeticError):
            return {'status':'selection_check'}
        finally:self.rows.clear()

def table(records,gates):
    need(set(records)==set(gates)==set(SEEDS))
    ok=tuple(s for s in SEEDS if gates[s]['pass'])
    rows=[]
    for s in SEEDS:
        d=records[s]
        need(d['status'] in ('failed_gate','ok','native_check','selection_check'))
        need((s not in ok)==(d['status']=='failed_gate'))
        for k in ARMS:
            x=d.get(k)
            if d['status']=='ok':need(len(x)==3 and all(isfinite(v) and v>=0 for v in x))
            else:need(x is None)
            rows.append([s,k,d['status'],5858 if x else None,*(x or [None]*3)])
    if len(ok)>=2:
        for k in ARMS:
            complete=all(records[s]['status']=='ok' for s in ok)
            x=mean([records[s][k] for s in ok]) if complete else [None]*3
            rows.append(['eligible_mean',k,'ok' if complete else 'incomplete',5858 if complete else None,*x])
    # Aggregate counts only. Missing description does not change usability.
    support=[[s,records[s].get('support')] for s in SEEDS]
    return {'support':support,'columns':['seed','arm','status','scenes',*COLUMNS],'rows':rows}

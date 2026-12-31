"""Eight-arm Wayformer 7b scalar scoring. Use after a confirmed private registered commit.
No source opening, target serialization, stage control, authorization, or retry.
Keep identifiers and numerical results in the original private process.
"""
import numpy as np
from collections import Counter

LABEL='补充分析，非登记终点'
SEEDS=(20261006,20261007,20261008)
ARMS=('C-med','N6','n6u','S','M1','M2','CG(F0)','CG_S')
def need(ok):
    if not ok: raise ValueError('scalar identity or frozen mapping')

def _ade(p,y):
    return 1000.*np.linalg.norm(p-y,axis=-1).sum(-1)/30
def _sse(native,y):
    return float(np.square((native-y)*1000.).sum(dtype=np.float64))
def _fde(raw,start,y):
    end=np.concatenate((raw[:1,-1],raw[start:,-1]))
    return 1000.*np.linalg.norm(end-y[-1],axis=-1)
def _arm(shift,p,y,top,selected):
    shift=np.array(shift,dtype=np.float64,copy=True)
    shift[top]=selected
    d=_ade(shift,y)
    dt=np.linalg.norm(selected-y,axis=-1)
    return np.array([1000.*dt.sum()/30,(d*p).sum()/p.sum(),d.min(),1000.*dt[-1]],dtype=np.float64)
def _calibrated(cm,raw,start,y):
    return _ade(cm+(raw[start:]-raw[0]),y)

class Record:
    """Store operation/failure class counts, never exception text or row identities."""
    def __init__(self):
        self.events=Counter()
    def try_value(self,name,fn,default):
        try:
            with np.errstate(over='ignore',invalid='ignore',divide='ignore'):
                x=fn()
            if not np.isfinite(x).all():
                self.events[(name,'Nonfinite')]+=1
                x=np.where(np.isfinite(x),x,np.nan) if np.ndim(x)>0 else float('nan')
            return x
        except (ArithmeticError,RuntimeError,MemoryError) as exc:
            self.events[(name,type(exc).__name__)]+=1
            return default
    def report(self):
        return [dict(stage=k,reason=r,count=v) for (k,r),v in sorted(self.events.items())]

def one(six,a,i,nr,pred,y,events):
    # Original order, output identity and codes are mandatory, outside arithmetic handlers.
    traj,probs,top=pred
    n=len(top)
    start=n-nr
    y=np.asarray(y,dtype=np.float64)
    need(y.shape==(30,2) and traj.shape==(n,6,30,2) and probs.shape==(n,6))
    need(np.array_equal(probs.argmax(axis=1),top) and (not nr or start==32))
    native,cm=a['S0'][i],a['C_med'][i]
    raw=np.asarray(traj[np.arange(n),top],dtype=np.float64)
    need(np.array_equal(native,raw[0]))
    on=bool(a['S']['acted'][i])
    j=int(a['S']['ungated_row'][i]) if on else 0
    need(not on or start<=j<n)
    need(np.array_equal(a['S']['output'][i],cm+(raw[j]-native) if on else cm,equal_nan=True))
    code=a['n6_pool_code'][i]
    need(code in (0,1,2,3,4) and (code==0)==(nr==0))
    step=np.asarray(a['N6']['ungated_step'][i],dtype=np.float64)
    n6=bool(a['N6']['acted'][i])
    need(step.shape==(30,2) and n6==bool(a['M1']['acted'][i]))
    need(code==4 or (not n6 and (step==0.).all()))
    n6u=cm-step if code==4 else cm
    chosen=(cm,a['N6']['output'][i],n6u,a['S']['output'][i],*(a[k]['output'][i] for k in ARMS[4:]))
    need(all(v.shape==(30,2) for v in chosen))
    need(np.array_equal(chosen[1],n6u if n6 else cm,equal_nan=True))
    for k in (4,5):
        need(a[ARMS[k]]['acted'][i] or np.array_equal(chosen[k],cm,equal_nan=True))
    p=np.asarray(probs[[0,0,0,j]+[0]*len(ARMS[4:])],dtype=np.float64)
    need(np.isfinite(p).all() and (p>=0).all() and (p.sum(1)>0).all())
    rc,sse,arms,fde=six.empty(nr)
    sse=events.try_value('native_sse_mm2',lambda:_sse(native,y),sse)
    fde=events.try_value('temporary_fde',lambda:_fde(raw,start,y),fde)
    rc=events.try_value('calibrated_R_top1_mm',lambda:_calibrated(cm,raw,start,y),rc)
    # Calculate each arm once. No fallback to a different gate or probability law.
    def value(k):
        source=j if k==3 else 0
        aligned=cm+(np.asarray(traj[source],dtype=np.float64)-native)
        if (k==1 and n6) or (k==2 and code==4): aligned=aligned-step
        if k>=4:aligned=aligned+(chosen[k]-cm)
        return _arm(aligned,p[k],y,top[source],chosen[k])
    for k,name in enumerate(ARMS):
        arms[k]=events.try_value(name,lambda:value(k),arms[k])
    if on and np.isfinite(arms[3,0]) and np.isfinite(rc[j-start]):
        need(arms[3,0]==rc[j-start])
    return rc,sse,arms,fde

def six_values(mem,six):
    # Never persist the temporary FDE vector. Restore no input from disk.
    records,fde=[],[]
    sc=six.Six(mem.packages,lambda *r:records.append(r),lambda *r:fde.append(r))
    need(six.SEEDS==SEEDS and six.ARMS==ARMS)
    n=len(sc.keys)
    need(len(mem.metrics)==3*n)
    missing_capture=not mem.rows
    need(missing_capture or len(mem.rows)==n)
    events=Record()
    for i,key in enumerate(sc.keys):
        for args in mem.metrics[3*i:3*i+3]:
            sc.actions(*args)
        need(tuple(sc.pending)==SEEDS and not sc.blocked and sc.i==i)
        sc.blocked=True
        if not missing_capture:
            row=mem.rows[i]
            need(row['key']==key)
        nr=sc.nr[i]
        for s,(m,why) in sc.pending.items():
            if not missing_capture:
                need(row['system_reasons'][s]==why)
            if why is None and not missing_capture:
                need(row['mask_accepted'] and row['reason'] is None and row['mask30'].shape==(30,) and
                     (row['mask30']==1).all())
                pred=row['predictions_by_seed'][s]
                need(len(pred[2])==len(m))
                rc,sse,arms,vector=one(six,sc.packages[s]['private'],i,nr,pred,row['target_xy'],events)
            else:
                rc,sse,arms,vector=six.empty(nr)
                if why is None:events.events[('temporary inputs','missing')]+=1
            c=sc.count[s]
            c['windows']+=1
            c['actions']+=len(m)
            c['replacements']+=nr
            c['missing']+=int(why is not None)
            c['nonfinite']+=int(why is None and not all(np.isfinite(v).all() for v in (m,rc,sse,arms,vector)))
            sc.take(s,i,key,m,six.readonly(rc),sse,six.readonly(arms),why)
            sc.oracle(s,i,key,six.readonly(vector),why)
        sc.pending.clear()
        sc.i+=1
        sc.blocked=False
    mem.coverage=sc.finish()
    mem.records=records
    mem.fde=fde
    return dict(label=LABEL,coverage=mem.coverage,issues=events.report())

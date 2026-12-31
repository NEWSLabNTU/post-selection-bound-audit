"""Candidate for the original one-pass host. Only public-code fixtures may call this
until separately authorized. No reader, send, grant, or real custody service.
Use Capture(p7) as Host's p7_module and invoke cap.push instead of host.push.
The original host runs first. A trusted caller supplies verified modules and
independently authenticated package and main receipt digests. All returns private.
"""
from types import SimpleNamespace
import numpy as np

SEEDS=(20261006,20261007,20261008)
ARMS=('C-med','N6','n6u','S','M1','M2','CG(F0)','CG_S')
METRICS=('top1','pw','min6','fde')
def need(v):
    if not v:raise ValueError('supplement input')
def frozen(v):
    x=np.array(v,copy=True,order='C')
    x.flags.writeable=False
    return x
def failed(stage,e):
    return dict(status='unavailable',stage=stage,reason=type(e).__name__)
def attempt(stage,fn):
    try:return fn(),None
    except Exception as exc:return None,failed(stage,exc)

class Capture:
    def __init__(self,p7):
        self.module=p7
        self.rows=[]
        self.metrics=[]
        self.errors={}
        self.spent=False

    def P7(self,packages,adapter):
        p=self.module.P7(packages,adapter)
        cap=self
        class PassThrough:
            def __call__(self,s,i,key,m,why):
                p(s,i,key,m,why)  # Original checks and exceptions are mandatory.
                if 'metrics' not in cap.errors:
                    try:
                        need(not m.flags.writeable and m.dtype==np.float64)
                        cap.metrics.append((s,i,key,m,why))
                    except Exception as exc:
                        cap.errors['metrics']=failed('metrics',exc)
                        cap.metrics.clear()
            def finish(self,**kw):
                return p.finish(**kw)
        return PassThrough()

    @staticmethod
    def _inputs(h,i,key,pred,y,ok,mask30,reason):
        need(h.main.next==i+1 and key==h.main.keys[i])
        bits=frozen(mask30)
        good=bool(ok and bits.shape==(30,) and bits.dtype.kind in 'biu' and (bits==1).all())
        why={s:h.main.issues[s][i] for s in SEEDS}
        pack={}
        # Keep independent references to immutable copies from this very push.
        # When the optional S3 callback has failed, retain the same slices directly.
        hook=getattr(h.s3,'_hook',None)
        cached=None
        if hook is not None and getattr(hook,'state',None)=='collect' and len(hook.data)==i+1:
            cached=hook.data[i][1]
        for s in SEEDS:
            if not good or why[s] is not None:
                pack[s]=None
                continue
            t,p,k=pred[s]
            if cached is None:
                tr,pr=frozen(t[:,:,:30,:2]),frozen(p)
            else:
                tr,pr=cached[s]
                need(not tr.flags.writeable and not pr.flags.writeable)
            need(tr.shape==(len(k),6,30,2) and pr.shape==(len(k),6))
            pack[s]=(tr,pr,frozen(k))
        return dict(key=key,predictions_by_seed=pack,target_xy=frozen(y) if good else None,
                    mask30=bits,mask_accepted=good,reason=reason if good else (reason or 'mask'),
                    system_reasons=why)

    def push(self,h,key,predictions_by_seed,target_xy,mask_accepted,*,mask30,reason=None):
        i=h.main.next
        h.push(key,predictions_by_seed,target_xy,mask_accepted,mask30=mask30,reason=reason)
        if 'inputs' not in self.errors:
            try:
                self.rows.append(self._inputs(h,i,key,predictions_by_seed,target_xy,mask_accepted,mask30,reason))
            except Exception as exc:
                self.errors['inputs']=failed('inputs',exc)
                self.rows.clear()

    def complete(self,h,*,choice,commit,predictions,after_host,adapter,operations):
        need(not self.spent)
        self.spent=True
        try:
            # Exactly the sealed entry. On a failed primary commit no extra work runs.
            original=choice.complete(h,commit,predictions,after_host,adapter)
            result={'label':'补充分析，非登记终点','capture':dict(self.errors)}
            cache=SimpleNamespace(rows=self.rows,metrics=self.metrics,packages=h.main.packages,
                                  primary=original[0][0])
            for name,op in operations:
                value,err=attempt(name,lambda:op(cache))
                result[name]=err if err else value
            return original,result
        finally:
            self.rows.clear()
            self.metrics.clear()

def six_values(mem,six):
    records=[]
    fde=[]
    sc=six.Six(mem.packages,lambda *r:records.append(r),lambda *r:fde.append(r))
    need(len(mem.metrics)==3*len(mem.rows))
    for i,row in enumerate(mem.rows):
        for v in mem.metrics[3*i:3*i+3]:
            sc.actions(*v)
        sc.window(**row)
    mem.coverage=sc.finish()
    mem.records=records
    mem.fde=fde
    return mem.coverage

def outcomes(mem):
    # The same eight rows as sections.one. H is only used on the old metrics.
    # FDE vectors never go to the durable writer.
    n=len(mem.rows)
    out={s:{nm:{arm:np.full(n,np.nan) for arm in (ARMS if nm=='top1' else (*ARMS,'H'))}
            for nm in METRICS} for s in SEEDS}
    need(len(mem.records)==len(mem.fde)==3*n)
    for rec,oracle in zip(mem.records,mem.fde):
        s,i,key,m,rc,sse,arms,why=rec
        need(oracle[:3]==(s,i,key) and why==oracle[4])
        if why is not None:continue
        for col,nm in enumerate(METRICS):
            item=out[s][nm]
            for j,arm in enumerate(ARMS):
                item[arm][i]=arms[j,col]
            if col==0:continue
            if col==3:base,others=oracle[3][0],oracle[3][1:]
            else:base,others=m[0,col],m[len(m)-len(rc):,col]
            need(len(others)==len(rc))
            if not len(rc):item['H'][i]=0.
            elif np.isfinite(base) and np.isfinite(others).all():
                item['H'][i]=max(0.,float(base-others.min()))
    return out

"""CL1307. In-memory WF/MTR bridge for independent inspection. No file, grant, report or CLI.
Use this package’s pinned main module as core. Input streams are owned upstream.
Never call the two stages on the same file handle or add a read to obtain a receipt.
"""
from math import fsum
from types import SimpleNamespace as NS
from . import dual
import numpy as np

SEEDS=(20261006,20261007,20261008)

def check(ok):
    if not ok:
        raise ValueError("inconsistent private reader binding")

def before_targets(core,model,ordered,streams):
    # Called only within an independently allowed unlabelled receipt.
    check(model in ('WF','MTR') and set(streams)==set(SEEDS))
    ids=tuple(ordered)
    check(len(set(ids))==len(ids)>4)
    result={s:core.prelabel(model,streams[s],ids) for s in SEEDS}
    check(len({r['actions'] for r in result.values()})==1)
    if model=='WF':
        check(len(ids)==5858 and all(r['outside']==0 for r in result.values()))
    return result  # internal only. Outside a six-set does not disqualify a window.

def one(core,model,seed,ids,origin,cuts,table,draws,stream,independent,tolerance):
    # Both views come from the same permitted pass. Joint reads require a real table.
    check(model in ('WF','MTR') and seed in SEEDS)
    check(table is not None and len(table)==2)
    loss=[]
    def observed():
        for meta,raw,target,cv,order in stream:
            a=raw['trajectory'] if model=='WF' else raw['traj']
            k=int(raw['top1'][0])
            delta=np.asarray(a[0,k,:30,:2],np.float64)-core.native.finite(target,(30,2))
            check(delta.shape==(30,2) and np.isfinite(delta).all())
            loss.append(float(1000*np.linalg.norm(delta,axis=1).mean()))
            yield meta,raw,target,cv,order
    z=core.summarize_one(model,seed,ids,origin,observed(),cuts,table,draws,independent,tolerance)
    check(len(loss)==len(ids) and np.isfinite(loss).all())
    return z,np.array(loss)

def compact(z,n,eps):
    # Do not keep seed-specific menus, labels or fitted models into the pooled step.
    if not z.gate['pass']:
        return NS(gate=z.gate)
    return NS(gate=z.gate,W1=z.W1,W2=z.W2,W3=z.W3,W4=z.W4,duals=dual.one(z,n,eps),placebo=(z.placebo[0],))

def attach_executed(report,products,executed):
    # CL1329. Separate keys beside the existing supplement, after the joint step.
    from . import executed29
    ok=tuple(report['passers'])
    return executed29.attach(report['gain24'],'MTR-F',ok,executed,
        {s:tuple(report['endpoint'][k]['per'][s][0] for k in ('W1','W2')) for s in ok},
        {s:products[s].duals[2] for s in ok})

def collect(core,model,ordered,origin,views,draws,eligibility=None,certificate=None):
    # ids and indices already independently bound to the frozen common roster.
    # eligibility is a prebound WF census result from native.census_wf, not a cache count.
    ids=tuple(ordered)
    check(len(ids)==len(set(ids))==len(origin) and set(views)==set(SEEDS))
    check(model in ('WF','MTR'))
    if model=='WF':
        check(certificate is None and eligibility is not None)
        success,excluded=eligibility
        check(len(ids)==5858 and len(success)==len(ids) and set(success)==set(ids) and excluded==9)
    elif certificate is not None:
        check(set(certificate)==set(SEEDS))
    core.independent.compare_indices(draws,len(ids))
    products={};err={};sens={};gates={};native27={};executed={};c_failed={}
    for s in SEEDS:
        x=views[s]
        check(x.seed==s and x.model==model)
        z,err[s]=one(core,model,s,ids,origin,x.cuts,x.table,draws,x.stream,x.independent,x.tolerance)
        gates[s]=z.stats if z.gate['pass'] else z.archive
        if certificate is not None and z.gate['pass']:
            # Frozen F actions and correction only. No fit on C.
            # CL1329 r3. A certificate-side failure never blocks the formal receipt:
            # it is kept as a separate status and the C stream is not offered again.
            try:
                c=certificate[s]
                check(c.seed==s)
                sens[s]=core.frozen_C(z,ids,c.ordered,c.stream)
            except Exception as e:
                c_failed[s]=type(e).__name__
        products[s]=compact(z,len(ids),x.tolerance[0])
        if model=='MTR' and z.gate['pass']:native27[s]=z.native27;executed[s]=z.executed29
        del z
    ok=[s for s in SEEDS if products[s].gate['pass']]
    means={s:fsum(err[s])/len(ids) for s in ok}
    d=fsum(means.values())/len(ok)*.01 if len(ok)>=2 else None
    ref=20261007 if 20261007 in ok else min(ok) if ok else 20261007
    # Private threshold record before any joint bands. If none pass archive only.
    threshold=(tuple(ok),d,ref,fsum(err[ref])/len(ids)*.01)
    report=core.joint.summarize(products,{s:ids for s in SEEDS},err,draws)
    check(report['passers']==threshold[0] and report['Delta']==d)
    check(report['m']==(threshold[3] if ok else None))
    report['decomposition']=dual.summarize(products,report,draws,core.joint.band)
    if model=='MTR':
        from . import main, fitted24
        check(core is main)
        report['native27']=native27
        report['gain24']=fitted24.after_joint(products,report,ids)
        report['gain24']=attach_executed(report,products,executed)
    return NS(internal=report,threshold=threshold,gates=gates,frozen_C=sens,certificate_failed=c_failed)

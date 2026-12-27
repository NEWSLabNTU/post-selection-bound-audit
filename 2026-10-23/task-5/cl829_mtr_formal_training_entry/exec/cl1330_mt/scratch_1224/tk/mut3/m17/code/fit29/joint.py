"""CL1305 WF/MTR. Operates strictly in memory, behind each model's signed support and reporting barriers."""
from math import fsum,isfinite
import numpy as np

def need(x):
    if not x:raise ValueError('unbound reporting populations')
def band(x,M):
    need(x.shape==(M.shape[1],) and np.isfinite(x).all())
    dist=np.concatenate([x[g].mean(1) for g in np.array_split(M,200)])
    return float(x.mean()),*map(float,np.quantile(dist,[.025,.975]))
def state(g,l,u,d):
    need(all(map(isfinite,(g,l,u,d))) and u>=l and d>0)
    if l>0:return 'A' if g>=d else 'B' if u>=d else 'C'
    return 'D' if u<d else 'E'
def placebo(a,b,M):
    n=len(b);need(len(a)==n and np.isfinite(b).all() and not np.isinf(a).any())
    ok=np.isfinite(a);m=int(ok.sum())
    den=fsum(b)/n
    out=dict(n=n,used=m,empty=n-m,point=None,band=None,undefined=0)
    if not m or not den:return out
    out['point']=(fsum(a[ok])/m)/den
    if m<=4:return out
    vals=[]
    for r in M:
        mask=ok[r];d=b[r].mean()
        if d and mask.any():vals.append(a[r][mask].mean()/d)
    out['undefined']=len(M)-len(vals)
    if len(vals)==len(M):out['band']=tuple(np.quantile(vals,[.025,.975]))
    return out
def summarize(products,ordered,errors,M):
    seeds=(20261006,20261007,20261008)
    need(set(products)==set(ordered)==set(errors)==set(seeds))
    ids=tuple(ordered[seeds[0]]);n=len(ids)
    need(n==len(set(ids)) and n>4 and all(tuple(ordered[s])==ids for s in seeds))
    need(M.shape==(20000,n) and M.dtype.kind in 'iu' and M.min()>=0 and M.max()<n)
    passed=[s for s in seeds if products[s].gate['pass']]
    need(all(len(errors[s])==n and np.isfinite(errors[s]).all() for s in passed))
    result=dict(passers=tuple(passed),usable=len(passed),Delta=None,m=None,endpoint={},ratio={})
    if not passed:return result
    means={s:fsum(errors[s])/n for s in passed}
    result['m']=means[20261007 if 20261007 in passed else min(passed)]*.01
    if len(passed)>=2:result['Delta']=fsum(means.values())/len(passed)*.01
    for name in ('W4','W2','W1','W3'):
        v={s:getattr(products[s],name) for s in passed}
        if any(a is None for a in v.values()):
            need(name=='W3');result['endpoint'][name]=None;continue
        per={s:band(x,M) for s,x in v.items()}
        joint=grade=None
        if len(passed)>=2:
            joint=band(np.mean(list(v.values()),axis=0),M)
            grade=state(*joint,result['Delta'])
        result['endpoint'][name]=dict(per=per,joint=joint,state=grade)
    for m in ('swap','native'):
        for p in ('donor','sign','rot'):
            per={}
            for s in passed:
                f=products[s].placebo[0]
                per[s]=placebo(f[m,p],f[m,'true'],M)
            z=[r['point'] for r in per.values()]
            value=fsum(z)/len(z) if len(z)>=2 and None not in z else None
            result['ratio'][m,p]=dict(per=per,mean_of_ratios=value)
    return result # internal only, still requires the approved cell/suppression and release layers

def planted_and_broken(entry,oracle,approved,background,increment,permutation):
    """No default signal or threshold. The signed experiment supplies the relation and exact row permutation."""
    need(approved.authorized_synthetic_only() is True)
    n=len(background);q=np.asarray(permutation)
    need(q.shape==(n,) and q.dtype.kind in 'iu' and np.array_equal(np.sort(q),np.arange(n)))
    need(approved.exact_grouped_permutation(q) is True)
    d=np.asarray(increment,dtype=float);z=np.asarray(background,dtype=float)
    need(d.shape==z.shape==(n,30,2) and np.isfinite(d).all() and np.isfinite(z).all())
    need(approved.prebound_signal(z,d) is True)
    # Apply every target to fitting, tuning, gate and evaluation, including nested folds.
    out=[]
    for task,y in [('null',z),('signal',z+d),('broken',z+d[q])]:
        a=entry.from_fresh_state(task,y.copy())
        b=oracle.from_fresh_state(task,y.copy())
        need(approved.verify_discrete_folds_and_numerics(a,b) is True)
        out.append(a)
    return approved.private_table_only(out,int((d!=d[q]).any((1,2)).sum()))

"""Unissued in-memory adjunct at CL1260 ho_label.py:312, after exact 24-field check.
Caller supplies the original bundle and returns no new summary or identifiers.
No entry, opening, ledger change or privileged operation. Use the verdict only after
authorized aggregate release. Loss is ADE in mm. Never persist this internal view.
"""
from collections import defaultdict
from math import fsum,sqrt,ceil,isfinite
import numpy as np
from scipy.stats import t

D=3.1852250056378315
KS=(2,3,5)
SEEDS=(20261006,20261007,20261008)
CITIES=('boston','las_vegas','pittsburgh','singapore','未认证')
def check(ok):
    if not ok: raise ValueError('hold original attempt')
def avg(v):
    check(len(v)>0)
    return fsum(v)/len(v)
def cluster(x,keys):
    n=len(x)
    z=avg(x)
    groups=[[k[i] for k in keys] for i in (0,1)]+[list(range(n))]
    if any(not k for a in groups[:2] for k in a):return None
    df=min(len(set(a)) for a in groups)-1
    if df<1:return None
    parts=[]
    for side in groups:
        by=defaultdict(list)
        for g,y in zip(side,x):by[g].append(y-z)
        m=len(by)
        parts.append(m/(m-1)*fsum((fsum(a)/n)**2 for a in by.values()))
    if not all(isfinite(v) and v>=0 for v in parts):return None
    var=parts[0]+parts[1]-parts[2]
    if var<=0:var=max(parts)
    if var<=0:return None
    se=sqrt(var)
    radius=float(t.ppf(.99375,df))*se
    return z-radius,z+radius,se
def day(x,sig,bundle):
    # Stratified studentized resampling, same realized indices. Unit B.
    check(bundle.seed==20261021 and bundle.replicates==10000)
    cities=tuple(sorted({c for c,_ in sig},key=str.encode))
    check(bundle.cities==cities and set(bundle.indices)==set(cities))
    if set(cities)!=set(CITIES):return None
    n=len(x)
    top=den=0.
    boot=np.zeros(10000)
    blocks=[]
    for city in cities:
        v=np.asarray([x[i] for i,k in enumerate(sig) if k[0]==city],np.float64)
        count=len(v)
        idx=bundle.indices[city]
        check(idx.dtype==np.int32 and idx.shape==(10000,count) and idx.min()>=0 and idx.max()<count)
        if count<2:return None
        w=count/n
        sample=v[idx]
        top+=w*float(v.mean())
        den+=w
        boot+=w*sample.mean(1)
        blocks.append((v,sample,w*w))
    z=top/den
    boot/=den
    se=sqrt(sum(w*np.var(v-z,ddof=1)/len(v) for v,b,w in blocks))/den
    if not isfinite(se) or se<=0:return None
    sigma=np.sqrt(sum(w*np.var(b-boot[:,None],axis=1,ddof=1)/len(v) for v,b,w in blocks))/den
    if not np.all(np.isfinite(sigma)&(sigma>0)):return None
    q=np.abs(boot-z)/sigma
    if not np.isfinite(q).all():return None
    j=ceil(.9875*10000)-1
    radius=np.partition(q,j)[j]*se
    return z-radius,z+radius,se
def same(expected,entry):
    check(entry['usable'] is (expected is not None) or
          isinstance(entry['usable'],np.bool_) and bool(entry['usable'])==(expected is not None))
    if expected is None:
        check(entry['reasons'])
        return
    check(tuple(float(entry[k])for k in ('low','high','se'))==expected)
def crosscheck(pop,loss,tables,tab):
    # Require primary gate, binding and original Q6 protections at the caller.
    n=pop.n
    check(len(pop.keys)==n==len(set(pop.keys)) and set(loss)==set(SEEDS))
    bins=defaultdict(lambda:defaultdict(list))
    trip={};owner={}
    for i in range(n):
        d=(pop.city[i],pop.vday[i]);r=pop.recording[i]; pair=(pop.vehicle[i],pop.date[i])
        check(owner.setdefault(r,d)==d and trip.setdefault(d,pair)==pair)
        bins[d][r].append(i)
    sig=tuple(sorted(bins,key=lambda k:(k[0].encode(),k[1].encode())))
    check(len(sig)==len({k[1] for k in sig}) and set(tab.bound)=={sig})
    bind=tab.bound[sig]
    check(bind.signature==sig)
    for k in KS:
        for ref in ('N6','S','C-med'):
            arm='S_'+str(k)
            table=tables[arm+'-'+ref]
            systems=[]
            for s in SEEDS:
                left,right=loss[s][ref],loss[s][arm]
                check(len(left)==len(right)==n)
                diff=[float(a)-float(b) for a,b in zip(left,right)]
                check(all(map(isfinite,diff)))
                systems.append([avg([avg([diff[i]for i in ids])for ids in bins[d].values()])for d in sig])
            systems.append([avg(a) for a in zip(*systems)])
            check(set(table)==set(map(str,(*SEEDS,'average'))))
            for s,v in zip((*SEEDS,'average'),systems):
                got=table[str(s)]
                check(got['point']==avg(v))
                check(got['day']['index_sha256']==bind.bundle.sha256)
                same(day(v,sig,bind.bundle),got['day'])
                same(cluster(v,[trip[d]for d in sig]),got['cluster'])
    return True

def verdict(main):
    # Only common-support average S_k - N6. Missing statistical bands are
    # represented by usable=False with reasons, never by absent input keys.
    positive=[]
    upper=[]
    for k in KS:
        row=main['S_%d-N6'%k]['average']
        p=row['point']
        usable_point=p is not None and isfinite(p)
        good=usable_point and p>=D
        for method in ('day','cluster'):
            b=row[method]
            check(isinstance(b['usable'],(bool,np.bool_)))
            if not b['usable']:
                check(b['reasons'])
                good=False
                continue
            a,z=b['low'],b['high']
            check(usable_point and isfinite(a) and isfinite(z) and a<=z)
            upper.append(z)
            good=good and a>0
        if good:positive.append(k)
    negative=len(upper)==6 and all(h<D for h in upper)
    check(not (positive and negative))
    return ('positive',tuple(positive)) if positive else ('negative' if negative else 'undetermined',())

"""Dormant PC candidate. No I/O, label argument, model, registration, RNG or issuer.
Host retains all existing day-bundle bindings and the original twelve contrasts.
All losses below are the host's existing unrounded window losses in its original unit.
"""
from collections import defaultdict
from dataclasses import dataclass
from math import fsum,isfinite
from operator import index

SEEDS=(20261006,20261007,20261008)
# Positive means lower loss for W-S. The intersection keeps the full denominator.
INTERSECTION='I_S * I_N * (J(W-N6-system) - J(W-S-system))'
DIRECT='J(N6) - J(W-S-system)'
WS,WN,N='W-S-system','W-N6-system','N6'

def check(ok):
    if not ok:raise ValueError('inconsistent pairing')

def average(v):
    return fsum(v)/len(v)

@dataclass(frozen=True)
class Fixed:
    # Each key is paired with its city, vehicle_day, vehicle, date, recording.
    members:tuple
    s:object
    n:object

def before(members,private):
    rows=tuple(tuple(r) for r in members)
    keys=set()
    days={}
    recs={}
    for key,city,d,vehicle,date,rec in rows:
        check(key not in keys and all((city,d,vehicle,date,rec)))
        keys.add(key)
        check(days.setdefault(d,(city,vehicle,date))==(city,vehicle,date))
        check(recs.setdefault(rec,d)==d)
    check(rows)
    def mask(name,arm):
        if name not in private:return None
        q=private[name]['system']
        if q['shortfall'] or q['selected'] is None:return None
        n=index(q['requested'])
        check(n==sum(map(bool,private[arm]['acted'])) and len(private[arm]['acted'])==len(rows))
        idx=frozenset(map(index,q['selected']))
        check(len(idx)==len(q['selected'])==n and n<=q['available']<=len(rows))
        check(all(0<=i<len(rows) for i in idx))
        return idx
    return Fixed(rows,mask('W_S','S'),mask('W_N6','N6'))

def aggregate(rows,values):
    by=defaultdict(lambda:defaultdict(list))
    for (_,city,d,vehicle,date,rec),x in zip(rows,values):
        by[city,d,vehicle,date][rec].append(x)
    return {k:average([average(xs) for xs in rs.values()]) for k,rs in by.items()}

def contributions(frozen,losses):
    # losses is the already assembled per-key action loss view. Never request withheld labels.
    members,s,n=frozen.members,frozen.s,frozen.n
    status={INTERSECTION:None,DIRECT:None}
    meta={}
    if s is None:return meta,status
    def delta(a,b,i):
        z=losses.get(members[i][0])
        if z is None:return None
        if a not in z or b not in z or z[a] is None or z[b] is None:return None
        if not (isfinite(z[a]) and isfinite(z[b])):return None
        return float(z[a])-float(z[b])
    def contrast(a,b,on):
        seq=[delta(a,b,i) if on is None or i in on else 0.0 for i in range(len(members))]
        return None if None in seq else aggregate(members,seq)
    status[DIRECT]=contrast(N,WS,None)
    if n is not None:
        both=s&n
        for k,ix in (('both',both),('only_s',s-n),('only_n',n-s)):
            masses=aggregate(members,[float(i in ix) for i in range(len(members))])
            meta[k]={'count':len(ix),'mass':average(masses.values())}
        status[INTERSECTION]=contrast(WN,WS,both) if both else None
    return meta,status

def same_pass(frozen,losses,day,stat,bundles,two_way):
    """Proposed additional results only. No allocation or modification of registered results."""
    check(set(frozen)==set(losses)==set(SEEDS))
    first=frozen[SEEDS[0]].members
    check(all(frozen[s].members==first for s in SEEDS))
    base={s:contributions(frozen[s],losses[s]) for s in SEEDS}
    out={}
    for key in (INTERSECTION,DIRECT):
        series={}
        for s in SEEDS:
            d=base[s][1][key]
            series[s]=None if d is None else day.validated([day.Day(*i,v) for i,v in d.items()])
        series['average']=day.shared_mean([series[s] for s in SEEDS]) if all(series.values()) else None
        table=out[key]={}
        for s,rows in series.items():
            if not rows:
                table[s]=None
                continue
            sig=day.signature(rows)
            existing=bundles.get(sig)
            check(existing is not None and existing.signature==sig)
            table[s]=dict(point=average([r.value for r in rows]),against=0,
                          day=day.call(rows,stat,existing,theta=False),cluster=two_way(rows,theta=False))
    return {s:base[s][0] for s in SEEDS},out

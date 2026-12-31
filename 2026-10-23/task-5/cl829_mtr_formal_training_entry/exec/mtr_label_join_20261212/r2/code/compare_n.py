"""Separate paired day stream for the descriptive controls."""
from math import isfinite
from collections import Counter,defaultdict
from fractions import Fraction as F
from core_n import S,j,np,need
from cg_n import CG,GS

DAY=j.day
J=(201,101)
CG_LINES={'S-CG(F0)':('S',CG),'S-CG_S':('S',GS)}
PAIR_LINES={f'{t}/{n}':roles for n in J for t,roles in
    (('F1',(f'pick/{n}',f'correct/{n}')),('F2',(f'pick/{n}','S')),('F3',(f'correct/{n}',CG)))}
LINES={**CG_LINES,**PAIR_LINES}

def rows(loss):
    return {name:F(float(loss[b]))-F(float(loss[a])) if loss.get(a)!=None and loss.get(b)!=None else None
            for name,(a,b) in LINES.items()}

def identity(table):
    for n in J:
        x,y,z,q=[table[k] for k in ('S-CG(F0)','F2/'+str(n),'F3/'+str(n),'F1/'+str(n))]
        if None not in (x,y,z,q):need(q==x+y-z,'F1 sum')

def days(windows,values):
    need(len(windows)==len(values),'window sequence')
    if any(x is None for x in values):return None
    by=defaultdict(lambda:defaultdict(list))
    meta={};owners={}
    for w,x in zip(windows,values):
        d=(w['city'],w['vehicle_day'])
        tr=(w['vehicle'],w['date'])
        rec=w['recording']
        need(owners.setdefault(rec,d)==d and meta.setdefault(d,tr)==tr and isfinite(x),'calendar')
        by[d][rec].append(x)
    return DAY.validated([DAY.Day(*d,*meta[d],j.mean([j.mean(z) for z in recs.values()]))
                          for d,recs in by.items()])

def summarize(windows,series):
    need(set(series)==set(S),'seeds')
    data={str(s):days(windows,series[s]) for s in S}
    data['average']=DAY.shared_mean(list(data.values()))
    # 29N stream independent of the registered endpoints. Both contrasts
    # and packings use identical indices on the same eligible-day axis.
    rng=np.random.Generator(np.random.PCG64(np.random.SeedSequence([DAY.SEED,29,14])))
    binds={}
    for sig in sorted({DAY.signature(ds) for ds in data.values() if ds},key=repr):
        b=j.stat.make_index_bundle(dict(Counter(x for x,_ in sig)),DAY.REPLICATES,DAY.SEED,rng=rng)
        binds[sig]=DAY.Binding(sig,b)
    out={}
    for s,ds in data.items():
        q=out[s]={'point':j.mean([d.value for d in ds]) if ds else None}
        if not ds:continue
        for name,fn in (('day',lambda:DAY.call(ds,j.stat,binds[DAY.signature(ds)])),
                        ('cluster',lambda:j.pa.two_way(ds))):
            try:q[name]=fn()
            except (ArithmeticError,ValueError) as e:q[name]=dict(usable=False,reasons=[type(e).__name__])
    return out


def control_tables(windows, valid, packed):
    """All eligible windows, including abstentions. Positive is an S gain."""
    ii = np.flatnonzero(valid)
    axis = [windows[i] for i in ii]
    tables = {}
    for pack, seeds in packed.items():
        tables[pack] = {}
        for line, (a,b) in CG_LINES.items():
            series = {s: [float(seeds[s][b][i])-float(seeds[s][a][i]) for i in ii] for s in S}
            tables[pack][line] = summarize(axis, series)
    return tables

"""Independent controls on one mock main readback. Shared paired draw stream."""
from math import isfinite
from collections import Counter,defaultdict
from fractions import Fraction as F
from core_n import S,j,np,need
from cg_n import CG,GS,metric

DAY=j.day
J=(201,101)
CG_LINES={'S-CG':('S',CG),'S-CG_S':('S',GS)}
PAIR_LINES={f'{t}/{n}':roles for n in J for t,roles in
    (('F1',(f'pick/{n}',f'correct/{n}')),('F2',(f'pick/{n}','S')),('F3',(f'correct/{n}',CG)))}
LINES={**CG_LINES,**PAIR_LINES}

def rows(loss):
    return {name:F(float(loss[b]))-F(float(loss[a])) if loss.get(a)!=None and loss.get(b)!=None else None
            for name,(a,b) in LINES.items()}

def identity(table):
    for n in J:
        x,y,z,q=[table[k] for k in ('S-CG','F2/'+str(n),'F3/'+str(n),'F1/'+str(n))]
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
    # Candidate stream independent of main, shared across contrasts on identical eligible axes.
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

def hook(policy):
    # policy is a synthetic, pre-consumption set of immutable action rows.
    def consume(windows,systems,books,y,valid,item,result,missing):
        ix=[i for i,v in enumerate(valid) if v]
        w=[windows[i] for i in ix]
        for p in j.PACKINGS:
            by={k:{s:[] for s in S} for k in LINES}
            for s in S:
                led=books[p][s]
                for i in ix:
                    k=f'{p}/{s}/{i}/'
                    rules=policy[s,i]
                    for tag in (GS,CG,'pick/201','correct/201','pick/101','correct/101'):
                        if tag not in rules:
                            missing[k+tag]='unavailable'
                            continue
                        def one():
                            d=rules[tag]
                            need(d.tag==tag.split('/')[0],'role')
                            return metric(d,led.windows[i],led.predictions[i],y[i],p=='formal')
                        item(k+tag,one)
                    def effects():
                        loss={tag:result.get(k+tag,{}).get('top1_ade_mm') for tag in (*rules,'S')}
                        r=rows(loss)
                        identity(r)
                        return {h:float(x) if x is not None else None for h,x in r.items()}
                    item(k+'effects',effects)
                    for h in LINES:by[h][s].append(result.get(k+'effects',{}).get(h))
            for name,x in by.items():
                item(f'{p}/tables/extra/{name}',lambda:summarize(w,x))
    return consume

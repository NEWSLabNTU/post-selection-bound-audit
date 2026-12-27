"""Fixture-side producer only. No user data or clinical/field-use interface."""
from math import isfinite, hypot
from fractions import Fraction as F

def L(x):
    # A scalar encodes 30 equal x components, all y components zero, already mm.
    return sum(hypot(x,0) for _ in range(30))/30

def gate(arm,score,t):
    if arm not in ('S','G'):
        raise ValueError('arm')
    return isfinite(score) and score>t

def row(raw):
    def field(a):
        alpha,scale,t,residual=raw[a]
        return -scale*residual,t
    u=raw['y']-raw['base']
    gain=lambda x:L(u)-L(u-x)
    ps,ts=field('S')
    pg,tg=field('G')
    p=raw['ledger'][0][2]
    actions=[(i,k,v-p) for i,(kind,k,v) in enumerate(raw['ledger']) if kind=='R']
    scores=[L(ps)-L(ps-d) for i,k,d in actions]
    j=scores.index(max(scores))
    phys,action,d=actions[j]
    m=gate('S',scores[j],ts)
    h=gate('G',L(pg),tg)
    ho=raw['n6_on']
    xn=-raw['n6_correction'] if ho else 0
    return dict(key=raw['key'],S=raw['S'],G=raw['G'],ps=ps,pg=pg,s=scores[j],g=L(pg),
                m=m,h=h,ho=ho,best=j,phys=phys,action=action,executed=j if m else -1,
                actual_key=action if m else None,d=d,xs=d if m else 0,xg=pg if h else 0,xn=xn,
                g_s=gain(d),g_g=gain(pg),s_inc=gain(d) if m else 0,
                g_inc=gain(pg) if h else 0,n_inc=gain(xn))

def consume(rows):
    return {v['key']:(v['m'],v['h'],str(int(v['m']))+str(int(v['h']))) for v in rows}

def distance(raw,r):
    p=raw['ledger'][0][2]
    ds=tuple(L(r['pg']-(v-p)) for kind,k,v in raw['ledger'] if kind=='R')
    low=min(ds)
    q=L(r['pg']-r['d'])
    e=L(raw['y']-raw['base']-r['pg'])
    a,b=low>2*e,q-low>2*e
    return dict(key=r['key'],ds=ds,low=low,q=q,gap=q-low,e=e,delta=r['g_s']-r['g_g'],
                bits=(r['m'],r['h']),hits=(a,b,a and b))

def summary(rows,scope):
    part=[r for r in rows if scope=='eligible' or all(r['bits'])]
    n=len(part)
    avg=lambda col:sum((F(x) for x in col),F(0))/n if n else None
    ordered=tuple(sorted(r['low'] for r in part))
    groups=[]
    for i in range(3):
        inc=[F(r['delta']) for r in part if r['hits'][i]]
        k=len(inc)
        groups.append((k,F(k,n) if n else None,sum(inc)/k if k else None))
    # No interpolation for nonconstant samples. Preserve the ordered values.
    points=tuple((tag,ordered[0] if n and ordered[0]==ordered[-1] else None)
                 for tag in ('P10','P25','P50','P75','P90'))
    return (n,ordered,avg(ordered),avg(r['gap'] for r in part),
            avg(int(r['low']<=r['e']) for r in part),tuple(groups),points)

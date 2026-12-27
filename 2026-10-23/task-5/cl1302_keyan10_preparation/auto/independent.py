"""Verifier uses a separately authenticated roster, FINAL coordinate pairs and proposed
integer frame certificates. No producer math, features, selections, grouping or code imports.
Recomputes each unique integer ceiling by proving its two defining inequalities."""
from fractions import Fraction
from collections import Counter,defaultdict
from math import isfinite
def require(condition):
    if not condition:raise ArithmeticError('uncertified displacement')
def audit(roster, observations, proposed):
    # roster is obtained independently of any ordering supplied by the prediction side.
    lookup={key:(day,rec) for key,rec,day in roster}
    require(len(lookup)==len(roster)==4817)
    counts=Counter(lookup.values())
    days=Counter(day for day,rec in counts)
    require(len(counts)==len({r for d,r in counts}))
    seeds={20261006,20261007,20261008}
    todo={(s,i) for s in seeds for i in lookup}
    totals=defaultdict(Fraction)
    for s,w,left,right,proof in observations:
        require((s,w) in todo)
        todo.remove((s,w))
        day,rec=lookup[w]
        denom=30*10**9*len(days)*days[day]*counts[day,rec]
        require(set(left)==set(right)==set(proof)=={2,3,5,'N6','S'})
        paths={}
        for a in left:
            require(len(left[a])==len(right[a])==len(proof[a])==30)
            both=[]
            for part in (left[a],right[a]):
                require(all(len(p)==2 and all(isfinite(x) for x in p) for p in part))
                both.append(tuple((float(x),float(y)) for x,y in part))
            paths[a]=tuple(both)
            for (x,y),(u,v),q in zip(*both,proof[a]):
                require(type(q) is int and q>=0)
                xn,xd=x.as_integer_ratio();un,ud=u.as_integer_ratio()
                yn,yd=y.as_integer_ratio();vn,vd=v.as_integer_ratio()
                m=max(xd,yd,ud,vd)
                dx=xn*(m//xd)-un*(m//ud)
                dy=yn*(m//yd)-vn*(m//vd)
                z=(dx*dx+dy*dy)*10**24
                require(z<=(q*m)**2 and (q==0 or ((q-1)*m)**2<z))
        for k in (5,3,2):
            for b in ('S','N6'):
                t=0 if paths[k]==paths[b] else sum(proof[k]+proof[b])
                totals[s,b,k]+=Fraction(t,denom)
                totals['mean',b,k]+=Fraction(t,3*denom)
    require(not todo and len(totals)==24 and dict(totals)==proposed)
    return dict(totals)

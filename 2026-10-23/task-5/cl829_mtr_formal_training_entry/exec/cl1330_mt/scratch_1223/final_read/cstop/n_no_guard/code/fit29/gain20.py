"""CL1320. In-memory descriptions in mm. No scores, files, bootstrap or access control.
Caller verifies the original scope, frozen units, ordered keys, folds and gate first.
A defect in an existing arm, support, or point is not an optional missing statistic.
"""
from collections import Counter
from math import fsum, isfinite
from numbers import Real

SEEDS=(20261006,20261007,20261008)
BASE=('h_S','h_N','p','q')

class Conflict(ValueError):
    pass

def require(ok):
    if not ok:
        raise Conflict("original identity, support or score conflict")

def number(z):
    require(isinstance(z, Real) and not isinstance(z,bool) and isfinite(z))
    return float(z)

def same(x,y,eps):
    require(abs(number(x)-number(y))<=eps)

def derive(d,base):
    hs,hn,p,q=(base[k] for k in BASE)
    b=hn-hs
    a=d-b
    return dict(net_improve=a,net_avoid=b,cost_improve=p-a,cost_avoid=q-b,R=d-hn)

def single(triples,weight,points,eps):
    # X,Y,D from native paired vectors, no reconstruction from endpoint means.
    require(number(eps)>=0 and len(weight)==len(triples)>0)
    require(all(w>0 and isfinite(w) for w in weight))
    same(fsum(weight),1.,1e-12)
    rows=[]
    for t in triples:
        x,y,d=map(number,t)
        same(x-y,d,eps)
        a=max(x,0.)-max(y,0.)
        b=max(-y,0.)-max(-x,0.)
        rows.append((x,y,d,max(-x,0.),max(-y,0.),max(a,0.),max(b,0.),
                     a,b,max(d,0.),min(x,d),abs(x)-abs(y),a+b-d))
    def avg(i):
        return fsum(w*r[i] for w,r in zip(weight,rows))
    x,y,d=(avg(i) for i in range(3))
    require(len(points)==3)
    for u,v in zip((x,y,d),points):
        same(u,v,eps)
    base=dict(zip(BASE,(avg(i) for i in range(3,7))))
    val=derive(d,base)
    a,b=val['net_improve'],val['net_avoid']
    # min(C,N6)-S = min(C-S,N6-S). No choice after pooling.
    checks=((a,avg(7)),(b,avg(8)),(base['p']+base['q'],avg(9)),
            (val['R'],avg(10)),(val['R'],a-base['h_S']),(a-b,avg(11)))
    if any(abs(r[12])>eps for r in rows) or any(abs(u-v)>eps for u,v in checks):
        return None
    return base

def collect(members,streams,weight,points,eps):
    # Same complete support for each member. Only four new totals per member leave.
    require(tuple(s for s in SEEDS if s in members)==tuple(members))
    require(set(members)==set(streams)==set(points))
    result={}
    for s in members:
        result[str(s)]=single(streams[s],weight,points[s],eps)
    return result

def report(passing,base,d):
    # Authorized paper presentation only. d holds the original unrounded D points.
    require(tuple(s for s in SEEDS if s in passing)==tuple(passing))
    require(set(base)==set(map(str,passing)) and set(d)==set(passing))
    available=[s for s in passing if base[str(s)] is not None]
    one={str(s):derive(number(d[s]),base[str(s)]) for s in available}
    pooled=None
    if len(available)==len(passing)>=2:
        n=len(passing)
        means={k:fsum(base[str(s)][k] for s in passing)/n for k in BASE}
        pooled=derive(fsum(d[s] for s in passing)/n,means)
    return dict(per=one,combined=pooled)

def plan_weights(pop):
    # Never use window count as the weight of a recording or a recording count
    # as the weight of a day. Identical recording names may occur on different days.
    require(len(pop.keys)==len(set(pop.keys))==len(pop.vday)==len(pop.recording)==pop.n>0)
    cells=list(zip(pop.vday,pop.recording))
    counts=Counter(cells)
    records=Counter(day for day,rec in counts)
    return [1./(len(records)*records[day]*counts[day,rec]) for day,rec in cells]

def heldout(pop,loss,registered):
    # AutoBot only. Call after registered 24-field match, MAIN_SEAL and donor match.
    require(set(loss)==set(SEEDS) and pop.n==4817)
    streams={}
    points={}
    for s in SEEDS:
        c,n,u=(loss[s][arm] for arm in ('C-med','N6','S'))
        require(len(c)==len(n)==len(u)==pop.n)
        streams[s]=[(number(i)-number(k),number(i)-number(j),number(j)-number(k))
                    for i,j,k in zip(c,n,u)]
        d=number(registered['S-N6'][str(s)]['point'])
        y=number(registered['N6-C-med'][str(s)]['point'])
        points[s]=(d+y,y,d)
    for key,col in [('S-N6',2),('N6-C-med',1)]:
        same(fsum(v[col] for v in points.values())/3,registered[key]['average']['point'],1e-9)
    return collect(SEEDS,streams,plan_weights(pop),points,1e-9)

def wf(parts,gate):
    require(tuple(part[0] for part in parts)==SEEDS)
    base={}
    for s,z,*_ in parts:
        require(z.gate==gate[s])
        if not z.gate['pass']:
            continue
        m,independent,eps=z.duals
        require(len(z.W1)==len(z.W4)==len(z.W2)==5858)
        require(m.shape==independent.shape==(5858,8))
        points=tuple(fsum(independent[:,i])/5858 for i in (5,2,4))
        triples=list(zip(z.W1,z.W4,z.W2))
        for (x,y,d),row in zip(triples,m):
            same(x,row[5],eps)
            same(y,row[2],eps)
            same(d,row[4],eps)
        b=single(triples,[1./5858]*5858,points,eps)
        if b is not None:
            direct=fsum(r[6]-max(r[0],r[3]) for r in independent)/5858
            if abs(direct-(points[2]-b['h_N']))>eps:
                b=None
        base[str(s)]=b
    return base

def t1(products,joint,eps):
    # After existing alignment and acceptance in the same domain; never E9.
    require(joint['model'] in ('NDPNet','DenseTNT'))
    require(tuple(p['seed'] for p in products)==SEEDS)
    require(all(p['scope']=='T1' and p['model']==joint['model'] for p in products))
    passing=tuple(p['seed'] for p in products if p['gate']['pass'])
    require(passing==tuple(joint['passing']))
    streams={}
    points={}
    keys=tuple((r['id'],r['index'],r['fold']) for r in products[0]['scenes'])
    require(len(keys)==len({r[0] for r in keys})>0)
    require([a[0] for a in keys]==[w for w,ok in products[0]['census'] if ok])
    for p in products:
        require(p['census']==products[0]['census'])
        require(tuple((r['id'],r['index'],r['fold']) for r in p['scenes'])==keys)
        s=p['seed']
        if s in passing:
            rows=(r['F0-29'] for r in p['scenes'])
            streams[s]=[(r['W1'],r['W4'],r['W2']) for r in rows]
            v=joint['per_seed'][str(s)]['views']['F0-29']
            points[s]=tuple(v[k]['point'] for k in ('W1','W4','W2'))
    return collect(passing,streams,[1./len(keys)]*len(keys),points,eps)

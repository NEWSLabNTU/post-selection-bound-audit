"""Draws from the complete ordered axis. Exact rational endpoints for the reduced workload."""
from collections import Counter
from dataclasses import replace
from fractions import Fraction as Q
from functools import lru_cache
import numpy as np
import blocks_29g as blocks
import reduce_29g as reduce
from band_k import make_band
from blocks_29g import plane,check

N=2000
METRICS=('B1','two','two_off','two_on','three','three_off','three_on')

def schedule(n):
    r=np.random.Generator(np.random.PCG64(20261115))
    return r.integers(0,n,size=(N,n),dtype=np.int64)

def q025(values):
    check(len(values)==N,'length')
    s=sorted(values)
    return (s[49]+39*s[50])/40

def lengths(b,w,side):
    residual=tuple(u-plane.dot(w,tuple(c[j] for c in b.columns)) for j,u in enumerate(b.y))
    v=plane.norms(residual)
    return tuple(sum((p[side] for p in v[i:i+30]),Q(0))/30 for i in range(0,len(v),30))

def schedule_ok(ids,n):
    check(ids.dtype==np.int64 and ids.shape==(N,n) and 0<=ids.min() and ids.max()<n,'draw-axis')

def paired(cell,rows,ids):
    schedule_ok(ids,len(cell.keys))
    layout=blocks.prepare(rows)
    check(layout.scenes==tuple(cell.keys[i] for i in cell.live),'live-axis')
    book={(r.seed,r.scene):r for r in rows}
    # Upper fixed-weight endpoint needs a LOWER enclosure of V.
    fixed_v=[]; baseline=[]
    for f in layout.blocks:
        block=[book[f.key[0],layout.scenes[i]] for i in f.positions]
        executed=plane.frames(np.stack([r.direct+r.alpha*r.s for r in block]),len(block))
        residual=tuple(y-x for y,x in zip(f.b2.y,executed))
        fixed_v.append(lengths(replace(f.b2,y=residual,columns=()),(),0))
        baseline.append([lengths(replace(f.b2,columns=()),(),j) for j in (0,1)])

    @lru_cache(maxsize=1)
    def solve(i,local):
        f=layout.blocks[i]
        counts=tuple(k for k in local for _ in range(30))
        pair=tuple(reduce.execute(replace(b,count=counts),t) for b,t in ((f.b2,False),(f.b3,True)))
        return pair

    full=(1,)*len(cell.live)
    # take(full) precedes every resample. Store point weights, not high-width witnesses.
    w0=[None]*len(layout.blocks)

    @lru_cache(maxsize=256)
    def consumed(i,local):
        f=layout.blocks[i]
        c=[0]*len(full)
        for k,n in zip(f.positions,local):c[k]=n
        try:
            x,y=solve(i,local)
            if w0[i] is None:
                check(local==tuple(1 for _ in f.positions),'point-first')
                w0[i]=(x.weights,y.weights)
            p=reduce.consume(f,tuple(c),x,y,w0[i])
        finally:
            solve.cache_clear()
        paths=tuple(e.proof.path if e.proof is not None else 'missing' for e in (x,y) if e is not None)
        return p,paths

    def take(c):
        parts=[]; routes=Counter(); b1=Q(0)
        for i,f in enumerate(layout.blocks):
            local=tuple(c[k] for k in f.positions)
            p,paths=consumed(i,local)
            routes.update(paths)
            parts.append(p)
            if f.key[-1]=='on':b1+=p.contribution(2)
            else:b1+=sum(v*k for v,k in zip(baseline[i][0],local))-p.v
        d=reduce.Draw(tuple(parts),3*sum(c))
        check(sum(p.mass for p in parts)==d.denominator,'support-count')
        if d.denominator==0:return d,None,routes
        v=(b1/d.denominator,)+tuple(d.difference(step,cut) for step in (2,3) for cut in (None,'off','on'))
        check(v[1]==v[2]+v[3] and v[4]==v[5]+v[6],'cuts')
        return d,v,routes

    point,pv,_=take(full)
    draws=[]; left=[]; freqs=[]; paths=Counter()
    for sampled in ids:
        a=np.bincount(sampled,minlength=len(cell.keys))
        c=tuple(int(a[k]) for k in cell.live)
        d,values,r=take(c)
        freqs.append(c);draws.append(d);left.append(values);paths.update(r)
    layout.unchanged(rows)
    stats=reduce.summarize(draws)
    stats.update(routes=dict(paths),undefined=sum(v is None for v in left))
    if stats['undefined']:
        return point,pv,draws,left,stats,None

    @lru_cache(maxsize=512)
    def fixed_loss(i,step,w):
        f=layout.blocks[i]
        if step==1 and f.key[-1]=='off':return baseline[i][1]
        return lengths(f.b3 if step==3 else f.b2,w,1)

    def fixed(d,j):
        step=1 if j==0 else 2 if j<=3 else 3
        cut={2:'off',3:'on',5:'off',6:'on'}.get(j)
        v=[Q(0) for _ in full]
        for i,(f,p) in enumerate(zip(layout.blocks,d.parts)):
            if cut and p.key[-1]!=cut:continue
            w=p.point_weights[int(step==3)]
            for k,x,y in zip(f.positions,fixed_loss(i,step,w),fixed_v[i]):
                v[k]+=x-y
        return tuple(v)

    band=lru_cache(maxsize=128)(make_band(freqs,q025))

    brackets={}
    for j,name in enumerate(METRICS):
        z=[a[j] for a in left]
        idx=sorted(range(N),key=lambda k:z[k])[:60]
        profiles=[fixed(point,j)]+[fixed(draws[k],j) for k in idx]
        lower=q025(z)
        upper=min(band(w) for w in profiles)
        check(lower<=upper,'bracket')
        brackets[name]=(lower,upper,sum(y>0 for y in z),tuple(idx),len(profiles))
    return point,pv,draws,left,stats,brackets

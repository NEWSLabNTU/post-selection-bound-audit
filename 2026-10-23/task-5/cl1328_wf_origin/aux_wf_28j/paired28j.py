"""Conditional in-memory points and paired bands for 28J. No raw draw output.

An Estimate is internal only. It is not a receipt or a public table.
The caller retains custody of the externally authenticated row ordering,
#7 references, U32, common indices and statuses. No sampling occurs here.
"""
from math import fsum, isfinite
import numpy as np
from noise28j import (Estimate, Origin, Scores, context, need, rankcorr)


def search_base(ctx, order, clean):
    """For search only. Provide just admitted (frame, J0, H) in final order."""
    context(ctx)
    need(len(clean)==len(order.selected), 'BASE_COUNT')
    rows=[]
    for i,(frame,b,h) in zip(order.selected,clean):
        c=order.cache[i]
        need(c.frame==frame and isfinite(b) and isfinite(h) and 0<=h<=b
             and (c.outs or h==0), 'BASE_ROW')
        rows.append(Scores(b,None,h,None))
    return Origin(ctx,order,tuple(rows))


def ratio(a,b):
    return None if a is None or b is None or b==0 else finite(a/b)


def finite(x):
    return float(x) if isfinite(x) else None


def gap(r,t):
    return None if t is None or r is None else ratio(r-t,1.-t)


def avg(xs):
    return finite(fsum(xs)/len(xs)) if xs else None


def both(x):
    return None if any(v is None for v in x) else avg(x)


def calculate(c, ix=None):
    """One point or one common resampling row. Preserve multiplicities.
    For ordinary Q, the #7 prefix uses the exact two-column reduction order
    of paired_r3 L67-70, not a mean of per-window ratios.
    """
    seed,method,a,_=c.route
    rows=c.values if ix is None else tuple(c.values[j] for j in ix)
    def vals(k):
        return [r[k] for r in rows if r.get(k) is not None]
    def fraction(name,den):
        if ix is None:
            return ratio(avg(vals(name)),avg(vals(den)))
        x=np.asarray([(r[den],r[name]) for r in rows],dtype=float)
        d,n=x.sum(axis=0)
        return ratio(float(n),float(d))
    if method!='N2':
        return dict(P=avg(vals('P')),signed=avg(vals('signed')),worst=avg(vals('worst')),
                    rho=fraction('P','h'),aligned=avg(vals('aligned')))
    q={}
    for s in c.sources:
        for tag,field,den in (('Q','d','h'),('Qp','dp','hp')):
            q[tag,s]=None if s in c.missing else fraction((field,s),den)
    r=fraction(('dp',seed),'hp')
    t=both([q['Q',s] for s in c.sources])
    tp=both([q['Qp',s] for s in c.sources])
    q.update(R=r,one_minus_R=None if r is None else 1.-r,T=t,Tp=tp,Sp=gap(r,tp),
             native_abs=avg(vals('native_abs')),rank=avg(vals('rank')),
             few=sum(vals('few')),constant=sum(vals('constant')),same=avg(vals('same')))
    if a==1:
        q['S']=gap(r,t)
    if ix is None:
        q['hp_over_h']=fraction('hp','h')
    return q


def point(c):
    p=calculate(c)
    n2=c.route[1]=='N2'
    subset=[r for r in c.values if ('same' in r if n2 else r['available'])]
    p['cross_rank']=rankcorr([r['h'] for r in subset],[r['hp' if n2 else 'P'] for r in subset])
    n=len(c.frames)
    support={k:n for k in p}
    support['cross_rank']=len(subset)
    if n2:
        support['same']=support['constant']=support['few']=len(subset)
        support['rank']=sum(r['rank'] is not None for r in subset)
        for s in c.missing:
            support['Q',s]=support['Qp',s]=0
            for k in ('T','Tp','Sp','S'):
                if k in p:
                    support[k]=0
    else:
        support['aligned']=sum('aligned' in r for r in subset)
    return p,support


def _indices(c,draws,prefix):
    n=len(c.frames)
    for a in (draws,prefix):
        need(type(a) is np.ndarray and a.dtype==np.dtype('<i8') and a.ndim==2 and
             a.shape[1]==n and len(a)>0 and a.flags.c_contiguous, 'INDEX_SHAPE')
    need(draws.min()>=0 and draws.max()<n and len(prefix)<=len(draws) and
         np.array_equal(draws[:len(prefix)],prefix), 'INDEX_PREFIX')


def _kernel(c,draws,prefix,ordinary):
    """Small paper fixtures call this kernel. Public paired() fixes 20000/2000."""
    _indices(c,draws,prefix)
    p,support=point(c)
    seed,m,_,_=c.route
    needed=tuple(s for s in c.sources if s not in c.missing and any(r['h']>0 for r in c.values))
    need(set(ordinary)==set(needed), 'ORDINARY_COVER')
    for s in needed:
        a=ordinary[s]
        need(a.source==s and a.target==seed and a.swap==p['Q',s] and
             np.shape(a.prefix)==(len(prefix),), 'ORDINARY_PAIR')
    # No bands on H'/H, cross-window Spearman or the two underlying #7 directions.
    groups={k:[] for k in p if type(k) is str and k not in ('cross_rank','hp_over_h','one_minus_R')}
    bad={k:0 for k in groups}
    for i,row in enumerate(draws):
        z=calculate(c,row)
        if i<len(prefix):
            for s in needed:
                actual=z['Q',s]
                expected=ordinary[s].prefix[i]
                need(np.isnan(expected) if actual is None else expected==actual, 'ORDINARY_PREFIX')
        for k in groups:
            if z[k] is None or not isfinite(z[k]):
                bad[k]+=1
            else:
                groups[k].append(z[k])
    bands={}
    for k,samples in groups.items():
        bands[k]=None if bad[k] or p[k] is None else tuple(map(float,np.quantile(samples,[.00625,.99375])))
    if m=='N2':
        b=bands['R']
        bands['one_minus_R']=None if b is None else (1.-b[1],1.-b[0])
        bad['one_minus_R']=bad['R']
    return Estimate(c.route,p,bands,bad,support)


def paired(c,frames,draws,prefix,ordinary):
    """The supplied matrix must already be the common authenticated PCG64 draw.
    The #7 projection is keyed by source, in the same paper seed namespace.
    """
    need(tuple(frames)==c.frames, 'DRAW_FRAME')
    need(len(draws)==20000 and len(prefix)==2000, 'DRAW_COUNT')
    return _kernel(c,draws,prefix,ordinary)


def curve_points(small, large):
    """Join estimates only. No readback of 0.1 m, no decision and no interpolation.
    Missing series members are left missing. The caller verifies common cohort.
    """
    need(len(large)==3, 'CURVE_SIZE')
    supplied=(small,)+tuple(large)
    label=None
    for i,item in enumerate(supplied):
        if item is None:
            continue
        s,m,j,a=item.route
        need(m in ('N1','N1b') and type(j) is int and j==i
             and a==('0.1','0.3','1.0','3.0')[i], 'CURVE_ORDER')
        need(label is None or label==(s,m), 'CURVE_ID')
        label=(s,m)
    return supplied

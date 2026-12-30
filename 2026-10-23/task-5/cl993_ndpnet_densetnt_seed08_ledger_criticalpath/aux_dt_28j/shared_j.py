"""Post-consumption only. No reader, scoring, draw generator, interpretation or I/O."""
from dataclasses import dataclass
from math import fsum, isfinite
from numbers import Real
import numpy as np

T3 = (('N1','0'), ('N1b','0'), ('N2','0'), ('N2','1'))
T4 = tuple((k,str(i)) for k in ('N1','N1b') for i in (1,2,3))
LEVELS = {'N1':('0.1','0.3','1.0','3.0'), 'N1b':('0.1','0.3','1.0','3.0'),
          'N2':('0.01','0.1')}


def need(ok, field):
    if not ok:
        raise ValueError(field)


def finite(x):
    return isinstance(x, Real) and not isinstance(x, (bool, np.bool_)) and isfinite(x)


def equal(a,b):
    if type(a) is not type(b):
        return False
    if isinstance(a,tuple):
        return len(a)==len(b) and all(equal(i,j) for i,j in zip(a,b))
    return a==b


@dataclass(frozen=True)
class Window:
    # Original index (not the final rank), physical ID lists without ego, T1 mm.
    pos: int
    name: str
    slots: tuple
    outside: tuple
    native: float
    h: float
    winner: object     # ('R', outgoing ID, incoming ID) or explicit abstention None
    original: object   # original W10 U32 object on matched windows only


@dataclass(frozen=True)
class Base:
    model: str
    seed: str
    source: tuple
    windows: tuple     # already final, original comparison order
    draws: object      # already shared, indexes the final order, never reseeded


@dataclass(frozen=True)
class Consumed:
    # Product uses AD2.Product fields. Each row = (pos, name, ((W10 symbol, ADE_mm), ...)).
    access: str
    product: object
    rows: tuple


def role(product):
    return product.method, product.index


def confirm(b, access, named, packets, stage):
    need(bool(access) and bool(b.source) and bool(b.windows), 'basis')
    ws=b.windows
    need(len({w.name for w in ws})==len(ws) and len({w.pos for w in ws})==len(ws),'support')
    for w in ws:
        ids=w.slots+w.outside
        need(type(w.pos) is int and w.pos>=0 and len(set(ids))==len(ids)
             and len(w.slots)<=31 and (not w.outside or len(w.slots)==31),'roster')
        need(finite(w.native) and finite(w.h) and 0<=w.h<=w.native,'native')
        need((w.winner is None and w.h==0) or
             (w.h>0 and type(w.winner) is tuple and len(w.winner)==3 and w.winner[0]=='R'
              and w.winner[1] in w.slots and w.winner[2] in w.outside),'winner')
        need((w.original is not None)==(len(w.outside)>=32),'u32_scope')
        if w.original is not None:
            need(w.original.locator.window==w.name,'u32_source')
    M=b.draws
    need(isinstance(M,np.ndarray) and M.shape==(20000,len(ws)) and M.dtype.kind in 'iu'
         and M.min()>=0 and M.max()<len(ws),'draws')
    names=tuple(map(role,named))
    need(stage in ('T3','T4') and
         (names==T3 if stage=='T3' else bool(names) and len(set(names))==len(names)
          and all(k in T4 for k in names)),'named_scope')
    need(len(packets)==len(named),'coverage')
    for p,g in zip(named,packets):
        need((p.model,p.seed,p.source)==(b.model,b.seed,b.source) and p.members and p.seal
             and equal(p,g.product) and g.access==access,'product')
        need(equal(tuple((i,key) for i,key,_ in g.rows),tuple((w.pos,w.name) for w in ws)),'order')


def symbol(w, p, key):
    moved=(key[1],) if p.method=='N1' else (w.slots if p.method=='N1b' else w.slots+w.outside)
    return (p.members[0],w.name,key,moved)


def draw_keys(w, method):
    if method=='N1':
        return (('N1',s,j) for s in w.slots for j in range(len(w.outside)))
    return (('N1b',j) for j in range(len(w.slots)*len(w.outside)))


def cells(w,p,record,keys,reference=None):
    v=record[2]
    need(len(v)==len(keys),'length')
    if reference is not None:
        need(len(reference)==len(keys),'length')
    out=[]
    for j,((token,x),k) in enumerate(zip(v,keys)):
        need(equal(token,symbol(w,p,k)) and
             (reference is None or equal(token,reference[j])),'cell')
        need(finite(x) and x>=0,'ade')
        out.append(float(x))
    return out


def avg(z):
    return fsum(z)/len(z) if len(z) else None


def summary(values,M,*,base=None,mask=None,count=False):
    """A04: ratio of scene means on identical draws including repetitions."""
    x=np.asarray(values,dtype=np.float64)
    y=np.ones(len(x)) if base is None else np.asarray(base,dtype=np.float64)
    use=np.ones(len(x),bool) if mask is None else np.asarray(mask,dtype=bool)
    need(len(x)==M.shape[1] and x.shape==y.shape==use.shape and
         np.isfinite(x[use]).all() and np.isfinite(y[use]).all(),'columns')
    n=int(use.sum())
    if not n:
        return dict(n=0, point=None, A98=None, reason='empty')
    denom=avg(y[use])
    pt=fsum(x[use]) if count else (avg(x[use])/denom if denom!=0 else None)
    if n<=4:
        return dict(n=n,point=None,A98=None,reason='small')
    rows=np.empty(len(M),float)
    for start in range(0,len(M),128):
        idx=M[start:start+128]
        ok=use[idx]
        num=np.where(ok,x[idx],0.).sum(axis=1)
        den=np.where(ok,y[idx],0.).sum(axis=1)
        if count:
            den=ok.any(axis=1).astype(float)
        rows[start:start+len(idx)]=np.divide(num,den,out=np.full(len(idx),np.nan),where=den!=0)
    bad=int((~np.isfinite(rows)).sum())
    band=None if bad or pt is None else tuple(map(float,np.quantile(rows,[.00625,.99375],method='linear')))
    return dict(n=n,point=pt,A98=band,undefined=bad)


def ranks(x,y):
    """Average ranks, used only on the replaceable support. No band."""
    def centered(v):
        _,inv,n=np.unique(np.asarray(v,float),return_inverse=True,return_counts=True)
        r=(np.cumsum(n)-(n-1)/2.)[inv.reshape(-1)]
        return r-r.mean()
    if len(x)<2 or len(set(x))==1 or len(set(y))==1:
        return None
    u,v=centered(x),centered(y)
    return float(np.dot(u,v)/np.sqrt(np.dot(u,u)*np.dot(v,v)))


def search(b,g,full=None,heads=None):
    method=g.product.method
    need(method in ('N1','N1b'),'search_role')
    best=[]; worst=[]; signed=[]; matched=[]; refs=[]
    for j,w in enumerate(b.windows):
        L=len(w.outside)
        keys=tuple(draw_keys(w,method))
        data=cells(w,g.product,g.rows[j],keys,None if full is None else full[j])
        gains=[w.native-x for x in data]
        best.append(max(0.,max(gains,default=0.)))
        worst.append(max(0.,-min(gains,default=0.)))
        signed.append(avg(gains) if gains else 0.)
        if L>=32:
            pos=(tuple(s*L+d for s in range(31) for d in range(32))
                 if method=='N1' else tuple(range(992)))
            if heads is not None:
                match,o,slot,joint=heads[len(refs)]
                v=match.n1 if method=='N1' else match.n1b
                need(equal((match.original_window,match.name,match.u32_position,match.u32,o),
                           (w.pos,w.name,len(refs),w.original.locator,w.original)) and
                     equal(v.positions,pos) and
                     equal(slot if method=='N1' else joint,tuple(g.rows[j][2][k][0] for k in pos)),
                     'matched')
            refs.append(w.original)
            matched.append(max(0.,max(gains[k] for k in pos)))
        else:
            matched.append(0.)
    if heads is not None:
        need(len(heads)==len(refs),'matched_count')
    H=[w.h for w in b.windows]
    a=[i for i,w in enumerate(b.windows) if w.outside]
    field=dict(P=summary(best,b.draws),rho=summary(best,b.draws,base=H),
               signed=summary(signed,b.draws),worst=summary(worst,b.draws),
               matched=summary(matched,b.draws,mask=[len(w.outside)>=32 for w in b.windows]),
               spearman=dict(point=ranks([best[i] for i in a],[H[i] for i in a]),n=len(a)))
    # refs are only for in-process lookup. Never copy original rows into the public result.
    return field,tuple(refs)


def row(method,index,metrics):
    return dict(method=method,index=index,metres=LEVELS[method][int(index)],metrics=metrics)


def three(seeds,received,roles):
    """Take only all-three, defined arithmetic means. Never average endpoints."""
    need(len(seeds)==len(set(seeds))==3 and set(received)<=set(seeds),'cohort')
    result={}
    for k in roles:
        rows=[received.get(s,{}).get(k) for s in seeds]
        fields=set().union(*(r['metrics'] for r in rows if r is not None))
        def point(name):
            points=[None if r is None else r['metrics'].get(name,{}).get('point') for r in rows]
            return avg(points) if all(finite(v) for v in points) else None
        result[k]={'missing':tuple(s for s,r in zip(seeds,rows) if r is None),
                   'point':{name:point(name) for name in sorted(fields)} if fields else None}
    return result

"""28F WOMD table 2. Pure in-memory kernel. No site access, data loaders or automatic run."""
from dataclasses import dataclass
from itertools import permutations
import hashlib
import json
import numpy as np

MODELS=('AutoBot','NDPNet','Wayformer')
SEEDS=('20261006','20261007','20261008')
ORDERS=tuple(permutations(MODELS,2))
MS=(1,3,7,15)
BASE=('E','H','rm1','rm3','rm7','rm15')
class Stop(ValueError):
    pass

def need(ok,why):
    if not ok:raise Stop(why)

def exact_payload(data,candidate=None):
    b=json.dumps(data,sort_keys=True,allow_nan=False,separators=(',',':')).encode('ascii')
    if candidate is not None:need(type(candidate) is bytes and candidate==b,'aggregate-only')
    return b

@dataclass(frozen=True)
class Reference:
    # Independent, authenticated projections. Menu sequence must be the exact
    # legal replacement subsequence of the original physical action axis.
    ids:tuple
    folds:tuple
    gates:dict       # model -> 3 bools, positional SEEDS
    legal:dict       # model -> tuple in canonical order of tuples of (out,in)
    eligible:dict    # model -> tuple of real flags, not inferred from score
    common:tuple     # independent ordered list of common eligible keys

@dataclass(frozen=True)
class Row:
    key:str
    fold:int
    eligible:bool
    legal:tuple
    native:float
    errors:tuple     # R errors in mm. No S0, deletion, occlusion or duplicate.

@dataclass(frozen=True)
class Seed:
    model:str
    seed:str
    passed:bool
    rows:tuple
    bootstrap:object=None

def triples(x):
    return type(x) is dict and set(x)==set(MODELS)

def axis(ref):
    need(type(ref) is Reference and type(ref.ids) is tuple and len(ref.ids)>0 and
         all(type(i) is str and i for i in ref.ids) and len(set(ref.ids))==len(ref.ids),'keys')
    n=len(ref.ids)
    need(type(ref.folds) is tuple and len(ref.folds)==n and
         all(type(f) is int and 0<=f<5 for f in ref.folds),'folds')
    need(all(triples(x) for x in (ref.gates,ref.legal,ref.eligible)),'three')
    for m in MODELS:
        g=ref.gates[m]
        need(type(g) is tuple and len(g)==3 and all(type(z) is bool for z in g) and any(g),'gates')
        flags=ref.eligible[m]
        seq=ref.legal[m]
        need(type(seq) is tuple and type(flags) is tuple and len(seq)==len(flags)==n,'proof-length')
        for ok,menu in zip(flags,seq):
            need(type(ok) is bool and type(menu) is tuple and bool(menu)==ok,'qualification')
            need(all(type(p) is tuple and len(p)==2 and p[0]!=p[1] and
                     all(type(a) is str and a for a in p) for p in menu)
                 and len(menu)==len(set(menu)),'legal')
    common=tuple(k for i,k in enumerate(ref.ids) if all(ref.eligible[m][i] for m in MODELS))
    need(type(ref.common) is tuple and common==ref.common,'intersection')
    return np.array([all(ref.eligible[m][i] for m in MODELS) for i in range(n)],dtype=bool)

def finite(x):
    return type(x) in (int,float) and np.isfinite(x)

def keyed(seed,m,j,ref,observed_gate):
    need(type(seed) is Seed and (seed.model,seed.seed)==(m,SEEDS[j]) and
         seed.passed is observed_gate and type(seed.rows) is tuple,'seed')
    if not observed_gate and not seed.rows:return {}
    need(all(type(r) is Row for r in seed.rows),'row')
    by={r.key:r for r in seed.rows}
    need(len(by)==len(seed.rows)==len(ref.ids) and set(by)==set(ref.ids),'bijection')
    if m=='NDPNet' and j==0:need(tuple(by)==ref.ids,'primary-order')
    for i,k in enumerate(ref.ids):
        r=by[k]
        need(type(r.fold) is int and r.fold==ref.folds[i],'fold')
        need(r.eligible is ref.eligible[m][i],'mask')
        need(r.legal==ref.legal[m][i] and type(r.errors) is tuple
             and len(r.errors)==len(r.legal),'menu')
        need(finite(r.native) and r.native>=0 and all(finite(x) and x>=0 for x in r.errors),'error')
    return by

# Exact C730 lines 168-179. Only this pure function is reused from that source.
def rand_m(g, m):
    """E[max(0, max over a uniformly random m-subset of g)]: positive parts sorted descending, weights
    C(N-k, m-1)/C(N, m) for k = 1..N-m+1.  Returns (value, weight sum)."""
    p = np.sort(np.maximum(np.asarray(g, dtype=np.float64), 0.0))[::-1]
    N = len(p)
    if N == 0:
        return 0.0, 1.0
    if m >= N:
        return float(p[0]), 1.0
    k = np.arange(1, N - m + 1, dtype=np.float64)            # ratios for k = 1..N-m
    w = (m / N) * np.concatenate(([1.0], np.cumprod((N - k - m + 1) / (N - k))))
    return float(np.dot(p[:N - m + 1], w)), float(w.sum())

def random_gain(g,m):
    v,s=rand_m(g,m)
    need(abs(s-1.)<=1e-9 and np.isfinite(v),'weights')
    return v

def profile(g):
    h=max(0.,float(g.max()))
    vs=[random_gain(g,b) for b in MS]
    avg=float(np.maximum(0.,g).mean())
    need(abs(avg-vs[0])<=1e-9*max(1.,abs(avg)),'floor')
    need(abs(rand_m(g,len(g))[0]-h)<=1e-12,'full')
    return [h]+vs

def draw_pin(matrix):
    return hashlib.sha256(memoryview(np.ascontiguousarray(matrix,dtype='<i8')).cast('B')).hexdigest()

def draws(ref,M,expected,*,synthetic):
    n=len(ref.ids)
    need(type(M) is np.ndarray and M.ndim==2 and M.shape[1]==n and len(M)>0 and
         M.dtype.kind in 'iu' and M.min()>=0 and M.max()<n,'draw-shape')
    need(draw_pin(M)==expected,'draw-id')
    if not synthetic:
        need(len(M)==20000,'registered-height')
        gen=np.random.Generator(np.random.PCG64(20261115))
        for k in range(0,len(M),100):
            need(np.array_equal(M[k:k+100],gen.integers(0,n,(100,n))),'registered-order')

def means(M,x,mask):
    """Point then draws. Never draw directly from a reduced support."""
    n=len(mask)
    ok=mask.astype(float)
    v=np.where(mask[:,None],x,0.)
    need(np.isfinite(v).all(),'finite')
    out=np.full((len(M)+1,x.shape[1]),np.nan)
    if mask.any():out[0]=x[mask].mean(axis=0)
    for k in range(0,len(M),128):
        idx=M[k:k+128].astype(np.int64,copy=False)
        off=(np.arange(len(idx),dtype=np.int64)*n)[:,None]
        c=np.bincount((idx+off).ravel(),minlength=len(idx)*n).reshape(len(idx),n).astype(float)
        den=(c@ok)[:,None]
        np.divide(c@v,den,out=out[1+k:1+k+len(idx)],where=den>0)
    return out

def stat(x):
    good=np.isfinite(x)
    missed=int((~good[1:]).sum())
    return dict(point=float(x[0]) if good[0] else None,
                A95=np.quantile(x[1:],[.025,.975]).tolist() if good.all() else None,
                invalid_draws=missed)

def columns(v):
    ratio=np.full_like(v,np.nan)
    np.divide(v,v[:,0:1],where=v[:,0:1]>0,out=ratio)
    return v,ratio

def summarize(pair,labels):
    a,b=pair
    return {k:dict(mm=stat(a[:,j]),fraction_E=stat(b[:,j])) for j,k in enumerate(labels)}

def difference(u,v):
    return (u[0]-v[0],u[1]-v[1])

def _prepare(ref,batches,M,pin,synthetic):
    support=axis(ref)
    draws(ref,M,pin,synthetic=synthetic)
    need(triples(batches),'three')
    n=len(support)
    lens={m:np.array(list(map(len,ref.legal[m])),dtype=np.int64) for m in MODELS}
    fixed={m:np.zeros((n,len(BASE))) for m in MODELS}
    balanced={p:np.zeros(n) for p in ORDERS}
    for m in MODELS:
        block=batches[m]
        need(type(block) is tuple and len(block)==3,'seeds')
        for j,s in enumerate(block):
            by=keyed(s,m,j,ref,ref.gates[m][j])
            if m=='NDPNet':need(s.bootstrap==pin,'seed-draw')
            if not s.passed:continue
            for i in np.flatnonzero(support):
                r=by[ref.ids[i]]
                g=r.native-np.asarray(r.errors,dtype=float)
                scores=[r.native]+profile(g)
                fixed[m][i]+=scores
                # Equalize within each window, while this seed's complete R vector exists.
                for other in MODELS:
                    if other==m:continue
                    b=min(int(lens[m][i]),int(lens[other][i]))
                    balanced[m,other][i]+=scores[1] if b==len(g) else random_gain(g,b)
        divisor=sum(ref.gates[m])
        fixed[m]/=divisor
        for other in MODELS:
            if other!=m:balanced[m,other]/=divisor
    return support,lens,fixed,balanced

def _panel(M,state,mask):
    support,lens,fixed,balanced=state
    need(mask.shape==support.shape and mask.dtype==bool and not (mask & ~support).any(),'support')
    x=np.column_stack([fixed[m] for m in MODELS]+[balanced[p] for p in ORDERS])
    z=means(M,x,mask)
    width=len(BASE)
    native={m:columns(z[:,j*width:(j+1)*width]) for j,m in enumerate(MODELS)}
    equal={}
    for j,(m,other) in enumerate(ORDERS):
        equal[m,other]=columns(np.column_stack((native[m][0][:,0],z[:,len(MODELS)*width+j])))
    result=dict(n=int(mask.sum()),models={m:summarize(native[m],BASE) for m in MODELS},pairs={})
    for m,other in ORDERS:
        d=(lens[m]-lens[other])[mask]
        rel=[int((d<0).sum()),int((d==0).sum()),int((d>0).sum())]
        need(sum(rel)==result['n'],'pair-coverage')
        a,b=equal[m,other],equal[other,m]
        result['pairs'][m+'-'+other]=dict(
            left_short_equal_long=rel,
            delta=summarize(difference(native[m],native[other]),BASE),
            equal_budget=dict(left=summarize(a,('E','gain'))['gain'],
                              right=summarize(b,('E','gain'))['gain'],
                              delta=summarize(difference(a,b),('E','gain'))['gain']))
    return result

def _overall(ref,batches,M,pin,synthetic,candidate=None):
    state=_prepare(ref,batches,M,pin,synthetic)
    return exact_payload(_panel(M,state,state[0]),candidate)

def overall(ref,batches,M,pin,*,candidate=None):
    """Only aggregate output. Caller authenticates original evidence and draw pin before invoking."""
    return _overall(ref,batches,M,pin,False,candidate)

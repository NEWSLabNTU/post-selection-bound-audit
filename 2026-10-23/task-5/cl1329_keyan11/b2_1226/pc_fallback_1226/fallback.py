"""Numerical kernel for the frozen fallback addendum. No file IO."""
import hashlib
from decimal import Decimal, ROUND_HALF_UP, ROUND_FLOOR, ROUND_CEILING
import numpy as np

ARMS = ('CG|F0','S|F0','Sdonor|F0','N6|F0')
SEEDS = (20261006,20261007,20261008)
PUBLIC = ('NDPNet','AutoBot','Wayformer')
DIFF = ('minus_CG','minus_donor_fill','minus_N6_fill','minus_S')


class Stop(Exception):
    """Constant category only. Never record input values or exceptions."""


def need(ok, code):
    if not ok:
        raise Stop(code)


def bits(x,n):
    b=np.asarray(x)
    need(b.shape==(n,) and b.dtype.kind in 'buif' and np.isin(b,[0,1]).all(),'binary')
    return b.astype(bool)


def real(x,n):
    v=np.asarray(x,dtype=np.float64)
    need(v.shape==(n,) and np.isfinite(v).all(),'value')
    return v


def check_identity(diffs,inc,a):
    c,s,d,n=inc
    other=np.stack(((~a)*s,(~a)*(s-d),(~a)*(s-n),a*(c-s)))
    need(np.isfinite(diffs).all() and np.array_equal(diffs,other),'identity')


def paired(inc,on):
    need(inc.shape==on.shape and inc.shape[0]==4 and on.dtype==bool,'shape')
    need((inc[~on]==0).all(),'closed')
    c,s,d,n=inc
    a=on[0]
    local=np.where(a,c,s)
    strategies=np.stack((c,np.where(a,c,d),np.where(a,c,n),s))
    result=local-strategies
    check_identity(result,inc,a)
    return result


def digest(draws):
    return hashlib.sha256(memoryview(np.ascontiguousarray(draws,dtype='<i8')).cast('B')).hexdigest()


def registered(n):
    g=np.random.Generator(np.random.PCG64(20261115))
    return np.concatenate((g.integers(0,n,(2000,n)),g.integers(0,n,(18000,n)))).astype('<i8',copy=False)


def draw_means(M,X):
    n=X.shape[0]
    need(M.ndim==2 and M.dtype.kind in 'iu' and M.shape[1]==n and M.size and
         M.min()>=0 and M.max()<n,'matrix')
    mask=np.isfinite(X)
    V,F=np.where(mask,X,0.),mask.astype(float)
    S=np.empty((len(M),X.shape[1]))
    N=np.empty_like(S)
    for k in range(0,len(M),500):
        rows=M[k:k+500].astype(np.int64,copy=False)
        off=(np.arange(len(rows),dtype=np.int64)*n)[:,None]
        C=np.bincount((rows+off).ravel(),minlength=len(rows)*n).reshape(len(rows),n).astype(float)
        S[k:k+len(rows)]=C@V
        N[k:k+len(rows)]=C@F
    need(np.isfinite(S).all(),'draw-sum')
    return np.divide(S,N,out=np.full_like(S,np.nan),where=N>0)


def effect(x,y):
    n=int(np.isfinite(x).sum())
    point=float(np.nanmean(x)) if n else None
    band=list(map(float,np.quantile(y,[.025,.975]))) if np.isfinite(y).all() else None
    return dict(n=n,point=point,A95=band)


def display(triple):
    q=Decimal('.001')
    a,b,c=(Decimal(str(v)).quantize(q,rounding=r) for v,r in
           zip(triple,(ROUND_HALF_UP,ROUND_FLOOR,ROUND_CEILING)))
    return f'{a} [{b}, {c}]'


def compare_g(model,result,ref):
    need(model in PUBLIC and ref['model']==model and ref['key']=='all/N6/comb_minus_corr','G-key')
    need(result['A95'] is not None and result['point'] is not None,'G-empty')
    triple=[result['point'],*result['A95']]
    need([float(v).hex() for v in triple]==[float(v).hex() for v in ref['raw']],'G-exact')
    need(display(triple)==ref['shown'],'G-shown')


def control(rows):
    # Preserve the subtraction AFTER computing the two seed means (4B).
    filled=[]; correction=[]
    for r in rows:
        w1,w4,act=r['old']
        filled.append(np.where(act,w4,w1))
        correction.append(w4)
    return np.mean(np.stack(filled),axis=0)-np.mean(np.stack(correction),axis=0)


def audit_counts(on,fold,counts):
    need(set(counts)==set(ARMS),'counts-schema')
    for k,b in zip(ARMS,on):
        q=counts[k]
        need(set(q)<= {'total','fold'},'count-key')
        if 'total' in q:
            need(type(q['total']) is int and int(b.sum())==q['total'],'count-total')
        if 'fold' in q:
            need(set(q['fold'])==set(map(str,np.unique(fold))),'fold-list')
            for f,w in q['fold'].items():
                need(type(w) is int and int(b[fold==int(f)].sum())==w,'count-fold')


def cell(model,rows,passers,ids,folds,M,ref=None):
    """Rows are already canonical. Keep all seed identities tied to the approved roster."""
    n=len(ids)
    F=np.asarray(folds)
    need(model in PUBLIC+('DenseTNT','MTR') and len(set(ids))==n and n and
         F.shape==(n,) and F.dtype.kind in 'iu' and np.isin(F,range(5)).all(),'order')
    need(passers and tuple(s for s in SEEDS if s in passers)==tuple(passers)
         and tuple(r['seed'] for r in rows)==tuple(passers),'roster')
    ds=[]; detail={}
    for r in rows:
        need(tuple(r['ids'])==tuple(ids) and np.array_equal(r['fold'],F),'key-fold')
        b=bits(r['own'],n)
        if ds: need(np.array_equal(b,own),'own')
        own=b
        inc=np.stack([real(x,n) for x in r['inc']])
        on=np.stack([bits(x,n) for x in r['on']])
        need(not on[:,~own].any(),'outside')
        audit_counts(on,F,r['counts'])
        ds.append(paired(inc,on))
        a,s=on[:2]
        detail[str(r['seed'])]=dict(source=r['source'],counts_checked={k:sorted(q) for k,q in r['counts'].items()},
            **{kind:dict(n=int(u.sum()),cg_closed=int((u&~a).sum()),s_in_closed=int((u&~a&s).sum()))
               for kind,u in [('all',np.ones(n,bool)),('own',own)]})
    x=np.mean(np.stack(ds),axis=0)
    X=np.concatenate([x,np.where(own,x,np.nan)]).T.copy()
    if model in PUBLIC:
        need(ref is not None,'G-required')
        g=real(control(rows),n)
        # Keep control on full matrix-multiply lanes, no extra research columns.
        X=np.column_stack((X,g,np.zeros((n,7))))
    Y=draw_means(M,X)
    if model in PUBLIC: compare_g(model,effect(X[:,8],Y[:,8]),ref)
    return dict(model=model,unit='mm',passers=list(passers),seeds=detail,
                proxy_note='increment_nonzero misses acted zero gains; see each source',
                **{kind:{label:effect(X[:,i],Y[:,i]) for i,label in enumerate(DIFF,start)}
                   for kind,start in [('all',0),('own',4)]})


def mtr_fallback(*,records,passers,ids,folds,order_sha256,index,receipts,draws):
    """Only in the original custodian's validated joint process, after all three are handed back.
    records[seed] = ((statistics_header, arrays), (acted_header, arrays)).
    Pass authenticated latest kept records, registered IDs/folds and original joint draws.
    """
    n=len(ids)
    need(tuple(records)==SEEDS and set(receipts)==set(SEEDS),'mtr-complete')
    need(draws.shape==(20000,n) and draws.dtype.kind in 'iu','mtr-draw')
    rng=np.random.Generator(np.random.PCG64(20261115))
    for p in range(0,len(draws),100):
        need(np.array_equal(draws[p:p+100],rng.integers(0,n,(100,n))),'mtr-draw')
    rows=[]
    for seed in SEEDS:
        (h,t),(j,v)=records[seed]
        for head in (h,j):
            need(head['index']==index and head['source']==receipts[seed] and
                 head['gate']['pass'] is (seed in passers),'mtr-binding')
        if seed not in passers: continue
        need(h['unit']=='mm' and j['order_sha256']==order_sha256,'mtr-order')
        can=bits(v['replaceable'],n)
        on=[bits(v[k],n) for k in ARMS]
        for k,b in zip(ARMS,on):
            need(j['counts'][k]==dict(acted=int(b.sum()),abstained=int((can&~b).sum()),
                                     not_replaceable=int((~can).sum())),'mtr-count')
        for i,k in [(1,'S_choice'),(2,'Sdonor_choice')]:
            need(np.array_equal(real(t[k],n)>=0,on[i]),'mtr-choice')
        rows.append(dict(seed=seed,ids=ids,fold=folds,own=can,on=on,
                         inc=[real(t[k],n)-real(t['baseline'],n) for k in ARMS],
                         counts={k:dict(total=j['counts'][k]['acted']) for k in ARMS},
                         source={k:'F_acted' for k in ARMS}))
    if not passers: return dict(scope='no_passer',table=None)
    return dict(scope='joint' if len(passers)>=2 else 'single_only',
                table=cell('MTR',rows,passers,ids,folds,draws))

"""Internal WOMD gain decomposition in mm, without extra fit, model calls or target access.
No changes to endpoints or grades. Supply only already aligned, eligible rows.
"""
import math
import numpy as np

COLUMNS=('B','W3','W4','N6_S0','W2','W1','S_S0','B_minus_W3')
DESCRIPTIVE=('B','N6_S0','S_S0','B_minus_W3')
def need(yes):
    if not yes: raise ValueError('paired decomposition mismatch')
def vector(x,n):
    a=np.asarray(x,dtype=np.float64)
    need(a.shape==(n,) and np.isfinite(a).all())
    return a
def same(x,y,eps):
    need(math.isfinite(eps) and eps>=0 and x.shape==y.shape and np.isfinite(x).all()
         and np.isfinite(y).all() and np.all(np.abs(x-y)<=eps))

def one(z,n,eps):
    # No inference of B from an external calibration, even if numerically close.
    f=z.fit
    b,t,n6,s=(vector(v,n) for v in (f.baseline,f.external,f.totals['N6|F0'],f.totals['S|F0']))
    w1,w2,w3,w4=(vector(getattr(z,k),n) for k in ('W1','W2','W3','W4'))
    for x,y in ((w3,t),(w4,n6-b),(w2,s-n6),(w1,s-b),(w1,w4+w2),(b+w4,n6),
                (b+w1,s),(b+w4+w2,s)):
        same(x,y,eps)
    main=np.column_stack((b,w3,w4,n6,w2,w1,s,b-t))
    # Independent nested fit and second application of the private training table.
    c,ct,ninc,sinc,extra=(vector(z.independent[k],n) for k in ('C','W3','W4','W1','W2'))
    independent=np.column_stack((c,ct,ninc,c+ninc,extra,sinc,c+sinc,c-ct))
    same(main,independent,eps)
    return main,independent,eps

def second(x,M):
    # Same scenario indices. Count multiplicities instead of indexing the main gain vectors.
    n=len(x)
    need(M.ndim==2 and M.shape[1]==n and M.dtype.kind in 'iu' and M.min()>=0 and M.max()<n)
    q=np.empty((len(M),x.shape[1]),np.float64)
    block=64
    for j in range(0,len(M),block):
        part=M[j:j+block].astype(np.int64,copy=False)
        counts=np.bincount((part+np.arange(len(part))[:,None]*n).ravel(),
                           minlength=len(part)*n).reshape(len(part),n)
        q[j:j+len(part)]=(counts @ x)/n
    q.sort(axis=0)
    def pct(p):
        v=p*(len(M)-1);lo=int(v);r=v-lo
        return (1-r)*q[lo]+r*q[math.ceil(v)]
    mean=np.array([math.fsum(col)/n for col in x.T])
    return np.stack((mean,pct(.025),pct(.975)),axis=1)

def summarize(products,report,M,band):
    # joint.summarize owns passer selection, thresholds, W intervals and status.
    passed=tuple(report['passers'])
    need(passed==tuple(s for s in sorted(products) if products[s].gate['pass']))
    out=dict(per={},joint=None)
    if not passed:return out
    def calculate(selected,seed):
        a=[products[s].duals for s in selected]
        x=np.mean([b[0] for b in a],axis=0)
        ref=sum(b[1] for b in a)/len(a)
        eps=max(b[2] for b in a)
        need(x.shape==ref.shape==(M.shape[1],len(COLUMNS)))
        guard=second(ref,M)
        result={}
        for col,name in enumerate(COLUMNS):
            if name in DESCRIPTIVE:
                r=band(x[:,col],M)
            else:
                z=report['endpoint'][name]
                r=z['joint'] if seed is None else z['per'][seed]
            arr=vector(r,3)
            same(arr,guard[col],eps)
            result[name]=tuple(map(float,arr))
        return result
    for s in passed:out['per'][s]=calculate([s],s)
    if len(passed)>=2:out['joint']=calculate(passed,None)
    return out

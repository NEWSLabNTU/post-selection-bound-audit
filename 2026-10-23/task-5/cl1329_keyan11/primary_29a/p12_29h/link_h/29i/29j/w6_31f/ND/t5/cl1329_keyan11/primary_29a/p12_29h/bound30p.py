"""P12 supplement 03, properties 24 and 28. One immutable block per worker.

Binary64 round-to-nearest. Every response and original column is first
recovered exactly, including the signed axis selection made by blocks_29g.
The approximate fit is only a proposal. Bounds are evaluated separately
on those input columns scaled by the specified powers of two.

Error budget: eps=2^-52 (twice unit roundoff). A dot of depth d has
absolute error <= d*eps/(1-d*eps) times the sum of absolute terms.
Split the Gram into sums of 60 per window then n integer-weighted terms.
Similarly combine direction products and norms in windows of 30 frames.
For each coordinate the depth is <= n+72, for a plane dot the absolute
term sum after averaging is <= 2 max|x| max|y|. Thus 8(n+80)*eps times
the product of maxima suffices, including division and scalar rounding.
A row product R G adds k*||R||inf times this per-entry uncertainty to
the row-sum defect, plus 16(k+4)*eps*k*(1+||R||inf*max|G|) for the
small products, subtraction and row sums. The row norm is rounded up.
We use exact fractions for the eigenvalue, cap, debit and final endpoints.
The proposal cannot certify itself: even its direction is admitted only
after checking the squared norm with slack for two squares and a sum.

Here n and sum(counts) <= 2^20, k <= 10, scaled X <= 2, magnitudes of
y, scaled proposals and R <= 2^120. The absolute allowance 2^-300 also
covers underflow: even discarding all binary64 subnormals in a squared
norm costs below 2^-510 in length. Other operations have depth < 2^22
and at most two subsequent factors of 2^120 besides integer weights.
Outside that range or on failed inverse certification use exact binary
products and the signed orthogonality construction. No numerical rank
decision can remove a column from a certificate.
"""
from dataclasses import replace
from fractions import Fraction as Q
from itertools import product
import math
import numpy as np
from blocks_29g import check, plane
import reduce_29g as reduce
import pool_parts
from pool_parts import THREADS, _small
from types import SimpleNamespace as NS

EPS = 2.**-52
PAD = 2.**-300
CEIL = 2.**120
_latest = None


def clear_cache():
    global _latest
    _latest = None


def _up(v):
    return Q(float(math.nextafter(float(v), math.inf)))


def _raw(x):
    a = np.fromiter(x, np.float64, len(x))
    check(all(t == v for t,v in zip(x, a.tolist())), 'raw-binary64')
    return a


class Block:
    def __init__(self,b):
        self.b = b
        self.y = _raw(b.y)
        self.n = len(b.y)//60
        self.k = len(b.keep)
        check(0 < self.n <= 2**20 and self.k<=10 and len(b.y)==60*self.n,'block-size')
        self.maxy = float(np.max(np.abs(self.y)))
        originals = [_raw(x) for x in b.columns]
        self.indices = []
        # b.keep was frozen before drawing. Zero or duplicate columns only.
        for i,c in enumerate(originals):
            if i in b.keep:
                j = b.keep.index(i)
            elif not np.any(c):
                j = None
            else:
                j = next(j for j,v in enumerate(b.keep)
                         if (b.free[v] or not b.free[i]) and np.array_equal(c, originals[v]))
            self.indices.append(j)
        self.X = np.empty((len(self.y),self.k))
        for j,i in enumerate(b.keep):
            s=plane.binary_scale(Q(float(np.abs(originals[i]).max())))
            check(s==b.scales[j],'scale')
            e=s.numerator.bit_length()-s.denominator.bit_length()
            self.X[:,j]=np.ldexp(originals[i],e)
            check(np.array_equal(np.ldexp(self.X[:,j],-e),originals[i])
                  and all(u==v for u,v in zip(b.x[j],self.X[:,j].tolist())), 'original-scale')
        self.mx = float(np.abs(self.X).max(initial=0))
        check(self.mx<=2,'scaled')
        self.free = np.array([b.free[i] for i in b.keep],dtype=bool)
        active=np.flatnonzero(~self.free)
        self.faces=np.ones((2**len(active),self.k),dtype=bool)
        self.faces[:,active]=list(product((False,True),repeat=len(active)))
        z=self.X.reshape(self.n,60,self.k)
        self.grams=z.transpose(0,2,1)@z
        self.err=8*(self.n+80)*EPS
        self.X.setflags(write=False)
        self.y.setflags(write=False)

    def weights(self,a):
        w=[Q(0)]*len(self.b.names)
        for j,i in enumerate(self.b.keep):
            w[i]=Q(float(a[j]))*self.b.scales[j]
        return tuple(w)


def _faces(H,t,c):
    """Constrained IRLS update. Solve faces together, QR if poorly conditioned."""
    A=H.T@H
    rhs=H.T@t
    masks=c.faces
    if c.k:
        try:
            # The mask fixes excluded coefficients at zero, never removes
            # observations. KKT and conditioning affect only the proposal.
            if np.linalg.cond(A)<1.e10:
                B=A[None,:,:]*(masks[:,:,None]&masks[:,None,:])
                B[:,range(c.k),range(c.k)]+=~masks
                a=np.linalg.solve(B,(masks*rhs)[:,:,None])[:,:,0]
                ok=np.all(a[:,~c.free]>=0,axis=1)
                if ok.any():
                    idx=np.flatnonzero(ok)
                    return a[idx[np.argmax(a[idx]@rhs)]]
        except np.linalg.LinAlgError:
            pass
    R=np.linalg.qr(np.column_stack((H,t)),mode='r')
    A=R[:,:-1]
    v=R[:,-1]
    score=math.inf
    chosen=None
    for mask in masks:
        a=np.zeros(c.k)
        if mask.any():
            a[mask]=np.linalg.lstsq(A[:,mask],v,rcond=max(H.shape)*EPS)[0]
        if np.any(a[~c.free]<0):
            continue
        cost=np.linalg.norm(A@a-v)
        if cost<score:
            chosen,score=a,cost
    check(chosen is not None,'fit')
    return chosen


def _fit(c,m,start,donor=False):
    if not c.k:
        return np.zeros(0)
    X=c.X
    a=start.copy()
    if donor:
        bound=np.sum(np.repeat(m,2)[:,None]*X**2)/.001
        if not bound:
            return a
    for _ in range(64):
        d=(c.y-X@a).reshape(-1,2)
        smooth=np.hypot(np.hypot(d[:,0],d[:,1]),.001)
        if donor:
            t=a+(X.T@((m/smooth)[:,None]*d).ravel())/bound
            t[~c.free]=np.maximum(t[~c.free],0)
        else:
            mult=np.repeat(np.sqrt(m/smooth),2)
            t=_faces(X*mult[:,None],c.y*mult,c)
        if np.array_equal(t,a):
            break
        a=t
    return a


class Draw:
    def __init__(self,c,counts):
        self.c=c
        self.counts=counts
        self.m=np.repeat(np.asarray(counts,dtype=float),30)
        self.M=30*sum(counts)
        self.eigen=Q(0)
        self.cap=Q(0)
        self.route='zero-columns'
        check(self.M and sum(counts)<=2**20,'mass')
        if c.maxy>CEIL:
            raise ArithmeticError()
        if c.k:
            self.route='inverse'
            G=(np.asarray(counts,dtype=float)@c.grams.reshape(c.n,-1)).reshape(c.k,c.k)/self.M
            R=np.linalg.inv(G)
            norm=float(np.linalg.norm(R,ord=np.inf))
            if not 0<norm<=CEIL:
                raise ArithmeticError()
            rn=_up(norm*(1+8*EPS*(c.k+1))+PAD)
            defect=float(np.linalg.norm(np.eye(c.k)-R@G,ord=np.inf))
            ge=_up(c.err*c.mx*c.mx+PAD)
            e=_up(defect)+c.k*rn*ge+16*(c.k+4)*c.k*Q(EPS)*(1+rn*Q(float(np.abs(G).max())))+Q(PAD)
            if not e<Q(1,2):
                raise ArithmeticError()
            self.eigen=(1-e)/rn
            min_mass=Q(min(k for k in counts if k),self.M)
            self.cap=2*self.upper(c.y,0)/plane.root(self.eigen*min_mass)[0]

    def upper(self,r,sum_a):
        c=self.c
        t=r.reshape(-1,2)
        length=np.sqrt(t[:,0]*t[:,0]+t[:,1]*t[:,1])
        avg=(length.reshape(c.n,30).sum(axis=1)@np.asarray(self.counts,dtype=float))/self.M
        # ||e||_2 <= 2 max|e_i|, including k products and subtraction.
        margin=16*(c.k+4)*EPS*(c.maxy+c.mx*sum_a)+c.err*float(np.max(np.abs(r)))
        return _up(avg+margin+PAD)

    def certificate(self,w,*,winner=None):
        c=self.c
        b=c.b
        check(len(w)==len(b.names) and all(f or t>=0 for t,f in zip(w,b.free)),'cone')
        a=[Q(0)]*c.k
        for j,v in zip(c.indices,w):
            if j is not None and v:
                a[j]+=v/b.scales[j]
        x=np.asarray(a,dtype=float)
        if not all(t==v for t,v in zip(a,x.tolist())) or np.max(np.abs(x),initial=0)>CEIL:
            raise ArithmeticError()
        r=c.y-c.X@x
        hi=self.upper(r,float(np.abs(x).sum()))
        d=r.reshape(-1,2)
        norms=np.hypot(d[:,0],d[:,1])
        z=np.zeros_like(d)
        np.divide(d,norms[:,None],out=z,where=(norms>1e-140)[:,None])
        z*=1-16*EPS
        z[self.m==0]=0
        check(np.all(z[:,0]*z[:,0]+z[:,1]*z[:,1]<=1-4*EPS),'unit-directions')
        weighted=(z*self.m[:,None]).reshape(c.n,1,60)
        def avg(array):
            a=array.reshape(c.n,60,-1)
            return (weighted@a).sum(axis=0)[0]/self.M
        val=Q(float(avg(c.y)[0]))-_up(c.err*c.maxy+PAD)
        if c.k:
            dots=avg(c.X)
            error=_up(c.err*c.mx+PAD)
            debit=sum(abs(Q(float(p)))+error if fr else max(Q(0),Q(float(p))+error)
                      for p,fr in zip(dots,c.free))
            val-=self.cap*debit
        lo=max(Q(0),val)
        check(lo<=hi,'interval')
        if winner is not None and (not winner or lo>winner[0].lower):
            winner[:]=[NS(lower=lo,raw=z,projection=None,
                          debit=self.cap*debit if c.k else Q(0))]
        return hi,lo

def _lift(x):
    d=max(t.denominator for t in x)
    return tuple(int(t.numerator)*(d//t.denominator) for t in x),d


def _ip(x,y,m,total):
    a,b=x
    c,d=y
    return Q(sum(k*v*t for k,v,t in zip(m,a,c) if k and v and t),b*d*total)


class Exact:
    """Second route on the exact dyadic inputs. No approximate orthogonality."""
    def __init__(self,c,counts):
        self.c=c
        self.counts=counts
        self.m=np.repeat(np.asarray(counts,dtype=float),30)
        self.weights=tuple(v for v in counts for _ in range(60))
        self.M=30*sum(counts)
        self.route='orthogonal' if c.k else 'zero-columns'
        self.eigen=Q(0)
        self.y=_lift(c.b.y)
        self.xs=tuple(_lift(x) for x in c.b.x)
        def prod(a,b):
            return _ip(a,b,self.weights,self.M)
        self.dot=prod
        self.G=tuple(tuple(prod(a,b) for a in self.xs) for b in self.xs)
        self.cross=tuple(prod(self.y,x) for x in self.xs)

    def certificate(self,w,*,winner=None):
        c=self.c
        check(all(u or v>=0 for u,v in zip(c.b.free,w)),'exact-cone')
        coeff=[Q(0)]*c.k
        for j,v in zip(c.indices,w):
            if j is not None:
                coeff[j]+=v/c.b.scales[j]
        h=self.y[1]
        for t,(_,d) in zip(coeff,self.xs):
            h=max(h,(t/d).denominator)
        r=[v*(h//self.y[1]) for v in self.y[0]]
        for t,(x,d) in zip(coeff,self.xs):
            if t:
                p=t*h/d
                check(p.denominator==1,'exact-denominator')
                r=[u-p.numerator*v for u,v in zip(r,x)]
        # Truncate the normalized directions inward. Recheck the unit disk
        # with integers. Root enclosures use an absolute 160-bit grid.
        U=1<<160
        a=0
        z=[0]*len(r)
        for i,m in enumerate(self.weights[::2]):
            if not m:
                continue
            x,y=r[2*i:2*i+2]
            if not (x or y):
                continue
            s=(x*x+y*y)<<320
            v=math.isqrt(s)
            v+=int(v*v<s)
            a+=m*v
            ax=(abs(x)<<320)//v
            ay=(abs(y)<<320)//v
            check(ax*ax+ay*ay<=U*U,'unit-exact')
            z[2*i]=ax if x>0 else -ax
            z[2*i+1]=ay if y>0 else -ay
        hi=Q(a,h*U*self.M)
        zz=(z,U)
        t=tuple(self.dot(x,zz) for x in self.xs)
        G=self.G
        active=[i for i,free in enumerate(c.free) if free]
        def sub(ids):
            return tuple(tuple(G[i][j] for j in ids) for i in ids)
        while True:
            basis=[]
            for j in active:
                if plane.inverse(sub(basis+[j])) is not None:
                    basis.append(j)
            co=plane.mv(plane.inverse(sub(basis)),tuple(t[j] for j in basis)) if basis else ()
            correction=tuple(plane.dot(co,tuple(row[j] for j in basis)) for row in G)
            prod=tuple(a-b for a,b in zip(t,correction))
            check(all(prod[j]==0 for j in active),'projection')
            add=[j for j,v in enumerate(prod) if v>0 and not c.free[j]]
            if not add:
                break
            active.extend(add)
        # Raw omitted columns were rechecked as literal zeros or duplicates.
        for free,j in zip(c.b.free,c.indices):
            if j is not None:
                check(prod[j]==0 if free else prod[j]<=0,'orthogonal-original')
        # Each positive frame mass >=1. Unweighted correction at any
        # supported frame <= square root of its unnormalised weighted sum.
        square=plane.dot(co,tuple(correction[j] for j in basis))*self.M
        length=plane.root(square)[1]
        delta=plane.dot(co,tuple(self.cross[j] for j in basis))
        lo=max(Q(0),(self.dot(self.y,zz)-delta)/(1+length))
        check(lo<=hi,'exact-order')
        if winner is not None and (not winner or lo>winner[0].lower):
            winner[:]=[NS(lower=lo,raw=zz,projection=(tuple(basis),co,length),debit=Q(0))]
        return hi,lo


def _solve(c,counts,third,*,capture=None):
    try:
        d=Draw(c,counts)
    except (np.linalg.LinAlgError,ArithmeticError):
        d=Exact(c,counts)
    attempts=[]
    winner=[] if capture is not None else None
    def take(w):
        hi,lo=d.certificate(w,winner=winner)
        attempts.append((hi,lo,w))
    def propose(a,donor=False):
        take(c.weights(_fit(c,d.m,a,donor)))
    propose(np.zeros(c.k))
    if attempts[0][0]-attempts[0][1]>plane.LIMIT:
        propose(np.ones(c.k))
    if third:
        i=c.b.names.index('W')
        start=np.zeros(c.k)
        j=c.indices[i]
        raw=[Q(0)]*len(c.b.names)
        raw[i]=Q(1)
        take(tuple(raw))
        if j is not None:
            start[j]=float(1/c.b.scales[j])
        propose(start,True)
    hi,_,w=min(attempts,key=lambda a:a[0])
    low=max(p[1] for p in attempts)
    check(low<=hi,'cross-order')
    if capture is not None:
        # max() keeps the first tie before rounding, independently of min(hi).
        check(winner[0].lower==low,'point-lower')
        capture.append(winner[0])
    # Round only the certified lower end down, never toward the proposal.
    low=Q((low.numerator<<160)//low.denominator,1<<160)
    return hi,low,w,d.route,d.eigen


def _evidence(b,result,chosen):
    """Only the original point is observed, in the process holding V."""
    hi,lo,w,route,eigen=result
    if not chosen.lower:
        z=(Q(0),)*len(b.y)
        eigen=debit=Q(0)
        route='zero'
    elif chosen.projection is None:
        z=tuple(Q(float(t)) for t in chosen.raw.flat)
        debit=chosen.debit
    else:
        raw,U=chosen.raw
        basis,co,length=chosen.projection
        z=plane._Projected(tuple(Q(t,U) for t in raw),b.count,
                           tuple(b.x[i] for i in basis),co,length)
        debit=Q(0)
    check(plane._unit(b,z) and plane._witness_inner(b,b.y,z)-debit>=lo,'point-witness')
    return NS(point=hi,weights=w,proof=NS(z=z,eigen=eigen,debit=debit,path=route,
                                        lower=lo,rounded_positive=chosen.lower>0))


def _part(f,n,counts,point,*,original=None):
    global _latest
    check(len(counts)==len(f.positions) and all(type(t) is int and t>=0 for t in counts)
          and all(0<=i<n for i in f.positions),'local-axis')
    total=sum(counts)
    if original is not None:
        check(point is None and total and counts==(1,)*len(counts),'original-only')
    if not total:
        return pool_parts._part(f,n,counts,point)
    if point is None:
        check(counts==(1,)*len(counts),'point-first')
    if _latest is None or _latest[0] is not f:
        _latest=None
        _latest=(f,Block(f.b2),Block(f.b3))
    capture=[] if original is not None else None
    try:
        with np.errstate(over='raise',divide='raise',invalid='raise'):
            two=_solve(_latest[1],counts,False,capture=capture)
            three=_solve(_latest[2],counts,True,capture=capture)
    except (ArithmeticError,np.linalg.LinAlgError):
        capture=None
        return pool_parts._part(f,n,counts,point,original=original)
    check(max(two[1],three[1])<=two[0],'nested')
    v=sum((a*b for a,b in zip(f.v_upper,counts) if b),Q(0))
    routes=(two[3],three[3])
    gap=tuple(j for j,e in enumerate((two,three),2) if e[0]-e[1]>plane.LIMIT)
    eigen=min((p[4] for p in (two,three) if p[3]!='zero-columns'),default=None)
    part=reduce.Part(f.key,total,two[1],max(two[1],three[1]),three[1],v,(),gap,
                     'orthogonal' in routes,eigen,max(map(abs,two[2]+three[2])),
                     (two[2],three[2]))
    if original is not None:
        original(f,_evidence(f.b2,two,capture[0]),_evidence(f.b3,three,capture[1]))
    return part,routes

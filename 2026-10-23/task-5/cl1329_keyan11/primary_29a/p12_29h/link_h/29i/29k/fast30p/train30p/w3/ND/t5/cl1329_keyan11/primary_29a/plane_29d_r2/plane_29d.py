"""Synthetic in-memory verification of one block of planar arms (signed 24-26).

No label/ledger adapter. Each window is a sequence of 30 xy pairs in mm.
The caller fixes the block and arm semantics BEFORE calling this kernel.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import isqrt
from typing import Union
import numpy as np
from exact16 import dot, binary_scale, inverse, mv, mm, I

LIMIT = Q(1, 1000)
FREE = ('CG.x','CG.y','N6')
CONE = ('B','V.direct')


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


@lru_cache(maxsize=4096)
def root(x):
    """Outward rational enclosure; use a relative binary scale, even at 2^-1200."""
    if not x:
        return Q(0), Q(0)
    scale = Q(2)**(112 + (x.denominator.bit_length()-x.numerator.bit_length())//2)
    v = x*scale*scale
    n = isqrt(v.numerator//v.denominator)
    lo = Q(n)/scale
    return lo, lo if lo*lo == x else Q(n+1)/scale


def frames(a, n):
    require(type(a) is np.ndarray and a.dtype == np.float64 and
            a.shape == (n,30,2) and np.isfinite(a).all(), 'frames')
    return tuple(Q(float(v)) for v in a.flat)


def _tree_mean(sums, total):
    """Unreduced exact integer bins, then pairwise rational addition."""
    cuts=[Q(n,d) for d,n in sums.items() if n]
    while len(cuts)>1:
        nxt=[cuts[i]+cuts[i+1] for i in range(0,len(cuts)-1,2)]
        if len(cuts)%2:
            nxt.append(cuts[-1])
        cuts=nxt
    return (cuts[0] if cuts else Q(0))/total


def _mean(self, a):
    count=self.count
    if type(a) is tuple and len(a)==len(count):
        sums={}
        for m,x in zip(count,a):
            if type(x) is not Q or type(m) is not int:
                break
            if m and x.numerator:
                d=x.denominator
                sums[d]=sums.get(d,0)+m*x.numerator
        else:
            return _tree_mean(sums,sum(count))
    return dot(count,a)/sum(count)


def _inner(self, a, b):
    count=self.count
    if type(a) is type(b) is tuple and len(a)==len(b)==2*len(count):
        sums={}
        for i,(x,y) in enumerate(zip(a,b)):
            m=count[i//2]
            if type(x) is not Q or type(y) is not Q or type(m) is not int:
                break
            if m and x.numerator and y.numerator:
                d=x.denominator*y.denominator
                sums[d]=sums.get(d,0)+m*x.numerator*y.numerator
        else:
            return _tree_mean(sums,sum(count))
    return self.mean(tuple(a[i]*b[i]+a[i+1]*b[i+1] for i in range(0,len(a),2)))


@dataclass(frozen=True)
class Block:
    y: tuple
    columns: tuple
    free: tuple
    names: tuple
    count: tuple
    keep: tuple
    scales: tuple
    x: tuple

    mean=_mean
    inner=_inner


def block(u, cols, count):
    """Generic, after signed column definition. Include all original rows for binding."""
    require(type(count) is tuple and count and all(type(i) is int and i>=0 for i in count),'mass')
    n=len(count)
    y=frames(u,n)
    names=tuple(c[0] for c in cols)
    require(len(names)==len(set(names)) and all(type(c[1]) is bool for c in cols),'schema')
    free=tuple(c[1] for c in cols)
    columns=tuple(frames(c[2],n) for c in cols)
    keep=[]
    seen=set()
    for j in sorted(range(len(cols)),key=lambda j:not free[j]):
        bits=cols[j][2].tobytes()
        if any(columns[j]) and bits not in seen:
            keep.append(j)
            seen.add(bits)
    scales=tuple(binary_scale(max(map(abs,columns[j]))) for j in keep)
    x=tuple(tuple(v*s for v in columns[j]) for j,s in zip(keep,scales))
    return Block(y,columns,free,names,tuple(m for m in count for _ in range(30)),tuple(keep),scales,x)


def deployed(u,cg,n6,base,direct,count):
    """Fired block, step one/two. The last column excludes the local S contribution."""
    frames(cg,len(count))
    gx=cg.copy()
    gy=cg.copy()
    gx[:,:,1]=0.
    gy[:,:,0]=0.
    cols=tuple((k,k in FREE,a) for k,a in zip(FREE+CONE,(gx,gy,n6,base,direct)))
    return block(u,cols,count)


def from_29a(seed, keys, cg, n6, base, direct, count):
    """Consume a previously checked seed and the toy executed columns in its live order."""
    rows=tuple(w for w in seed.windows if w.actions)
    require(seed.geometry=='plane' and keys==tuple((w.key,w.fold,w.anchor) for w in rows),'keys')
    require(all(np.array_equal(w.u,w.target-w.cal) for w in rows),'residual')
    return deployed(np.stack([w.u for w in rows]),cg,n6,base,direct,count)


def gram(b,ids):
    return tuple(tuple(b.inner(b.x[i],b.x[j]) for j in ids) for i in ids)


def eigen_floor(g):
    r=inverse(g)
    if r is None:
        return Q(0)
    e=max(sum(abs(a-b) for a,b in zip(row,unit)) for row,unit in zip(mm(r,g),I(len(g))))
    return (1-e)/max(sum(map(abs,row)) for row in r) if e<Q(1,2) else Q(0)


@dataclass(frozen=True,eq=False)
class _Projected:
    """Exact expansion of (raw - X_basis @ co)/(1+length), with zero-mass masking."""
    raw: tuple
    count: tuple
    cols: tuple
    co: tuple
    length: Q

    def __len__(self):
        return len(self.raw)

    def __getitem__(self,i):
        k=range(len(self))[i]
        if isinstance(k,range):
            return tuple(self[j] for j in k)
        d=dot(self.co,tuple(x[k] for x in self.cols)) if self.count[k//2] else Q(0)
        return (self.raw[k]-d)/(1+self.length)

    def __eq__(self,other):
        if type(other) is _Projected:
            if (self.raw,self.count,self.cols,self.co,self.length)==(
                    other.raw,other.count,other.cols,other.co,other.length):
                return True
            return tuple(self)==tuple(other)
        if type(other) is tuple:
            return tuple(self)==other
        return NotImplemented

    def __hash__(self):
        return hash(tuple(self))


def project(b,z,flags):
    return _project(b,z,flags,gram(b,range(len(b.x))))


def _project(b,z,flags,G):
    """Use the original ordered active set and weighted basis on the exact Gram."""
    h=tuple(b.inner(x,z) for x in b.x)
    active=[j for j,f in enumerate(flags) if f]
    def sub(ids):
        return tuple(tuple(G[i][j] for j in ids) for i in ids)
    while True:
        basis=[]
        for j in active:
            if inverse(sub(basis+[j])) is not None:
                basis.append(j)
        co=mv(inverse(sub(basis)),tuple(h[j] for j in basis)) if basis else ()
        # Masked rows have zero mass in every inner product; d is zero there.
        gd=tuple(dot(co,tuple(row[j] for j in basis)) for row in G)
        g=tuple(a-v for a,v in zip(h,gd))
        require(all(g[j]==0 for j in active),'projection')
        add=[j for j,v in enumerate(g) if not flags[j] and v>0]
        if not add:
            break
        active.extend(add)
    square=dot(co,tuple(gd[j] for j in basis))*sum(b.count)
    length=root(square)[1]
    expr=_Projected(z,b.count,tuple(b.x[j] for j in basis),co,length)
    return expr,length,tuple(active)


def _witness_inner(b,v,z):
    if type(z) is _Projected:
        return (b.inner(v,z.raw)-dot(z.co,tuple(b.inner(v,x) for x in z.cols)))/(1+z.length)
    return b.inner(v,z)


def _unit(b,z):
    def check(t):
        return all(x*x+y*y<=1 for x,y in zip(t[::2],t[1::2]))
    if (type(z) is _Projected and z.count==b.count and
            len(z.cols)==len(z.co) and z.length>=0 and
            all(type(n) is int and n>=0 for n in z.count) and check(z.raw)):
        # Rebuild the weighted squared norm from the stored expression itself.
        # Each nonempty mass is >=1, so every correction has norm <= length.
        # A zero-mass correction is zero. Apply triangle inequality per frame.
        H=tuple(tuple(b.inner(a,c) for c in z.cols) for a in z.cols)
        square=dot(z.co,mv(H,z.co))*sum(z.count)
        if 0<=square<=z.length*z.length:
            return True
    return check(z)


def norms(x):
    return tuple(root(a*a+c*c) for a,c in zip(x[::2],x[1::2]))


@dataclass(frozen=True)
class Proof:
    w: tuple
    point_lo: Q
    point_hi: Q
    lower: Q
    gap: Q
    path: str
    z: Union[tuple,_Projected]
    eigen: Q
    cap: Q
    debit: Q
    correction: Q
    active: tuple
    products: tuple


class LocalFloor:
    """One execute, including all starts. A fresh certify without local is the reviewer."""
    def __init__(self,b):
        self.problem=b
        self.pair=None

    def get(self,b):
        require(self.problem is b,'floor-problem')
        if self.pair is None:
            g=gram(b,range(len(b.x)))
            self.pair=(g,eigen_floor(g))
        return self.pair


def certify(b,w,*,local=None):
    """Exact on the submitted binary values. No floating rank or fitted objective is trusted."""
    w=tuple(Q(a) for a in w)
    require(len(w)==len(b.names) and all(f or a>=0 for a,f in zip(w,b.free)),'weights')
    if not any(b.count):
        return Proof(w,Q(0),Q(0),Q(0),Q(0),'empty',(),Q(0),Q(0),Q(0),Q(0),(),())
    r=tuple(u-dot(w,tuple(c[i] for c in b.columns)) for i,u in enumerate(b.y))
    lens=norms(r)
    lo,hi=(b.mean(tuple(v[k] for v in lens)) for k in (0,1))
    z=tuple(x/lens[i//2][1] if lens[i//2][1] and b.count[i//2] else Q(0) for i,x in enumerate(r))
    flags=tuple(b.free[i] for i in b.keep)
    if local is not None and b.x:
        G,eig=local.get(b)
    else:
        G=gram(b,range(len(b.x))) if b.x else ()
        eig=eigen_floor(G) if b.x else Q(0)
    cap=debit=correction=Q(0)
    active=()
    if eig:
        path='inverse'
        minimum=Q(min(m for m in b.count if m),sum(b.count))
        cap=2*b.mean(tuple(t[1] for t in norms(b.y)))/root(eig*minimum)[0]
        prod=tuple(b.inner(x,z) for x in b.x)
        debit=cap*sum((abs(a) if f else max(a,Q(0))) for a,f in zip(prod,flags))
    elif b.x:
        path='orthogonal'
        z,correction,active=_project(b,z,flags,G)
    else:
        path='zero-columns'
    products=tuple(_witness_inner(b,col,z) for col in b.columns)
    if not eig:
        require(all(t==0 if f else t<=0 for t,f in zip(products,b.free)),'original-columns')
    require(_unit(b,z),'direction')
    lower=max(Q(0),_witness_inner(b,b.y,z)-debit)
    require(lower<=hi,'order')
    return Proof(w,lo,hi,lower,hi-lower,path,z,eig,cap,debit,correction,active,products)


def require_same_problem(original, proposed):
    """Guard against submitting a smaller cone, a sign change, or a different support."""
    def columns(b):
        return {name:(f,x) for name,f,x in zip(b.names,b.free,b.columns)}
    require(original.y==proposed.y and original.count==proposed.count
            and columns(original)==columns(proposed),'wrong-column')


def propose(b,restart):
    """Small-block candidate only: smoothed IRLS with explicit nonnegative faces."""
    k=len(b.x)
    require(k<=10,'small-block')
    w=[Q(0)]*len(b.names)
    if not k or not any(b.count):
        return tuple(w)
    x=np.asarray(b.x,dtype=float).T
    y=np.asarray(b.y,dtype=float)
    m=np.asarray(b.count,dtype=float)
    cone=[j for j,i in enumerate(b.keep) if not b.free[i]]
    faces=[]
    for mask in product((False,True),repeat=len(cone)):
        drop={i for i,on in zip(cone,mask) if not on}
        faces.append([i for i in range(k) if i not in drop])
    a=np.full(k,1. if restart else 0.)
    for it in range(64):
        r=(y-x@a).reshape(-1,2)
        smooth=np.hypot(np.hypot(r[:,0],r[:,1]),0.001)
        weight=np.repeat(np.sqrt(m/smooth),2)
        h=x*weight[:,None]
        v=y*weight
        best=np.inf
        chosen=None
        for ids in faces:
            t=np.zeros(k)
            if ids:
                t[ids]=np.linalg.lstsq(h[:,ids],v,rcond=None)[0]
            if any(t[j]<0 for j in cone):
                continue
            loss=np.linalg.norm(h@t-v)
            if loss<best:
                best,chosen=loss,t
        require(chosen is not None,'no-candidate')
        if np.array_equal(a,chosen):
            break
        a=chosen
    for j,i in enumerate(b.keep):
        w[i]=Q(float(a[j]))*b.scales[j]
    return tuple(w)


@dataclass(frozen=True)
class Result:
    point: Proof
    bound: Proof
    attempts: tuple

    @property
    def gap(self):
        return self.point.point_hi-self.bound.lower

    @property
    def status(self):
        if self.point.path=='empty':
            return 'empty'
        return 'open' if self.gap>LIMIT else 'within'


def fit(b, *, initial=None, local=None):
    first=certify(b,propose(b,False) if initial is None else initial,local=local)
    tried=[first]
    if first.gap>LIMIT:
        tried.append(certify(b,propose(b,True),local=local))
    return Result(min(tried,key=lambda p:p.point_hi),max(tried,key=lambda p:p.lower),tuple(tried))


def ledger(u,cg,n6,base,direct,s,count):
    """On-block accounting. Enforce the signed cone independently of hand-case permutations."""
    b=deployed(u,cg,n6,base,direct,count)
    candidate=fit(b)
    if candidate.status=='empty':
        return candidate,None
    frames(s,len(count))
    def loss(d):
        return np.average(np.linalg.norm(u-d,axis=2).mean(axis=1),weights=count)
    B,V=loss(base),loss(direct+s)
    point=float(candidate.point.point_hi)
    return candidate,dict(B=B,V=V,alpha=B-V,retuned=B-point,
                          remaining=point-V,lower_minus_V=float(candidate.bound.lower)-V)

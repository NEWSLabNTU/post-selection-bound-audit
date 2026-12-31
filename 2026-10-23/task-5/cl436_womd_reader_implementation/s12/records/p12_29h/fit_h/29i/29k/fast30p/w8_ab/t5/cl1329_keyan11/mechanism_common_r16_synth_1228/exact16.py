"""Exact polyhedral specialization for the axial, stationary 30-frame synthetic books.
No float tolerance is used to decide feasibility or column rank."""
import math
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
import numpy as np
from typing import NamedTuple

class Opt(NamedTuple):
    w: tuple
    lower: Q
    z: tuple
    path: int
    eig: Q
    cap: float
    gap: Q

def dot(x,y):
    return sum((u*v for u,v in zip(x,y)),Q(0))

def I(n):
    return tuple(tuple(Q(i==j) for j in range(n)) for i in range(n))

def T(A): return tuple(zip(*A))
def mv(A,v): return tuple(dot(r,v) for r in A)
def mm(A,B): return tuple(mv(T(B),r) for r in A)

@lru_cache(32768)
def inverse(A):
    n=len(A)
    b=[list(a+e) for a,e in zip(A,I(n))]
    for j in range(n):
        i=next((i for i in range(j,n) if b[i][j]),None)
        if i is None: return None
        b[i],b[j]=b[j],b[i]
        b[j]=[v/b[j][j] for v in b[j]]
        for k in range(n):
            if k!=j and b[k][j]:
                b[k]=[v-b[k][j]*w for v,w in zip(b[k],b[j])]
    return tuple(tuple(r[n:]) for r in b)

@lru_cache(4096)
def certify_gram(X):
    # Gram over distinct input constraints. Each present at least once.
    if not X[0]: return Q(0)
    G=mm(T(X),X)
    R=inverse(G)
    if R is None: return Q(0)
    e=max(sum(abs(x-y) for x,y in zip(a,b)) for a,b in zip(mm(R,G),I(len(G))))
    return (1-e)/max(sum(map(abs,r)) for r in R) if e<Q(1,2) else Q(0)

@lru_cache(1024)
def candidates(X,y,free,start,closest,scale):
    # Intersect residual hyperplanes and bounds. For nearest minimizer also
    # project start onto each possible affine face, in original coordinates.
    k=len(free)
    rows=X+I(k)
    rhs=y+(Q(0),)*k
    p={}
    for size in (range(k+1) if closest else [k]):
        for indices in combinations(range(len(rows)),size):
            A=tuple(rows[i] for i in indices)
            b=tuple(rhs[i] for i in indices)
            if size==k:
                inv=inverse(A)
                if inv is None: continue
                w=mv(inv,b)
            elif size:
                At=tuple(tuple(x/(s*s) for x in r) for r,s in zip(T(A),scale))
                inv=inverse(mm(A,At))
                if inv is None: continue
                delta=mv(At,mv(inv,tuple(t-u for t,u in zip(b,mv(A,start)))))
                w=tuple(u+v for u,v in zip(start,delta))
            else: w=start
            if any(a<0 and not f for a,f in zip(w,free)): continue
            if w not in p:
                p[w]=(tuple(b-a for a,b in zip(mv(X,w),y)),
                      sum(((a-b)*s)**2 for a,b,s in zip(w,start,scale)))
    return tuple((w,r,d) for w,(r,d) in p.items())

@lru_cache(2048)
def templates(X,Z):
    # At a vertex of the dual feasible face, some zero residuals hit their
    # box bounds. Solve remaining coordinates by exact column equations.
    z=[]
    for size in range(min(len(Z),len(X[0])),-1,-1):
        for ids in combinations(Z,size):
            rest=tuple(i for i in Z if i not in ids)
            for cols in combinations(range(len(X[0])),size):
                inv=inverse(tuple(tuple(X[i][j] for i in ids) for j in cols))
                if inv is not None: z.append((ids,rest,cols,inv))
    return z

def direction(X,r,n,free):
    Z=tuple(i for i,v in enumerate(r) if not v)
    if len(Z)==len(r): return (Q(0),)*len(r)
    for ids,rest,cols,inv in templates(X,Z):
        for signs in product((-1,1),repeat=len(rest)):
            masses=[Q(k*((v>0)-(v<0))) for k,v in zip(n,r)]
            for i,s in zip(rest,signs): masses[i]=Q(s*n[i])
            rhs=tuple(-dot(masses,col) for j,col in enumerate(T(X)) if j in cols)
            for i,v in zip(ids,mv(inv,rhs)): masses[i]=v
            if any(abs(m)>k for m,k in zip(masses,n)):continue
            if all(v==0 if f else v<=0 for v,f in zip(mv(T(X),masses),free)):
                return tuple(m/k for m,k in zip(masses,n))
    raise ArithmeticError('no exact dual witness')

def binary_scale(x):
    # x positive Fraction. Multiply columns by exact powers of two.
    return Q(2)**(x.denominator.bit_length()-x.numerator.bit_length())

@lru_cache(50000)
def solve(rows,n,flags,start,closest):
    k=len(flags)
    y=tuple(r[-1] for r in rows)
    X0=tuple(r[:-1] for r in rows)
    keep=[]
    for i in sorted(range(k),key=lambda j:not flags[j]):
        c=tuple(r[i] for r in X0)
        if closest or any(c) and not any(all(r[i]==r[j] for r in X0) for j in keep):
            keep.append(i)
    free=tuple(flags[i] for i in keep)
    sc=tuple(binary_scale(max(abs(r[i]) for r in X0)) for i in keep)
    X=tuple(tuple(r[i]*s for i,s in zip(keep,sc)) for r in X0)
    s0=tuple(start[i]/s for i,s in zip(keep,sc))
    pool=candidates(X,y,free,s0,closest,sc)
    w,r,_=min(pool,key=lambda a:(sum(m*abs(x) for m,x in zip(n,a[1])),a[2]))
    eig=certify_gram(X)
    z=direction(X,r,n,free)
    mu=tuple(Q(m,sum(n)) for m in n)
    l=tuple(v*t for v,t in zip(mu,z))
    # Direction on a zero residual is any subgradient in the unit ball.
    # Singular case already solves the original equations exactly: correction 0.
    g=mv(T(X0),l)
    assert all(abs(v)<=1 for v in z)
    assert all(v==0 if f else v<=0 for v,f in zip(g,flags))
    bound=dot(y,l)
    primal=dot(tuple(map(abs,r)),mu)
    assert bound==primal and bound>=0
    cap=0. if not eig else float(2*sum(a*abs(b) for a,b in zip(n,y)))/math.sqrt(float(eig))
    out=[Q(0)]*k
    for j,a,s in zip(keep,w,sc): out[j]=a*s
    assert all(b-a==v for a,b,v in zip(mv(X0,out),y,r))
    return Opt(tuple(out),bound,z,1 if eig or not keep else 2,eig,cap,primal-bound)

def fit(X,y,flags,n=None,start=None,closest=False):
    if n is None: n=np.ones(len(y),int)
    if start is None: start=[0]*len(flags)
    keys=[tuple(Q(float(v)) for v in list(row)+[u]) for row,u in zip(X,y)]
    sums={}
    for key,m in zip(keys,n):
        if m: sums[key]=sums.get(key,0)+int(m)
    if not sums: return np.zeros(len(flags)),np.zeros(len(y)),None
    a=solve(tuple(sums),tuple(sums.values()),tuple(flags),tuple(Q(v) for v in start),closest)
    z=dict(zip(sums,a.z))
    return np.array(a.w,float),np.array([z.get(r,0) for r in keys],float),a

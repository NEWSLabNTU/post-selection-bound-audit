"""Direct scalar ADE minimization by independent primal and dual vertex enumeration.
All scenarios synthetic, one horizontal component. Window weights equal.
"""
import sys
from itertools import combinations,product
from fractions import Fraction as F
from random import Random
print(sys.version,sys.argv,'Seed 20261227; rational arithmetic')
def ck(label,y,ref):
    print(label,y,'expected',ref,flush=True)
    if y!=ref: raise AssertionError(label)
def dot(x,y): return sum((a*b for a,b in zip(x,y)),F(0))
def avg(y): return sum(y,F(0))/len(y)
def obj(y,beta,X): return avg([abs(t-dot(z,beta)) for z,t in zip(zip(*X),y)])
def linsolve(eqs):
    A=[list(map(F,a))+[F(t)] for a,t in eqs]
    n=len(A)
    for j in range(n):
        i=next((k for k in range(j,n) if A[k][j]),None)
        if i is None:return None
        A[i],A[j]=A[j],A[i]
        A[j]=[v/A[j][j] for v in A[j]]
        for i in range(n):
            if i!=j:A[i]=[u-A[i][j]*w for u,w in zip(A[i],A[j])]
    return [row[-1] for row in A]
def unit(n,j):return [int(k==j) for k in range(n)]
def primal(y,X):
    # active sets of the hyperplane arrangement in nonnegative weights
    p=len(X)
    planes=list(zip(zip(*X),y))+[(unit(p,j),0) for j in range(p)]
    opts=[]
    for eqs in combinations(planes,p):
        b=linsolve(eqs)
        if b is not None and min(b)>=0:opts.append((obj(y,b,X),b))
    return min(opts)
def dual(y,X):
    # independent vertices of the subgradient box intersected with polar constraints
    n=len(y)
    planes=[(unit(n,j),s) for j in range(n) for s in (-1,1)]+[(c,0) for c in X]
    opts=[]
    for eqs in combinations(planes,n):
        v=linsolve(eqs)
        if v is not None and max(map(abs,v))<=1 and all(dot(x,v)<=0 for x in X):
            opts.append((dot(y,v)/n,v))
    return max(opts)
data=[i+1 for i in range(1,6)]
lst=[]
for a in range(5):
    tr=[j for j in range(5) if j!=a]
    yt=[data[j] for j in tr];xt=[[1]*4,[j+1 for j in tr]]
    t0,b0=primal(yt,xt[:1]);t1,b1=primal(yt,xt)
    ev=[data[a]];xe=[[1],[a+1]]
    B=obj(ev,b0,xe[:1]);V=obj(ev,b1,xe)
    r0=primal(ev,xe[:1])[0];r1=primal(ev,xe)[0]
    print('fold',a+1,'train beta',b0,b1,'eval B,V,R0,R1',B,V,r0,r1)
    lst.append((B,V,r0,r1))
ck('fold example B,V,R0,R1',tuple(map(avg,zip(*lst))),(F(9,5),0,0,0))
g=Random(20261227);cases=80
matches=0;strict=0;dualzero=0;nest=0;equation=0;donor=0
for _ in range(cases):
    y=[g.randrange(-5,7) for _ in range(3)]
    def column():return [g.randrange(-3,5) for _ in y]
    X0=[column(),column(),column()]
    X1=X0+[column()];XD=X0+[column()]
    r=[]
    for X in (X0,X1,XD):
        p,b=primal(y,X);d,v=dual(y,X)
        matches+=int(d==p and all(b[i]*dot(x,v)==0 for i,x in enumerate(X)))
        e=[t-dot(z,b) for z,t in zip(zip(*X),y)]
        dualzero+=int(any(z==0 and a!=0 for z,a in zip(e,v)))
        r.append(p)
    r0,r1,rd=r
    b0=[F(g.randint(0,4),2) for _ in X0]
    b1=[F(g.randint(0,4),2) for _ in X1]
    B=obj(y,b0,X0);V=obj(y,b1,X1)
    M=r0-V;G=r0-r1;J=B-V
    nest+=int(r1<=r0<=B and r1<=V and M<=min(J,G))
    strict+=int(G>0)
    equation+=int(J==G+(B-r0)-(V-r1) and M==G-(V-r1)==J-(B-r0))
    donor+=int((r0-r1)-(r0-rd)==rd-r1)
ck('primal=dual and complementarity',matches,3*cases)
ck('nesting, decomposition and donor comparison',(nest,equation,donor),(cases,cases,cases))
print('cases with strict improvement',strict,'of',cases,'solutions with nonzero zero-residual subgradient',dualzero,'of',3*cases)
print('RESULT: PASS')
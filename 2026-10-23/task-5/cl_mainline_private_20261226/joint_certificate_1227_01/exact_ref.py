"""Exact arithmetic certificate references, synthetic tests only. Rationals, no numerical rank cutoff."""
from fractions import Fraction as F
from math import isqrt
from random import Random
def upper_sqrt(x):
    if x==0:return F()
    sc=1<<88
    y2=x*sc**2
    y=isqrt(y2.numerator//y2.denominator)
    return F(y if y*y==y2 else y+1,sc)
def norm2(pair):return pair[0]**2+pair[1]**2
def deinterleave(v):return list(zip(v[::2],v[1::2]))
def vector(v):return tuple(map(F,v))
def sub(a,b,m):return tuple(x-y*m for x,y in zip(a,b))
def dot(a,b,c):
    return sum((x*y*c[i//2] for i,(x,y) in enumerate(zip(a,b))),F())
def cert(cols,k,u,z,c):
    # Finite exact weighted orthogonalization. Add a violated ray as an equality.
    if not sum(c):return F(),0,0
    basis=[]
    def strip(v):
        for b in basis:v=sub(v,b,dot(b,v,c)/dot(b,b,c))
        return v
    for v in cols[:k]:
        b=strip(v)
        if dot(b,b,c):basis.append(b)
    extra=0
    while True:
        h=strip(z)
        bad=next((v for v in cols[k:] if dot(h,v,c)>0),None)
        if bad is None:break
        b=strip(bad)
        assert dot(b,b,c)>0
        basis.append(b);extra+=1
        assert extra<=len(cols)-k
    # A single global rescaling, only evaluate supported rows.
    beta=max([F(1)]+[upper_sqrt(norm2(pr)) for m,pr in zip(c,deinterleave(h)) if m])
    h=tuple(x/beta for x in h)
    assert all(norm2(pr)<=1 for m,pr in zip(c,deinterleave(h)) if m)
    assert all(dot(h,x,c)==0 for x in cols[:k])
    assert all(dot(h,x,c)<=0 for x in cols[k:])
    return max(F(),dot(h,u,c)/sum(c)),len(basis),extra
def axes(x,y,u,z,c):
    # on Z: m_j/s_j times the sign of each co-ordinate. No inverse.
    if not sum(c):return F()
    z=vector(z);u=vector(u)
    assert all(norm2(pr)<=1 for pr in deinterleave(z))
    delta=[F() for _ in z]
    for j,col in enumerate((x,y)):
        s=sum(abs(v)*a for v,a in zip(col,c))
        if not s:continue
        eps=sum(v*a*z[2*i+j] for i,(v,a) in enumerate(zip(col,c)))/s
        for i,v in enumerate(col):delta[2*i+j]=eps*((v>0)-(v<0))
    beta=1+upper_sqrt(max(norm2(pr) for a,pr in zip(c,deinterleave(delta)) if a))
    h=tuple((zi-di)/beta for zi,di in zip(z,delta))
    assert all(norm2(pr)<=1 for a,pr in zip(c,deinterleave(h)) if a)
    for j,col in enumerate((x,y)):assert sum(h[2*i+j]*xx*a for i,(xx,a) in enumerate(zip(col,c)))==0
    return max(F(),dot(h,u,c)/sum(c))
def check(name,expected,got):
    print(name,'expected',expected,'observed',got)
    assert expected==got
def flat(x):return vector(v for j in x for v in (j,0))
e=F(1,2**52)
g=flat([1]*20+[1+e,1]*5)
n=flat([1]*20+[1,1+e]*5)
u=sub(g,n,1);u=tuple(a*2**47 for a in u)
zn=tuple(32*a for a in u)
check('exact old example floor/rank/extra',(F(),2,0),cert([g,n],2,u,zn,[1]*30))
check('old exact witness predicts target',u,sub(tuple(t*2**47 for t in g),n,2**47))
# Stored mixture versus algebraic mixture, same initial float data and float coefficient 3.
x=flat([1,1+e]); mix=tuple(i*3 for i in x)
stored=tuple(F(float(y)) for y in mix)
target=flat([0,F(1,32)]);z=flat([-1,1])
check('rounded mixture one-ulp-scale perturbation',e,stored[2]-mix[2])
check('stored witness with positive mixture column',target,sub(tuple(i*2**47 for i in stored),x,3*2**47))
check('rounded cone floor',(F(0),2,1),cert([x,stored],1,target,z,[1,1]))
# exact unrounded cone d=1/(64(1+e)), certify using exact unit-subgradient
q=F(1,1)/(1+e)
d=F(1,64)*q
check('unrounded cone certified floor',d,cert([x,mix],1,target,flat([-1,q]),[1,1])[0])
check('unrounded feasible upper',d,(q/32)/2)
check('fold 1 only rank',1,cert([x,stored],1,target,z,[2,0])[1])
check('no positive support',(F(),0,0),cert([x,stored],1,target,z,[0,0]))
check('two identical positive rays cannot point backwards',F(1),cert([flat([1]),flat([1])],0,flat([-1]),flat([-1]),[1])[0])
check('opposite rays can',F(0),cert([flat([1]),flat([-1])],0,flat([-1]),flat([-1]),[1])[0])
for p in [0,52,500,1074]:
    k=F(1,2**p)
    check('Z axis x=2^-'+str(p)+', y=0, d=1',F(1),axes([k,k],[0,0],[1,0,-1,0],[1,0,-1,0],[1,1]))
# 2,000 exact Z cases, two axes both active. A binary-power change of units leaves the certificate equal.
r=Random(271299);mx=F();positive=0
for i in range(2000):
    cols=[vector(r.randint(-8,8) for j in range(6)) for k in range(2)]
    c=[r.randint(0,3) for j in range(6)]
    u=vector(r.randint(-10,10) for _ in range(12))
    z=tuple(t/F(16) for t in u)
    w=vector(r.randint(-4,4) for k in range(2))
    a=axes(*cols,u,z,c)
    b=axes(tuple(x*F(1,2**500) for x in cols[0]),cols[1],u,z,c)
    assert a==b
    positive+=int(a>0)
    res=tuple(t-cols[j%2][j//2]*w[j%2] for j,t in enumerate(u))
    # Prove floor <= primal via exact lower roots, for these tests. Empty =0.
    def floor_norm(pr):
        t=norm2(pr)*2**160
        return F(isqrt(t.numerator//t.denominator),2**80)
    lowertrial=sum(m*floor_norm(v) for m,v in zip(c,deinterleave(res)))/max(1,sum(c))
    assert a<=lowertrial
    mx=max(mx,a)
print('exact integer multiplicities, six-frame Z blocks, expected invariance and lower <= checked feasible trial in 2000; observed',i+1,'positive floor',positive,'max floor',float(mx))
print('Verification only. No real records, incidence claim or CPU forecast.')
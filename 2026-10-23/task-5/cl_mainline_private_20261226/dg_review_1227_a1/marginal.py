"""Two worlds, 30 frames. All constants are constructed. No study files."""
from math import hypot,fsum,isclose
from random import Random
from fractions import Fraction as F
import sys
def ok(k,v,w,tol=1e-11):
    print(k,'observed',v,'expected',w)
    if abs(v-w)>tol:raise AssertionError(k)
def E(s):return sum(s,F(0))/30
def mag(x):return E(map(abs,x))
def sub(x,y):return [a-b for a,b in zip(x,y)]
def mix(x,y,b,a):return [b*i+a*j for i,j in zip(x,y)]
def der(v,x):return E([((1 if t>0 else -1)*d if t else -abs(d)) for t,d in zip(v,x)])
def proj(v,x):return E([(int(t>0)-int(t<0))*d for t,d in zip(v,x)])
def D(v,x):return mag(v)-mag(sub(v,x))
def pair(a,b):return [F(a)]*15+[F(b)]*15
print('Python',sys.version,'30 frames in all sign and cone cases. Exact rational unless stated.')
u=pair('0.5','1.5');z=pair(1,1);zero=pair(0,0);v=sub(u,z)
A=pair('0.4','0.1');B=pair('0.1','0.4')
def summary(s):
    # Only swap is s. Score vs p_S=z is strictly positive, actual gate thresholds 0.
    fields=[]
    for w in (s,z,z,z,zero):
        g=proj(u,w); d=D(u,w); c=g-d
        fields.extend((g,c,d,mag(w),c/g if g else None))
    fields.extend((max(0,proj(u,s)),max(0,D(u,s)),proj(u,s),proj(u,s)-D(u,s),proj(u,z),mag(sub(z,s)),D(z,s)))
    return fields
print('table entries ordered S, CG, C(F0), N6, zero donor; h, H, winner g,c, kappa, q, S score')
print('case A',summary(A));print('case B',summary(B))
ok('different fields including missing ratios',sum(a!=b for a,b in zip(summary(A),summary(B))),0)
ok('fixed field identity kappa',proj(u,z),1)
ok('cheap base derivative in own direction',der(v,z),0)
ok('cheap base gain',D(u,z),F(1,2))
for n,s,sign in [('A',A,-1),('B',B,1)]:
    ok(n+' max q to winning motion',mag(sub(z,s)),F(3,4))
    ok(n+' S gate score',D(z,s),F(1,4))
    ok(n+' S gain',D(u,s),F(1,4))
    ok(n+' cheap plus S right derivative',der(v,s),sign*F(3,20))
    ok(n+' move from cheap to S derivative',der(v,sub(s,z)),sign*F(3,20))
    ok(n+' add exactly S on top of unchanged cheap',D(v,s),sign*F(3,20))
    ok(n+' half mixture vs cheap',D(u,mix(z,s,F(1,2),F(1,2)))-D(u,z),sign*F(3,40))
    best=max(D(u,mix(z,s,F(i,6),F(j,6))) for i in range(13) for j in range(31))
    ok(n+' cone attainable gain over C by enumeration',best,F(1,2) if n=='A' else 1)
ok('B exact fit via legal nonnegative coefs',mag(sub(u,mix(z,B,F(1,6),F(10,3)))),0)
# Degenerate case: nonzero direction yet all improvements zero when baseline exact on other frames.
ok('zero baseline penalty',der(pair(0,1),pair(2,1)),F(-1,2))
# General exact decompositions, loss upper bound and sharp directed radius on arbitrary residuals.
rg=Random(441331)
worst=[0.]*6
for i in range(4000):
    v=[(rg.gauss(0.,1.),rg.gauss(0.,1.)) if (j+i)%11 else (0.,0.) for j in range(30)]
    x=[(rg.gauss(0.,2.),rg.gauss(0.,2.)) for j in range(30)]
    t=rg.random()
    def norm(r):return fsum(hypot(*w) for w in r)/len(r)
    def diff(a,b,sc=1):return [(xx-sc*yy,uu-sc*vv) for (xx,uu),(yy,vv) in zip(a,b)]
    def slope(v,x):
        return fsum((a*c+b*d)/hypot(a,b) if (a or b) else -hypot(c,d) for (a,b),(c,d) in zip(v,x))/len(v)
    w=diff(v,x);a=slope(v,x);c=slope(w,[(-i,-j) for i,j in x])
    J=norm(v)-norm(w);mid=norm(v)-norm(diff(v,x,t))
    # Concave bound and endpoint support.
    low=t*J
    upper=min(a*t,J+c*(1-t))
    upperbest=max(0.,J,a*(J+c)/(a+c) if a+c>1e-14 and 0<=(J+c)/(a+c)<=1 else 0.)
    ex=[]
    for (y,z),(d,f) in zip(v,x):
        r=hypot(y,z);p=(y*d+z*f)/r if r else 0.;cost=hypot(y-d,z-f)-r+p
        over=2*max(p-r,0.);other=hypot(y-d,z-f)-abs(r-p)
        ex.extend([abs(cost-over-other),-other])
    R=[[(0.,0.)]*30,x[:15]+[(0.,0.)]*15]
    A=R+[x,w]
    h=lambda u,S:min(norm(diff(u,s)) for s in S)
    rad=max(h(y,R) for y in A)
    er=[low-mid,mid-upper,mid-upperbest,max(ex),h(v,R)-h(v,A)-rad,abs(max(h(y,R)-h(y,A) for y in A)-rad)]
    worst=[max(0.,x,y) for x,y in zip(worst,er)]
for k,x in zip(('chord','upper tangents','peak from tangents','cost split','pruning guarantee','radius attained'),worst):ok(k+' excess 4000',x,0)
print('RESULT: PASS')

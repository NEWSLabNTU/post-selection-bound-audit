"""Finite exact cross-check of the Z carryover theorem. One spatial axis, same vector all frames.
Find primal optimum independently by enumeration of all vertices in (signed p, nonnegative T)
and the restricted optimum by weighted medians. Conditional on fixed columns, no fitted-weight population claim."""
from fractions import Fraction as Q
from itertools import combinations
import random
rnd=random.Random(31271)
def cost(d,c):
    return sum(c[i]*abs(v) for i,v in enumerate(d))
def diff(u,v):return [a-b for a,b in zip(u,v)]
def mul(a,p):return [a*b for b in p]
def best1(u,p,c,sign_free=True):
    grid=sorted([(a/b,g*abs(b)) for a,b,g in zip(u,p,c) if b and g])
    g=sum(z for _,z in grid)
    a=Q(0); v=Q(0)
    for t,b in grid:
        v+=b
        if 2*v>=g:a=t;break
    if not sign_free and a<0:a=Q(0)
    return cost(diff(u,mul(a,p)),c)
def best2(u,p,w,c):
    # Absolute linear norm: kinks at residual=0 or nonnegative-axis boundary. On collinear collapse, axis rays suffice.
    cand=[(Q(0),Q(0))]+[(b/t,Q(0)) for b,t in zip(u,p) if t]+[(Q(0),b/t) for b,t in zip(u,w) if t and b/t>0]
    for i,j in combinations(range(len(u)),2):
        det=p[i]*w[j]-p[j]*w[i]
        if det:
            l=(p[i]*u[j]-p[j]*u[i])/det
            if l>=0:cand.append(((u[i]*w[j]-u[j]*w[i])/det,l))
    return min(cost(diff(diff(u,mul(a,p)),mul(l,w)),c) for a,l in cand)
mins=[None]*6;pk=0;severe=0
def test(u,p,t,s,a,b,c):
    q=[x*y for x,y in zip(a,t)]
    v=[x*y for x,y in zip(a,s)]
    w=[x*y for x,y in zip(b,t)]
    norm=lambda e:cost(e,c)
    den=sum(c)+3
    B3=best2(u,p,w,c);V=norm(diff(u,v))
    H=best1(q,w,c,False);H0=norm(diff(q,w));d=best2(q,p,w,c)
    fixed=best1(diff(u,q),p,c)-V
    direct=norm(diff(u,q))-V
    n=norm(diff(q,v))
    vals=[B3-V-H0,B3-V-H,B3-V-d,fixed,direct,n]
    assert H0>=H>=d>=0 and all(j>=i for i,j in zip(vals,vals[1:]))
    assert best2(q,p,w,c)-best1(diff(q,q),p,c)==d
    return [x/den for x in vals],(B3-V)/den,H/den
for k in range(600):
    gen=lambda n,m:[Q(rnd.randint(n,m)) for _ in range(5)]
    u,p,t,s,a,b,c=gen(-5,6),gen(-3,3),gen(-4,4),gen(-4,4),gen(0,3),gen(0,4),gen(1,4)
    if k%5==0:s=t
    vals,r,h=test(u,p,t,s,a,b,c)
    if vals[1]>0:pk+=1
    if r>0 and s==t:severe+=1
    for i,x in enumerate(vals):mins[i]=x if mins[i] is None else min(mins[i],x)
print('Exact weighted collinear cases',k+1,'expected 600. Inequality failures observed 0 expected 0')
print('Illustrations, not rates. Positive after median correction',pk,'raw S=T with R3>0',severe)
# new mixtures are exact: missing action T occurs in first two scenes, v also occurs in last two; both slopes positive.
U=[Q(1)]*5;O=[Q(0)]*5
vals,r,h=test(U,O,[Q(1),Q(1),Q(0),Q(0),Q(0)],U,U,U,U)
print('positive witness: unadjusted R, H, corrected contrast, expected 3/8, 0, 3/8',r,h,vals[1])
assert (r,h,vals[1])==(Q(3,8),0,Q(3,8))
# exact discrepancy when all raw actions match: here t=v=y and b varies, so V=0 and H is tight.
vals,r,h=test(U,O,U,U,U,[Q(1),Q(1),Q(1,2),Q(1,2),Q(1,2)],U)
print('identical action stress case: R,H,matched prediction, expected 3/16,3/16,0',r,h,vals[1])
assert (r,h,vals[1])==(Q(3,16),Q(3,16),0)
print('RESULT: PASS')
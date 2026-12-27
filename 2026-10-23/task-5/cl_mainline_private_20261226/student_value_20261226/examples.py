from fractions import Fraction as F
from collections import defaultdict
from math import factorial
import sys,itertools
print(sys.version,'stdlib. Fully enumerated artificial scalar forecast repeated for 30 frames, second coordinate zero, mm.')
def ck(label,seen,expected):
    print(label,'observed',seen,'expected',expected)
    if seen!=expected:raise SystemExit(10)
def mean(x):
    q=list(x)
    return sum(q,F(0))/len(q)
def quantile(distribution,prob):
    t=F(0)
    for x,v in sorted(distribution.items()):
        t+=v
        if t>=prob:return x
def bands(rows,n):
    # 3 possible paired rows (A1,A3,B), masses 1/4,1/4,1/2
    D=defaultdict(F)
    for i in range(n+1):
        for j in range(n-i+1):
            k=n-i-j
            count=factorial(n)//(factorial(i)*factorial(j)*factorial(k))
            D[(i*rows[0]+j*rows[1]+k*rows[2])/n]+=F(count*2**k,4**n)
    ck('mass',sum(D.values()),1)
    return quantile(D,F(1,40)),quantile(D,F(39,40))
def score(y,a):
    return abs(y)-abs(y-a)
print('Model inputs are supplied columns, not an end-to-end reconstruction of a fitted scene feature extractor.')
for b in [2,3,4]:
    y=(b+3,b+5,10,10)
    G=(2,2,10,10); raw=(1,3,-1,-1)
    S=tuple(d if score(x,d)>0 else 0 for x,d in zip(G,raw))
    ck('acted S',S,(1,3,0,0))
    T=tuple(mean(d for w,d in zip(G,S) if w==z) for z in G)
    ck('ideal mean teacher mimic',T,(F(2),F(2),0,0))
    # x6 and y-axis pass-through columns zero. B anchors the common slope to 1.
    def losses(g,t,s):
        return tuple(abs(u-g*p-t*v-s*d) for u,p,v,d in zip(y,G,T,S))
    coeff={'B':(1,0,0),'S':(1,0,1+F(b,3)),'T':(1,F(b+1,2),0),'J':(1,F(b,2),1)}
    seen={nm:tuple(map(F,losses(*a))) for nm,a in coeff.items()}
    want={'B':F(b+2,2),'S':F(b,6),'T':F(1,2),'J':0}
    for key,val in seen.items():
        ck(f'b={b} {key} loss',mean(val),want[key])
        print('weights g,t,s',coeff[key],'cases',val)
    # Independent evaluation at breakpoints of the weighted absolute losses. For fixed t,s the anchor
    # forces g=1 since moving g costs 20|g-1| there and can save at most 4|g-1| elsewhere.
    for arm,x,j in [('S',S,2),('T',T,1)]:
        candidates={F(0)}|{F(yy-gg,xx) for gg,yy,xx in zip(G,y,x) if xx}
        pool=[(mean(abs(yy-gg-a*xx) for gg,yy,xx in zip(G,y,x)),a*a,a) for a in candidates]
        ck(arm+' breakpoint and minimum norm', (min(pool)[0],min(pool)[2]), (want[arm],coeff[arm][j]))
    for a,c in [('B','S'),('B','T'),('T','S'),('T','J'),('S','J')]:
        z=tuple(m-n for m,n in zip(seen[a],seen[c]))
        q=bands(z[:3],20)
        print('b=',b,'error',a,'minus',c,'delta',str(mean(z)),'paired exact description, n=20 [5,5,10], 95pct percentiles',tuple(float(z_) for z_ in q))
    # finite-population sum vs separation. No sampling or training claim.
print('Toy where ideal nonlinear refit without candidate cannot match J but equals or beats S.')
print('Same CG grid, opposite results at the S gate.')
p=(4,4,4,4,6);u=(4,1,1,-4,6)
# 12 cutpoints: all intermediate quantiles either split 4 versus 6, or close all.
# enumerate each distinct mask at each lambda; identical ridge output supplied for each alpha.
lams=[F(x,10) for x in (1,2,3,5,7,10,15,20)]
masks=[(1,1,1,1,1),(0,0,0,0,0),(0,0,0,0,1)]
grid=[(mean(k*score(y,a*x) for k,y,x in zip(m,u,p)), a,m) for a in lams for m in masks]
best=max(grid)
c0=max([(x,a,m) for x,a,m in grid if m==masks[0]]+[(0,0,masks[0])])
ck('CG optimum',best,(F(6,5),1,masks[-1]))
ck('C(F0) optimum',c0,(F(17,25),F(3,10),masks[0]))
ck('closed total, original p',sum(score(y,x) for x,y in zip(p[:-1],u[:-1])),-4)
for k in (0,1):
    print('same S credit',score(u[k],1),'S-pG on selected',score(u[k],1)-score(u[k],p[k]),'S-C0 on selected',score(u[k],1)-score(u[k],c0[1]*p[k]))
print('Same-window comparison vs evidence for WHEN to act. h=0 all, S only first. Both rows are eligible.')
for v in [4,2,-4]:
    y=(4,v)
    s=(1,0)
    cf=(2,4) if v!=2 else (2,2)
    z=(score(y[0],cf[0]),score(y[1],cf[1]))
    actual=F(score(y[0],s[0]),2); W=F(z[0],2)
    D=actual-W
    null=F(1,2)*mean(z)
    print('gC=',z,'B,D,rate-matched,selection',actual,D,null,W-null)
    ck('identity',D+(W-null)+null,actual)
print('Single-fold weights are fixed. Inner-row overfit can change apparent calibration even for a deterministic teacher.')
for scale in [F(1),F(1,2)]:
    print('unit target=teacher=1. train mimic',scale,'evaluation mimic=1/2','nonnegative scale',1/scale,'held-out absolute loss',abs(1-F(1,2)/scale))
print('End. All intervals and test data above are synthetic.')

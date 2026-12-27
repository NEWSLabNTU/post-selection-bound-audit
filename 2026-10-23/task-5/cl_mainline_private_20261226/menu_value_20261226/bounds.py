"""Exact toy examples. No model or data import. All outputs are displacements repeated on 30 frames."""
from math import hypot, sqrt
from itertools import product
from statistics import mean
from collections import defaultdict
import sys
print('Python',sys.version,'No RNG. Uniform finite sign factors. Every fold uses the same product population.')
def check(label,obs,exp,eps=1e-11):
    print(label,'observed',obs,'expected',exp,'tol',eps); assert abs(obs-exp)<=eps
def L(a,b):return hypot(a[0]-b[0],a[1]-b[1])
def rows(model):
    for x,r,t,k in product((-1,1),(-1,1),(-1,1),(1,2)):
        w=r if model=='A' else t
        ans=x*(1+(.5 if model=='C' else 1)*r)
        # f=(2 times the gated x movement, prior y) or (gated x movement, prior y) in C
        # calc f using only the mask and candidate. Unknown outcome never enters.
        mx=x*(1+.5*r) if model=='C' else x*max(0,r)
        f=((1 if model=='C' else 2)*mx,w)
        yield x,w,k,(ans,w),f,int(mx!=0)
def fit_pred(train,test):
    a=mean(x*f[0] for x,w,k,u,f,m in train)
    b=mean(x*w*f[0] for x,w,k,u,f,m in train)
    return a,b,[(a*x+b*x*w,w) for x,w,k,u,f,m in test]
for kind in ('A','B','C'):
    test=list(rows(kind))
    print('world',kind,'mm')
    a,b,pred=fit_pred(4*test,test)
    # outputs of fitted combination f only as training target; no u enters fit.
    check('student coefficient x',a,1);check('interaction x*y',b,1 if kind=='A' else 0)
    d=mean(L(h,v[4]) for h,v in zip(pred,test))
    excess=mean(L(h,v[3])-L(v[4],v[3]) for h,v in zip(pred,test))
    print('candidate-free student minus teacher ADE',excess,'displacement bound',d)
    for mask in (False,True):
        groups=defaultdict(list)
        for x,w,k,u,f,m in test:
            groups[(x,w,k,m if mask else None)].append((u,f))
        # All targets in each group have the same y. Median in x is a geometric median.
        losses=[]; upper=[]; diff=[]; oracle=[]
        for block in groups.values():
            opt=min(mean(L(p,u) for u,f in block) for p,_ in block)
            for u,f in block:
                losses.append(opt-L(u,f))
                diff.append(mean((L(u,v)-L(u,f)-L(v,g))/2 for v,g in block))
                upper.append(mean(L(f,g)/2 for v,g in block))
        print('including mask',mask,'num groups',len(groups),'oracle gap / pair bound / pair ceiling',mean(losses),mean(diff),mean(upper))
        gap={'A':0,'B':0 if mask else 1,'C':.5}[kind]
        check('empirical prior-only optimum excess',mean(losses),gap)
        check('random independent conditional pair floor',mean(diff),gap/2)
        check('label-free ceiling',mean(upper),gap/2)
        if not mask:check('student bracket closed',d-mean(losses),0)
print('1D exhaustive sharpness of K-pair floor. Integer feasible grid is sufficient in these examples.')
n=0;worst=0.;bad=0.
for u,v,a,b,t in product(range(-2,3),range(-2,3),range(-2,3),range(-2,3),range(5)):
    j=(max(abs(u-v)-t,0)-abs(u-a)-abs(v-b))/2
    m=max(0,abs(a-b)-t)/2
    opt=min((abs(u-p)+abs(v-q)-abs(u-a)-abs(v-b))/2 for p,q in product(range(-2,3),repeat=2) if abs(p-q)<=t)
    worst=max(worst,abs(j-opt));bad+=int(j>m);n+=1
print('example count',n)
check('max error',worst,0)
check('ceiling violations',bad,0)
# Names are illustrative residuals in mm. The grouped amounts from R5 are enough for the identity.
n=0;worst=0.
for h,m,p,d in product((0,1),(0,1),(-3,1,4),(-2,1,5)):
    # p and d here denote signed improvements of forced moves
    fallback=h*p+(1-h)*m*d
    G=h*p
    shadow=h*p+(1-h)*m*p
    worst=max(worst,abs(fallback-G-(1-h)*m*d),abs(fallback-shadow-(1-h)*m*(d-p)),abs(fallback-m*d-h*(p-m*d)))
    n+=1
print('fallback case count',n)
check('max identity error',worst,0)
print('PASS. Witnesses establish logic; no new predictions about real model performance.')

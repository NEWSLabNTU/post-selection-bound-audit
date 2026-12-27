"""Supplement to construct.py. No study data. Independent checks by enumeration."""
import sys, math, random
from itertools import combinations
from statistics import fmean
SEED=271220261
rg=random.Random(SEED)
def check(name,v,t):
    print(name,'observed',v,'expected',t)
    if abs(v-t)>1e-9: raise AssertionError(name)
print('Synthetic only',SEED,sys.version)
# For each posterior m, reward is (1+m) d+ /2 + (1-m) d- /2
def envelope(lines,m):
    return max(o*m-k for o,k in lines)
def knots(lines,active=True):
    K={-1.,0.,1.}
    for (o,k),(p,l) in combinations(lines,2):
        if abs(o-p)<=1e-13:continue
        m=(k-l)/(o-p)
        if -1 < m <1 and (not active or o*m-k>=envelope(lines,m)-1e-11):K.add(m)
    return sorted(K)
def gap(A,B,x):
    return envelope(A,x)-envelope(B,x)
def certificate(A,B,K):
    G={m:gap(A,B,m) for m in K}
    point=max(G.values())
    sym=max(.5*(G[m]+gap(A,B,-m)) for m in K)
    mix=max([G[0.]]+[(y*G[x]-x*G[y])/(y-x) for x in K if x<0 for y in K if y>0])
    return point,sym,mix
def length(a,b):return fmean(math.dist(u,v) for u,v in zip(a,b))
def make(z,U,actions):
    uneg=[(-x,-y) for x,y in U];r=length(z,U)
    out=[]
    for d in actions:
        p=r-length(d,U);n=r-length(d,uneg)
        out.append(((p-n)/2,-(p+n)/2))
    return out
def test():
    common=[(0,0),(1.5,.0),(-1.5,.0),(0,1),(0,-1)]
    z=[(0.,0.)]
    def one(actions):return make(z,[(1.,0.)],[[a] for a in actions])
    B=one(common);A=one(common+[(.4,.0),(-.4,.0)])
    print('representative knots',knots(B))
    check('actual and mirrored oracle loss',gap(A,B,1)+gap(A,B,-1),0)
    for label,value in zip(['worst posterior','worst symmetric','worst experiment'],certificate(A,B,knots(B))):check(label,value,.2)
    # asymmetry: remove the negative interior action. Negative posterior can be -1, positive .5
    A=one(common+[(.4,.0)])
    for label,value,t in zip(['asym point','asym symmetric','asym experiment'],certificate(A,B,knots(B)),[.2,.1,2/15]):check(label,value,t)
    worst=[0.]*9;count=0;largest=0
    for trial in range(600):
        T=[1,2,3,30][trial%4];z=[(0.,0.)]*T
        def sample():return [(rg.gauss(0,1),rg.gauss(0,1)) for i in range(T)]
        u=sample()
        if trial%3==0:u[0]=z[0]
        acts=[z]+[sample() for j in range(14)];acts.append(acts[3])
        all_lines=make(z,u,acts)
        n=1+trial%8;sub=all_lines[:n]
        pr,sy,mx=certificate(all_lines,sub,knots(sub))
        # Denser independent reference with all active and inactive intersections plus a grid of beliefs.
        dense=set(knots(all_lines,False))|set(knots(sub,False))|{j/10 for j in range(-10,11)}
        dense |= {-p for p in dense}
        p2,s2,m2=certificate(all_lines,sub,sorted(dense))
        R=max(min(length(d,v) for v in acts[:n]) for d in acts)
        end=(gap(all_lines,sub,1)+gap(all_lines,sub,-1))/2
        largest=max(largest,len(knots(sub)))
        # independent dual of max expected gap over a fair prior via minimizing the intercept
        pts=[(a,gap(all_lines,sub,a)) for a in knots(sub)]
        S=[0.]+[(y-v)/(x-z0) for (x,y),(z0,v) in combinations(pts,2) if abs(x-z0)>1e-13]
        dual=min(max(y-g*x for x,y in pts) for g in S)
        err=[abs(pr-p2),abs(sy-s2),abs(mx-m2),end-sy,sy-mx,mx-pr,pr-R,abs(mx-dual),len(pts)-(n+2)]
        worst=[max(0.,x,y) for x,y in zip(worst,err)]
        count+=1
    check('simulated menus',count,600)
    for label,v in zip(['all point','symmetric','Bayes fair','endpoint<=symmetric','symmetric<=fair','fair<=point','point<=radius','dual identity','active knot count including zero'],worst):check(label+' max excess',v,0)
    print('largest point set including zero',largest)
test()
print('RESULT: PASS')

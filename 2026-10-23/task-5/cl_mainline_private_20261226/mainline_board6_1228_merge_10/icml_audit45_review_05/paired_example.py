"""Finite counterexample for the interpretation of F1 and F4; no imported project code, no data.
All quantities in mm. Embed the same 1-D motion in all 30 two-dimensional frames.
From T5: python -B -u cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_05\\paired_example.py
"""
from fractions import Fraction as Q
from statistics import median
from functools import lru_cache
from collections import Counter
import sys
print(sys.version,'stdlib rational enumeration. No RNG.')
def ck(k,x,y):
    print(k,'observed',x,'expected',y)
    assert x==y,k
# One lexicographically ordered block per fold. All speeds equal, all days different.
# W,Z are two cheap columns, others constant. Native location and all calibration medians zero.
# Every legal menu is a deterministic function of the cheap columns only.
def action(w,z):return w*(1+Q(z,2))
block=[(w,z) for z in [-1]*10+[0]*20+[1]*10 for w in (1,-1,1,-1,0)]
cases=block*5
ck('five balanced blocks',(len(cases),median([action(*c) for c in block])),(1000,0))
def menu(c):return action(*c),4*c[0]
def donor(i):return i-1 if i else 1  # rank distance, prefer lower rank
ck('donor always opposite sign or zero',all(c[0]*cases[donor(i)][0]<=0 for i,c in enumerate(cases)),True)
ck('first 200 and every other one same histogram',Counter(block),Counter(block[::2]*2))
ck('orthogonal centered features, Y slopes before shrinkage W,Z',
   (sum(w for w,z in block),sum(z for w,z in block),sum(w*z for w,z in block),
    sum(w*action(w,z) for w,z in block)/sum(w*w for w,z in block),
    sum(z*action(w,z) for w,z in block)/sum(z*z for w,z in block)),(0,0,0,1,0))
# Standardized ridge with intercept: p=lambda*n/(n+alpha)*W. For the donor, n is smaller by 200.
# At K={a,b} donor fits on 400. Calibration excludes up to 4 folds. At least one full block remains.
# All folds have same block. The first 200 eligible windows form one entire block.
# For borrowed actions a boundary in the lexicographic order matters only at i=0; the first and the
# remaining four blocks are both handled below. These collapse the 5 outer folds to 2 cases.
hist=[Counter((c,cases[donor(i)]) for i,c in enumerate(cases) if i//200==k) for k in range(5)]
ck('folds 1..4 exchangeable',all(x==hist[1] for x in hist[1:]),True)
A=list(map(Q,('0.1','10','1000','100000','10000000')))
L=list(map(Q,('0.1','0.2','0.3','0.5','0.7','1.0','1.5','2.0')))
@lru_cache(None)
def scores(n,a,l,k,c,loan):
    # Realized gain computed only after the action is fixed.
    p=l*Q(n)/(n+a)*c[0]
    emp=Counter()
    for (w,z),cnt in Counter(block).items():
        t=p+k*(action(w,z)-l*Q(n-200)/(n-200+a)*w)
        emp[t]+=cnt
    order=sorted(emp.elements())
    assert order[99]==order[100]==p
    def cost(d):return sum(abs(t-d)*cnt for t,cnt in emp.items())/200
    c0=cost(0)
    q=p
    def pick(m):return min(m,key=cost)
    result=[]
    for d in (pick(menu(c)),q,pick(menu(loan))):
        assert cost(d)>=cost(p)
        y=action(*c)
        result.append((c0-cost(d),abs(y)-abs(y-d)))
    return tuple(result)
def quant(xs,pc):
    h=Q((len(xs)-1)*pc,100)
    i=int(h)
    return xs[i]+(h-i)*(xs[i+1]-xs[i])
def fit_case(outer):
    train=sum([v for j,v in enumerate(hist) if j!=outer],Counter())
    test=hist[outer]
    pools=[[],[],[]]
    for k in [0,1]:
        for a in A:
            for l in L:
                scores_per=[(scores(600,a,l,k,c,loan),cnt) for (c,loan),cnt in train.items()]
                for arm in range(3):
                    pairs=[(ss[arm],cnt) for ss,cnt in scores_per]
                    ss=sorted(s for (s,_),cnt in pairs for rep in range(cnt))
                    thresholds=[float('inf')]+[quant(ss,100-x) for x in [1,2,5,10,15,25,35,50,75]]+[float('-inf'),0]
                    for idx,tau in enumerate(thresholds):
                        gain=sum((v*cnt for (s,v),cnt in pairs if s>tau),Q(0))/800
                        rate=sum(cnt for (s,v),cnt in pairs if s>tau)
                        pools[arm].append((gain,l,-a,rate,idx,k,tau))
    out={}
    for name,j,ks in [('S',0,[0]),('CG',1,[0]),('W',0,[0,1]),('R',1,[0,1]),('B',2,[0,1])]:
        candidates=[r for r in pools[j] if r[5] in ks]
        best=max(c[0] for c in candidates)
        win=min((r for r in candidates if best-r[0]<=Q(1,1000000)),key=lambda r:r[1:6])
        _,l,nega,rate,idx,k,tau=win
        total=Q(0)
        for (c,loan),cnt in test.items():
            s,v=scores(800,-nega,l,k,c,loan)[j]
            if s>tau:total+=v*cnt
        out[name]=total/200
        print('outer type',outer,name,'options',len(candidates),'kappa',k,'alpha',-nega,'lambda',l,'grid',idx,'gain',float(out[name]))
    return out
o0=fit_case(0);o1=fit_case(1)
m={key:(o0[key]+4*o1[key])/5 for key in o0}
S,C,W,R,B=map(m.get,('S','CG','W','R','B'))
print('F1,F2,F3,F4',*(float(x) for x in (W-R,W-S,R-C,W-B)))
ck('W,S,borrowed',(W,S,B),(Q(4,5),Q(4,5),0))
ck('both positive, all old gap, no incremental W,R effect',(W-R>0,W-B>0,W-S,R-C),(True,True,0,0))
ck('one cheap nonlinear rule can reconstruct winner without querying',sum(abs(menu(c)[0]-action(*c)) for c in cases),0)
print('J=100 follows because every candidate empirical distribution is identical for each donor prefix after halving; no bootstrap claim.')
print('PASS')
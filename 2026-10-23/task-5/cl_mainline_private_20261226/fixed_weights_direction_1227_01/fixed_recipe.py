"""Matched-weights hand examples. Does not load any window inputs or external service.
Run from project root: python -B fixed_recipe.py (absolute path). Rational 1D or orthogonal axes.
In examples with a direct column on y, its coefficient one uniquely fits y.
Every 2D frame is repeated 30 times. Exact minimizers of loss, tie closest to inherited zero.
"""
from fractions import Fraction as F
from pathlib import Path
import sys, json, hashlib
print('Python',sys.version,'unit: mm; exact weighted absolute loss')
def ck(label,v,t):
    print(label,'observed',v,'expected',t);assert v==t
def fit(rows,j): # u, s, t, z, fold
    pts={y[0]/y[j] for y in rows if y[j]!=0 and y[0]*y[j]>=0}|{F(0)}
    err=lambda w: sum(abs(y[0]-w*y[j]) for y in rows)/len(rows)
    opt=min(pts,key=lambda w:(err(w),w))
    return opt if err(0)-err(opt)>F(1,10**6) else F(0)
def calc(rows):
    folds=sorted({r[4] for r in rows})
    coefs=[tuple(fit([r for r in rows if r[4]!=i],j) for j in [1,2]) for i in folds]
    print('outer weights',coefs)
    def summary(indices):
        E=lambda fn:sum(fn(rows[i]) for i in indices)/len(rows)
        L=lambda b,j:E(lambda r:abs(r[0]-coefs[r[4]][b]*r[j]))
        ss,st,ts,tt=L(0,1),L(0,2),L(1,1),L(1,2)
        vals=(ss,st,ts,tt,tt-ss,st-ss,tt-ts)
        print('n, denominator',len(indices),len(rows),'SS ST TS TT Ji own donor',*[str(x) for x in vals])
        assert tt-ss==st-ss+(tt-st)==tt-ts+(ts-ss)
        assert (st-ss)-(tt-ts)==(ts-ss)+(st-tt)
        # exact path-symmetric arithmetic: separate policies from outer weights
        assert (st-ss+tt-ts)/2+(ts-ss+tt-st)/2==tt-ss
        return vals
    return coefs,summary(range(len(rows))),summary([i for i,r in enumerate(rows) if r[3]])
print('1. reconstruct fivefold case from scratch; G opens y on A, only orthogonal y possible on Z')
rows=[]
for f in range(5):
    for i in range(13):
        z=i==12
        u,t=(F(1),F(1)) if z else ((F(1+i%2),F(2-i%2)) if f<2 else (F(1,4),F(1,4)))
        rows.append((u,u,t,z,f))
c,b,z=calc(rows)
ck('weights',c,[(1,1)]*2+[(1,F(1,2))]*3)
ck('Z results',z,(0,0,F(3,130),F(3,130),F(3,130),0,0))
ck('all results',b,(0,F(24,65),F(6,65),F(30,65),F(30,65),F(24,65),F(24,65)))
def rep(items):
    return [(F(u),F(s),F(t),True,k) for k in range(5) for u,s,t in items]
print('2. exact constant scale mismatch, only grouping is speed. identical span only.')
c,b,z=calc(rep([(1,1,2)]))
ck('weights',c,[(1,F(1,2))]*5)
ck('no recipe-invariant advantage',b,(0,1,F(1,2),0,0,1,F(-1,2)))
print('3. reflected in magnitudes alone; same direction every frame, donor permuted')
c,b,z=calc(rep([(1,1,1),(2,2,2),(3,3,4),(4,4,3)]))
ck('weights',c,[(1,1)]*5)
ck('positive under both recipes, identical angles',b,(0,F(1,2),0,F(1,2),F(1,2),F(1,2),F(1,2)))
print('4. reversal after direct component, the prescribed scores are post-fit')
from math import sqrt,dist
s=(1,0);t=(0,1);u=(2,1);res=(0,1)
ck('angles favor S before and T after',[(a[0]-a[1])/dist(a,(0,0)) for a in (u,res)],[1/sqrt(5),-1.])
ck('finite differences',[dist(a,t)-dist(a,s) for a in (u,res)],[2-sqrt(2),-sqrt(2)])
f,digest=["cl_mainline_private_20261226\\mtr_womd_sc_resume_1227\\tail.json","946ad18ac665962d6b2af813a6dc263312f880969b12abeb9308ea75f8667cd8"]
p=Path(f); dat=p.read_bytes()
ck('permitted MTR aggregate',hashlib.sha256(dat).hexdigest(),digest)
o=json.loads(dat)
fields=o['by_support']['own']
print('aggregate only: paired contrasts and labels reported on eligible support',fields['n'],fields['pairs']['CG|F0']['point'],o['donor']['own']['point'])
print('available act flags per fit',[sorted(z['acted']) for z in fields['counts']],'donor keys',sorted(o['donor']['own']))
print('RESULT: PASS')
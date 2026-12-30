"""python -B -u mechanism.py; all examples are finite, deterministic. No primary data.
All gains in mm. 95% intervals copied from the project summary, not re-estimated.
"""
from fractions import Fraction as Q
from itertools import product
import math,sys
from pathlib import Path
print('Python',sys.version,'standard library')
print('support: 5858 WOMD cases per registered aggregate; no pooling; three fitted systems averaged')
# Presented rounded differences from 23 Dec slides 15/24, board r6 lines 26-29, owner-supplied MTR summary.
w2=[('Wayformer',1.445,.828,2.086,2.702),('AutoBot',1.209,-.574,3.071,3.789),('MTR',.5914,.2257,.9613,2.530),('NDPNet',.503,.092,.909,2.465),('DenseTNT',-3.739,-5.182,-2.301,5.028)]
for name,x,l,h,d in w2:
    print(name,x,l,h,d,'upper / one percent reference',round(h/d,6),'observed h < d',h<d,'expected True')
    assert l<=x<=h<d
print('zero classification',sum(l>0 for n,x,l,h,d in w2),sum(l<=0<=h for n,x,l,h,d in w2),sum(h<0 for n,x,l,h,d in w2),'expected 3 1 1')
print('MTR',3247/5858,'eligible; .2203*share, 1.0649*share',.2203*3247/5858,1.0649*3247/5858,'reference rounded .1221 and .5903')
for n,a,b,r in [('AB CG',2.302,.007,2.309),('AB N6',-.288,1.497,1.209),('NDP CG',.281,.010,.291),('NDP N6',.279,.224,.503)]:
    print(n,'low high sum',a,b,a+b,'displayed expected',r)
    assert abs(a+b-r)<1e-8
print('Finite example. Repeated thirty times per scene with equal weights. x1 and x2 are known; z is candidate side; b is a borrowed independent sign.')
def norm(x):return math.hypot(*x)
def dist(y,t):return norm([a-b for a,b in zip(y,t)])
for world in ['prior','menu']:
    rows=[]
    for x1,x2,k,b in product((-1,1),repeat=4):
        z=x1*x2 if world=='prior' else k
        Y=(10,z); f=(10,0);v=Y
        rows.append(((x1,x2),Y,f,v,(10,b)))
    mu={x:tuple(sum(t[j] for w,t,*_ in rows if w==x)/4 for j in range(2)) for x,*_ in rows}
    mean=lambda vals:sum(vals)/len(rows)
    B=mean([norm(y) for x,y,f,v,b in rows])
    U=F=mean([dist(y,f) for x,y,f,v,b in rows])
    V=mean([dist(y,v) for x,y,f,v,b in rows])
    W=mean([dist(y,b) for x,y,f,v,b in rows])
    T=mean([dist(y,mu[x]) for x,y,f,v,b in rows])
    rms=math.sqrt(mean([dist(v,f)**2 for x,y,f,v,b in rows]))
    print(world,'B U F V W, mean action risk T',B,U,F,V,W,T,'recovery',(B-U)/(B-V),'rho',(F-V)/rms,'U-T',U-T,'T-V',T-V)
    assert (U-V,F-V,W-V)==(1,1,1) and (B-U)/(B-V)>.9
    assert T==int(world=='menu')
    # given horizontal-only direct actions + independent borrowed vertical sign,
    # average conditional 1D loss >= 1 by |t+1|+|t-1| >= 2
    for t in [-8,-1,0,.5,1,6]:
        assert mean([abs(y[1]-t*b[1]) for x,y,f,v,b in rows])>=1
print('gain chain for corrections on x-axis only, truth (3,4), competitor (3,0)')
for t in (-2,0,1,2,3,4,5,6,7,8,9):
    val=4-dist((3,4),(3,t));g=t;novel=abs(t)
    print(t,'gain, aim, novelty',val,g,novel)
    assert val<=g<=novel
print('finite sample inequality for any restricted class, same averages and same costs')
k=0
for v,u,f,b,lo in product(range(6),repeat=5):
    if lo>b:continue
    # union of two frozen controls and all of the restricted comparator; NOT their mixture
    covered=min(u,f,b)
    gen=min(u,f,lo)
    for student in (u,f):
        assert 0<=student-covered<=student-gen
        assert (student-v)==(student-covered)+(covered-v)
        assert covered-v>=min(u-v,f-v,lo-v)
        k+=1
print('bounded signed decompositions',k,'expected 9072')
assert k==9072
print('toy V=7 U=8 F=10 comparator risk in [7.6,7.8], minimum guaranteed advantage, U-recoverable, F-recoverable',min(8,10,7.6)-7,8-min(8,10,7.6),10-min(8,10,7.6))
print('if losses all shrink by a shared gate signal, control can be exact: no gain implied for additional information')
print("RESULT: PASS")
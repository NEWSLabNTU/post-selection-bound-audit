"""Can the proposed test use the already signed Ding rather than an additional evaluated F? Synthetic examples only. All quantities J are per-window. Signed student is a different combination."""
import numpy as np
rng=np.random.default_rng(2026122804)
def J(x):return np.linalg.norm(x,axis=-1).mean(-1)
def eq(k,x,y):
    print(k,'observed',x,'expected',y)
    assert np.allclose(x,y,atol=1e-10,rtol=0)
# Deployed combination L_stu may be different from the fixed student. Half the time both are equal.
n=1024
for narm in [1,5]:
    draw=lambda:rng.normal(size=(n,30,2))
    U,d,f,S,db=[draw() for _ in range(5)]
    a,b=[rng.uniform(0,2,(n,1,1)) for _ in range(2)]
    F=d+a*f
    L=J(U-F);V=J(U-d-a*S)
    P=np.stack([db+b*f]+[draw() for _ in range(narm-1)])
    known=J(U-P);distance=J(F-P)
    low=abs(known-distance).max(axis=0);high=(known+distance).min(axis=0)
    gap=(L-V).mean();Ding=(known[0]-V).mean()
    eq('all triangle intervals simultaneously cover fixed F. #arms='+str(narm),[(low>L+1.e-10).sum(),(high<L-1.e-10).sum()],[0,0])
    eq('signed contrast +/- distance brackets Gamma',abs(Ding-gap)<=distance[0].mean()+1.e-10,True)
    print('Ding Gamma naive low pointwise-low high upper',Ding,gap,Ding-distance[0].mean(),(low-V).mean(),(high-V).mean(),Ding+distance[0].mean())
# 40 pairs of sign worlds at saturation with 20 discordant pairs. Both have d=0 and a=1. Student f=(1,0).
# J signed combination computed with coefficient b. Fixed Gamma=1.
for b in [1.,.9,.5]:
    Ding=np.hypot(1-b,1)
    lower=Ding-abs(1-b)
    thresh=.5+np.sqrt(np.log(40)*.05/2)
    print('refitted student b, Ding, distance deduction, guaranteed Gamma lower, simple line, clears?', b,Ding,abs(1-b),lower,thresh,lower>thresh)
    eq('correct at b='+str(b),[lower<=1.,lower>thresh],[True,b!=.5])
# Endpoint reversal: same signed scalar Ding and distance, latent same-weight improvement differs in sign.
# F=1, deployed f=0, V arm=0 too. U=+/-1. Ding=0 and distance=1. 
eq('Ding both zero',[abs(u)-abs(u) for u in [-1,1]],[0,0])
eq('Gamma with same three predictions, Ding and distance',[abs(u-1)-abs(u) for u in [-1,1]],[1,-1])
print('RESULT: PASS')
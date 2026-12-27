"""Fixed data stress test of the finite list versus all common weights, exact Euclidean minimizers.
Constructed values, not a type I error study. The final additive constant may be chosen after the
two thresholds have been computed, purely to exhibit existence. No research outcomes are used."""
import numpy as np
from math import sqrt
# 3200=2 groups x 5 folds x 20 repeats x 16 scene patterns. Nine signs in each scene:
# 3 seeds x 3 columns. Each varies as a different balanced Walsh function.
# Per seed: three blocks of 9 frames each with distinct active 100mm X axis
# (longitudinal for 1, transverse for 2, longitudinal step for 3). In its local frame
# residual before fit is (100*(1+sign),100). Training/empirical baseline weight 1.
# Last 3 frames have only a perfectly predicted S displacement. It adds a common gain a.
# Thus b=xV=X(1,1,1) is redundant. S targets the last 3 frames,
# neither the signed columns nor their fitted combinations can hit them.
rng=np.random.default_rng(270812)
n=3200
signs=np.array([[(-1)**(bin(i&j).count('1')) for j in range(1,10)] for i in range(16)])
assert np.array_equal(signs.sum(0),np.zeros(9))
draws=rng.multinomial(n,np.full(32,1/32),size=2000).reshape(2000,2,16)
total=np.repeat(draws.sum(axis=-1,keepdims=True),9,axis=2)
positive=(draws@((1+signs)//2))
negative=total-positive
print('paired scenes',n,'seed copies per scene 3, block counts minimum',min(positive.min(),negative.min()),'expected >0')
p=positive/total
def grad(t):return p*(t-1)/np.hypot(t-1,1)+(1-p)*(t+1)/np.hypot(t+1,1)
lo=-np.ones_like(p);hi=-lo
for _ in range(60):
    mid=(lo+hi)/2
    cond=grad(mid)<0
    lo=np.where(cond,mid,lo);hi=np.where(cond,hi,mid)
opt=(lo+hi)*.5
print('max derivative',np.max(abs(grad(opt))),'target <1e-12')
assert np.max(abs(grad(opt)))<1e-12
# offsets from the baseline weight 1
full=np.concatenate((opt,np.zeros((3,2,9))),axis=0)
def score(t):
    # weighted mean change from B = original direct optimum. One time unit = 100mm
    dm=(np.hypot(1+t,1)-sqrt(2)).reshape(len(t),-1)
    dp=(np.hypot(1-t,1)-sqrt(2)).reshape(len(t),-1)
    return (dp @ positive.reshape(2000,-1).T + dm @ negative.reshape(2000,-1).T)*10/n
D=score(full)
mineach=D.min(0)
print('max inner loss excess over retuned draw',np.max(abs(mineach-D[:2000].diagonal())),'target <1e-12')
assert np.max(abs(mineach-D[:2000].diagonal()))<1e-12
qt=lambda d:np.quantile(d,.025,axis=-1)
obj=qt(D)
print('w/out common gain: q of inside-min',qt(mineach),'min q of 2003',obj.min(),'index',obj.argmin())
scale=np.array([.25,1/3,.4,.5,.6,.7,.75,.8,.9])
values=[]
for t in scale:
    cur=qt(score(opt*t))
    print('convex interpolation with baseline',t,'min lower',cur.min(),'index',cur.argmin())
    values.append((cur.min(),t,cur.argmin()))
v,t,i=min(values)
probe=opt[i]*t
print('alternative 18 offsets',probe,'distance to nearest listed offset vector',np.linalg.norm((full-probe).reshape(2003,-1),axis=1).min())
# Choose additive gain strictly by midpoint (constructive proof), not a calibrated test.
a=-(v+obj.min())/2
print('synthetic midpoint a',a,'corresponding last three frames length',a*10,'mm each')
print('V vs B (alpha) both ends',a,'V vs optimum B1 point',a,'min listed lower',obj.min()+a,'probe lower',v+a,'q of min',qt(mineach)+a)
print('probe point',a+(np.hypot(1+probe,1)+np.hypot(1-probe,1)-2*sqrt(2)).mean()*45)
print('min over list passes but one feasible common opponent does not pass?',obj.min()+a>0>v+a)
print('No population coverage claim. Exact same simulated 2000 draws for all comparisons.')
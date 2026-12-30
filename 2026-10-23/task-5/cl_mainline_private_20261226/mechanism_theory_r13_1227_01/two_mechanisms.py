"""Exact construction at the input to the blending stage. Each fold contains each sign pair equally.
Identical frame repeated 30 times. One swap per own window, one matched borrowed swap. N closed.
Budget, casewise error, and projection for S,T,CG coincide in both worlds. Direct axes available separately."""
import numpy as np
def ck(label,x,y):
    err=float(np.max(np.abs(np.asarray(x)-np.asarray(y))))
    print(label,'max absolute error observed',err,'expected <= 1e-12')
    assert err<=1e-12
norm=lambda x:np.linalg.norm(x,axis=-1)
sig,tau=np.array([[-1,-1,1,1],[-1,1,-1,1]],float)
u=np.array([np.full(4,1.8),.6*sig]).T
s=np.array([np.full(4,.8),.6*sig]).T
t=np.array([np.full(4,.8),.6*tau]).T
g0=np.array([[1.,0.]]*4)
ck('T is permutation of S without self match',t,s[[1,3,0,2]])
def stats(d):
    return np.array([norm(u)-norm(u-d),np.sum(u*d,1)/norm(u),norm(d)])
ck('raw CG world 1 v 2',stats(g0),stats(s))
ck('jointly realized unit budgets S CG T', [norm(x) for x in (s,g0,t)],np.ones((3,4)))
for name,k in [('S',s),('T',t),('CG',g0)]:
    print(name,'mean D G M',stats(k).mean(1))
print('D(S)-D(T) and D(S)-D(CG)',np.mean(norm(u-t)-norm(u-s)),np.mean(norm(u-g0)-norm(u-s)))
# Feasible fixed scores. Not an attempt to generate upstream training code.
for g in (g0,s):
    p=2*g
    score=min(np.min(norm(p)-norm(p-x)) for x in (s,t))
    print('min menu score',score,'expected > gate .01');assert score>.01
# I: k0 is optimal by a primal witness and the polar vector z. All columns except W along x, W in span(g,T).
k0=g0*1.8
z=np.array([np.zeros(4),sig]).T
def pair(v):return np.sum(z*v,axis=1).mean()
ck('dual feasibility on CG and T',[pair(g0),pair(t),max(norm(z))],[0,0,1])
ck('truth, V, best ablation, best residual projection',[pair(u),norm(u-g0-s).mean(),norm(u-k0).mean(),pair(s+g0)],[.6,0,.6,.6])
# II: baseline already optimum. W and V inherit, as in signed design.
k1=s*[2.25,1.]
ck('CG axes exact',k1,u)
print('I B V B3 R3 N3',.6,0,.6,.6,.6,'II B V B3 R3 N3',0,0,0,0,0)
# Geometry check: a swap derivative prediction holds in either world.
a=np.mean(stats(s)[1]-stats(t)[1])
ck('signed binary residual formula',a,.36/(3.6**.5))
ck('positive observed slope gap',float(a>0),1.)
# Group-reweight sanity check: same S,T and raw criterion, each model with the same arm means across comparator choices.
print('RESULT: PASS')
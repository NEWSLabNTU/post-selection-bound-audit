"""Bias sensitivity before assuming a noise floor. Independent finite-support checks of the algebra."""
import numpy as np, math
rng=np.random.default_rng(2026122803)
def norm(x):return np.linalg.norm(x,axis=-1)
def need(g,p,z,h):
    if g>p@h+1.e-11:return math.inf
    if g<=p@z:return p@(z*z)
    lo,hi=0.,max(h)
    for _ in range(65):
        c=.5*(lo+hi)
        if p@np.clip(c,z,h)>=g:hi=c
        else:lo=c
    b=np.clip(hi,z,h)
    return p@(b*b)
def eq(name,got,expect):
    print(name,'observed',got,'expected',expect)
    assert np.allclose(got,expect,atol=1e-10,rtol=0)
# Two speed groups, one cannot absorb the same residual as the other. Symmetric teacher signs, zero group means.
p=np.array([.5,.5]);z=np.array([0.,0.]);h=np.array([.1,1.9])
g=.8;v=need(g,p,z,h)
eq("G=.8, H=1, Q=1.81, min Qpred and stronger lower fraction vs raw", [p@h,p@(h*h),v,v/(p@(h*h)),g*g/(p@(h*h))],[1,1.81,1.13,1.13/1.81,.64/1.81])
# Achieve the limit exactly under the null. S scalar residual equals h[g] times a biased sign depending on an additional prior bit.
# U minus student baseline points far enough in the prior bit direction to cover either sign.
b=np.array([.1,1.5]);gain=H=Q=P=0.
for i in range(2):
    for x in [-1.,1.]:
        for s in [-1.,1.]:
            mass=.25*(1+x*s*b[i]/h[i])/2
            r=s*h[i];u=x*3.
            gain+=mass*(abs(u)-abs(u-r));H+=mass*abs(r);Q+=mass*r**2;P+=mass*b[i]**2
eq('attainment under no conditional information',[gain,H,Q,P],[.8,1,1.81,1.13])
# magnitude-only variance has no cancellation; conditional means all along a fixed ray
eq("S=(1,3) equal probs one axis: H=B=1-fold gain=2, variance 1 despite no tightening",[np.mean(np.abs([1,3])),abs(np.mean([1,3])),np.var([1,3]),np.mean(4-np.abs(4-np.array([1,3])))],[2,2,1,2])
# independent finite conditional laws, arbitrary gates; X=(group,state), action depends on random j, U equals a fixed outcome per X.
errors=[]
for _ in range(1000):
    r=rng.standard_normal((5,9,4,2))*rng.random((5,9,1,1))*rng.integers(0,2,(5,9,4,1))
    u=rng.normal(size=(5,9,1,2))+r.mean(2,keepdims=True)
    p=rng.dirichlet(np.ones(5))
    gam=p@(norm(u)-norm(u-r)).mean((1,2))
    t=r.mean(2)
    z=norm(t.mean(1));h=norm(r).mean((1,2));B=p@norm(t).mean(1);H=p@h
    pr=p@(norm(t)**2).mean(1);q=p@(norm(r)**2).mean((1,2))
    E=need(gam,p,z,h)
    errors.append([gam>B+1e-10,B>H+1e-10,E>pr+1e-10,pr>q+1e-10,E+1e-10<max(gam,0)**2])
eq('null violations on 1000 finite conditional laws: Gamma<=B<=H, need<=predictable<=Q and need>=Gamma_+^2',np.sum(errors,axis=0),np.zeros(5))
print("RESULT: PASS")
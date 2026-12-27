"""A deterministic witness for improvement in the original loss, not a test of population effects.
Synthetic 30-frame examples only, independent of consultation. Numpy Euclidean loss.
For a continuous set of checks, cheap X contributes constant x-coordinate with weight beta>=0.
Each case has 15 +- pairs about a positive fitted beta, so the true cheap minimizer is known.
The feasible (not always optimal) starting point is deliberately perturbed.
"""
import numpy as np,sys
seed=2727671
g=np.random.default_rng(seed)
print(sys.version,'numpy',np.__version__,'seed',seed)
def eq(n,a,b,t=1e-10):
    print(n,'observed',a,'expected',b)
    if not np.allclose(a,b,atol=t,rtol=0):raise AssertionError(n)
def norm(a):return np.linalg.norm(a,axis=1)
def J(a):return norm(a).mean()
def dot(a,b):return np.mean(np.sum(a*b,axis=1))
def unit(a):return a/np.where(norm(a)>0,norm(a),1.)[:,None]
def cert(r,s,L):
    e=norm(r);q=norm(s);U=e.mean();gap=U-L
    a=dot(unit(r),s)-np.mean(np.where(e==0.,q,0.))
    M=np.mean(np.where(e>0,q*q/np.where(e>0,e,1.),0.))
    t=max(0.,min(1.,a/M)) if M>0 else 0.
    h=t*a-.5*t*t*M-gap
    return a,M,gap,t,h,L-J(r-t*s),(J(r+t*s)-L)
def case(r,s,L):
    a,M,gap,t,h,lo,rev=cert(r,s,L)
    print('fixed right slope, M, gap, t, quadratic lower, witness, opposite numerator',a,M,gap,t,h,lo,rev)
    return h,lo
# Each of these is one trajectory with cheap constant x, optimum (2,0), dual aligned y.
r=np.tile([0.,1.],(30,1));s=np.tile([0.,2.],(30,1))
h,lo=case(r,s,.9998)
eq('strict benefit despite a bounded numerical gap, unit step gains zero',[h,lo,J(r)-J(r-s)],[.4998,.9998,0.])
s=np.tile([.9,.1],(30,1))
h,lo=case(r,s,.9998)
eq('oblique: guaranteed and materially different from unit',[h,lo>h,J(r)-J(r-s)<0],[.01/1.64-.0002,1.,1.])
# A very small target residual can give a large projection even if no lowered-error gain can be material.
h,lo=case(r*.0001,np.tile([0.,1.],(30,1)),0.)
eq('gap larger than or equal to the entire headroom => no lower certificate',max(0,lo),0.)
# Random exact profiled optimizations. Rare zero pairs; casewise symmetric 2D targets, X=(1,0).
N=2400
worst=np.full(6,-np.inf);count=[0]*5
for i in range(N):
    d=g.normal(size=(15,2))*np.exp(g.uniform(-3,3,(15,1)))
    if i%4==0:d[0,:]=0
    r=np.concatenate((d,-d))
    v=g.uniform(-.001,.001)
    x=np.array([2.,0.]);u=r+x
    xhat=x+[v,0.]
    s=g.normal(size=(30,2))+.4*(i%3)*unit(r)
    z=unit(r)*(1-g.uniform(0,.0001))
    R=J(r);L=dot(z,u);U=J(u-xhat)
    a,M,gap,t,h,lo,rev=cert(u-xhat,s,L)
    count[0]+=int(t>0);count[1]+=int(h>0);count[2]+=int(lo>0);count[3]+=int(i%4==0)
    # Exact profiled cheap loss at the witness by a one-parameter bisection on the convex loss.
    w=u-t*s
    left=0.;right=max(0.,w[:,0].max())
    for k in range(58):
        m=(left+right)/2
        if np.mean(unit(w-[m,0.])[:,0])>0:left=m
        else:right=m
    D=R-J(w-[(left+right)/2,0.])
    count[4]+=int(J(r)-J(u-xhat-s)<0 and lo>0)
    worst=np.maximum(worst,[L-R,R-U,h-lo,lo-D,D-(gap+t*dot(z,s)),abs(z[:,0].mean())])
print('random 30-frame geometry cases',N,'counts positive t, positive quadratic, positive witness, with zero optimal frames, certified step while full applied at xhat loses',count)
print('worst violations L<=R<=U, quadratic<=witness<=profiled<=dual, moment abs',worst)
eq('all numerical inequalities verified with absolute slack 1e-10',np.max(worst)<=1e-10,True)
print('RESULT: PASS')
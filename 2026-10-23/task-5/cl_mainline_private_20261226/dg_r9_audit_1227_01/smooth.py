"""Smoothing and certification. No true trajectories. All numbers in mm."""
import sys,math
import numpy as np
print(sys.version,sys.argv,np.__version__)
def ck(k,a,b):
    print(k,'observed',a,'expected',b);assert a==b
eps=.001
phi=(math.sqrt(5)+1)/2
t=math.sqrt(1/phi)
def f(x):return x/(np.hypot(x,1)*(np.hypot(x,1)+x))
print('argmax, maximum and maximum in mm',t,f(t),eps*f(t))
ck('golden ratio formula',abs(f(t)-phi**(-2.5))<1e-14,True)
ck('stationarity',abs(1-t*t-t**4)<1e-14,True)
zz=np.r_[0.,np.logspace(-12,12,250001)]
ck('grid under .31, attains threshold within 1e-8',bool(f(zz).max()<.31 and abs(f(zz).max()-f(t))<1e-8),True)
# Orthogonal disjoint blocks with residual pairs, deterministic minimizer beta=(2,3,4,5), all three settings.
rng=np.random.default_rng(20261227)
print('seed 20261227: 30 frames per example with offsets +/-v; 3 or 4 active columns; synthetic.')
basic=[]
for p in (3,4):
    beta=np.arange(p)+2.
    for kind in range(5):
        X=rng.normal(size=(128,30,2,p))
        if kind==0: X[:,:,:,p-1]=0.
        v=rng.normal(size=(128,30,2))
        lens=np.linalg.norm(v,axis=2,keepdims=True)
        r=(0.,t*eps,10**(-4),.1,100.)[kind]
        v=v/lens*r
        # centered pairs, with same X and opposite residuals. Exact symmetry supplies dual in real arithmetic.
        z=X@beta
        w=np.stack((v,-v))
        y=w/np.sqrt((w*w).sum(axis=3,keepdims=True)+eps**2)
        moment=(X[None,:,:,:,:]*y[...,None]).sum(axis=3).mean(axis=(0,1,2))
        l=np.linalg.norm(w,axis=-1).mean()
        low=((z+w)*y).sum(axis=3).mean()
        gap=l-low
        print('cols,type,gap,expected,max absolute numerical moment',p,kind,gap,eps*f(r/eps),np.abs(moment).max())
        basic.append(abs(gap-eps*f(r/eps))<1e-10 and np.abs(moment).max()<1e-10 and np.linalg.norm(y,axis=-1).max()<=1+1e-12)
ck('ten cases match',sum(basic),10)
# KKT example for false gap due to violation.
Y=1/math.hypot(1,eps)
print('single row u=X=1, beta=0: trial upper, putative lower, apparent gap, moment, true optimum',1,Y,1-Y,Y,0)
ck('apparent gap passes but dual infeasible',1-Y<.001 and Y>0,True)
# r2's old wrong median example with smooth direction: lower not exactly zero with smoothing.
u=np.asarray([1.,2.,3.]);v=u-2.5;y=v/np.hypot(v,eps)
print('old beta=5/2, smooth moment and lower, exact lower from sign, raw upper, raw optimum',y.mean(),(y*u).mean(),(np.sign(v)*u).mean(),np.abs(v).mean(),2/3)
ck('smoothed wrong median trial still fails by gap',bool(np.abs(v).mean()-(y*u).mean()>.001),True)
# Smoothing the ADE must not change A for exact zero frames.
u=np.asarray([9.,11.,11.]);x=np.asarray([2.,5.,2.]);v=u-11.
print('A when zero frames use correct rule, vs smoothed direction',np.where(v==0,-abs(x),x*np.sign(v)).mean(),(x*v/np.hypot(v,eps)).mean())
print('RESULT: PASS')
"""Analytic certificates, stress cases and metamorphic checks for the proposed geometry."""
import numpy as np, sys
print(sys.version,np.__version__,'Only synthetic examples; ADE in mm')
def eq(label,a,b,tol=1.e-10):
    print(label,'observed',a,'expected',b)
    if not np.allclose(a,b,rtol=0,atol=tol):raise AssertionError(label)
def good(label,b):eq(label,bool(b),True)
def length(x):return np.linalg.norm(x,axis=-1)
def J(x):return length(x).mean()
def dot(z,s):return (z*s).sum(axis=-1).mean()
def slope(u,s):
    d=length(u)
    return np.where(d>0,(s*u).sum(axis=-1)/np.where(d>0,d,1.),-length(s)).mean()
def strip(v):return np.array([v,np.zeros(len(v))],dtype='d').T
u=strip([9,11,11]);s=strip([2,5,2])
eq('property 20 exact fixed slopes',[slope(u-strip([a]*3),s) for a in [10,11]],[5/3,-3])
# Three exact solutions to the dual, one primal. All optima, valid dual lengths and moments.
u=strip([1,1,2]);X=strip([1,1,1]);s=strip([1,0,1])
for k in [0.,.5,1.]:
    z=strip([-k,k-1,1]);eq('dual norms/moment/L/A at k='+str(k),[length(z).max(),dot(z,X),dot(z,u),dot(z,s)],[1,0,1/3,(1-k)/3])
def profile(t,s):
    y=(u-t*s)[:,0]
    b=max(0,np.median(y))
    return J(u-b*X-t*s)
tt=np.linspace(0,4,401)
eq('nonnegative median optimization min, t<=1 max, t=2',[min(profile(t,s) for t in tt), max(profile(t,s) for t in tt[:101]),profile(2,s)],[1/3,1/3,2/3])
s2=strip([1,1,2])
eq('fixed and profiled gain derivatives differ',[slope(u-X,s2),(J(u-X)-profile(.01,s2))/.01],[0,1/3])
eq('K=0: A, unit gain, t=10 gain',[1.,10-abs(10-1),10-abs(10-10)],[1,1,10])
# 30-frame near-zero reversal with 3 nondegenerate cheap columns. Each has positive optimal coefficient.
x=np.zeros((3,30,2))
for i in range(3):x[i,5*i:5*i+5,0]=1
b=np.array([1.,2.,3.]);xb=b@x.reshape(3,-1);xb=xb.reshape(30,2)
r=np.zeros((30,2));r[:15,1]=.1;r[15:25,0]=-1e-4;r[25:,0]=1
u=xb+r;s=np.zeros_like(r);s[15:,0]=1
e=.001;z=r/np.sqrt(length(r)**2+e**2)[:,None];U=J(r);L=dot(z,u);gap=U-L
eq('smooth optimality three moments',[dot(z,a) for a in x],np.zeros(3))
good('all true residuals nonzero, each dual length <=1 and certified gap <=.001',length(r).min()>0 and length(z).max()<=1 and 0<=gap<=.001)
print('smooth U L gap max_norm',U,L,gap,length(z).max())
eq('true right slopes forward/reverse',[slope(r,s),slope(r,-s)],[-1/6,1/6])
print('forward smooth A, reverse smooth A',dot(z,s),dot(z,-s))
good('smooth forward positive while true negative',dot(z,s)>0 and slope(r,s)<0)
eq('reverse actual gain at t=.0001',J(r)-J(r+.0001*s),.0001/6)
good('forward no benefit through t=2',max(J(r)-J(r-t*s) for t in np.linspace(0,2,2001))<=1e-12)
# A two-sided quotient certificate and a better point via t>0 (reweighting remains allowed).
for sign in (1,-1):
    S=sign*s
    for E in (.001,.000001):
        Z=r/np.sqrt(length(r)**2+E**2)[:,None];L=dot(Z,u);eta=J(r)-L
        steps=10.**(-np.arange(0,9,dtype=float))
        lo=max((L-J(r-t*S))/t for t in steps)
        hi=min((J(r+t*S)-L)/t for t in steps)
        cap=eta+max(0.,dot(Z,S))
        print('direction',sign,'epsilon',E,'slope bracket',lo,hi,'unit-range gain cap',cap)
        good('bracket contains exact profiled slope',lo-1e-10<=slope(r,S)<=hi+1e-10)
# Common scalar is not blockwise, even when gradients are unique.
u=strip([1,-1]);s=strip([1,1]);sh=strip([1,0])
eq('two blocks, zero cheap directions: common slope and gain, trained hetero gain',[slope(u,s),max(J(u)-J(u-t*s) for t in np.linspace(0,2,201)),J(u)-J(u-sh)],[0,0,.5])
# Nontrivial nesting, alpha split and exact identities. One speed group, two folds.
# Target x coordinates 1,3, vertical 1, cheap X along x. Already-trained b=(2,2).
# K_P best pooled x=2 by symmetry. K_F fits x exactly. v uses cheap 1.2,2.6 and S multipliers .7,.4.
u=np.array([[1.,1.],[3.,1.]])
b=np.array([[2.,0.],[2.,0.]])
xp=b.copy();xf=np.array([[1.,0.],[3.,0.]])
xv=np.array([[1.2,0.],[2.6,0.]])
s=np.array([[0.,1.],[0.,1.]])
sw=s*np.array([[.7],[.4]]);v=xv+sw
B=J(u-b);V=J(u-v);RP=J(u-xp);RF=J(u-xf)
eq('B RP RF V',[B,RP,RF,V],[np.sqrt(2),np.sqrt(2),1,(np.sqrt(.13)+np.sqrt(.52))/2])
eq('alpha split',B-V,(B-RP)+(RP-RF)+(RF-V))
for name,fit,scale in [('P',xp,1.),('F',xf,1.),('F-approx',xf,.9998)]:
    z=(u-fit)/length(u-fit)[:,None]*scale
    L=dot(z,u);chi=dot(z,sw);C=-dot(z,xv);G=V-dot(z,u-v)
    print(name,'eta, B-L, S weighted, cheap penalty, residual penalty',J(u-fit)-L,B-L,chi,C,G)
    eq(name+' primal dual decomposition',B-V,(B-L)+chi-C-G)
    if name=='P':good('pooled cheap term can be positive for trained foldwise v',C<0)
    else:good('both penalties nonnegative, RF-V bracketed above',C>=0 and G>=0 and RF-V<=chi+(RF-L)+1e-12)
# Caution that profile slope can be arbitrarily insensitive to realized step size.
for size in [1.,.001,.000001]:
    print('K=0, target',size,'S=1, slope',1,'best achievable gain',size,'unit gain',size-abs(1-size))
print('RESULT: PASS')
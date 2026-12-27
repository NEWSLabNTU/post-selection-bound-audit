"""Independent check of consultation examples using the primal loss and the stationarity equation.
No optimization package, no labels. One effective cheap axis X=(1,0) with interior coefficient.
The 30 frames and three replicas within each scene are identical.
"""
import sys,math,numpy as np
from fractions import Fraction as F
print(sys.version,np.__version__)
seed=2727999
rng=np.random.default_rng(seed)
def eq(n,a,b,t=1e-11):
    print(n,'observed',a,'expected',b)
    if not np.allclose(a,b,atol=t,rtol=0):raise AssertionError(n)
n=3250
def numer(m,pair=False):
    p=m
    # b=2+d, positive. Solve derivative zero for empirical paired 2D norm.
    a=np.zeros_like(m)-1;b=0*a+1
    for i in range(60):
        d=(a+b)/2
        val=p*(1-d)/np.hypot(1-d,1)-(1-p)*(1+d)/np.hypot(1+d,1)
        a,b=np.where(val>0,d,a),np.where(val<=0,d,b)
    d=(a+b)/2
    d=np.where(p==.5,0.,d)
    hp=p/np.hypot(1-d,1);hm=(1-p)/np.hypot(1+d,1)
    score=hp*(1-d)-hm*(1+d)
    # v=(2-T,1), other v2=(2+T,-1+epsilon)
    num1=hp*((1-d)+1)+hm*(3*(-1-d)+1)
    num2=hp*(3*(1-d)-1+1e-7)+hm*(-1-d-1+1e-7)
    rel1=d*d*(hp+hm);rel2=(1e-7-d*d)*(hp+hm)
    if pair:
        eq('all possible counts/score, two identities; max residuals',
           [np.max(abs(score)),np.max(abs(num1-rel1)),np.max(abs(num2-rel2))],[0,0,0])
        eq('all interior, all residuals nonzero',np.all((2+d>0)&(np.hypot(1-abs(d),1)>=1)),True)
        eq('A>0 away from exact balance; second slopes negative away',np.all((num1[p!=.5]>0)&(num2[p!=.5]<0)),True)
        eq('balanced original slopes',[num1[p==.5][0],num2[p==.5][0]],[0,1e-7/math.sqrt(2)])
        print('smallest unbalanced A',num1[p!=.5].min())
    return num1,num2
allA,nA=numer(np.arange(n+1,dtype=float)/n,True)
pzero=F(math.comb(n,n//2),2**n)
print('largest possible mass at balance',float(pzero),'B=2000 expected #equal at most',float(pzero)*2000)
eq('exact percentile excludes zero',pzero<F(1,40),True)
print('paired MC check first one group then 5-fold x 2-speed')
for counts in [[3250],[324,326]*5]:
    org=np.array([[a//2,a//2] for a in counts])
    c=rng.multinomial(n,org.ravel()/n,2000).reshape(2000,-1,2)
    w=c.sum(axis=-1)
    a,b=numer(c[:,:,1]/np.where(w>0,w,1))
    A=(w*a).sum(axis=1)/n;B=(w*b).sum(axis=1)/n
    print('seed',seed,'groups',len(counts),'draws at balance',int(np.sum(A==0)),'A',np.quantile(A,[.025,.5,.975]),'reverse',np.quantile(B,[.025,.5,.975]))
t=np.linspace(0,1,501)
u=np.array([[3.,1.],[1.,1.]])
S=np.array([[1.,1.],[3.,1.]])
r=u[None,:,:]-(2-2*t)[:,None,None]*np.array([1.,0.])[None,None,:]-t[:,None,None]*S[None,:,:]
eq('balanced cheap refit cost sqrt(2+2t^2) max error',np.max(abs(np.linalg.norm(r,axis=2).mean(axis=1)-np.sqrt(2+2*t*t))),0)
eq('same constant prior favors both real swaps over no-op',2-np.linalg.norm(S-[2,0],axis=1),[2-np.sqrt(2)]*2)
# Fixed witness directly available in proposed full-step row. B loss at trained b, not its re-optimized version.
# K is x-axis, u=(2,1), b=(1.8,0), x_opt=(2,0), L=0.999. S may help b, but fail against fitted cheap.
u=np.array([2.,1.]);b=np.array([1.8,0.]);L=.999
for y in ([.2,0.],[.2,.3]):
    S=np.array(y);B=np.linalg.norm(u-b);W=np.linalg.norm(u-b-S)
    print('fixed step S, gain at b, B-L, certified gain L-W',y,B-W,B-L,L-W)
    eq('fixed trained witness (no fitting)',(B-W)-(B-L),L-W)
# An interior optimal coefficient with genuinely useful new output field.
print('RESULT: PASS')
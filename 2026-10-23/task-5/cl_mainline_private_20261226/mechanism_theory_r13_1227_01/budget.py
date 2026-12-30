"""Matched displacement budget under Top-1 ADE. Fresh synthetic checks. No external inputs."""
import numpy as np
r=np.random.default_rng(20261227)
norm=lambda x: np.linalg.norm(x,axis=-1)
dot=lambda x,y: (x*y).sum(-1)
b=2600
n=30
u=r.normal(size=(b,n,2))*r.lognormal(0.,1.1,(b,n,1))
u[::4,::5]=0
x=r.normal(size=u.shape)*r.lognormal(.05,.65,(b,n,1))
x[::9,::2]=0
w=r.uniform(size=(b,n)); w/=w.sum(1,keepdims=True)
E=lambda a: (w*a).sum(1)
v=norm(u)
m=E(norm(x))
pu=np.divide(u,v[:,:,None],out=np.zeros_like(u),where=v[:,:,None]>0)
g=E(dot(pu,x)); z=E(norm(x)*(v==0))
a=(g-z)/m
d=(E(v)-E(norm(u-x)))/m
c=E(np.divide(norm(x)**2,2*v,out=np.zeros_like(v),where=v!=0))/(m*m)
def test(n,err,t=5e-12):
    e=np.max(np.atleast_1d(err))
    print(n,'observed largest one-sided violation or absolute difference',float(e),'expected <=',t)
    assert e<=t
test('chord vs derivative; derivative vs support',np.r_[d-a,a-g/m])
test('slope |a|<=1',abs(a)-1.)
print('zero-hit correction: trajectories with nonzero correction',int((z>0).sum()),'of',b,'maximum',float(max(z/m)))
errs=[]
for lam in np.linspace(0,1,51):
    R=E(v-norm(u-lam*x))/m
    errs.append([np.max(d*lam-R),np.max(R-np.minimum(a*lam,d+1-lam)),np.max(lam*a-c*m*lam**2-R)])
test('normalized envelope over 51 steps, including quadratic lower bound',errs)
test('slope at small step',abs(E(v-norm(u-1.e-6*x))/m/1.e-6-a)-1.e-6*m*c,3.e-8)
x2=r.normal(size=x.shape); m2=E(norm(x2)); g2=E(dot(pu,x2)); z2=E(norm(x2)*(v==0)); a2=(g2-z2)/m2
d2=E(v-norm(u-x2))/m2
test('symmetric difference of gain identities',abs(m*d-m2*d2-((m+m2)*(a-a2)/2+(a+a2)*(m-m2)/2-((g-z-m*d)-(g2-z2-m2*d2)))))
t=.35*np.minimum(m,m2)
gain1=E(v-norm(u-(t/m)[:,None,None]*x)); gain2=E(v-norm(u-(t/m2)[:,None,None]*x2))
test('certified interval on common budget',np.r_[t*d-np.minimum(t*a2,m2*(1+d2)-t)-(gain1-gain2),(gain1-gain2)-np.minimum(t*a,m*(1+d)-t)+t*d2])
# Construct endpoints and initial slopes for extremal examples using collinear motions only, no exact hits.
s=r.uniform(-.95,.99,5000)
h=r.uniform(.0001,1,5000)
p=(1+s)/2
D=h*(1+s)-1
eps=1.e-8
hfrac=(h-eps)/(1-eps)
forward=lambda t,h: h-abs(h-t)
R=lambda t,hh: p*forward(t,hh)-(1-p)*t
U=lambda t: np.minimum(s*t,1+D-t)
L=lambda t: t*D
R2=lambda t: hfrac*R(t,1)+(1-hfrac)*R(t,eps)
test('endpoint of collinear examples',np.r_[abs(R(1,h)-D),abs(R2(1)-D)])
test('initial slopes, no hits',np.r_[abs(R(eps/2,h)*2/eps-s),abs(R2(eps/2)*2/eps-s)],3.e-8)
test('ceiling attained for all budgets checked',[abs(R(t,h)-U(t)) for t in np.linspace(0,1,81)])
test('upper bound for the best possible clipped step attained',abs(np.maximum(0,s)*(1+D)/(1+s)-R(np.where(s>0,h,0),h)))
test('lower chord approached by alternative examples with same inputs',[abs(R2(t)-L(t)) for t in np.linspace(0,1,81)],2.1e-8)
# Exhibit a positive endpoint difference despite ordering of matched slopes or the reverse.
# Construct p=(1+s)/2, h=(1+D)/(1+s).
for si,di in ((.6,.1),(.3,.2)):
    hi=(1+di)/(1+si); pi=(1+si)/2
    y=lambda a:pi*(hi-abs(hi-a))-(1-pi)*a
    print('toy slope/gain',si,di,'observed 0,.2,1',y(0.),y(.2),y(1.))
    test('toy',abs(np.array([y(0.),y(.2),y(1.)])-[0,si*.2,di]))
print('RESULT: PASS')

"""Alternative audit: bounded golden-section minimization of the average distance itself.
Uses the same scene draws to check the h=0.1 decision without any derivative identity.
Adds an independent check with exactly the same S and menu in all scenes, no dependence
on T or W whatsoever. No files or readouts other than the synthetic first audit output.
"""
import sys, math,numpy as np
from pathlib import Path
print(sys.version,np.__version__)
old=(Path(__file__).parent/'records'/'two_bands.txt').read_text(encoding='utf-8-sig').splitlines()
row=lambda prefix:next(v for v in old if v.startswith(prefix))
p=tuple(map(float,row('h 0.1 first batch point,low,high,reflected_lower ').split()[-4:]))
win=int(row('h k 0.1 0.3 N positive:').split('both negative ')[-1].split()[2])
def test(label,x,y,tol=1e-10):
    print(label,'observed',x,'expected',y)
    assert np.allclose(x,y,atol=tol,rtol=0)
def direct(p,h):
    # d in [-1,1] follows from convexity, also for unconstrained coefficients
    a=p*0-1.;b=p*0+1.
    def J(d):
        return p*np.hypot(1-d,h)+(1-p)*np.hypot(-1-d,h)
    k=(math.sqrt(5)-1)/2.
    for _ in range(61):
        u=b-k*(b-a);v=a+k*(b-a)
        left=J(u)<J(v)
        a,b=np.where(left,a,u),np.where(left,v,b)
    d=(a+b)/2
    return np.where(p==.5,0.,d)
seed=27122755
rng=np.random.default_rng(seed)
print('seed',seed,'300 batches of 3250, B=2000 paired. Weight ten blocks by their draw sizes.')
z=np.empty((300,2001,10,4),dtype=np.int16)
for j in range(300):
    first=rng.multinomial(3250,np.repeat(1/40,40))
    z[j,0]=first.reshape(10,4)
    z[j,1:]=rng.multinomial(3250,first/3250,2000).reshape(2000,10,4)
n=z.sum(axis=3,dtype=np.int16)
a=z[:,:,:,2:].sum(axis=3,dtype=np.int16)
idn=1000*n.astype(np.int32)+a;blocks=np.unique(idn)
prob=(blocks%1000)/(blocks//1000)
h=.1;d=direct(prob,h)
qm=np.hypot(-1-d,h);qp=np.hypot(1-d,h)
err=np.abs((1-prob)*(-1-d)/qm+prob*(1-d)/qp)
print('independent direct search max normalized residual score',max(err))
test('direct search check to tolerance 2e-6 in derivative units',np.max(err)<2e-6,True)
def lift(v):
    g=np.zeros(max(blocks)+1)
    g[blocks]=v
    return g[idn]
def assess(name,A):
    base=A[:,0];l,r=np.percentile(A[:,1:],[2.5,97.5],axis=1)
    refl=2*base-r
    yes=(l>0)&(refl>0);no=(r<=0)&(2*base-l<=0)
    print(name,'first [A,l,r,2A-r]',base[0],l[0],r[0],refl[0])
    print(name,'percentile,reflection,both+,both-',int((l>0).sum()),int((refl>0).sum()),int(yes.sum()),int(no.sum()),'minimum distance to cut',np.min(abs(np.concatenate((l,refl)))))
    return (base[0],l[0],r[0],refl[0]),int(yes.sum())
A=np.zeros_like(n,dtype=float);C=A.copy()
for idx,(t,w) in enumerate([(-1,-1),(-1,1),(1,-1),(1,1)]):
    q=np.hypot(t-d,h)
    A+=z[:,:,:,idx]*lift((60*(2-h*t)*(t-d)+60*(1+.3*w)*h)/q/3)
    C+=z[:,:,:,idx]*lift((120*(t-d)+60*h)/q/3)
P,W=assess('original h=.1 k=.3',A.sum(axis=2)/3250)
test('4 quantities match analytic computation allowing numerical error',P,p,.0001)
test('both positive decisions',W,win)
# constant trajectory S1=(120,60), S2=(-60h/sqrt(1+h^2),0), S3=(0,0)
# X2 vertical, residual=(100,0). Population S pairing zero by cancellation.
v=60*h/np.hypot(1,h)
expected=20*h*((1-prob)/qm+prob/qp-1/math.hypot(1,h))
test('analytical sign (non-balanced)',np.all(expected[prob!=.5]>0),True)
test('analytical sign (balanced) maximum',np.max(abs(expected[prob==.5])),0)
C=C.sum(axis=2)/3250-v/3
X=lift(expected)*n;X=X.sum(axis=2)/3250
test('constant direct projection agrees with analytic law within 0.0001 mm',np.max(abs(X-C))<1e-4,True)
test('constant wins unchanged',assess('constant vector',C)[1],assess('constant formula',X)[1])
assess('constant vector reversed (S reflected in its constant X1 component)',-X)
assess('same constant vector with true slope -0.5',X-.5)
# Independently verify that the profiled population loss with the constant S
# cannot drop at t>0. In the symmetric paired law all cheap refits can be made in closed form.
t=np.linspace(0,2,401)
def loss(t):return (np.hypot(100,10-60*t)+100+v*t+100)/3
test('population minimum of profile on grid at t=0',np.argmin(loss(t)),0)
print('R_F and profiled loss at 1',loss(0.),loss(1.))
print('constant S reduction of distance to shared prior in the three segments, total mean',
      (200-100+200-math.hypot(200,v))/3)
print('RESULT: PASS')
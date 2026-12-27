"""Separate stress test selected after the two high-variance examples.
Identical predictor versions; 3250 iid scenes, three seed copies, 2 strata; same signs/multinomials as identical.py.
First 26 frames: target-baseline = (300T,0.1), X1=(100,0); S=0 there.
Frame 27: (0,1), X1=(0.5,0), S=(0,-60).  Frame 28: (0,100), S=(0,60+6W).
Frames 29 and 30: (100,0) each, X2=(0,100) then zero, X3=(0,30) then (0,100); S=X2.
All unmentioned components zero. Constant columns, no unseen feature or training leakage. All in mm.
Signed optimum on the population: w=0, sigma=0, unique minimum; no residual has zero length.
Weight valley is shallow in the middle, steep at both sides. Even a one-count tilt in a training mixture can move the optimizer.
"""
from math import comb
import numpy as np,time
start=time.perf_counter()
N,R,B,seed=3250,300,2000,12271713
print('synthetic only. seed,N,trials,B',seed,N,R,B,'numpy',np.__version__,'expect sigma=0 for each group, nominal 7.5 per tail')
def solve(q,ep=.001):
    # q = T+ minus T- as fraction of training size
    p=(1+q)/2
    lo=np.full_like(q,-3.,dtype=float);hi=-lo
    for i in range(60):
        w=(hi+lo)/2
        x,y=300-100*w,-300-100*w
        f=2600*(p*x/np.sqrt(x*x+.01+ep**2)+(1-p)*y/np.sqrt(y*y+.01+ep**2))-.25*w/np.sqrt(.25*w*w+1+ep**2)
        lo,hi=np.where(f>0,w,lo),np.where(f>0,hi,w)
    w=(hi+lo)/2
    w=np.where(q==0,0.,w)
    x,y=300-100*w,-300-100*w
    g=1+.25*w*w
    h=26e4*(.01+ep**2)*(p/(x*x+.01+ep**2)**1.5+(1-p)/(y*y+.01+ep**2)**1.5)+.25*(1+ep**2)/(g+ep**2)**1.5
    et=-15*w/(g+ep**2)**1.5/h
    # Gradients on evaluation rows: use unperturbed (unsmoothed) norms.
    c=(60*(1-1/np.sqrt(g))+.25*w*et/np.sqrt(g))/30
    plus=c-2600*et*x/np.hypot(x,.1)/30
    minus=c-2600*et*y/np.hypot(y,.1)/30
    return (plus+minus)/2,(plus-minus)/2,w,et
def enum(n,ep=.001):
    prob=np.array([comb(n,k)/2**n for k in range(n+1)])
    a=solve((2*np.arange(n+1)-n)/n,ep)
    return np.sum(a[0]*prob)
for n in [650,1300,2600,5200]:
    A,D=enum(n),enum(n//2)
    print('n Z4 Z2 A J, unsmoothed A',n,A,D,2*A-D,D-A,2*enum(n,0.)-enum(n//2,0.))
for diff in [0,1,2,8,36,70]:
    n=1300+diff%2
    print('n imbalance, w eta E_hold_Z',n,diff,*[float(x) for x in np.array(solve(np.array(diff/n)))[[2,3,0]]])
# Direct lookup by both integer counts, no interpolation. T+ - T- is at most N. Unusual counts solved individually.
sizes=np.arange(400,1701)[:,None]
imbalance=np.arange(0,221)[None,:]
table=solve(imbalance/sizes)[:2]
def mu(d,n):
    a=np.abs(d)
    clipped=(n<400)|(n>1700)|(a>220)
    idx=(np.clip(n-400,0,1300),np.minimum(a,220))
    m,h=table[0][idx],table[1][idx]
    if clipped.any():m[clipped],h[clipped]=solve(a[clipped]/n[clipped])[:2]
    return m,np.sign(d)*h
rng=np.random.default_rng(seed)
out=[]
for trial in range(R):
    p=rng.multinomial(N,np.full(40,.025))
    data=np.vstack([p,rng.multinomial(N,p/N,size=B)]).reshape(B+1,5,2,2,2)
    n=data.sum((3,4))
    d=data[:,:,:,1,:].sum(3)-data[:,:,:,0,:].sum(3)
    W=(data[:,:,:,:,1]-data[:,:,:,:,0]).sum((1,2,3))
    out4=np.zeros(B+1);out2=np.zeros(B+1)
    # Each fitted pair scores the three remaining folds with identical versions. Each a is paired with six pairs.
    for i in range(5):
        m,h=mu(d.sum(1)-d[:,i],n.sum(1)-n[:,i])
        out4+=(m*n[:,i]+h*d[:,i]).sum(1)
        for j in range(i):
            dd=d[:,i]+d[:,j];nn=n[:,i]+n[:,j]
            m,h=mu(dd,nn)
            out2+=(m*(n.sum(1)-nn)+h*(d.sum(1)-dd)).sum(1)/6.
    f=(out4+.2*W)/N
    r=(out2+.2*W)/N
    t=np.stack((f,r,2*f-r,r-f),axis=1)
    out.append(np.column_stack([t[0],np.quantile(t[1:],[.025,.975],axis=0).T]))
z=np.array(out)
print('field mean_point mean_lo mean_hi #above #below first batch [point,lo,hi], min_lower')
for k,name in enumerate(['Z4','Z2','A','J']):
    v=z[:,k,:]
    print(name,*np.round(v.mean(axis=0),7),int((v[:,1]>0).sum()),int((v[:,2]<0).sum()),np.round(v[0],7),v[:,1].min())
print('max point closure |Z4-A-J|',np.abs(z[:,0,0]-z[:,2,0]-z[:,3,0]).max(),'expected small')
print('seconds',time.perf_counter()-start)
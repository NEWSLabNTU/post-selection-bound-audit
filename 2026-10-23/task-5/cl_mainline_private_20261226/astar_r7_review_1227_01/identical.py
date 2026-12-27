"""Feature versions identical. Synthetic i.i.d. paired 5-fold scoring, S sign convention target minus baseline.
Each 30-frame trajectory contains:
  26 frames u=(a*T,100), X1=(100,0), S=0;
  one frame u=(0,b), X1=(10,0), S=(0,-60);
  one frame u=(0,100), S=(0,60+6*W);
  last 2 frames u=(100,0), X2=(0,100) then 0, X3=(0,30) then (0,100), S=X2.
Other entries zero. T,W independent fair signs. X1, X2, X3 and S fixed across all model versions and three seeds.
True w=0, E(unit residual dot X)=0. True frame contributions to S slope 0,-60,60,0 in expectation -> sigma=0.
"""
import numpy as np,math,time
from itertools import combinations
start=time.perf_counter()
N,T,B,seed=3250,300,2000,12271713
print('numpy',np.__version__,'N,trials,draws,seed',N,T,B,seed)
print('sigma=0. identical versions. nominal reference each tail 7.5 of 300.')
def coefs(p,a,b,ep):
    l=np.full_like(p,-a/100.,dtype=float)
    h=-l
    c=100**2+ep**2
    for _ in range(54):
        w=(l+h)/2
        x,y=a-100*w,-a-100*w
        g=2600*(p*x/np.sqrt(x*x+c)+(1-p)*y/np.sqrt(y*y+c))-100*w/np.sqrt(100*w*w+b*b+ep**2)
        l,h=np.where(g>0,w,l),np.where(g>0,h,w)
    w=(l+h)/2
    x,y=a-100*w,-a-100*w
    r=np.sqrt(100*w*w+b*b+ep**2)
    H=26*10000*c*(p/(x*x+c)**1.5+(1-p)/(y*y+c)**1.5)+100*(b*b+ep**2)/r**3
    eta=-60*100*w*b/r**3/H
    # use unsmoothed unit vectors on the score side
    r0=np.hypot(10*w,b)
    common=(60*(1-b/r0)+eta*100*w/r0)/30
    plus=common-2600*eta*x/np.hypot(x,100)/30
    minus=common-2600*eta*y/np.hypot(y,100)/30
    return (plus+minus)/2,(plus-minus)/2,w,eta
def exact(n,a,b):
    q=np.array([math.comb(n,i)/2**n for i in range(n+1)])
    m,_,_,_=coefs(np.arange(n+1)/n,a,b,.001)
    return np.sum(q*m)
# Verify derivative on an independent population by perturbing t and refitting the scalar w directly
def held(p,t,a,b):
    lo,hi=-a/100.,a/100.
    for _ in range(72):
        w=(lo+hi)/2
        x,y=a-100*w,-a-100*w
        g=2600*(p*x/math.hypot(x,math.hypot(100,.001))+(1-p)*y/math.hypot(y,math.hypot(100,.001)))-100*w/math.hypot(10*w,math.hypot(b+60*t,.001))
        if g>0:lo=w
        else:hi=w
    l=13*(math.hypot(x,100)+math.hypot(y,100))+math.hypot(10*w,b+60*t)+abs(100-60*t)+200
    return l/30,w
gridn=400000
grid=np.arange(gridn+1)/gridn
def lookup(p,arr):
    idx=p*gridn
    j=np.minimum(idx.astype(np.int64),gridn-1)
    return arr[j]+(idx-j)*(arr[j+1]-arr[j])
def simulate(a,b):
    print('case a,b',a,b,'zero weight score expectation',float(coefs(np.array(.5),a,b,.001)[0]))
    for n in [650,1300,2600,5200]:
        e=exact(n,a,b);e2=exact(n//2,a,b)
        print('independent evaluation, training n',n,'Z4 Z2 A J',*(round(x,7) for x in [e,e2,2*e-e2,e2-e]))
    point,slope,_,_=coefs(grid,a,b,.001)
    ps=np.random.default_rng(112).uniform(.41,.59,20001)
    v=coefs(ps,a,b,.001);u=coefs(ps,a,b,0.)
    print('max interpolation diff (both T signs) and epsilon change in conditional mean',np.max(abs(lookup(ps,point)-v[0])+abs(lookup(ps,slope)-v[1])),np.max(abs(u[0]-v[0])))
    err=[]
    for p in (.445,.47,.49,.496,.499,.5,.502,.515,.543):
        mu,c,w,et=coefs(np.array(p),a,b,.001)
        h=2e-6
        lp,wp=held(p,h,a,b);lm,wm=held(p,-h,a,b)
        err.append([abs(mu-(lm-lp)/(2*h)),abs(et-(wm-wp)/(2*h))])
    print('numeric refit vs score and weight derivative, max errors, expected near 0',np.max(err,axis=0))
    rng=np.random.default_rng(seed)
    results=[]
    for trial in range(T):
        counts=rng.multinomial(N,np.full(40,.025))
        z=np.vstack([counts,rng.multinomial(N,counts/N,size=B)]).reshape(B+1,5,2,2,2)
        n=z.sum(axis=(3,4)).astype(float)
        k=z[:,:,:,1,:].sum(axis=-1).astype(float)
        W=(z[:,:,:,:,1]-z[:,:,:,:,0]).sum(axis=(1,2,3))/N
        Z=np.zeros((B+1,2))
        for f in range(5):
            g=[i for i in range(5) if i!=f]
            for group in [g]+list(combinations(g,2)):
                # Training counts by speed. Every scoring fold has all four predictions, which here coincide.
                p=sum(k[:,j] for j in group)/sum(n[:,j] for j in group)
                m=lookup(p,point);v=lookup(p,slope)
                zf=(m*n[:,f]+v*(2*k[:,f]-n[:,f])).sum(axis=1)/N
                if len(group)==4:Z[:,0]+=zf
                else:Z[:,1]+=zf/6
        Z+=.2*W[:,None]
        w=np.column_stack([Z,2*Z[:,0]-Z[:,1],Z[:,1]-Z[:,0]])
        results.append(np.column_stack([w[0],np.quantile(w[1:],[.025,.975],axis=0).T]))
    res=np.array(results)
    print('field mean_point mean_lo mean_hi #above #below first batch [point,lo,hi]')
    for j,label in enumerate(('Z4','Z2','A','J')):
        z=res[:,j,:]
        print(label,*np.round(z.mean(axis=0),7),int((z[:,1]>0).sum()),int((z[:,2]<0).sum()),np.round(z[0],7))
    print('max closure |Z4-A-J|',np.abs(res[:,0,0]-res[:,2,0]-res[:,3,0]).max(),'expected ~0')
for a,b in [(400.,1.),(200.,.1)]:simulate(a,b)
print('seconds',time.perf_counter()-start)
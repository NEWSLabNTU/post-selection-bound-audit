"""Signed-weight finite-sample directional audit, synthetic only. Adjacent record is stdout.
10 blocks = five folds and two speeds. Three identical replicas with shared scene weights.
First ten 2D frames u=100(2+T,h), X1=100(2,0), S=60(2-hT,1+kW) mm.
Second ten u=100(1,2), X2=100(0,2); last ten u=100(2,1), X3=100(2,0).
All other column entries zero, S zero after frame ten. All signed coefficients are fitted.
T and W independent fair signs, fixed given the scene. Counts below are the actual iid draws,
followed by ordinary with-replacement paired scene resamples of all 3 replicas simultaneously.
Every draw is reoptimized by its exact table of within-block sign counts.
"""
import math,sys
import numpy as np
rngseed=27122755;rng=np.random.default_rng(rngseed);B=2000;N=3250;G=10;trials=300
print(sys.version,np.__version__,'seed',rngseed,'n',N,'groups',G,'draws',B,'trials',trials)
def eq(desc,x,y,tol=1e-10):
    print(desc,'observed',x,'expected',y)
    assert np.allclose(x,y,atol=tol,rtol=0)
def ok(desc,condition):eq(desc,bool(condition),True)
def root(p,h):
    l=0*p-1;r=0*p+1
    for it in range(58):
        d=(l+r)/2
        score=p*(1-d)/np.hypot(1-d,h)-(1-p)*(1+d)/np.hypot(1+d,h)
        l=np.where(score>0,d,l);r=np.where(score<0,d,r)
        z=score==0
        l=np.where(z,d,l);r=np.where(z,d,r)
    return (l+r)/2
hs=[1.,.30,.20,.10,.05]
ks=[0.,.3]
cnt=np.empty((trials,B+1,G,2,2),dtype=np.int16)
for a in cnt:
    y=rng.multinomial(N,np.ones(G*4)/(G*4))
    a[0]=y.reshape(G,2,2);a[1:]=rng.multinomial(N,y/N,B).reshape(B,G,2,2)
n0=cnt[:,:,:,0,:].sum(axis=-1,dtype=np.int16)
n1=cnt[:,:,:,1,:].sum(axis=-1,dtype=np.int16)
n=n0+n1
diff0=cnt[:,:,:,0,1]-cnt[:,:,:,0,0];diff1=cnt[:,:,:,1,1]-cnt[:,:,:,1,0]
eq('scene count min max and common pairing',[n.sum(axis=2).min(),n.sum(axis=2).max()],[N,N])
print('actual block support range',n.min(),n.max())
codes=n.astype(np.int32)*(n.max()+1)+n1
counts=np.unique(codes)
total=counts//(n.max()+1);pos=counts%(n.max()+1)
p=pos/np.maximum(total,1)
print('integer pairs of sign counts used',len(p))
def ext(q):
    v=np.zeros(codes.max()+1);v[counts]=q
    return v[codes]
def bands(A):
    est=A[:,0]
    low,high=np.quantile(A[:,1:],[.025,.975],axis=1,method='linear')
    ref=2*est-high
    return est,low,high,ref,(low>0)&(ref>0)
for h in hs:
    # Stationarity at the population fit and one useful prior with positive executed S scores
    prior=np.array([200.,0])
    ww=np.array([(t,w) for t in [-1,1] for w in [-1,1]])
    y=100*np.stack([2+ww[:,0],h*np.ones(4)],axis=1)
    s=60*np.stack([2-h*ww[:,0],1+.3*ww[:,1]],axis=1)
    z=(y-prior)/np.linalg.norm(y-prior,axis=1)[:,None]
    eq('h='+str(h)+' exact population cheap moments and S slope',[z[:,0].mean(),(z*s).sum(axis=1).mean()/3],[0,0])
    ok('same decision prior favors S on each type',np.max(np.linalg.norm(prior-s,axis=1))<200)
    d=root(p,h);im=1/np.hypot(-1-d,h);ip=1/np.hypot(1-d,h)
    score=p*(1-d)*ip-(1-p)*(1+d)*im
    eq('maximum physical cheap-column moment',np.max(abs(200*score/3)),0)
    raw=20*(p*((2-h)*(1-d)+h)*ip+(1-p)*((2+h)*(-1-d)+h)*im)
    systematic=20*h*d*d*(p*ip+(1-p)*im)
    eq('direct frame vs stationarity identity max mm',abs(raw-systematic).max(),0)
    # Compare actual r5 epsilon solution to nonsmooth optimum for every block,
    # worst case over noise signs. Valid dual under exact stationarity; checks only.
    he=math.hypot(h,.001/100.);de=root(p,he)
    sm=1/np.hypot(1+de,he);sp=1/np.hypot(1-de,he)
    err=0.;traj=0.;opte=0.
    for t in [-1,1]:
        for w in [-1,1]:
            num=lambda v:20*((2-h*t)*(t-v)+h*(1+.3*w))
            rr=1/np.hypot(t-de,h)
            zz=sm if t<0 else sp
            err=max(err,np.max(abs(num(de)*(zz-rr))))
            opte=max(opte,np.max(abs(num(de)*zz-num(d)/np.hypot(t-d,h))))
            traj=max(traj,np.max(abs(de-d)*100))
    print('h',h,'max discrepancies smooth vs direct at smoothed fit, vs exact optimum, fit shift mm',err,opte,traj)
    ok('smoothed slope checks less than requested 0.001',max(err,opte)<.001)
    ok('per-frame dual norm <=1 and |moment| <=1e-6',np.max(abs(200*(p*(1-de)*sp-(1-p)*(1+de)*sm)/3))<1e-6 and np.max(np.hypot(1+de,h)*sm)<=1+1e-14 and np.max(np.hypot(1-de,h)*sp)<=1+1e-14)
    common=(ext(systematic)*n).sum(axis=2)/N
    noise=(20*h*(ext(im)*diff0+ext(ip)*diff1)).sum(axis=2)/N
    # Exact smoothed slope with actual candidate, incl. optimizer re-solved at every draw.
    smoothraw=20*(p*((2-h)*(1-de)+h)*sp+(1-p)*((2+h)*(-1-de)+h)*sm)
    smoothed=((ext(smoothraw)*n+6*h*(ext(sm)*diff0+ext(sp)*diff1)).sum(axis=2))/N
    for k in ks:
        A=common+k*noise
        point,lo,hi,ref,both=bands(A)
        print('h k',h,k,'N positive: percentile, reflection, both, both negative',int((lo>0).sum()),int((ref>0).sum()),int(both.sum()),int(((hi<0)&(2*point-lo<0)).sum()),'medians: point, low, high, reflected_lower',np.median(np.array([point,lo,hi,ref]),axis=1))
        if k==.3:
            print('h',h,'first batch point,low,high,reflected_lower',point[0],lo[0],hi[0],ref[0])
            print('h',h,'smooth both positive',int(bands(smoothed)[4].sum()),'control both pos, sign-balanced centered score',int(bands(noise)[4].sum()))
            # A small true negative shift in the second run can be achieved with S=(-3c,0).
            if h==.10:
                for c in [.1,.5,1.]:
                    print('opposed population slope',-c,'both positive',int(bands(A-c)[4].sum()))
print('No empirical forecasts or real outcomes. These are stress DGPs, not a prevalence estimate.')
print('RESULT: PASS')
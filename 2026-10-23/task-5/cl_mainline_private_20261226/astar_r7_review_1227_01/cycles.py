"""Local synthetic test of SUPP03 r7 L26-38, L95-98 and L142. No real windows or fitted objects.
Five folds. Model x_ab=+1 for adjacent omitted IDs (5-cycle) and -1 otherwise.
At a, b's training version and the corresponding scoring version on a are identical.
Three seeds are copies, grouped as one scene. Two speed strata, independent fair signs W.
10-frame segments. d=target minus baseline. Third components below are shifts not scores.
d = [(200,100),(100,0),(100,0)]
X1=[(100*x,0),0,0], X2=[0,(0,100),0], X3=[0,(0,30),(0,100)]
S =[(30,-60),(0,100),(6*W,0)]; second variant reverses S first segment and adds 0.9 to last x.
At zero weight the first and third residuals have mean dot products 0 with S under null.
X2, X3 span both vertical corrections; give-way exactly 1,0 for them, full rank.
"""
import numpy as np
from itertools import combinations
from math import sqrt
from time import perf_counter
t0=perf_counter()
seed=12271677
ntrials,N,B=300,3250,2000
print('synthetic cycles r7, numpy',np.__version__,'seed',seed,'trials n draws',ntrials,N,B)
eps=.001/100
def fit(p,ep):
    left=np.full_like(p,-2.,dtype=float)
    right=-left
    for i in range(57):
        d=(left+right)/2
        a,b=2-d,2+d
        f=p*a/np.sqrt(a*a+1+ep**2)-(1-p)*b/np.sqrt(b*b+1+ep**2)
        left=np.where(f>0,d,left)
        right=np.where(f>0,right,d)
    d=(left+right)/2
    a,b=2-d,2+d
    hp=p/(a*a+1+ep**2)**1.5
    hm=(1-p)/(b*b+1+ep**2)**1.5
    eta100=((30+60*a/(1+ep**2))*hp-(30+60*b/(1+ep**2))*hm)/(hp+hm)
    g=((a*(30-eta100)-60)/np.hypot(a,1)+(b*(30+eta100)-60)/np.hypot(b,1))/6.
    L=100*(np.hypot(a,1)+np.hypot(b,1)-2*sqrt(5))/6.
    return d,eta100,g,L
M=np.array([[0 if a==b else (1 if (a-b)%5 in (1,4) else -1) for b in range(5)] for a in range(5)])
print('M, expect symmetric zero diagonal and each row two signs of each kind\n',M)
pop=-10*(3/sqrt(17)-1)/3
print('balanced exact expectation: w=0, E dot S=0; pure pair slope one segment',30*(3/sqrt(17)-1))
print('balanced exact Z4=0 Z2=',-pop,'A=',pop,'J=',-pop,'mm. J here is the apparent tuning term, not ADE')
print('balanced half direct loss increase, expected 100*(1+sqrt(17)-2*sqrt(5))/18',100*(1+sqrt(17)-2*sqrt(5))/18)
for v in (0.,.25,.5,.75,1.):
    print('proportion',v,'w, 100 eta, Z, excess loss',*(float(x) for x in fit(np.array(v),eps)))
# Re-evaluate every different training share in the resamples via a high-resolution lookup.
grid=np.linspace(0,1,400001)
_,_,tab,loss=fit(grid,eps)
q=np.random.default_rng(113).uniform(size=10000)
g0=fit(q,0.)[2];g1=fit(q,eps)[2]
print('interpolation delta, smoothing delta (10000 independent p; compare to .001)',np.abs(g1-np.interp(q,grid,tab)).max(),np.abs(g0-g1).max())
g=np.random.default_rng(seed)
# one paired scene is a fold, speed, W cell; counts sufficient. No independent sampling by seed/version.
def collect(z):
    counts=z.sum(axis=-1).astype(float)
    shift=(z[:,:,:,1]-z[:,:,:,0]).sum(axis=(1,2))*2./N
    Z=np.zeros((len(z),2));ld=np.zeros_like(Z)
    for a in range(5):
        wa=counts[:,a]/N
        pp,qq=np.flatnonzero(M[a]>0),np.flatnonzero(M[a]<0)
        np1,np2=counts[:,pp[0]],counts[:,pp[1]]
        nm1,nm2=counts[:,qq[0]],counts[:,qq[1]]
        full=(np1+np2)/(np1+np2+nm1+nm2)
        # 2 homogeneous pairs; 4 heterogeneous pairs. Evaluation always half plus, half minus.
        for target,values in ((Z,tab),(ld,loss)):
            target[:,0]+=np.sum(wa*np.interp(full,grid,values),axis=1)
            mix=values[0]+values[-1]
            for p in (np1,np2):
                for m in (nm1,nm2):mix=mix+np.interp(p/(p+m),grid,values)
            target[:,1]+=np.sum(wa*mix,axis=1)/6.
    z4,z2=Z.T
    a=2*z4-z2
    return np.stack([z4+shift,z2+shift,a+shift,z2-z4,ld[:,1]-ld[:,0],-a+.3+shift,shift,shift+.3],axis=1)
res=np.empty((ntrials,8,3))
for t in range(ntrials):
    c=g.multinomial(N,np.full(20,1/20))
    z=np.vstack([c,g.multinomial(N,c/N,B)]).reshape(B+1,5,2,2)
    r=collect(z)
    res[t]=np.column_stack([r[0],np.quantile(r[1:],(.025,.975),axis=0).T])
print('null true sigma=0, nominal above/below reference each 7.5 of 300. reverse variant sigma=+.3.')
print('field mean_point mean_lo mean_hi  #above #below first batch [point,lo,hi] in mm')
for j,label in enumerate(('Z4','Z2','A','J','loss2-loss4','A_reversed_plus_.3','balanced_versions_null','balanced_versions_plus_.3')):
    v=res[:,j,:]
    print(label,*np.round(v.mean(axis=0),7),int((v[:,1]>0).sum()),int((v[:,2]<0).sum()),np.round(v[0],7))
print('max point closure |A+J-Z4|',np.abs(res[:,2,0]+res[:,3,0]-res[:,0,0]).max(),'expected ~0')
print('balanced_versions uses 1/4 per version both in full and within-b halves. Here all fits reduce to w=0, 100 eta=0 on segment 1. This check is specific to this example.')
print('seconds',perf_counter()-t0)
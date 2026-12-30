"""Gate, relative budget, angle and fixed-recipe loss checks. Synthetic only.
All columns use calibration-relative x, u=truth-C in mm. P1 uses u, fixed recipe uses r=u-d.
A row contains all three seeds and 30 frames. E averages over frames, seeds, and eligible scenes.
"""
import numpy as np
import sys
print(sys.version,np.__version__)
def ck(k,x,y,t=2e-12):
    diff=float(np.max(np.abs(np.array(x)-np.array(y))))
    print(k,'observed max discrepancy',diff,'expected <=',t);assert diff<t
norm=lambda x:np.linalg.norm(x,axis=-1)
dot=lambda x,y:np.sum(x*y,axis=-1)
def ratio(x,y):
    return np.divide(x,y,out=np.zeros_like(x,dtype=float),where=y!=0)
def unit(x):
    return ratio(x,norm(x)[...,None])
def xy(cs,r):
    c=np.asarray(cs);return np.asarray(r)[...,None]*np.stack([c,np.sqrt(1-c*c)],axis=-1)
# exact accounting using motion-normalized overlap and two directional cosines
def decomposition(s,t,cs,ct):
    a=s/s.mean(); b=t/t.mean()
    w=np.minimum(a,b)
    P=(a*cs-b*ct).mean()
    on=w*(cs-ct)
    res=(a-w)*cs-(b-w)*ct
    return np.array([P,w.mean(),on.mean()/w.mean() if w.sum() else np.nan,on.mean(),res.mean()])
def hand(title,s,t,cs,ct,expected):
    z=decomposition(*[np.asarray(k,dtype=float) for k in [s,t,cs,ct]])
    print(title,'P, overlap, angle on common mass, weighted angle, rest',z)
    ck(title,z,expected)
hand('different gates only',[1,1,0],[1,0,1],[1,1,-1],[1,1,-1],[1,.5,0,0,1])
hand('same gates same directions',[2,1],[1,2],[1,-1],[1,-1],[2/3,2/3,0,0,2/3])
hand('S points worse at BOTH scenes, total better',[9,1],[1,9],[.8,-.8],[1,-.6],[1.08,.2,-.2,-.04,1.12])
# symmetric 4-case distribution, exact same pre-gate marginal. Thresholds independent by arm.
u0=np.array([10.,0.]);cs=np.array([.8,.8,.2,.2]);ct=np.array([.8,.2,.8,.2])
S=xy(cs,np.ones(4));T=xy(ct,np.ones(4))
score=lambda z:norm(u0)-norm(u0-z)
onS=score(S)>.5; onT=score(T)>.1
print('receiver priors shared, scores',score(S),score(T),'gates',onS,onT)
hand('selection on intersection',onS,onT,cs,ct,[.3,.5,.3,.15,.15])
hand('no gates, common field',np.ones(4),np.ones(4),cs,ct,[0,1,0,0,0])
ck('gates held jointly with same threshold, raw cos',np.mean((cs-ct)[onS & (score(T)>.5)]),0)
# random 3-seed batches with exact hits, inactive controls, common openings, frame zero motion
rng=np.random.default_rng(131401);N=180
F=(N,3,30,2)
u=rng.normal(size=F)*3; u[::7,:,0]=0
s=rng.normal(size=F); t=rng.normal(size=F)
ms=rng.random((N,3,1))>.4;mt=rng.random((N,3,1))>.35
s*=ms[...,None]; t*=mt[...,None]
s[::11,:,0:3]=0;t[::9,:,2:4]=0
as_=rng.integers(0,6,size=(N,3,1))*.4
at=rng.integers(0,6,size=(N,3,1))*.4
ds=rng.normal(size=F);dt=rng.normal(size=F)
Z=rng.random((N,3,1))<.28;ds*=~Z[...,None];dt*=~Z[...,None]
ES=lambda z:z.mean((1,2))
D=lambda w:norm(u-w)
vx=ds+as_[...,None]*s; w=dt+at[...,None]*t
v_cross=ds+as_[...,None]*t; w_cross=dt+at[...,None]*s
ss=D(vx); st=D(v_cross);ts=D(w_cross); tt=D(w)
Sonly=ms & ~mt; Tonly=mt & ~ms
both=ms & mt
r=u-ds; q=as_*np.minimum(norm(s),norm(t))
rs=norm(r-q[...,None]*unit(s)); rt=norm(r-q[...,None]*unit(t))
angle=rt-rs
ck('finite angular contrast',angle,ratio(2*q*norm(r)*dot(unit(r),unit(s)-unit(t)),rs+rt))
ck('single-open contributions to matched direction',angle[~np.broadcast_to(both,q.shape)],0)
# decomposition of signed Ji, no candidate missing in these synthetic fixtures.
terms=[tt-st,(st-ss)*Sonly,(st-ss)*Tonly,((st-rt)+(rs-ss))*both,angle]
ck('five terms, frame-level',sum(terms),tt-ss)
ck('reverse path',tt-ss,(tt-ts)+(ts-ss))
ck('Z equals shortcut',st*Z,norm(u-as_[...,None]*t)*Z)
ck('Z shortcut valid only there',np.max(abs(st[Z.repeat(30,2)]-norm(u-as_[...,None]*t)[Z.repeat(30,2)])),0)
print('illustrative max change omitting direct component on non-Z',abs(st-norm(u-as_[...,None]*t)).max())
def resample(a):
    return a.mean(axis=(1,2))
W=rng.multinomial(N,np.full(N,1/N),size=2000)/N
for name,mask in [('full',1),('Z',Z),('A',~Z)]:
    a=W@np.array([ES(mask*x) for x in terms]).T
    ck('2,000 paired draw accounting, '+name,a.sum(1),W@ES((tt-ss)*mask))
# Exact P1 decomposition for the SAME draw and moving totals; no window-wise ratios
s1,t1=norm(s),norm(t);cs=dot(unit(u),unit(s));ct=dot(unit(u),unit(t))
def averages(w,z):return w@ES(z)
ms_=averages(W,s1); mt_=averages(W,t1)
num=averages(W,s1*cs)/ms_-averages(W,t1*ct)/mt_
err=[];failure=[];joint=[]
for b,row in enumerate(W):
    a=s1/ms_[b];f=t1/mt_[b];m=np.minimum(a,f)
    overlap=averages(row,m)
    da=averages(row,m*(cs-ct));dr=averages(row,(a-m)*cs-(f-m)*ct)
    err.append(abs(num[b]-da-dr))
    failure.append(abs(dr)-2*(1-overlap));joint.append(overlap)
ck('2,000 paired projection identities',max(err),0)
ck('2,000 bounds',max(0,max(failure)),0)
print('overlap extrema for synthetic draws',min(joint),max(joint))
print('RESULT: PASS')
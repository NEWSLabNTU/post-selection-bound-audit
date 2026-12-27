"""Synthetic rerun of both earlier counterexamples. No empirical input, no label access.
Per fold, fit the two speed-specific cheap baselines on all four OTHER folds.
10 blocks ordered fold-major. Same paired bootstrap counts and same 3 replicas as earlier.
Scene output columns and labels are exogenous to fold assignment, no nested fit is needed here.
r5 diagnostic refits whole statistic per draw. Also report freezing each training fit per draw.
For a second control subtract S's horizontal cheap component, fixed ex ante.
"""
import numpy as np, sys, math
from pathlib import Path
rngseed=27122755; rng=np.random.default_rng(rngseed)
N=3250; B=2000; reps=300; h=.1; v=60*h/np.hypot(1,h)
print('Python',sys.version,'numpy',np.__version__,'args',sys.argv)
print('seed N B reps h v',rngseed,N,B,reps,h,v)
def chk(tag,x,y,tol=1e-9):
    print(tag,'observed',x,'expected',y)
    assert np.allclose(x,y,atol=tol,rtol=0)
def fit(pos,n):
    # compress exact sufficient pairs (N,nplus); monotone stationarity in horizontal offset d
    key=n*4096+pos; unique,inverse=np.unique(key,return_inverse=True)
    p=(unique%4096)/(unique//4096)
    d=np.zeros_like(p);left=d-1;right=d+1
    for _ in range(56):
        d=(left+right)/2
        sc=p*(1-d)/np.hypot(1-d,h)-(1-p)*(1+d)/np.hypot(1+d,h)
        left=np.where(sc>=0,d,left);right=np.where(sc<=0,d,right)
    return d[inverse.reshape(key.shape)]
def other(z):return z.sum(axis=2,keepdims=True)-z
def agg(m):return m.sum(axis=(2,3))/N
def terms(d):
    im=1/np.hypot(1+d,h);ip=1/np.hypot(1-d,h)
    horizontal=40*(pos*(1-d)*ip-neg*(1+d)*im)
    vertical=20*h*(pos*ip+neg*im)-v/3*n
    var=20*h*(d*(pos*ip-neg*im)+.3*(dw0*im+dw1*ip))
    return horizontal,vertical,var
def loss(d):return 100*(neg*np.hypot(1+d,h)+pos*np.hypot(1-d,h))/3
def score(d):
    # Direct per-type formula independent of the split in terms()
    A=0.;V=0.
    for k,(t,w) in enumerate([(-1,-1),(-1,1),(1,-1),(1,1)]):
        q=np.hypot(t-d,h);count=z[...,k]
        A+=count*(40*(t-d)+20*h)/q-count*v/3
        V+=count*20*((2-h*t)*(t-d)+h*(1+.3*w))/q
    return agg(A),agg(V)
def summarize(label,x):
    a=x[:,0]; l,r=np.quantile(x[:,1:],[.025,.975],axis=1)
    f=2*a-r; win=(l>0)&(f>0)
    print(label,'mean median p025 p975',*(round(y,8) for y in [a.mean(),*np.quantile(a,[.5,.025,.975])]),
          '#point+,percentile+,reflected+,double+,double-',int(sum(a>0)),int(sum(l>0)),int(sum(f>0)),int(sum(win)),int(sum((r<0)&(2*a-l<0))))
    return int(sum(win))
M={};err=0;maxmom=0;debt=[]
for b in range(0,reps,10):
    z=np.empty((10,B+1,5,2,4),dtype=np.int32)
    for a in z:
        first=rng.multinomial(N,np.ones(40)/40)
        a[0]=first.reshape(5,2,4);a[1:]=rng.multinomial(N,first/N,B).reshape(B,5,2,4)
    n=z.sum(axis=-1,dtype=np.int32)
    neg=z[...,0]+z[...,1];pos=z[...,2]+z[...,3];dw0=z[...,1]-z[...,0];dw1=z[...,3]-z[...,2]
    if not b:
        chk('whole batch size',np.unique(agg(n)),[1.])
        chk('nonempty and sizes below key radix',int(n.min()>0 and other(n).max()<4096),1)
        chk('test fold held out',int(np.array_equal(other(pos)[:,:,3],pos[:,:,[0,1,2,4],:].sum(axis=2))),1)
    ds=fit(pos,n);dc=fit(other(pos),other(n));d0=np.zeros_like(n,dtype=float)
    db=agg(loss(dc)-loss(ds));debt.append(db[:,0])
    for tag,d in [('same',ds),('CF',dc),('CFfixed',dc[:,:1]),('known',d0)]:
        x,y,w=terms(d);vc=agg(x+y);vv=agg(x+w)
        if tag=='same':maxmom=max(maxmom,abs(agg(x)).max())
        if not b or tag=='CF':
            ac,av=score(d);err=max(err,np.max(abs(ac-vc)),np.max(abs(av-vv)))
        for key,ar in [('constant',vc),('variable',vv),('span',agg(x)),('constant-0.6X',agg(y)),('variable-0.6X',agg(w))]:
            M.setdefault((tag,key),[]).append(ar)
    # Conditional expectation over an entirely new balanced test population per training fit.
    d=dc[:,:1]; rp=np.hypot(1-d,h);rm=np.hypot(1+d,h)
    even=10*h*(1/rp+1/rm)-v/3
    odd=20*((1-d)/rp-(1+d)/rm)
    vv=10*h*d*(1/rp-1/rm)
    stat=np.stack([even,odd,even+odd,vv,vv+odd],axis=-1)
    M.setdefault('cond',[]).append(stat)
chk('per-type direct vs split max discrepancy',err,0.)
chk('same-sample max absolute projection of 0.6 X1',maxmom,0.)
print('conditional over new balanced data: mean even, odd, raw const, variable residual, variable raw',np.concatenate(M.pop('cond')).mean(axis=(0,1,2,3)))
debt=np.concatenate(debt);print('CF cheap loss minus empirical re-fit minimum across batches mean,median,min,max',debt.mean(),np.median(debt),debt.min(),debt.max())
M={key:np.concatenate(ar) for key,ar in M.items()}
for key in ['constant','variable','span','constant-0.6X','variable-0.6X']:
    for tag in ['same','CF','CFfixed','known']:
        if key=='span' and tag=='same':continue
        if tag=='known' and key.endswith('-0.6X'):continue
        x=M[tag,key]
        wins=summarize(tag+' '+key,x)
        if tag=='same' and key in ('constant','variable'):
            expected=265 if key=='constant' else 262
            chk('old count '+key,wins,expected)
        if key in ('constant','variable') and tag in ('same','CF'):
            summarize(tag+' '+key+' NEGATIVE(-.5)',x-.5)
        if key in ('constant','variable') and tag=='CF':
            summarize(tag+' '+key+' POSITIVE(+1.5)',x+1.5)
print('All synthetic. Raw CF and horizontal-residualized CF are different estimands.')
print('RESULT: PASS')
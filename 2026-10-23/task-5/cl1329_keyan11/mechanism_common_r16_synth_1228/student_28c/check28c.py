"""28C only. Direct analytical guards, independent references and one-field negatives."""
import numpy as np
import student28c as m
from sample28c import N,COUNT,ID,SEEDS,DRAW,sha,build,rng
from itertools import combinations
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise SystemExit(1)
def near(x,y):
    return bool(np.allclose(x,y,atol=1.e-8,rtol=0.,equal_nan=False))
def check(k,fn,good,bad):
    ck(k+' match',bool(fn(good)),True)
    ck(k+' single-error match',bool(fn(bad)),False)
def fixture(d):
    ck('P1 ID',str(d['identifier']),ID)
    ck('P1 scene list',np.array_equal(d['scenes'],np.arange(4000)),True)
    ck('P1 split order',np.array_equal(np.sort(d['pair']),np.arange(2000)),True)
    ck('P1 draw bytes',sha(d['draws']),sha(rng(DRAW).integers(0,4000,(2000,4000),dtype=np.int32)))
    def pairs(f):
        return (np.array_equal(f[::2],f[1::2]) and
            np.array_equal(np.bincount(10*f+d['speed'],minlength=50),np.full(50,80)) and
            np.array_equal(d['speed'][::2],d['speed'][1::2]))
    other=d['fold'].copy(); other[0]=(other[0]+1)%5
    check('P1 pair folds',pairs,d['fold'],other)
    for k in range(len(SEEDS)):
        x,s,u=build(d,'binary',k)
        y,t,v=build(d,'continuous',k)
        z,b,c=build(d,'positive_scale',k)
        ck('P2 shape',x.shape,(4000,90))
        ck('P2 equal partners',np.array_equal(x[1::2,1:],x[::2,1:]),True)
        ck('P2 signs',np.array_equal(x[:,0],np.tile([-1.,1.],2000)),True)
        expected=np.zeros((4000,30,2));expected[1::2,::2]=[3,4];expected[1::2,1::2]=[-4,3]
        ck('P2 fixed teacher',np.array_equal(s,expected),True)
        off=u.copy();off[0,0,0]=1.
        check('P2 zero off',lambda p:np.array_equal(p,expected),u,off)
        ck('P3 continuous',np.array_equal(x[:,1:],y[:,1:]) and
           np.array_equal(y[:,0]>0,x[:,0]>0) and np.unique(y[:,0]).size>2 and
           np.array_equal(t,s) and np.array_equal(v,u),True)
        factor=1.+.75*x[:,1]
        ck('P3 length inputs',np.array_equal(z,x) and np.min(factor)>0. and np.array_equal(c,b),True)
        flip=b.copy();flip[1,0,0]*=-1.
        check('P3 scale direction',lambda p:near(p,s*factor[:,None,None]),b,flip)
def internal():
    r=rng(280721309)
    fold=np.repeat(np.arange(5),8)
    x=r.normal(size=(40,4)); x[:,3]=2.
    y=r.normal(size=(40,30,2))
    om,phase=m.bank(4)
    ck('P4 omega',om.shape,(4,1200))
    r2=rng(280721243)
    ck('P4 Gaussian',sha(om),sha(r2.standard_normal((4,1200))))
    ck('P4 uniform',sha(phase),sha(r2.uniform(0,2*np.pi,1200)))
    state=m.stats(x)
    t=(x-x.mean(0))/np.array([*x[:,:3].std(0),1.])
    med=np.median([np.linalg.norm(a-b) for a,b in combinations(t,2)])
    ck('P4 distance',near(state[2],med),True)
    h=m.phi(m.project(x,state,om),phase,1.)
    literal=np.sqrt(2./1200)*np.cos(t@om/med+phase)
    check('P4 pure cosine',lambda a:a.shape==(40,1200) and near(a,literal),h,np.column_stack((h,x[:,0])))
    pred,st=m.refit(x,y.reshape(40,60),x,(om,phase),1.,10.)
    hh=literal-literal.mean(0)
    yy=y.reshape(40,60)
    dual=hh@hh.T
    ref=dual@np.linalg.solve(dual+10.*np.eye(40),yy-yy.mean(0))+yy.mean(0)
    bad=pred.copy();bad[1,1]+=.01
    check('P5 dual ridge two-dimensional 60 targets',lambda a:near(a,ref),pred,bad)
    ck('P5 intercept',near(pred.mean(0),yy.mean(0)),True)
    for a in range(5):
        for f in range(5):
            keep=[i for i in range(5) if i!=a and i!=f]
            ck('P6 split %d/%d'%(a,f),m.split(a,f),(tuple(keep[1:]),keep[0],tuple(keep)))
    i,b,k=m.split(0,1)
    check('P6 exclude f',lambda j:j==(2,3,4),k,k+(1,))
    p,l=m.student(x,y,fold,0,1,(om,phase))
    alt=y.copy();alt[fold==1]=100.
    q,o=m.student(x,alt,fold,0,1,(om,phase))
    ck('P6 f teacher perturbation',sha(q),sha(p))
    # For f the external a feature and its teacher can change, but not fit/validation.
    xx=x.copy();xx[fold==0]=-333.;alt=y.copy();alt[fold==0]=23.
    tmp,oo=m.student(xx,alt,fold,0,1,(om,phase))
    ck('P6 a exclusion',sha(tmp),sha(p))
    ck('P6 inner-only mean',l['inner_center'],sha(x[fold>=3].mean(0)))
    ck('P6 refit mean',l['refit_center'],sha(x[fold>=2].mean(0)))
    ck('P6 inner-only distance',near(l['inner_med'],m.stats(x[fold>=3])[2]),True)
    ck('P6 refit distance',near(l['refit_med'],m.stats(x[fold>=2])[2]),True)
    # Independently enumerate 15 losses, small n dual Gram and held-out rows.
    ix=fold>=3; val=fold==2
    rmu=x[ix].mean(0); rs=np.r_[x[ix,:3].std(0),1.]
    v=(x-rmu)/rs
    med=np.median([np.linalg.norm(a-b) for a,b in combinations(v[ix],2)])
    losses=[]
    for c in (.5,1.,2.):
        h=np.cos(v@om/(c*med)+phase)*np.sqrt(2./1200)
        h=h-h[ix].mean(0)
        gram=h[ix]@h[ix].T
        for al in (.1,10.,1000.,100000.,10000000.):
            base=yy[ix].mean(0)
            out=h[val]@h[ix].T@np.linalg.solve(gram+al*np.eye(ix.sum()),yy[ix]-base)+base
            losses.append((np.mean((out-yy[val])**2),c,al))
    bad=np.array(l['losses']); bad[0,0]+=1.
    check('P7 validation loss',lambda grid:near(grid,losses),l['losses'],bad)
    ck('P7 winner',(l['band'],l['ridge']),min(losses,key=lambda a:(a[0],a[1],-a[2]))[1:])
    # New non-collinear control. Disjoint perpendicular axes, nonzero orthogonal residual.
    d=np.zeros((6,30,2));d[:,::2,0]=1.;d[:,1::2,1]=1.
    tiers=np.array([0,1,2,3,6,9])
    u=np.array([2.,2.,2.,5.,5.,5.])[:,None,None]*d+d[:,:,::-1]
    w=m.weights(u,d,tiers)
    check('P8 2D norm two weights',lambda a:near(a,[2.,5.]),w,np.array([w[0],w[0]]))
    ck('P8 orthogonal residual err',near(m.error(u,m.put(w,d,tiers)),np.ones(6)),True)
    ck('P8 tiny joint gain inheritance',m.weights(1.e-7*d,d,tiers).tolist(),[0.,0.])
    # Distinct collinear examples. Even count gives a flat minimum [2,7].
    axis=np.zeros((4,30,2));axis[:,:,1]=1.
    axu=axis*np.array([-3.,2.,7.,8.])[:,None,None]
    check('P9 axial nearest tie',lambda a:near(a,2.),m.optimum(axu,axis),7.)
    ck('P9 nonnegative',m.optimum(-axis,axis),0.)
    ck('P9 stationary',m.optimum(axis,0.*axis),0.)
    ck('P10 unrounded boundary',m.decision(10.,9.),'PASS')
    ck('P10 below',m.decision(10.,np.nextafter(9.,0.)),'FAIL')
    ck('P10 no recovery denominator',m.decision(0.,9.),'UNDECIDED')
    check('P10 verdict',lambda a:a=='UNDECIDED',m.decision(-1.,9.),'PASS')
    # An off window still receives the student's displacement; F uses V weight.
    v=m.put(np.array([2.,4.]),axis,np.array([0,1,2,7]))
    gated=v.copy();gated[0]=0.
    check('P11 ungated F',lambda a:np.array_equal(a[:,0,1],[2.,2.,2.,4.]),v,gated)
    vals=np.array([[1.,1.,1.],[2.,2.,5.],[6.,6.,6.]])
    j=np.array([1,1,2])
    check('P12 common indices',lambda a:near(vals[a].mean(1).mean(),4.),j,np.array([0,1,2]))
def traces(rows,fold,x,s):
    ck('P6 records',sorted((l['a'],l['f']) for l in rows),[(i,j) for i in range(5) for j in range(5)])
    ok=0
    for l in rows:
        a=l['a'];f=l['f']
        keep=[k for k in range(5) if k not in (a,f)]
        inner=np.isin(fold,keep[1:]);full=np.isin(fold,keep)
        def hashes(mask):
            arr=x[mask]
            sd=arr.std(0);sd[np.ptp(arr,axis=0)==0]=1.
            return sha(arr.mean(0)),sha(sd)
        z=l['losses']
        ok+=int(l['valid']==keep[0] and l['inner']==keep[1:] and l['refit']==keep and
               (l['inner_center'],l['inner_scale'])==hashes(inner) and
               (l['refit_center'],l['refit_scale'])==hashes(full) and
               l['fit_y']==sha(s[full]) and l['fit_x']==sha(x[full]) and
               [(a,b) for _,a,b in z]==[(a,b) for a in (.5,1.,2.) for b in (.1,10.,1e3,1e5,1e7)] and
               (l['band'],l['ridge'])==min(z,key=lambda p:(p[0],p[1],-p[2]))[1:])
    ck('P6/P7 nested moments and selections',ok,25)

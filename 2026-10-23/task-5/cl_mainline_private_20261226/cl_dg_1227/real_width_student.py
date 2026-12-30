
"""Made-up data only. Same student recipe as registered (1,200 cosine features, inner held-out fold, S ridge grid),
run with (a) 3 live columns out of 90 and (b) every column live, speed drawn from the published WOMD decile cuts."""
import numpy as np,sys,time
Q=1200; BAND=(.5,1.,2.); RID=(.1,10.,1e3,1e5,1e7)
CUT=[0,.0004,.0008,.0024,.70,2.23,4.25,6.27,9.38,13.39,25.]      # NDPNet cuts, middle of five folds; ends are mine
def make(n,seed,live,nf0,atom=True):
    r=np.random.default_rng(seed); m=n//2
    fold=np.repeat(r.permutation(m)%5,2); sw=np.tile([-1.,1.],m)
    u=r.random(m)
    v=np.interp(u,np.linspace(0,1,11),CUT) if atom else 5+3*r.standard_normal(m)
    tier=np.minimum((u*10).astype(int),9)
    z=r.uniform(-1,1,m)
    cols=[z]
    if live:
        e=r.standard_normal((m,40)); k=1+.1*e[:,0]; lat=.05*v*e[:,1]
        cols+=[v,v*(1+.02*e[:,2]),v*(1+.02*e[:,3])]
        cols+=[v*t*k*(1+.02*t*e[:,4]) for t in (1,2,3)]+[lat*t*t for t in (1,2,3)]
        cols+=[.3*v*np.abs(e[:,5]),.1*v*np.abs(e[:,6])]
        p=np.exp(1.2*r.standard_normal((m,6))); p/=p.sum(1,keepdims=True); s=np.sort(p,1)
        cols+=list(p.T)+[s[:,-1]-s[:,-2]]
        cols+=[np.exp(.7*e[:,7])*.2,np.exp(1.*e[:,8])*.3]
        mix=r.standard_normal((40,40))
        g=(e[:,9:29]@mix[:20,:20])/np.sqrt(20)
        while len(cols)<nf0-1: cols.append(g[:,len(cols)%20])
    F=np.column_stack(cols)
    if not live: F=np.column_stack([F,np.zeros((m,nf0-1-F.shape[1]))])
    T=np.arange(1,31)/30.
    if live:
        S=(F-F.mean(0))/np.where(F.std(0)>0,F.std(0),1)
        a=r.standard_normal((F.shape[1],4))/np.sqrt(F.shape[1])
        c=S@a
        px=c[:,[0]]*T+c[:,[1]]*T**2; py=c[:,[2]]*T+c[:,[3]]*T**2
        ps=np.stack([px,py],2)
    else: ps=np.broadcast_to(np.array([[3.,4.],[-4.,3.]]*15)[None],(m,30,2)).copy()
    d=np.array([[3.,4.],[-4.,3.]]*15)/5.
    return dict(F=np.repeat(F,2,0),ps=np.repeat(ps,2,0),z=np.repeat(z,2),v=np.repeat(v,2),tier=np.repeat(tier,2),
                fold=fold,sw=sw,d=d,g=sw*np.repeat(1-r.random(m),2),pair=np.repeat(np.arange(m),2))
def world(D,w):
    n=len(D['sw']); sw=D['sw']; col=sw
    if w=='binary': t=(sw>0)[:,None,None]*D['d']
    if w=='continuous': col=D['g']; t=(D['g']>0)[:,None,None]*D['d']
    if w=='scale': t=((sw>0)*(1+.75*D['z']))[:,None,None]*D['d']
    if w=='speed': col=0*sw; t=(D['v']>=.5)[:,None,None]*D['d']
    if w=='scorer':
        col=0*sw; q=np.hypot(D['ps'][...,0],D['ps'][...,1]).mean(1); t=(q>np.median(q))[:,None,None]*D['ps']
    X=np.column_stack([col,D['F'],D['ps'].reshape(n,60),D['tier']])
    return X,t
def stat(X):
    mu=X.mean(0); sd=X.std(0); sd=np.where(np.ptp(X,axis=0)==0,1.,sd); Z=(X-mu)/sd
    r=(Z*Z).sum(1); D2=np.maximum(r[:,None]+r[None]-2*Z@Z.T,0); i=np.triu_indices(len(Z),1)
    return mu,sd,float(np.median(np.sqrt(D2[i])))
def proj(X,s,W): return ((X-s[0])/s[1])@W/s[2]
def fitpred(Xt,Yt,Xv,Yv,Xa,Ya,Xo,W,ph,raw):
    def ph_(P,c,X,s):
        H=np.cos(P/c+ph)*np.sqrt(2/Q)
        return np.column_stack([H,(X-s[0])/s[1]/np.sqrt(X.shape[1])]) if raw else H
    s=stat(Xt); A,B=proj(Xt,s,W),proj(Xv,s,W); my=Yt.mean(0); best=None
    for c in BAND:
        H=ph_(A,c,Xt,s); mh=H.mean(0); H=H-mh; ev,U=np.linalg.eigh(H.T@H); R=U.T@(H.T@(Yt-my)); V=(ph_(B,c,Xv,s)-mh)@U
        for a in RID:
            l=np.mean((V@(R/(ev[:,None]+a))+my-Yv)**2)
            if best is None or l<best[0]: best=(l,c,a)
    _,c,a=best; s=stat(Xa); H=ph_(proj(Xa,s,W),c,Xa,s); mh=H.mean(0); H=H-mh; my=Ya.mean(0); G=H.T@H; G.flat[::len(G)+1]+=a
    b=np.linalg.solve(G,H.T@(Ya-my))
    return (ph_(proj(Xo,s,W),c,Xo,s)-mh)@b+my,(c,a)
def err(u,p): return np.hypot(*(u-p).transpose(2,0,1)).mean(1)
def opt(u,p):
    lo,hi=0.,4.
    f=lambda w: np.sum(err(u,w*p))
    g=(np.sqrt(5)-1)/2; a,b=lo,hi; c,d=b-g*(b-a),a+g*(b-a); fc,fd=f(c),f(d)
    for _ in range(45):
        if fc<=fd: b,d,fd=d,c,fc; c=b-g*(b-a); fc=f(c)
        else: a,c,fc=c,d,fd; d=a+g*(b-a); fd=f(d)
    w=(a+b)/2
    return w if f(w)<f(0.) else 0.
def run(D,w,seed,raw=False):
    X,t=world(D,w); n=len(X); Y=t.reshape(n,60); fold=D['fold']; low=D['tier']<3
    r=np.random.default_rng(seed); W=r.standard_normal((X.shape[1],Q)); ph=r.uniform(0,2*np.pi,Q)
    P={}
    for a in range(5):
        for f in range(a,5):
            al=[i for i in range(5) if i not in (a,f)]; k=np.isin(fold,al); i=np.isin(fold,al[1:]); j=fold==al[0]; o=~k
            q,par=fitpred(X[i],Y[i],X[j],Y[j],X[k],Y[k],X[o],W,ph,raw); Z=np.full((n,60),np.nan); Z[o]=q; P[a,f]=Z
    U=np.zeros(n); own=np.zeros((n,30,2)); wt=[]
    for a in range(5):
        S=np.zeros((n,60))
        for f in range(5): S[fold==f]=P[min(a,f),max(a,f)][fold==f]
        S=S.reshape(n,30,2); own[fold==a]=S[fold==a]
        for grp in (low,~low):
            tr=grp&(fold!=a); te=grp&(fold==a); ww=opt(t[tr],S[tr]); wt.append(ww); U[te]=err(t[te],ww*S[te])
    B=err(t,0*t)
    g=[1-U[m].sum()/B[m].sum() if B[m].sum()>0 else float('nan') for m in (np.ones(n,bool),low,~low)]
    im=1-((own-t)**2).sum()/(t**2).sum()
    return g[0],g[1],g[2],im,par

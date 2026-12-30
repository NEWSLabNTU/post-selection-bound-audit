
import numpy as np, sys, json, os
LAM=(0.3,0.7,1.0,1.5); ALP=(1.,100.)
def world(name,n,rng,F=6,m=12):
    v=rng.uniform(0,1,n); X=np.c_[np.ones(n),v,rng.normal(size=(n,4))]
    B=rng.normal(size=(6,F,2))*.35; B[1]*=.5
    sig=np.einsum('nk,kfd->nfd',X,B)
    e=rng.normal(size=(n,F,2))
    if name=='同律圆': pass
    elif name=='同律帧不齐': e*=np.array([.15,.15,.15,2.,2.,2.])[None,:,None]*.9
    elif name=='同律纵横不等': e[...,0]*=1.4; e[...,1]*=.14
    elif name=='大小随速度': e*=(0.1+1.9*v)[:,None,None]
    elif name=='方向随速度':
        hi=v>.5; a=np.where(hi[:,None],[[1.4,.14]],[[.14,1.4]]); e*=a[:,None,:]
    elif name=='帧不齐随速度':
        a=np.where((v>.5)[:,None],[.15,.15,.15,2.,2.,2.],[2.,2.,2.,.15,.15,.15]); e*=a[:,:,None]*.9
    elif name=='中心随速度':
        e*=.3; e[...,0]+=1.2*np.where((v<1/3)|(v>2/3),1.,-1.)[:,None]
    elif name=='偏斜随速度':
        g=(rng.exponential(size=(n,F))-1)*1.5
        e=.2*e; e[...,0]+=g*np.where(v>.5,1,-1)[:,None]
    u=sig+e
    # 菜单：每个替换是整条位移，方向朝信号附近再加散布，长度各异
    D=sig[:,None]*rng.uniform(0,1.2,(n,m,1,1))+rng.normal(size=(n,m,F,2))*rng.uniform(.2,1.1,(n,m,1,1))
    return v,X,u,D
def ridge(X,u,al):
    Y=u.reshape(len(u),-1); P=al*np.eye(X.shape[1]); P[0,0]=1e-9
    return np.linalg.solve(X.T@X+P,X.T@Y)
def pred(X,W,sh): return (X@W).reshape(sh)
def Lm(d): return np.sqrt((d**2).sum(-1)).mean(-1)
def gmed(T,it=80):
    m=np.median(T,axis=1)
    for _ in range(it):
        r=np.maximum(np.sqrt(((T-m[:,None])**2).sum(-1)),1e-9); w=1/r
        m=(T*w[...,None]).sum(1)/w.sum(1)[...,None]
    return m
def scores(p,E,D,bs=250):
    """p (n,F,2), E (n,J,F,2) or (1,J,F,2), D (n,m,F,2) -> J(0)-J(d) (n,m)"""
    out=np.empty(D.shape[:2])
    for s in range(0,len(p),bs):
        sl=slice(s,s+bs); T=p[sl][:,None]+(E[sl] if len(E)>1 else E)
        b=Lm(T).mean(1)
        for k in range(D.shape[1]): out[sl,k]=b-Lm(T-D[sl][:,None,k]).mean(1)
    return out
def near(vt,vd,J):
    o=np.argsort(vd,kind='stable'); vs=vd[o]; pos=np.searchsorted(vs,vt)
    out=np.empty((len(vt),J),int)
    for i,(a,x) in enumerate(zip(pos,vt)):
        lo,hi=max(0,a-J),min(len(vs),a+J); c=np.arange(lo,hi); d=np.abs(vs[lo:hi]-x)
        out[i]=o[c[np.argsort(d,kind='stable')[:J]]]
    return out
def donors_err(X,u,fold,pool_folds,al):
    idx=np.where(np.isin(fold,pool_folds))[0]; ps=np.empty((len(idx),)+u.shape[1:])
    for f in pool_folds:
        tr=np.isin(fold,[g for g in pool_folds if g!=f]); te=fold[idx]==f
        ps[te]=pred(X[idx][te],ridge(X[tr],u[tr],al),(te.sum(),)+u.shape[1:])
    return idx,ps

def loc_center(vd,eps,J,ts=300):
    nb=near(vd,vd,J); out=np.empty((len(vd),)+eps.shape[1:])
    for s in range(0,len(vd),ts): out[s:s+ts]=gmed(eps[nb[s:s+ts]],40)
    return out
def outer(p,eps,vt,vd,D,ka,J):
    """五条动作与三种分数；返回每窗动作下标与 选择臂/全池 的过门前分数"""
    r=np.arange(len(p))
    if ka==0:
        sc=Lm(p)[:,None]-Lm(p[:,None]-D); k=sc.argmax(1); return {q:k for q in 'QMPNO'},sc.max(1),sc.max(1),p,p
    C=eps[near(vt,vd,J)]; m=p+gmed(C); sq=scores(p,C,D); med=gmed(eps[None])[0]
    en=eps-loc_center(vd,eps,J); en=en-gmed(en[None])[0]
    sp=scores(p,eps[None],D,60)
    return {'Q':sq.argmax(1),'M':(-Lm(m[:,None]-D)).argmax(1),'P':sp.argmax(1),
            'N':scores(m,en[None],D,60).argmax(1),'O':scores(m,(eps-med)[None],D,60).argmax(1)},sq.max(1),sp.max(1),m,p+med
def summarize(res,n):
    A=res['A'];B=res['AP']; g=res; f=lambda d:(float(d.mean()),float(d.mean()/(d.std()/n**.5+1e-15)))
    o={'打分新':f(A*(g['N']-g['M'])),'形状新':f(A*(g['Q']-g['N'])),'中心新':f(A*(g['N']-g['P'])),
       '打分旧':f(A*(g['O']-g['M'])),'形状旧':f(A*(g['Q']-g['O'])),'中心旧':f(A*(g['O']-g['P'])),
       '同窗总':f(A*(g['Q']-g['P'])),'出手差':f((A-B)*g['P']),'各自出手':f(A*g['Q']-B*g['P']),
       '修正换中心':f(A*(g['Lm0']-g['Lm'])),'上限新':f(A*g['bN']),'上限旧':f(A*g['bO']),'出手':f(A),'出手池':f(B),'W':f(A*g['Q'])}
    return o
def run(name,seed,n=1500,J=201,tune=True):
    rng=np.random.default_rng([41229201,seed]); v,X,u,D=world(name,n,rng); fold=rng.permutation(n)%5
    L0=Lm(u); G=L0[:,None]-Lm(u[:,None]-D)
    res={k:np.zeros(n) for k in ('Q','M','P','N','O','A','AP','Lm','Lm0','bN','bO')}
    for a in range(5):
        if tune:
            cand={}
            for al in ALP:
                for lam in LAM:
                    S=np.full(n,np.nan); T=np.full(n,np.nan)
                    for b in range(5):
                        if b==a: continue
                        pool=[f for f in range(5) if f not in (a,b)]; te=np.where(fold==b)[0]
                        tr=np.isin(fold,pool); p=lam*pred(X[te],ridge(X[tr],u[tr],al),(len(te),)+u.shape[1:])
                        idx,ps=donors_err(X,u,fold,pool,al); eps=u[idx]-lam*ps
                        sc=scores(p,eps[near(v[te],v[idx],J)[:,::3]],D[te])
                        k=sc.argmax(1); S[te]=sc[np.arange(len(te)),k]; T[te]=G[te,k]
                    ok=~np.isnan(S); s,t=S[ok],T[ok]
                    for th in [np.inf,0.]+list(np.quantile(s,np.linspace(0,.9,10))): cand[(al,lam,th)]=np.where(s>th,t,0).mean()
            al,lam,th=max(cand,key=lambda q:cand[q])
        else: al,lam,th=1.,1.,0.
        te=np.where(fold==a)[0]; pool=[f for f in range(5) if f!=a]; tr=fold!=a; r=np.arange(len(te))
        p=lam*pred(X[te],ridge(X[tr],u[tr],al),(len(te),)+u.shape[1:])
        idx,ps=donors_err(X,u,fold,pool,al); eps=u[idx]-lam*ps
        ac,sq,sp,m,m0=outer(p,eps,v[te],v[idx],D[te],1,J)
        for q,k in ac.items(): res[q][te]=G[te,k]
        res['A'][te]=sq>th; res['AP'][te]=sp>th; res['Lm'][te]=Lm(u[te]-m); res['Lm0'][te]=Lm(u[te]-m0)
        for q in 'NO': res['b'+q][te]=Lm(D[te][r,ac['Q']]-D[te][r,ac[q]])
    return summarize(res,n)
if __name__=='__main__':
    w,nw,R,tune,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
    names=sys.argv[6].split(',')
    with open(out+'%d.jsonl'%w,'w') as f:
        for i,(s,nm) in enumerate([(s,nm) for s in range(R) for nm in names]):
            if i%nw==w: f.write(json.dumps([nm,s,run(nm,s,tune=bool(tune))],ensure_ascii=False)+'\n'); f.flush()

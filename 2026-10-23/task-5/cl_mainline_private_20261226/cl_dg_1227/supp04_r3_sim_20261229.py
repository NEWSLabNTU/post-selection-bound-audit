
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
def run(name,seed,n=1500,J=201):
    rng=np.random.default_rng([41229201,seed]); v,X,u,D=world(name,n,rng); fold=rng.permutation(n)%5
    L0=Lm(u); G=L0[:,None]-Lm(u[:,None]-D)      # 真实增益
    RES=[{k:np.zeros(n) for k in ('Q','c','cf','m','o','of','A','bound','dis')} for _ in range(2)]; KAP=[[],[]]
    for a in range(5):
        cand={}   # 内折
        for al in ALP:
            for lam in LAM:
                for ka in (0,1):
                    S=np.full(n,np.nan); T=np.full(n,np.nan)
                    for b in range(5):
                        if b==a: continue
                        pool=[f for f in range(5) if f not in (a,b)]; te=np.where(fold==b)[0]
                        tr=np.isin(fold,pool); p=lam*pred(X[te],ridge(X[tr],u[tr],al),(len(te),)+u.shape[1:])
                        if ka==0: sc=Lm(p)[:,None]-Lm(p[:,None]-D[te])
                        else:
                            idx,ps=donors_err(X,u,fold,pool,al); eps=u[idx]-lam*ps
                            nb=near(v[te],v[idx],J); 
                            # 调参时抽 67 份省时
                            sc=scores(p,eps[nb[:,::3]],D[te])
                        k=sc.argmax(1); S[te]=sc[np.arange(len(te)),k]; T[te]=G[te,k]
                    ok=~np.isnan(S); s,t=S[ok],T[ok]
                    for th in [np.inf,0.]+list(np.quantile(s,np.linspace(0,.9,10))):
                        cand[(al,lam,ka,th)]=(np.where(s>th,t,0).mean(),-ka)
        for mode in (0,1):
            res=RES[mode]; kap=KAP[mode]
            al,lam,ka,th=max((q for q in cand if mode==0 or q[2]==1),key=lambda q:cand[q]); kap.append(ka)
            te=np.where(fold==a)[0]; pool=[f for f in range(5) if f!=a]; tr=fold!=a; r=np.arange(len(te))
            p=lam*pred(X[te],ridge(X[tr],u[tr],al),(len(te),)+u.shape[1:])
            idx,ps=donors_err(X,u,fold,pool,al); eps=u[idx]-lam*ps
            if ka==0:
                sc=Lm(p)[:,None]-Lm(p[:,None]-D[te]); acts={q:sc.argmax(1) for q in ('Q','c','cf','m','o','of')}; sq=sc.max(1)
            else:
                nb=near(v[te],v[idx],J); C=eps[nb]; mu=gmed(C); m=p+mu
                sc=scores(p,C,D[te]); acts={'Q':sc.argmax(1)}; sq=sc.max(1)
                o=np.argsort(v[idx],kind='stable'); sys_=o[((np.arange(J)+.5)*len(idx)/J).astype(int)]
                Es=eps[sys_]; ms=gmed(Es[None])[0]; Ef=eps; mf=gmed(Ef[None])[0]
                acts['c']=scores(m,(Es-ms)[None],D[te]).argmax(1)
                acts['cf']=scores(m,(Ef-mf)[None],D[te],60).argmax(1)
                acts['o']=scores(p,Es[None],D[te]).argmax(1)
                acts['of']=scores(p,Ef[None],D[te],60).argmax(1)
                acts['m']=(-Lm(m[:,None]-D[te])).argmax(1)
            for q,k in acts.items(): res[q][te]=G[te,k]
            res['A'][te]=sq>th
            res['bound'][te]=Lm(D[te][r,acts['Q']]-D[te][r,acts['c']]); res['dis'][te]=acts['Q']!=acts['c']
    def fin(res,kap):
      A=res['A']; out={}
      for tag,w in (('Z',A),('U',np.ones(n))):
          out[tag]=(w*(res['Q']-res['m'])).mean(); out[tag+'分']=(w*(res['c']-res['m'])).mean(); out[tag+'速']=(w*(res['Q']-res['c'])).mean()
          out[tag+'速全']=(w*(res['Q']-res['cf'])).mean(); out[tag+'心']=(w*(res['c']-res['o'])).mean(); out[tag+'分全']=(w*(res['cf']-res['m'])).mean(); out[tag+'心全']=(w*(res['cf']-res['of'])).mean(); out[tag+'速总']=(w*(res['Q']-res['of'])).mean()
          d=w*(res['Q']-res['c']); out[tag+'速t']=d.mean()/(d.std()/n**.5+1e-15)
          d=w*(res['c']-res['m']); out[tag+'分t']=d.mean()/(d.std()/n**.5+1e-15)
      out['出手']=A.mean(); out['k']=float(np.mean(kap)); out['换人']=(A*res['dis']).mean(); out['上限']=(A*res['bound']).mean(); out['W']=(A*res['Q']).mean()
      return {k:float(x) for k,x in out.items()}
    return fin(RES[0],KAP[0]),fin(RES[1],KAP[1])
NAMES=['同律圆','同律帧不齐','同律纵横不等','大小随速度','方向随速度','偏斜随速度','帧不齐随速度']
if __name__=='__main__':
    w=int(sys.argv[1]); nw=int(sys.argv[2]); R=int(sys.argv[3])
    jobs=[(nm,s) for s in range(R) for nm in NAMES]
    with open('/tmp/s4/x%d.jsonl'%w,'w') as f:
        for i,(nm,s) in enumerate(jobs):
            if i%nw==w: f.write(json.dumps([nm,s,*run(nm,s)],ensure_ascii=False)+'\n'); f.flush()

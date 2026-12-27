"""Separate W4/W2 fit, no score_ext calls. Shared design, registered grid constants and NumPy."""
from functools import lru_cache
import sys
import numpy as np
from .fixed19 import check,same

def norm(x):
    return np.linalg.norm(x,axis=-1).mean(-1)

def _menu_cost(take, target, cost):
    # Use only the native C-order float64 menu. Preserve the original path
    # for other layouts and dtypes; never retry after a computation error.
    if not (type(take) is np.ndarray and type(target) is np.ndarray
            and take.dtype == target.dtype == np.float64
            and take.flags.c_contiguous and target.flags.c_contiguous
            and take.ndim == 3 and take.shape[1:] == (30, 2)
            and target.shape == (8, 30, 2) and len(take) > 0):
        return cost(take[None]-target[:,None])
    if True:
        # CL1329 timing tree D: same guard as above, one-thread vector routine of cl240_core.
        out = sys.modules['cl240_core'].ade_mm(take[None], target[:, None])
        if out.shape != (8, len(take)) or out.dtype != np.float64:
            raise ValueError('menu cost shape')
        return out
    width = min(128, len(take))
    dx = np.empty((8, width, 30), dtype=np.float64)
    dy = np.empty_like(dx)
    result = np.empty((8, len(take)), dtype=np.float64)
    # Block only the menu axis. Each 30-frame sum stays contiguous.
    tx, ty = target.transpose(2, 0, 1).copy(order='C')
    for lo in range(0, len(take), width):
        hi = min(lo + width, len(take))
        px, py = take[lo:hi].transpose(2, 0, 1).copy(order='C')
        x = dx[:, :hi-lo]
        y = dy[:, :hi-lo]
        np.subtract(px[None], tx[:, None], out=x)
        np.square(x, out=x)
        np.subtract(py[None], ty[:, None], out=y)
        np.square(y, out=y)
        np.add(x, y, out=x)
        np.sqrt(x, out=x)
        result[:, lo:hi] = 1000*x.sum(-1)/30
    return result

def design_model(x,y):
    mu=x.mean(0)
    sig=x.std(0)
    def z(v):
        a=(v-mu)/np.where(sig>0,sig,1.)
        a[:,sig<=0]=0
        return a
    u=z(x)
    center=y.mean(0)
    return lambda alpha: (lambda v,beta=np.linalg.solve(u.T@u+alpha*np.eye(u.shape[1]),
        u.T@(y-center)): (center+z(v)@beta).reshape(-1,30,2))

def rank(records,param,alpha,sc,inc,tr,outer):
    clean=sc[np.isfinite(sc)]
    rates=[.01,.02,.05,.10,.15,.25,.35,.50,.75]
    cuts=list(np.quantile(clean,[1-x for x in rates])) if len(clean) else [np.inf]*9
    for idx,tau in enumerate([np.inf,*cuts,-np.inf,0.]):
        act=np.isfinite(sc)&(sc>tau)
        gain=np.zeros(len(outer))
        gain[tr[act]]=inc[act]
        records.append((float(gain[outer].mean()),param,-alpha,int(act.sum()),idx,tau))

def winner(records,reported,field):
    best=max(v[0] for v in records)
    gain,p,na,count,grid,tau=min((v for v in records if best-v[0]<=1e-6),key=lambda x:x[1:5])
    check((p,-na,count,grid,tau)==tuple(reported[k] for k in (field,'alpha','acted','grid','tau')))
    same(gain,reported['U'])
    return p,-na,tau

def refit(r,X,scenes,actions,speeds,targets,D,result):
    f=np.array([r.common.fold_of(v['id']) for v in scenes])
    speed=np.asarray(speeds)
    ok=np.array([bool(row['outside']) for row in scenes])
    pos=np.flatnonzero(ok)
    check(len(pos)==3247 and list(f)==[v['fold'] for v in scenes])
    residual=np.stack([a['Y'][0] for a in actions])-np.stack(targets)
    tier=r.cl243_core.stratum_p3(speed)
    @lru_cache(None)
    def med(K):
        use=ok & ~np.isin(f,list(K))
        cuts=np.quantile(speed[use],[i/10 for i in range(1,10)])
        label=np.sum(speed[:,None]>=cuts,axis=1)
        correction=np.empty_like(residual)
        for g in range(10):
            take=label==g
            if np.any(use&take):
                correction[take]=np.median(residual[use&take],axis=0)
            else:
                for t in np.unique(tier[take]):
                    m=(tier==t)
                    check(np.any(use&m))
                    correction[take&m]=np.median(residual[use&m],axis=0)
        return residual-correction,label
    @lru_cache(None)
    def model(K):
        use=ok & ~np.isin(f,list(K))
        y=np.empty_like(residual)
        for g in set(f[use]):
            rows=use&(f==g)
            y[rows]=med(K|{g})[0][rows]
        fit=design_model(X[use],y[use].reshape(-1,60))
        label=med(K)[1]
        layers={}
        for l in set(label[use]):
            z=y[use&(label==l)]
            v=np.linalg.svd(z.reshape(-1,60),full_matrices=False)[2][0].reshape(30,2)
            if v[:,0].sum()<0: v=-v
            layers[l]=(v/norm(v),np.median(1000*norm(z)))
        return fit,layers
    c6=np.zeros_like(residual)
    acted=np.zeros(len(f),bool)
    pick=np.full(len(f),-1)
    k9=r.cl259_core
    for a in range(5):
        outer=f!=a
        tr=np.flatnonzero(outer&ok)
        te=np.flatnonzero(~outer&ok)
        same(1000*med(frozenset([a]))[0][~outer],1000*D['Rout'][~outer])
        dev=np.zeros_like(residual)
        v=np.zeros_like(dev)
        m=np.zeros(len(f))
        has=np.zeros(len(f),bool)
        preds={al:np.zeros_like(dev) for al in k9.ALPHAS}
        for g in range(5):
            ix=np.flatnonzero((f==g)&ok)
            K=frozenset([a,g])
            fit,layers=model(K)
            err,label=med(K)
            dev[ix]=err[ix]
            for i in ix:
                if label[i] in layers:
                    v[i],m[i]=layers[label[i]]
                    has[i]=True
            for al,y in preds.items(): y[ix]=fit(al)(X[ix])
        candidates=[]; swaps=[]; options={}; menus={}
        for al,y in preds.items():
            ip=np.einsum('mtc,mtc->m',y,v)
            sc=np.where(has&(ip!=0),np.abs(ip),np.nan)
            for p in k9.KAPPAS:
                step=(p*m/1000*np.sign(ip))[:,None,None]*v
                rank(candidates,p,al,sc[tr],1000*(norm(dev[tr])-norm(dev[tr]-step[tr])),tr,outer)
                options[p,al]=(sc,step)
            scores=np.empty((len(f),len(k9.LAM8)))
            utility=np.empty_like(scores)
            chosen=np.empty(scores.shape,int)
            for i in pos:
                paths=actions[i]['Y']
                take=paths[actions[i]['kind']==2]
                target=paths[0]-np.array(k9.LAM8)[:,None,None]*y[i]
                def cost(delta):return 1000*np.linalg.norm(delta,axis=-1).sum(-1)/30
                values=cost(paths[0]-target)[:,None]-_menu_cost(take,target,cost)
                chosen[i]=values.argmax(1)
                scores[i]=values.max(1)
                alt=paths[0]-dev[i]
                utility[i]=cost(paths[0]-alt)-cost(take[chosen[i]]-alt)
            for col,lam in enumerate(k9.LAM8):
                rank(swaps,lam,al,scores[tr,col],utility[tr,col],tr,outer)
                menus[lam,al]=(scores[:,col],chosen[:,col])
        def select(name,pool,field,cache):
            z=result.per_fold[name+'|F0'][a]
            check(z['outer_fold']==a)
            p,al,tau=winner(pool,z['chosen'],field)
            score,action=cache[p,al]
            on=te[np.isfinite(score[te])&(score[te]>tau)]
            return on,action[on]
        on,c=select('N6',candidates,'p',options)
        c6[on]=c
        acted[on]=True
        on,j=select('S',swaps,'lam',menus)
        pick[on]=j
    same(c6*1000,D['c6_out']*1000)
    check(np.array_equal(acted,result.acted['N6|F0']) and np.array_equal(pick,result.s_choice))
    med.cache_clear()
    model.cache_clear()

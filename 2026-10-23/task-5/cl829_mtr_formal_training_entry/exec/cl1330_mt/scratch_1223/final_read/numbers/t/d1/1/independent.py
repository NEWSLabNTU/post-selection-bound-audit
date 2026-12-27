"""CL1305 private comparison library. No data source or access authority."""
from hashlib import sha256
import math
from . import native
from itertools import zip_longest
import numpy as np

ALPHA=(.1,10.,1e3,1e5,1e7)
STEPS={'N6':(.05,.1,.2,.3,.5,.75,1.),'S':(.1,.2,.3,.5,.7,1.,1.5,2.)}
def check(x):
    if not x:raise ValueError('incomplete or inconsistent independent evidence')
def number(a,shape):
    a=np.asarray(a,dtype=np.float64)
    check(a.shape==shape and np.isfinite(a).all())
    return a
def length(a):
    return 1000*np.linalg.norm(a,axis=-1).mean(axis=-1)
def fold(key):
    return int(sha256(('womd-fold-v1|'+key).encode('utf8')).hexdigest(),16)%5
def fit_view(keys,speeds,design,base,local_target,menus):
    """menus(i) exposes only physical-order native winners of R. Returns no future.
    Design comes from a second reconstruction and is refit separately for each registered view."""
    n=len(keys)
    check(n==len(set(keys)) and n>4)
    f=np.array([fold(i) for i in keys])
    check(set(f)==set(range(5)))
    x=np.asarray(design,np.float64)
    check(x.ndim==2 and x.shape[0]==n and x.shape[1] in (29,36) and np.isfinite(x).all())
    v=number(speeds,(n,))
    p3=np.searchsorted([.5,5.],v,side='right')
    y0=number(base,(n,30,2))
    e=y0-number(local_target,(n,30,2))
    repl=x[:,19]>0
    cache={}
    def correction(K):
        if K not in cache:
            keep=repl & ~np.isin(f,list(K))
            check(keep.any())
            cuts=np.quantile(v[keep],[i/10 for i in range(1,10)])
            band=np.searchsorted(cuts,v,side='right')
            med=[{b:np.median(e[keep & (z==b)],axis=0) for b in np.unique(z[keep])} for z in (band,p3)]
            profile=np.stack([med[0].get(b,med[1].get(c)) for b,c in zip(band,p3)])
            cache[K]=(number(profile,(n,30,2)),band,keep)
        return cache[K]
    def predictions(K,where):
        corr,band,tr=correction(K)
        t=np.flatnonzero(tr)
        # Training row excludes its own fold in addition to the current training exclusions.
        res=np.stack([e[i]-correction(K|{int(f[i])})[0][i] for i in t])
        raw=res.reshape(len(t),60)
        center=raw.mean(0)
        mu=x[t].mean(0)
        sd=x[t].std(0)
        z=np.divide(x-mu,sd,out=np.zeros_like(x),where=sd>0)
        L=z[t].T@z[t]
        rhs=z[t].T@(raw-center)
        hats={a:(center+z[where]@np.linalg.solve(L+a*np.eye(len(L)),rhs)).reshape(-1,30,2) for a in ALPHA}
        coeff={}
        for b in set(band[t]):
            rt=res[band[t]==b]
            axis=np.linalg.svd(rt.reshape(len(rt),60),full_matrices=False)[2][0].reshape(30,2)
            if axis[:,0].sum()<0:axis=-axis
            axis=axis/np.linalg.norm(axis,axis=1).mean()
            coeff[b]=(axis,np.median(length(rt)))
        return hats,coeff,band[where],e[where]-corr[where]
    result={arm:np.zeros(n) for arm in STEPS}
    acted={arm:np.zeros(n,dtype=bool) for arm in STEPS}
    choice=np.full(n,-1,dtype=int)
    parameters={}
    calibrated=np.zeros_like(e)
    for outer in range(5):
        test=f==outer
        calibrated[test]=correction(frozenset([outer]))[0][test]
        cells={(arm,a,h):(np.full(n,np.nan),np.zeros(n),np.full(n,-1,dtype=int))
               for arm in STEPS for a in ALPHA for h in STEPS[arm]}
        for inner in range(5):
            pos=np.flatnonzero(repl & (f==inner))
            if not len(pos):continue
            hats,axes,band,res=predictions(frozenset([outer,inner]),pos)
            for ii,i in enumerate(pos):
                paths=number(menus(i),(31*int(round(x[i,19]*100)),30,2))
                for a in ALPHA:
                    pred=hats[a][ii]
                    if band[ii] in axes:
                        axis,m=axes[band[ii]]
                        proj=np.einsum('ij,ij->',pred,axis)
                        check(math.isfinite(proj))
                        if proj!=0:
                            for step in STEPS['N6']:
                                score,inc,j=cells['N6',a,step]
                                score[i]=abs(proj)
                                inc[i]=length(res[ii])-length(res[ii]-step*m/1000*np.sign(proj)*axis)
                    for lam in STEPS['S']:
                        score,inc,j=cells['S',a,lam]
                        pseudo=y0[i]-lam*pred
                        gains=length(y0[i]-pseudo)-length(paths-pseudo)
                        check(np.isfinite(gains).all())
                        j[i]=np.argmax(gains)
                        score[i]=gains[j[i]]
                        actual=y0[i]-res[ii]
                        inc[i]=length(y0[i]-actual)-length(paths[j[i]]-actual)
        for arm in STEPS:
            options=[]
            for key,(score,inc,j) in cells.items():
                if key[0]!=arm:continue
                cal=score[~test & np.isfinite(score)]
                middle=np.quantile(cal,[1-u for u in (.01,.02,.05,.1,.15,.25,.35,.5,.75)]).tolist() if len(cal) else [math.inf]*9
                for grid,tau in enumerate([math.inf,*middle,-math.inf,0.]):
                    mask=np.isfinite(score)&(score>tau)&~test
                    quality=np.where(mask,inc,0.)[~test].mean()
                    check(np.isfinite(quality))
                    options.append((quality,(key[2],-key[1],int(mask.sum()),grid),key,tau))
            best=max(i[0] for i in options)
            z=min((i for i in options if best-i[0]<=1e-6),key=lambda item:item[1])
            _,order,key,tau=z
            score,inc,j=cells[key]
            on=test & np.isfinite(score) & (score>tau)
            acted[arm][on]=True
            result[arm][on]=inc[on]
            if arm=='S':choice[on]=j[on]
            parameters[arm,outer]=(key[1],key[2],order[-1],tau)
    return dict(C=length(e)-length(e-calibrated),W1=result['S'],W4=result['N6'],W2=result['S']-result['N6'],
                choice=choice,acted=acted,parameters=parameters)

def joint(keys,values,rows):
    """Only common support. Independently rebuild bootstrap and compare matrices before use."""
    n=len(keys)
    check(len(set(keys))==n and n>4 and rows.shape==(20000,n))
    check(np.issubdtype(rows.dtype,np.integer) and rows.min()>=0 and rows.max()<n)
    check(1<=len(values)<=3)
    x=number(np.stack(values),(len(values),n)).mean(0)
    est=np.array([np.mean(x[row]) for row in rows])
    return x.mean(),tuple(np.quantile(est,[.025,.975]))

def signed_change(a,b,r):
    """Fixed policy and common support, no reoptimization. a/b are two predictions."""
    return length(b-r)-length(a-r)
def planted(policy,reference,target,null):
    G=lambda p,y:signed_change(p[0],p[1],y).mean()
    u=G(policy,target)
    w0=G(reference,null)
    v=u-G(policy,null)
    vref=G(reference,target)-w0
    check(np.isfinite([u,w0,v,vref]).all())
    return dict(U=u,W0=w0,I=u-w0,V=v,V_ref=vref)

def compare_indices(rows,n):
    check(rows.shape==(20000,n))
    rng=np.random.Generator(np.random.PCG64(20261115))
    # Keep one stream. Never reseed at the 2,000-row boundary.
    for begin,end in ((0,2000),(2000,20000)):
        for start in range(begin,end,100):
            check(np.array_equal(rows[start:start+100],rng.integers(0,n,size=(100,n))))
def check_cv(hist,mask,t0,future):
    a=np.flatnonzero(mask)
    if len(a)<2:return None
    i,j=a[-2:]
    delta=(hist[j]-hist[i])/(j-i)
    cv=hist[j]+np.arange(21-j,51-j)[:,None]*delta
    return float(length(t0-future)-length(cv-future))
def cv_gate(differences,rows):
    d=np.array([np.nan if x is None else float(x) for x in differences])
    check(all(x is None or np.isfinite(x) for x in differences))
    valid=np.isfinite(d)
    if valid.sum()<=4:return int(valid.sum()),False,None
    estimates=[]
    for rr in rows[:2000]:
        a=rr[valid[rr]]
        if not len(a):return int(valid.sum()),False,None
        estimates.append(d[a].mean())
    lo,hi=np.quantile(estimates,[.025,.975])
    return int(valid.sum()),bool(hi<0),(d[valid].mean(),lo,hi)
def donor_draws(ordered,lexical,j0,speed,seed):
    """No use of returned reader indices as inputs. Lexical ordinals precede filtering."""
    count=len(ordered)
    check(count==len(j0)==len(speed)==len(set(lexical))==len(lexical)==len(set(ordered)))
    tier=np.searchsorted([.5,5.],speed,side='right')
    check(np.isfinite(j0).all() and min(j0)>=0)
    z=(20261006,20261007,20261008).index(seed)
    for w in range(count):
        order=sorted((i for i in range(count) if tier[i]==tier[w] and (j0[i]>0 or i==w)),
                     key=lambda i:(j0[i],ordered[i].encode('utf8')))
        mid=order.index(w)
        options=sorted((abs(i-mid),i,k) for i,k in enumerate(order) if i!=mid)[:20]
        if not options:yield ();continue
        rg=np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261118,12,z,lexical[w]])))
        yield tuple(options[k][2] for k in rg.integers(0,len(options),20))
def ratio(numer,denom,rows):
    check(len(numer)==len(denom)==rows.shape[1])
    check(all(x is None or np.isfinite(x) for x in numer) and np.isfinite(denom).all())
    a=np.asarray([np.nan if x is None else x for x in numer])
    b=np.asarray(denom)
    n=np.isfinite(a).sum()
    if n<=4:return {'suppressed':True,'count':int(n)}
    def calc(ix):
        y=a[ix]
        d=b[ix].mean()
        return y[np.isfinite(y)].mean()/d if d and np.isfinite(y).any() else None
    return dict(point=calc(slice(None)),resampled=[calc(rr) for rr in rows],empty=len(b)-n)
def compare_fold(observed,reference,eps):
    """Executed in the comparison domain only. eps requires adjudication; no default."""
    check(math.isfinite(eps) and eps>=0)
    for arm,key in [('N6','N6|F0'),('S','S|F0')]:
        check(np.array_equal(observed.acted[key],reference['acted'][arm]))
        for a in range(5):
            p=observed.per_fold[key][a]
            check(p['outer_fold']==a)
            h=p['chosen']
            v=reference['parameters'][arm,a]
            check((h['alpha'],h['p' if arm=='N6' else 'lam'],h['grid'])==v[:3])
            check(h['tau']==v[3] or (np.isfinite(h['tau']) and np.isfinite(v[3]) and abs(h['tau']-v[3])<=eps))
    check(np.array_equal(observed.s_choice,reference['choice']))
    u=observed.totals
    for key,value in [('C',observed.baseline),('W4',u['N6|F0']-observed.baseline),
                      ('W1',u['S|F0']-observed.baseline),('W2',u['S|F0']-u['N6|F0'])]:
        expected=reference[key]
        check(value.shape==expected.shape and np.isfinite(value).all() and np.all(np.abs(value-expected)<=eps))
def rebuild(meta,frame,prefix,speed):
    """prefix is the separately recomputed 18-column context. Do not read main design."""
    full=[i for i in meta.slots if i is not None]
    check(full[0]==meta.ego and full+[None]*(32-len(full))==list(meta.slots))
    outs=list(meta.outs)
    check(not outs or len(full)==32)
    ids=[(0,-1,-1,None,None)]+[(1,i,-1,v,None) for i,v in enumerate(full) if i]
    ids.extend((2,i,j,full[i],w) for i in range(1,len(full)) for j,w in enumerate(outs))
    check(ids==list(meta.physical))
    path=frame.get('trajectory',frame.get('traj'))
    prob=frame.get('probability',frame.get('probs'))
    check(len(ids)==len(path)==len(prob))
    values=[]
    for i,(p,t) in enumerate(zip(prob,path)):
        check(len(p) in (6,64) and len(t)==len(p))
        best=max(range(len(p)),key=lambda j:(float(p[j]),-j))
        check(best==frame['top1'][i])
        k=list(map(int,frame['kept_ids'][i])) if len(p)==64 else list(range(6))
        check(len(k)==len(set(k))==6 and min(k)>=0 and max(k)<len(p))
        if len(p)==64:check(np.array_equal(frame['kept_traj'][i],t[k]))
        values.append(number(t[best,:30,:2],(30,2)))
        if i==0:
            end=[[float(t[j,29,d]) for j in k] for d in range(2)]
            sds=[math.sqrt(sum((a-sum(col)/6)**2 for a in col)/6) for col in end]
            a,b=sorted(map(float,p),reverse=True)[:2]
            feature=[*prefix,(len(full)-1+len(outs))/100,len(outs)/100,speed,*[p[j] for j in k],
                     a-b,*[t[best,h,d] for h in (9,19,29) for d in (0,1)],*sds]
            check(len(feature)==36)
    return values[0],number(feature,(36,)),np.array(values[len(full):]).reshape(-1,30,2)

def check_train(keys,z,v,origin,target,observed,eps):
    """z is a separately bound table. Private residual records never enter the main reader."""
    cut=number(z[0],(9,));med=number(z[1],(10,30,2))
    check(np.all(np.diff(cut)>=0) and len(keys)==len(v)==len(set(keys)))
    e=number(origin,(len(keys),30,2))-number(target,(len(keys),30,2))
    est=[]
    for speed,err in zip(v,e):
        corr=med[sum(c<=speed for c in cut)] if speed>=.5 else np.zeros((30,2))
        est.append(length(err)-length(err-corr))
    check(np.all(abs(number(observed,(len(v),))-est)<=eps))
    return np.asarray(est,dtype=np.float64)

def review(rows,source,result,seed,draw_matrix,table,tol_mm,tol_feature):
    check(min(tol_mm,tol_feature)>=0 and np.isfinite([tol_mm,tol_feature]).all())
    keys=[];speeds=[];X=[];Y=[];menus=[];target=[];lex=[]
    for r,source_item in zip_longest(rows,source):
        check(r is not None and source_item is not None)
        m,frame,ctx,speed,y=source_item
        check(m.sid==r.key and m.lexical==r.lex and speed==r.v)
        head,x,menu=rebuild(m,frame,ctx,speed)
        check(np.array_equal(head,r.Y[0]) and np.array_equal(menu,r.Y[r.kind==2]))
        check(np.max(abs(r.X-x))<=tol_feature and np.array_equal(y,r.y))
        keys.append(m.sid);lex.append(m.lexical);speeds.append(speed)
        X.append(x);Y.append(head);menus.append(menu);target.append(y)
    compare_indices(draw_matrix,len(keys))
    ref=fit_view(keys,speeds,X,Y,target,menus.__getitem__)
    compare_fold(result.fit,ref,tol_mm)
    if table is not None:ref['W3']=check_train(keys,table,speeds,Y,target,result.W3,tol_mm)
    else:check(result.W3 is None)
    j0=length(np.array(Y)-np.array(target))
    check(list(donor_draws(keys,lex,j0,speeds,seed))==result.placebo[1])
    valid=[i for i,x in enumerate(X) if x[19]>0]
    bands=np.searchsorted([.5,5],speeds,side='right')
    for i,k in enumerate(keys):
        ans=-1
        if i in valid:
            q=sorted((j for j in valid if bands[j]==bands[i]),key=lambda j:(1+abs(speeds[j]),keys[j].encode()))
            rank=q.index(i)
            if len(q)>1:ans=q[rank-1 if rank else 1]
        check(ans==result.donor[i])
    return {k:ref[k] for k in ('C','W1','W2','W4','W3') if k in ref}

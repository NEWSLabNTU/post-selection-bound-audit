"""S5, K6 independent calculation draft. No files, no provider, no credentials or CLI.
Only for permitted synthetic futures in private memory after separate authorization.
Never reuse fitted values from the inspected reader. Keys and all discrete outputs are exact.
"""
from hashlib import sha256
import math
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
def reconstruct(m,records):
    """records is an independent in-memory iterator in R9 order, world frame.
    z = (physical key, paths, scores, winner). The host verifies provenance first."""
    sl,out=tuple(m['slots']),tuple(m['outside'])
    count=len(sl)-1
    check(0<=count<=31 and (not out or count==31) and len(set(sl+out))==len(sl+out))
    check(len(sl+out)-1==m['N'] and len(out)==m['L'] and m['speed']>=0 and fold(m['id'])==m['fold'])
    indices=range(1,count+1)
    keys=[('S0',-1,-1)]+[('D',i,-1) for i in indices]+[('R',i,j) for i in indices for j in range(len(out))]+[('O',i,-1) for i in indices]
    check(len(keys)==len(records))
    c,s=math.cos(m['heading']),math.sin(m['heading'])
    R=np.array([[c,-s],[s,c]])
    origin=number(m['origin'],(2,))
    menu=[]
    for k,(key,paths,scores,top) in zip(keys,records):
        check(k==tuple(key))
        t=number(scores,(6,))
        check(t.min()>=0 and t.max()<=1 and t.sum()>0 and t.argmax()==top)
        local=(number(paths,(6,30,2))-origin)@R
        if k[0]=='S0':
            base=local[top]
            q=t/t.sum()
            p=np.r_[number(m['context'],(18,)),m['N']/100,len(out)/100,m['speed']]
            geom=np.r_[base[[9,19,29]].flatten(),local[:,29].std(axis=0,ddof=0)]
            features=(np.r_[p,geom],np.r_[p,q,q[top]-np.sort(q)[-2],geom])
        if k[0]=='R':menu.append(local[top].copy())
    return base,features,np.asarray(menu).reshape(-1,30,2)

def fit_view(keys,speeds,design,base,artificial_local,menus):
    """menus(i) exposes only physical-order native winners of R. Returns no future.
    Design comes from reconstruct and is refit separately for each registered view."""
    n=len(keys)
    check(n==len(set(keys)) and n>4)
    f=np.array([fold(i) for i in keys])
    check(set(f)==set(range(5)))
    x=np.asarray(design,np.float64)
    check(x.ndim==2 and x.shape[0]==n and x.shape[1] in (29,36) and np.isfinite(x).all())
    v=number(speeds,(n,))
    p3=np.searchsorted([.5,5.],v,side='right')
    y0=number(base,(n,30,2))
    e=y0-number(artificial_local,(n,30,2))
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
    # Separately computed maxima, scores and realised increments before thresholding.
    s_cube=np.full((n,5,len(ALPHA),len(STEPS['S']),3),np.nan)
    inner6=np.full((n,5,len(ALPHA),2),np.nan)
    calibrated=np.zeros_like(e)
    n6=np.zeros_like(e)
    swap=np.zeros_like(e)
    for outer in range(5):
        test=f==outer
        calibrated[test]=correction(frozenset([outer]))[0][test]
        cells={(arm,a,h):(np.full(n,np.nan),np.zeros(n),np.full(n,-1,dtype=int))
               for arm in STEPS for a in ALPHA for h in STEPS[arm]}
        for inner in range(5):
            pos=np.flatnonzero(repl & (f==inner))
            if not len(pos):continue
            hats,axes,band,res=predictions(frozenset([outer,inner]),pos)
            if inner==outer:outer_hats,outer_axes,outer_band=hats,axes,band
            for ii,i in enumerate(pos):
                paths=number(menus(i),(31*int(round(x[i,19]*100)),30,2))
                for a in ALPHA:
                    pred=hats[a][ii]
                    if band[ii] in axes:
                        axis,m=axes[band[ii]]
                        proj=np.einsum('ij,ij->',pred,axis)
                        check(math.isfinite(proj))
                        inner6[i,outer,ALPHA.index(a)]=proj,m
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
                        s_cube[i,outer,ALPHA.index(a),STEPS['S'].index(lam)]=score[i],j[i],inc[i]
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
            if arm=='N6':
                for ii,i in enumerate(np.flatnonzero(repl & test)):
                    if on[i]:
                        axis,scale=outer_axes[outer_band[ii]]
                        direction=np.sign(np.einsum('ij,ij->',outer_hats[key[1]][ii],axis))
                        n6[i]=key[2]*scale/1000*direction*axis
            else:
                for i in np.flatnonzero(on):
                    swap[i]=menus(i)[choice[i]]-y0[i]
            parameters[arm,outer]=(key[1],key[2],order[-1],tau)
    y=y0-calibrated
    return dict(grid=s_cube,inner6=inner6,arms=(y,y-n6,y+swap),future=np.array(artificial_local),
                C=length(e)-length(e-calibrated),W1=result['S'],W4=result['N6'],W2=result['S']-result['N6'],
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
        check(value.shape==expected.shape and np.isfinite(value).all() and np.all(np.abs(value-expected)<=eps)(

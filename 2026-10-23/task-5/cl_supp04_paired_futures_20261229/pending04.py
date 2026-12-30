"""Pending acceptance driver. Inject a reviewed implementation module, never a data path.
These tests deliberately do not provide an execution entry or invoke a failed timer.
"""
from types import SimpleNamespace as NS
import math, hashlib, numpy as np
import reference04 as r
import examples04 as ex

def log(prop,item,actual,expected,ok):
    print(prop,item,'observed',actual,'expected',expected,flush=True)
    if not ok:raise AssertionError((prop,item,actual,expected))
def same(prop,item,a,b,want=True):
    def summary(x):
        x=np.ascontiguousarray(x)
        return (x.shape,x.dtype.str,hashlib.sha256(x.tobytes()).hexdigest())
    sa,sb=summary(a),summary(b)
    log(prop,item,(sa,sa==sb),(sb,want),(sa==sb)==want)
def close(prop,item,a,b,eps,want=True):
    a,b=np.asarray(a),np.asarray(b)
    equal=(a==b)|(np.isnan(a)&np.isnan(b))
    err=float(np.max(np.abs(np.where(equal,0.,a)-np.where(equal,0.,b))))
    log(prop,item,err,('max' if want else 'greater than',eps),bool(err<=eps)==want)
def copy_with_error(z,fold,offset):
    E=z.E.copy()
    E[z.d.fold==fold]+=offset
    return NS(**dict(vars(z),E=E))
def trace_view(impl,eng,c,K,recv):
    p,e,group,order=impl.prior_errors(c,K,recv,[(10.,.7)])
    actual=eng.score(impl.pack(c.z,recv),p,e,group)
    return order,p[:,0,None]+e[0,group],actual
def exclusions(impl,eng,make):
    z=make(460,20261006)
    orig=impl.Cross(z)
    a,b,f=3,1,4
    fold=z.d.fold
    changed=impl.Cross(copy_with_error(z,a,.37))
    def full(c):
        # Keep the entire inner selection calculation. Ignore outer gains when checking leakage.
        zero=impl.single(c,a)
        paired,_=impl.multi(c,eng,a)
        first,second=[impl.candidates(c.z.d,a,batch,k) for k,batch in enumerate((zero,paired[0]))]
        return np.asarray([[w['alpha'],w['lam'],w['kappa'],w['grid'],w['tau'],w['U']] for arm in range(3)
            for w in [impl.choose(first[arm]+second[arm],arm)]])
    same(39,'outer winner thresholds and parameters',full(orig),full(changed))
    for target,k,other in [(a,frozenset([a]),changed),(b,frozenset([a,b]),impl.Cross(copy_with_error(z,b,-.21)))]:
        recv=np.flatnonzero(z.d.repl & (fold==target))
        q,t,res=trace_view(impl,eng,orig,k,recv)
        q2,t2,res2=trace_view(impl,eng,other,k,recv)
        same(39,'ordered donor ids',q,q2)
        same(39,'future vectors',t,t2)
        same(39,'actions and scores both sizes',res,res2)
        legal=np.flatnonzero(z.d.repl & ~np.isin(fold,list(k)))
        ref=np.asarray([sorted(legal,key=lambda j:(abs(z.d.v0[i]-z.d.v0[j]),z.d.window_id[j]))[:201] for i in recv])
        same(39,'lexical order',q,ref)
        if target==b:
            ix=np.flatnonzero(z.d.repl & (fold==f))
            changed_f=impl.Cross(copy_with_error(z,f,.08))
            same(39,'donor prior',orig.donor_pred(k,10.)[ix],changed_f.donor_pred(k,10.)[ix])
            close(39,'donor target movement',changed_f.R[k][ix]-orig.R[k][ix],.08,1e-14)
            wrong=q.copy();wrong[0,0]=recv[0]
            same(39,'negative admitted b',wrong,ref,False)
            ctr=res[:,0,0,6:].reshape(-1,30,2)
            same(39,'realized gain changed',impl.gain(-orig.R[k][recv],ctr),impl.gain(-other.R[k][recv],ctr),False)
        # Compare the actual serialized Q/R kernel inputs against direct, separately indexed construction.
        prior=orig.donor_pred(k,10.)
        expected=(-.7*orig.pred[a,10.][recv])[:,None]+(-orig.R[k][ref]+.7*prior[ref])
        same(40,'shared double buffer before rank interleaving',t,expected)
        same(40,'101 future bytes',t[:,::2],expected[:,::2])
        print('40 order hash',impl.digest(q),impl.common.ids_digest(z.d.window_id))
        bad=t.copy();bad.view(np.uint64)[0,0,0,0]^=np.uint64(1)
        same(40,'negative one mutated component bit',bad,expected,False)
        # Reconstruct menus and recompute the actual input for the first arm. Verify R costs too.
        for row,i in enumerate(recv):
            cloud=t[row]
            m=res[row,0,0,6:].reshape(30,2)
            own=z.acts[i];Y=own['Y']
            actions=Y[own['kind']==2]-Y[own['kind']==0][0]
            sx=lambda v:1000*(r.lengths(cloud)-r.lengths(cloud-v)).mean()
            close(40,'same-cloud scores',[max(sx(v) for v in actions),sx(m)],res[row,0,0,:2],1e-8)
    try:
        impl.Cross(make(220,20261006)).indices(frozenset([a,b]))
    except impl.Missing as why:
        log(39,'201 support',str(why),'fewer than 201','fewer than 201' in str(why))
    else:raise AssertionError('missing donor pool was used')

def geometric(impl,eng):
    p=ex.traj(1)
    donor=np.stack([ex.traj(x) for x in [4,1,1]])
    # Invoke the actual sign construction. Pad the three-point hand example only at the
    # batch boundary, then retain exactly the three signed points for the median and score.
    ids=np.tile([1,2,3],67)[None]
    k=frozenset([0])
    stub=NS(z=NS(d=NS(fold=np.array([0,1,1,1]))),nearest=lambda K,recv:ids,
            R={k:-np.concatenate([p[None],donor])},pred={(0,10.):-p[None]},
            donor_pred=lambda K,alpha:-np.stack([p]*4))
    pri,err,grp,_=impl.prior_errors(stub,k,np.array([0]),[(10.,1.)])
    t=pri[0,0]+err[0,grp[0],:3]
    m=eng.median(t[None])[0]
    score=(r.lengths(t)-r.lengths(t-m)).mean()
    close(41,'signed hand',[*t[:,0,0],m[0,0],score],[4,1,1,1,1],0.)
    reverse=p-(donor-p)
    close(41,'negative reversed residual',reverse,t,0.,False)
    rng=np.random.default_rng(2904)
    e=rng.normal(0,.09,(8,201,30,2))
    e[0]=ex.traj(2)
    e[1,:101]=ex.traj(.02)
    e[2,:, :,1]=0
    e[3,:100]=0
    pri=np.zeros((8,1,30,2))
    cuts=np.arange(17,dtype=int)
    m1=rng.normal(0,.1,(16,30,2))
    m2=m1+.3
    left=eng.score((cuts,m1),pri,e[None],np.arange(8))
    right=eng.score((cuts,m2),pri,e[None],np.arange(8))
    for sl in [slice(6,None),1]:same(42,'menu intervention',left[...,sl],right[...,sl])
    for i in range(len(e)):
        for side,cloud in enumerate((e[i],e[i,::2])):
            actual=left[i,0,side,6:].reshape(30,2)
            _,gap=r.certificate(cloud,actual)
            log(42,'certificate mm',gap,'<= 0.001',gap<=.001)
    _,gap=r.certificate(e[0],ex.traj(1))
    log(42,'negative x=1',gap,'> 0.001',gap>.001)
    close(42,'even median interval midpoint',eng.median(np.stack((ex.traj(0),ex.traj(2)))[None])[0],ex.traj(1),0.)
    for i in range(len(e)):
        x=left[i,0,0,6:].reshape(30,2)
        menu=m1[2*i:2*i+1]
        bounds(47,e[i],x,menu,left[i,0,0,1]-left[i,0,0,0])
    for j,(cloud,x,menu) in enumerate(ex.approximate()):
        h=r.envelope(cloud,x,menu)
        bounds(47,cloud,x,menu,h.c)
        if j==1:log(47,'signed small negative c',h.c,'negative',h.c<0)
        else:
            h0=h.hi-1000*np.mean(np.sum(h.v*(menu[0]-x),axis=1))
            log(47,'negative omit v',h.c-h0,'> 1e-6 mm',h.c-h0>1e-6)
def bounds(num,cloud,x,menu,observed):
    h=r.envelope(cloud,x,menu)
    log(num,'bound mm',(observed,h.delta),(h.lo,h.hi,'slack 1e-6'),h.delta<=.001 and h.lo-1e-6<=observed<=h.hi+1e-6)
    close(num,'direct loss',observed,h.c,1e-6)

def tiny(impl,eng):
    z=r.balanced_ledger()
    out=impl.calculate(z,eng)
    for a in range(5):
        for odd,w in [(False,out.main),(True,out.odd)]:
            ix,ref=r.oracle(z,a,odd)
            for b,(U,key,tau,action,score,winner,act) in enumerate(ref):
                same(43,'legal first winner',w.idx[b,ix],winner)
                same(43,'gate',w.act[b,ix],act)
                close(43,'displacement mm',1000*w.action[b,ix],1000*r.scalar_field(action),1e-8)
                close(43,'simulated gain',w.score[b,ix],score,1e-8)
                ch=w.chosen[a][b]
                close(43,'threshold and utility',[ch['tau'],ch['U']],[tau,U],1e-8)
                if b==0:
                    wrong=winner.copy();wrong[0]=2 if winner[0]==0 else 0
                    same(43,'negative changed ordinal',w.idx[b,ix],wrong,False)

def hands(impl,eng):
    t=np.stack([ex.traj(1)]*201)
    pair=np.stack([ex.traj(.1)]*2)
    res=eng.score(([0,1,2],pair),np.zeros((1,1,30,2)),t[None,None],np.array([0]))[0,0,0]
    p=res[6:].reshape(30,2)
    s=pair[int(res[3])];u=ex.traj(0)
    f1=(impl.gain(u,s)-impl.gain(u,p))/1000
    f4=(impl.gain(u,s)-impl.gain(u,pair[1+int(res[4])]))/1000
    close(44,'forced only',[f1,f4],[.9,0],1e-14)
    close(44,'negative direction',-f1,.9,1e-14,False)
    for i,(factory,expected) in enumerate([(ex.one,[.1388,0]),(ex.two,[0,.0913]),(ex.three,[0,0,.1333]),(ex.four,[.1333,-.6667])]):
        evidence=[]
        # Repeated realized targets share deterministic menus and simulated scores.
        cache={}
        for p,e,shared,pool,menu,u,tau in factory():
            key=tuple(impl.digest(v) for v in (p,e,shared,pool,menu))
            if key not in cache:
                center=eng.median((p+e)[None])[0]
                def rank(mu,err):
                    a=eng.score(([0,len(menu),len(menu)],menu),mu[None,None],err[None,None],np.array([0]),False)[0,0]
                    return menu[int(a[3])],bool(a[0]>tau)
                dq,A=rank(p,e)
                ds,_=rank(center,shared)
                dn=menu[np.argmin(r.lengths(menu-center))]
                dp,Ap=rank(p,pool)
                cache[key]=(dq,ds,dn,dp,A,Ap)
            dq,ds,dn,dp,A,Ap=cache[key]
            g=[np.asarray([impl.gain(u,v)/1000]) for v in (dq,ds,dn,dp)]
            ans=impl.contrast(np.array([A]),np.array([Ap]),*g,dq[None],ds[None],dp[None])
            evidence.append([ans[t][0] for t in ('scoring','shape','change','gate')])
        actual=np.mean(evidence,axis=0)
        obs=actual[2:] if i==3 else actual[:len(expected)]
        close(50,'signed display case '+str(i+1),np.round(obs,4),expected,0.)
        if i==2:
            wrong=obs.copy();wrong[-1]=0
            close(50,'negative pool replaced by common',np.round(wrong,4),expected,0.,False)
        if i==3:
            gap=abs(evidence[0][2]+evidence[0][3])
            log(49,'negative use A for both executed displacements',gap,'exceeds wrong zero bound',gap>0)

def accounting(cols,where):
    maxima=r.verify_accounting(cols)
    for key,v in maxima.items():log(key[:2],where+' '+key,v,'<= 1e-8 mm',v<=1e-8)
def paired_draws(impl,cells):
    result=impl.bands(cells)
    for i,c in enumerate(cells):accounting(c.stats,'seed '+str(i))
    accounting(result.rep,'replaceable draws')
    accounting(result.allrep,'all draws')
    for k in ('F1','question2'):
        changed=dict(result.rep);changed[k]=changed[k].copy();changed[k][1]+=1
        v=r.verify_accounting(changed)['46_i' if k=='F1' else '49_ii']
        log(46 if k=='F1' else 49,'negative one draw',v,'> 1e-8 mm',v>1e-8)
    # Regenerate draws independently and re-index explicitly, including repeats.
    mask=cells[0].repl
    draw=np.random.Generator(np.random.PCG64(20261115)).integers(0,len(mask),(2000,len(mask)))
    for name in ('F1','old','I','question1','question2','shape_limit','second_limit'):
        v=np.mean([c.stats[name] for c in cells],axis=0)
        ref=np.asarray([math.fsum(v[g])/mask[g].sum() for g in draw])
        close(46 if name in ('F1','old','I') else 49,'paired '+name,ref,result.rep[name][1:],1e-8)

def companions(impl,eng):
    def check(c,a,t,pairs,rows,desc,o,odd):
        z,d=c.z,c.z.d
        ix=np.flatnonzero(d.repl & (d.fold==a))
        ch=o.chosen[a][0];k=ch['kappa']
        al,la=ch['alpha'],ch['lam']
        K=frozenset([a]);tr=np.flatnonzero(d.repl&(d.fold!=a))
        p=-la*c.pred[a,al][ix]
        if not k:
            same(48,'point actions',desc['keys'],np.tile(o.idx[0,ix],(4,1)))
            same(48,'point flag',desc['Ap'],o.act[0,ix])
        else:
            e=-c.R[K]+la*c.donor_pred(K,al)
            def nearest(i):
                return sorted(tr,key=lambda v:(abs(d.v0[v]-d.v0[i]),d.window_id[v]))[:201]
            local=np.stack([e[nearest(i)] for i in tr])
            residual=e[tr]-eng.median(local)
            shared=residual-eng.median(residual[None])[0]
            log(48,'common error identity',desc['shared'],impl.digest(shared),desc['shared']==impl.digest(shared))
            changed=shared.copy();changed[0,0,0]+=.01
            log(48,'negative one common entry',impl.digest(changed),'different',desc['shared']!=impl.digest(changed))
            same(48,'pool own flag at Q threshold',desc['Ap'],desc['ps'][:,0]>ch['tau'])
            same(48,'selection flag',o.act[0,ix],o.score[0,ix]>ch['tau'])
            for j,i in enumerate(ix):
                cloud=e[nearest(i)]+p[j]
                x=desc['x'][j]
                menu=impl.deltas(z,i)
                def expected(T):return np.argmin([r.lengths(T-v).mean() for v in menu])
                ref=np.array([expected(cloud),expected(x+shared),expected(x[None]),expected(p[j]+e[tr])])
                same(48,'common menu and center',desc['keys'][:,j],ref)
                bounds(47,cloud,x,menu,pairs[0].sc[1,ch['par'],i]-o.score[0,i])
    return check

def worlds(impl,eng,make):
    labels=[]
    def support(values):return set(values)=={0,1}
    for world in ['null','direct','menu','both','skew']:
        if world=='skew' and support(labels):break
        cells=[]
        for seed in (20261006,20261007,20261008):
            z=make(460,seed,world)
            if world=='null':z.E[:]=0
            if world=='direct':
                # A translation outside the span of all swaps. Make every legal action purely lateral.
                z.E[:,:,1]=0.
                for i,act in z.acts.items():act['Y'][:,:,0]=z.Y0[i,:,0]
            if world=='menu':
                # Keep the latent action, remove the predictive feature tied to the base signal.
                z.X[:,0]=0.
            v=impl.calculate(z,eng,trace=companions(impl,eng))
            cells.append(v)
            labels.extend(row['kappa'] for fold in v.main.chosen for row in fold)
            log(45,world+' '+str(seed),len(v.main.chosen),5,len(v.main.chosen)==len(v.odd.chosen)==5)
        paired_draws(impl,cells)
    log(45,'kappa support',set(labels),{0,1},support(labels))
    disconnected=[0 for _ in labels]
    log(45,'negative disconnected kappa',set(disconnected),'fails required support',not support(disconnected))


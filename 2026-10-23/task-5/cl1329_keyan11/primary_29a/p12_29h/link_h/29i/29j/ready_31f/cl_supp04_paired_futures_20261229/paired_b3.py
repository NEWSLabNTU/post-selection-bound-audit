"""SUPP04 r5 L42-150 and L183. NumPy for fitting and inference. A synchronous local CPU worker for distances."""
import subprocess,struct,json,math,gc
from concurrent.futures import ThreadPoolExecutor
from base import *
class Engine:
    def __init__(self):
        self.worker=subprocess.Popen([os.environ['PAIR_PWSH'],'-NoLogo','-NoProfile','-NonInteractive','-File',str(HERE/'worker.ps1')],
            stdin=subprocess.PIPE,stdout=subprocess.PIPE,creationflags=subprocess.CREATE_NO_WINDOW)
        self.high=0
        self.gap=0
        self.count=0
    def __enter__(self):return self
    def __exit__(self,*args):
        p=self.worker
        if p.poll() is None:
            p.stdin.write(struct.pack('<i',0))
            p.stdin.close()
        p.stdout.close()
        status=p.wait()
        if status:raise RuntimeError(('worker exit',status))
    def send(self,*arr):
        for x in arr:self.worker.stdin.write(memoryview(np.ascontiguousarray(x)).cast('B'))
    def recv(self,shape):
        p=self.worker
        p.stdin.flush()
        r=np.empty(shape)
        if p.stdout.readinto(r)!=r.nbytes:raise RuntimeError(('short stream',p.poll()))
        self.high=max(self.high,struct.unpack('<q',p.stdout.read(8))[0])
        return r
    def median(self,t):
        t=np.ascontiguousarray(t,dtype=np.float64)
        g,n=t.shape[:2]
        assert t.shape==(g,n,30,2)
        self.send(np.int32([3,g,n]),t)
        x=self.recv((g,61))
        if not np.all(x[:,60]*1000<=.001):raise ArithmeticError(('median',x[:,60].max()))
        return x[:,:60].reshape(g,30,2)
    def score(self,packed,prior,errors,grp,both=True):
        cuts,menu=packed
        n,h=prior.shape[:2]
        H,G,J=errors.shape[:3]
        assert H==h and prior.shape==(n,h,30,2) and errors.shape==(h,G,J,30,2)
        assert menu.shape==(cuts[-1],30,2) and len(cuts)==2*n+1 and len(grp)==n and max(grp)<G
        assert not both or J==201
        self.send(np.int32([1 if both else 2,n,h,G,J]),np.int32(grp),np.int32(cuts),
                  np.float64(menu),np.float64(prior),np.float64(errors))
        if not both:return self.recv((n,h,5))
        r=self.recv((n,h,2,66))
        bounds=r[...,5]
        if not np.all(bounds<=.001):raise ArithmeticError(('translated median',bounds.max()))
        self.gap=max(self.gap,float(bounds.max()))
        self.count+=bounds.size
        return r
def pack(z,recv,borrow=True):
    cuts=[0]
    rows=[]
    for i in recv:
        for k in (i,z.donor[i] if borrow else -1):
            if k>=0:
                rows.append(deltas(z,k))
                cuts.append(cuts[-1]+len(rows[-1]))
            else:cuts.append(cuts[-1])
    return np.int32(cuts),np.concatenate(rows)
def prior_errors(c,K,recv,params=PAR):
    # p_i=-lambda*rhat_i. epsilon_j= -R_of[K,j] - p_j. Group by identical donor order only.
    d=c.z.d
    b=int(d.fold[recv[0]])
    if not np.all(d.fold[recv]==b) or b not in K:raise ValueError('receiver fold')
    a=next(iter(K-{b}),b)
    rank=c.nearest(K,recv)
    labels,group=np.unique(rank,axis=0,return_inverse=True)
    group=group.reshape(-1)
    p=np.empty((len(recv),len(params),30,2))
    eps=np.empty((len(params),len(labels),201,30,2))
    for al in dict.fromkeys(x[0] for x in params):
        base=c.donor_pred(K,al)
        for j,(alpha,la) in enumerate(params):
            if alpha!=al:continue
            p[:,j]=-la*c.pred[a,al][recv]
            eps[j]=-c.R[K][labels]+la*base[labels]
    return p,eps,group,rank
def block(c,eng,K,recv,params=PAR):
    p,eps,g,rank=prior_errors(c,K,recv,params)
    rows=eng.score(pack(c.z,recv),p,eps,g)
    return rows,rank
def multi(c,eng,a):
    d=c.z.d
    pairs=[table(d.n),table(d.n)]
    ids={}
    for b in range(5):
        recv=np.flatnonzero(d.repl & (d.fold==b))
        K=Z.model_key(a,b)
        # Keep all 40 pairs. Chunk receivers to bound the size of the array on arbitrary speed grids.
        order=[]
        for part in np.array_split(recv,max(1,math.ceil(len(np.unique(d.v0[recv]))/24))):
            out,rank=block(c,eng,K,part)
            order.append(rank)
            for side,t in enumerate(pairs):
                scores=out[:,:,side]
                t.sc[:,:,part]=scores[:,:,:3].transpose(2,1,0)
                t.j[0,:,part]=scores[:,:,3].astype(np.int64)
                t.j[2,:,part]=scores[:,:,4].astype(np.int64)
                center=scores[:,:,6:].reshape(len(part),40,30,2)
                if b==a:
                    if not hasattr(t,'med'):t.med=np.empty((40,len(recv),30,2))
                    t.med[:,np.searchsorted(recv,part)]=center.transpose(1,0,2,3)
                residual=c.R[K][part]
                t.g[1,:,part]=Q.corr_gain(residual[:,None],-center)
                for arm in (0,2):
                    for row,i in enumerate(part):
                        k=i if arm==0 else c.z.donor[i]
                        if k<0:continue
                        t.g[arm,:,i]=Q.corr_gain(residual[row],-deltas(c.z,k)[t.j[arm,:,i]])
        seq=np.concatenate(order)
        ids[b]=[digest(recv),digest(seq),digest(seq[:,::2])]
    return pairs,ids

def n6(c):
    # Restricted to the N6 branch of the original program. Receives the identical R_of and strata.
    z=c.z
    d=z.d
    fit={}
    for k in Z.all_keys(2):
        m=c.train[k]
        st=P.stratum_p10(d.v0,P.decile_cuts(d.v0[m]))
        fit[k]=(K9.n6_fit(c.R[k][m],st[m]),st)
    inc=np.zeros(d.n);on=np.zeros(d.n,bool);choices=[]
    for a in range(5):
        tr=np.flatnonzero(d.repl & (d.fold!=a))
        te=np.flatnonzero(d.repl & (d.fold==a))
        r=c.residual(a)
        V=np.zeros_like(z.E);mk=np.zeros(d.n);has=np.zeros(d.n,bool)
        for b in range(5):
            h,st=fit[Z.model_key(a,b)]
            m=(d.fold==b)&d.repl
            V[m],mk[m],has[m]=K9.n6_lookup(h,st[m])
        rows=[]
        def corr(al,kp,ix):
            ip=K9.n6_inner(c.pred[a,al][ix],V[ix])
            x,s,ok=K9.n6_corr(ip,V[ix],mk[ix],has[ix],kp)
            return Q.corr_gain(r[ix],x),K9.gate_nan(s,ok)
        for al in K9.ALPHAS:
            for kp in K9.KAPPAS:
                g,s=corr(al,kp,tr)
                rows.extend(dict(row,alpha=al,p=kp) for row in Z.grid_candidates(GRID,d,s,g,tr,d.fold!=a))
        ch=K9.select_step(rows,TOL);choices.append(ch)
        g,s=corr(ch['alpha'],ch['p'],te)
        inc[te],on[te]=W.gated(g,s,ch['tau'])
    return inc,on,choices

def L(x):
    return np.linalg.norm(x,axis=-1).mean(axis=-1)*1000
def gain(u,x):return L(u)-L(u-x)
def contrast(A,Ap,gq,gs,gn,gp,dq,ds,dp):
    scale=A.astype(float);pool=Ap.astype(float)
    return dict(scoring=scale*(gs-gn),shape=scale*(gq-gs),question1=scale*(gq-gn),
                change=scale*(gq-gp),gate=(scale-pool)*gp,question2=scale*gq-pool*gp,
                shape_limit=scale*L(dq-ds),second_limit=L(scale[:,None,None]*dq-pool[:,None,None]*dp),
                forced= gq-gn)
def common_errors(c,K,al,la,eng):
    ix=c.indices(K)
    e=-c.R[K]+la*c.donor_pred(K,al)
    order=c.nearest(K,ix)
    groups,back=np.unique(order,axis=0,return_inverse=True)
    local=np.concatenate([eng.median(e[g]) for g in np.array_split(groups,max(1,math.ceil(len(groups)/128)))])
    centered=e[ix]-local[back.reshape(-1)]
    pivot=eng.median(centered[None])[0]
    return e[ix],centered-pivot
def extra(c,eng,a,q,win,side=0):
    d,z=c.z.d,c.z
    ix=np.flatnonzero(d.repl & (d.fold==a))
    K=frozenset([a])
    al,la,j,k=q['alpha'],q['lam'],q['par'],q['kappa']
    p=-la*c.pred[a,al][ix]
    x=win.med[j] if k else p
    bank=np.zeros((1,30,2)); shared=bank
    if k:
        bank,shared=common_errors(c,K,al,la,eng)
        rows=pack(z,ix,False)
        group=np.zeros(len(ix),dtype=np.int32)
        cs=eng.score(rows,x[:,None],shared[None,None],group,False)[:,0]
        ps=eng.score(rows,p[:,None],bank[None,None],group,False)[:,0]
    return ix,x,shared,(cs if k else None),(ps if k else None)
def companion(c,eng,a,o,old,win,*,qr=None):
    d,z=c.z.d,c.z
    q=o.chosen[a][0]
    k,j=q['kappa'],q['par']
    ix,x,sh,cs,ps=extra(c,eng,a,q,win)
    A=o.act[0,ix]
    Ap=ps[:,0]>q['tau'] if k else A.copy()
    dq=o.action[0,ix]
    ds,dn,dp=(dq.copy() for _ in range(3))
    u=-c.R[frozenset([a])][ix]
    nearest_score=o.score[0,ix].copy()
    bp=np.zeros(len(ix))
    qlen=np.empty(len(ix))
    keys=np.tile(o.idx[0,ix],(4,1))
    if k:
        _,eps,grp,_=prior_errors(c,frozenset([a]),ix,[(q['alpha'],q['lam'])])
    for r,i in enumerate(ix):
        menu=deltas(z,i)
        dist=L(menu-x[r])
        qlen[r]=dist.min()
        if k:
            js,jn,jp=int(cs[r,3]),int(np.argmin(dist)),int(ps[r,3])
            keys[1:,r]=js,jn,jp
            ds[r],dn[r],dp[r]=menu[js],menu[jn],menu[jp]
            t=eps[0,grp[r]]-q['lam']*c.pred[a,q['alpha']][i]
            nearest_score[r]=gain(t,dn[r]).mean()
            bp[r]=o.score[0,i]-nearest_score[r]
    gq,gs,gn,gp=(gain(u,v) for v in (dq,ds,dn,dp))
    gq=o.raw[0,ix]
    if not k:gs=gn=gp=gq
    ch=contrast(A,Ap,gq,gs,gn,gp,dq,ds,dp)
    rp=A*gain(u,x)
    cost=(win.sc[1,j,ix] if k else old.score[1,ix])-o.score[0,ix]
    if not k:
        cost=W.gate_score(x)-o.score[0,ix]
        rp=A*Q.corr_gain(-u,-x)
    diff=o.gain[0,ix]-rp
    better=nearest_score>q['tau']
    ch.update(mismatch=diff+A*cost,negative_cost=-(A*cost),retuning=rp-o.gain[1,ix],matched=diff,
              menu_cost=cost,recovered=bp,nearest_cost=cost+bp,q=qlen,
              near_on=A&better,near_off=A&~better,near_on_value=ch['question1']*better,
              near_off_value=ch['question1']*~better,near_off_Q=o.gain[0,ix]*~better,
              pool_on=Ap,pool_gain=Ap*gp,unrestricted_at_Q=rp,kappaQ=np.full(len(ix),k))
    if qr is not None:
        # Original seed order. Menu ordinals precede both gates, including when closed.
        if (np.any(keys<0) or not np.isfinite(o.score[:2,ix]).all()
                or not np.isfinite(o.gain[:2,ix]).all()
                or not np.isfinite(o.action[:2,ix]).all()
                or (k and not np.isfinite(ps[:,0]).all())):
            raise Missing('incomplete Q/R record')
        for name,row in zip(('id_Q','id_common','id_near','id_pool'),keys):
            qr[name][ix]=row
        # R uses its own fitted action and gate. x belongs to the matched comparison.
        left,right=np.where(o.act[:2,ix,None,None],o.action[:2,ix],0.)
        qr['Q_mm'][ix],qr['R_mm'][ix]=L(left),L(right)
        qr['QR_mm'][ix]=L(left-right)
        qr['Q_near_pre_mm'][ix]=L(dq-dn)
        qr['Q_pool_pre_mm'][ix]=L(dq-dp)
        qr['present'][ix]=True
    return ix,ch,dict(keys=keys,shared=digest(sh),x=x,Ap=Ap,ps=ps,cs=cs)
def calculate(z,eng,verbose=False,trace=None,*,retain_qr=None):
    start=time.perf_counter()
    d=z.d
    qr=None
    if retain_qr is not None:
        if trace is not None:
            raise ValueError('no debug callback during Q/R retention')
        domain,model,seed=retain_qr
        if domain!='WOMD' or model not in ('AutoBot','Wayformer','DenseTNT','NDPNet') or seed not in common.SEEDS:
            raise ValueError('Q/R retention scope')
        # Private per-seed columns for the existing label-level store only. Never enter bands.
        qr=dict(window_id=d.window_id,repl=d.repl,fold=d.fold,present=np.zeros(d.n,bool))
        for name in ('id_Q','id_common','id_near','id_pool'):
            qr[name]=np.full(d.n,-1,dtype=np.int64)
        for name in ('Q_mm','R_mm','QR_mm','Q_near_pre_mm','Q_pool_pre_mm'):
            qr[name]=np.full(d.n,np.nan)
    c=Cross(z)
    old,o,odd=(blank(d.n) for _ in range(3))
    stats={};ranklog={}
    if verbose:say('Cross seconds',time.perf_counter()-start,'peak',peak())
    with ThreadPoolExecutor(max_workers=3) as pool:
        other=pool.submit(n6,c)
        for a in range(5):
            stamp=time.perf_counter()
            first=pool.submit(single,c,a)
            pairs,ranklog[a]=multi(c,eng,a)
            if verbose:say('multi',a,'seconds',time.perf_counter()-stamp,'peak',peak(),eng.high,'bound mm',eng.gap)
            t=first.result()
            orig=candidates(d,a,t,0)
            apply(c,a,old,[t],orig)
            cand=[]
            for out,batch in zip((o,odd),pairs):
                # All 960 candidates per arm and run. The identical point-mass subgrid is shared.
                rows=[l+r for l,r in zip(orig,candidates(d,a,batch,1))]
                apply(c,a,out,[t,batch],rows,batch.med)
                cand.append(rows)
            ix,ch,desc=companion(c,eng,a,o,old,pairs[0],qr=qr)
            if trace is not None:trace(c,a,t,pairs,cand,desc,o,odd)
            for key,value in ch.items():
                stats.setdefault(key,np.zeros(d.n))[ix]=value
            if verbose:say('fold',a,'of 5 seconds',time.perf_counter()-stamp,'winner k',[[v['kappa'] for v in h.chosen[a]] for h in (o,odd)],'peak bytes',peak(),eng.high)
            del pairs,t,first,batch,cand,desc
        ninc,nact,nchoices=other.result()
    f1=o.gain[0]-o.gain[1]
    f2=o.gain[0]-old.gain[0]
    f3=o.gain[1]-old.gain[1]
    stats.update(F1=f1,F2=f2,F3=f3,F4=o.gain[0]-o.gain[2],I=f2-f3,old=old.gain[0]-old.gain[1],
            Q_vs_CG=o.gain[0]-old.gain[1],Q_vs_N6=o.gain[0]-ninc,F1_101=odd.gain[0]-odd.gain[1],N6=ninc,N6_act=nact)
    for b,name in enumerate(ARMS):
        stats[name]=o.gain[b];stats[name+'_act']=o.act[b]
        stats[name+'_sim']=np.where(o.act[b],o.score[b],0.)
        stats[OLD[b]]=old.gain[b];stats[OLD[b]+'_act']=old.act[b]
    result=NS(stats=stats,main=o,old=old,odd=odd,n6=nchoices,ranks=ranklog,keys=common.ids_digest(d.window_id),repl=d.repl)
    if qr is not None:
        if not np.array_equal(qr['present'],d.repl):
            raise Missing('missing eligible Q/R row')
        # Reuse signed gated gains, original gates and both registered bounds.
        qr.update({name:stats[name] for name in ('Q','R','Q_act','R_act','shape_limit','second_limit')})
        qr['pool_on']=stats['pool_on'].astype(bool)
        result.qr=qr  # Use the original (domain, model, seed) key in the protected store.
    return result
def bands(cells,*,shared=None):
    # Rows are scene keys common to the three seeds. Use the original shared prefix, never three independent samples.
    assert len(cells)==3 and len(set(c.keys for c in cells))==1
    mask=cells[0].repl
    assert all(np.array_equal(c.repl,mask) for c in cells)
    keys=list(cells[0].stats)
    values=np.stack([np.column_stack([c.stats[k] for k in keys]) for c in cells]).mean(axis=0)
    n=len(mask)
    if shared is None:
        draw=np.random.Generator(np.random.PCG64(common.MATRIX_SEED)).integers(0,n,(common.PREFIX_ROWS,n))
    else:
        # Same ordered scenes and prefix as the original fit. No new draw.
        draw=np.asarray(shared)[:common.PREFIX_ROWS]
        if (draw.shape!=(common.PREFIX_ROWS,n) or draw.dtype.kind not in 'iu'
                or draw.min()<0 or draw.max()>=n):
            raise ValueError('shared scene prefix')
        draw=draw.astype(np.int64,copy=False)
    count=np.stack([np.bincount(row,minlength=n) for row in draw]).astype(float)
    count=np.vstack((np.ones(n),count))
    denom=count@mask.astype(float)
    total=count@values
    means=np.divide(total,denom[:,None],out=np.full_like(total,np.nan),where=denom[:,None]>0)
    allwin=total/n
    def summarize(m):
        return {k:[float(m[0,i]),*np.quantile(m[1:,i],common.LEVEL['P95']).tolist()] for i,k in enumerate(keys)}
    data=summarize(means)
    # SUPP04 L124,146. Keep the zero-extended totals above. For each Q-active
    # subgroup divide its own sum by its own seed-averaged membership at each draw.
    groups={}
    if 'near_on' in keys:
        by_name=dict(zip(keys,total.T))
        for name in ('near_on','near_off'):
            size=by_name[name]
            fields={'question1':by_name[name+'_value']}
            if name=='near_off':
                fields['Q']=by_name['near_off_Q']
            rep,summary={},{}
            for field,num in fields.items():
                val=np.divide(num,size,out=np.full_like(num,np.nan),where=size>0)
                rep[field]=val
                # No imputation and no shortened resampling set for an empty group.
                point=float(val[0]) if np.isfinite(val[0]) else None
                interval=(np.quantile(val[1:],common.LEVEL['P95']).tolist()
                          if point is not None and np.isfinite(val[1:]).all() else [None,None])
                summary[field]=[point,*interval]
            groups[name]=NS(denom=size,rep=rep,summary=summary)
    # L183,202. Both unrounded bands remain available even when the calls differ.
    def state(v):
        if not np.isfinite(v).all():return None
        return '+' if v[1]>0 else '-' if v[2]<0 else '?'
    s201,s101=state(data['F1']),state(data['F1_101'])
    agreement=None if None in (s201,s101) else s201==s101
    winner={'+':'Q','-':'R'}.get(s201) if agreement else None
    return NS(summary=data,all=summarize(allwin),rep=dict(zip(keys,means.T)),allrep=dict(zip(keys,allwin.T)),
              denom=denom,draw=digest(draw),groups=groups,agreement=agreement,
              f1_201=s201,f1_101=s101,f1_winner=winner)


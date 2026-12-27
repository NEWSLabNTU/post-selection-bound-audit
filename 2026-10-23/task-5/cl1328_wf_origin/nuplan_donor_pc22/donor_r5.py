"""WF nuPlan 7b supplementary 3(a), private PC candidate, no I/O or approval.
Trusted host alone retains the original arrays before finish,
checks full support, identity, actual commit and exclusive use, then invokes compute.
Never construct a second join. Use only WF31's pinned cl240_core as core.
"""
import numpy as np

SEEDS=(20261006,20261007,20261008)

def need(condition):
    if not condition:
        raise ValueError('donor input integrity')

def _draw(si,rank,pool):
    # Plan L42 overrides cl253_core.donor_draw's stream, not its first-call rule.
    rng=np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261208,7,si,rank])))
    return pool[rng.integers(0,len(pool),size=20)]

def _gain(core,origin,options,targets):
    # Optimize separately at EVERY target, then average. Block only the action axis.
    base=core.ade_mm(origin,targets)
    best=base.copy()
    for j in range(0,len(options),128):
        cost=core.ade_mm(options[None,j:j+128],targets[:,None])
        best=np.minimum(best,cost.min(axis=1))
    out=base-best
    need(np.isfinite(out).all() and (out>=0).all())
    return out

def _one(core,keys,days,tiers,y,six,top,swaps,si,rank):
    n=len(keys)
    six=np.asarray(six,dtype=np.float64)
    top=np.asarray(top)
    need(six.shape==(n,6,30,2) and np.isfinite(six).all())
    need(top.shape==(n,) and top.dtype.kind in 'iu' and ((top>=0)&(top<6)).all())
    need(len(swaps)==n)
    origins=six[np.arange(n),top]
    errors=origins-y
    j0=core.ade_mm(origins,y)
    need(np.isfinite(j0).all())
    active=[i for i,t in enumerate(tiers) if t is not None]
    pools=[np.empty(0,dtype=np.int64) for _ in range(n)]
    if active:
        sub=core.donor_pools([tiers[i] for i in active],[days[i] for i in active],
                            j0[active],[keys[i] for i in active])
        ix=np.asarray(active,dtype=np.int64)
        for i,pool in zip(active,sub):pools[i]=ix[pool]
    valid=np.array([len(p)>0 for p in pools],dtype=bool)
    out={k:(np.empty(n,np.float64),np.full(n,np.nan)) for k in ('H','H_nat')}
    for i,pool in enumerate(pools):
        r=np.asarray(swaps[i],dtype=np.float64)
        need(r.ndim==3 and r.shape[1:]==(30,2) and len(r)%31==0 and np.isfinite(r).all())
        targets=y[i:i+1]
        if valid[i]:
            draw=_draw(si,rank[i],pool)
            pseudo=origins[i]-core.scaled_donor_fields(errors[draw],j0[i])
            targets=np.concatenate((targets,pseudo))
        for arm,options in (('H',r),('H_nat',six[i])):
            gains=_gain(core,origins[i],options,targets)
            true,placebo=out[arm]
            true[i]=gains[0]
            if valid[i]:placebo[i]=gains[1:].mean()
    out['pool']=valid
    return out

def support(result,v0):
    """Private masks per seed; never infer empty pool from ~pool alone."""
    speed=np.asarray(v0,dtype=np.float64)
    valid=np.isfinite(speed)&(speed>=0)
    out={}
    for s in SEEDS:
        x=result[s]
        scored=np.isfinite(x['H'][0])
        need(scored.shape==valid.shape==x['pool'].shape)
        for k in ('H','H_nat'):
            need(np.array_equal(np.isfinite(x[k][0]),scored))
            need(np.array_equal(np.isfinite(x[k][1]),x['pool']))
        need(not np.any(x['pool'] & ~(valid & scored)))
        out[s]=dict(scored=scored,speed_invalid=scored & ~valid,
                    empty_pool=scored & valid & ~x['pool'],defined=x['pool'].copy())
    return out

def compute(core,keys,days,v0,y,by_seed,*,eligible=None):
    """Trusted parent authenticates the complete aligned host support before calling.
    keys: full ledger.window_id sequence (SHA-256 hex), never metadata triples. days: vehicle_day.
    y: shared original frame targets [n,30,2] metres. v0: anchor m/s [n].
    by_seed[int]=(S0 six [n,6,30,2], S0 probability winner INDEX [n],
                  sequence of legal R Top1 arrays [31*L_i,30,2], empty [0,30,2]).
    Private output only. H' is NaN outside pool. Use support() to distinguish reasons.
    Any other error is isolated at the caller. No retries or support reordering.
    """
    keys=tuple(keys); days=tuple(days)
    n=len(keys)
    need(n>0 and len(set(keys))==n==len(days) and all(type(k) is str and k for k in keys+days))
    need(all(len(k)==64 and set(k)<=set('0123456789abcdef') for k in keys))
    need(tuple(by_seed)==SEEDS and core.K==31 and core.SCORE_FRAMES==30)
    need(core.R_DONOR==core.N_NEAREST==20 and core.SPEED_CUTS==(.5,5.))
    y=np.asarray(y,dtype=np.float64)
    v0=np.asarray(v0,dtype=np.float64)
    need(y.shape==(n,30,2) and v0.shape==(n,))
    need(not np.any(np.isfinite(v0) & (v0<0))) # finite negative speed violates the input contract
    tiers=[core.speed_tier(v) if np.isfinite(v) else None for v in v0]
    if eligible is None:eligible={s:np.ones(n,bool) for s in SEEDS}
    need(tuple(eligible)==SEEDS)
    rank={i:k for k,i in enumerate(sorted(range(n),key=lambda j:keys[j].encode('utf8')))}
    out={}
    lengths={}
    for j,s in enumerate(SEEDS):
        mask=np.asarray(eligible[s])
        need(mask.dtype==bool and mask.shape==(n,))
        ix=np.flatnonzero(mask)
        six,top,swaps=by_seed[s]
        need(len(six)==len(top)==len(swaps)==n and np.isfinite(y[ix]).all())
        for i in ix:need(lengths.setdefault(i,len(swaps[i]))==len(swaps[i]))
        res={k:(np.full(n,np.nan),np.full(n,np.nan)) for k in ('H','H_nat')}
        res['pool']=np.zeros(n,bool)
        if len(ix):
            v=_one(core,[keys[i] for i in ix],[days[i] for i in ix],[tiers[i] for i in ix],
                   y[ix],np.asarray(six)[ix],np.asarray(top)[ix],[swaps[i] for i in ix],j,[rank[i] for i in ix])
            for arm in ('H','H_nat'):
                for dest,src in zip(res[arm],v[arm]):dest[ix]=src
            res['pool'][ix]=v['pool']
        res['nonfinite_v0']=int(np.count_nonzero(mask & ~np.isfinite(v0)))
        res['empty_pool']=int(np.count_nonzero(mask & np.isfinite(v0) & (v0>=0) & ~res['pool']))
        out[s]=res
    return out

def from_buffers(main,retained,core):
    """Call ONLY after verified primary and choice commits. The trusted parent
    already holds a full original-order sequence of (y, {seed:(t,p,top)}).
    t: original float32 [actions,6,30,2], p: original float32 [actions,6],
    top: original int16 [actions]. Retain separately from S3; no reopen.
    Parent verifies common input binding and owns disposal after ALL consumers.
    """
    need(main.complete and main.next==main.n==len(retained)==len(main.keys))
    need(tuple(main.packages)==SEEDS)
    n=main.n
    y=np.empty((n,30,2),np.float64)
    by={};ids=[];days=[];eligible={}
    for s in SEEDS:
        need(len(main.issues[s])==n and all(r in (None,'mask','nonfinite','missing') for r in main.issues[s]))
        eligible[s]=np.asarray([r is None for r in main.issues[s]],bool)
    for s in SEEDS:
        six=np.empty((n,6,30,2),np.float32)
        winners=np.empty(n,np.int16)
        swaps=[]
        for i,(target,pack) in enumerate(retained):
            w=main.packages[s]['windows'][i]
            row=main.rows[s][i]
            need(row['key']==main.keys[i] and row['window_id']==w['window_id'] and row['vehicle_day']==w['vehicle_day'])
            if s==SEEDS[0]:
                ids.append(w['window_id']);days.append(w['vehicle_day'])
            else:need((ids[i],days[i])==(w['window_id'],w['vehicle_day']))
            if not eligible[s][i]:
                swaps.append(None)
                continue
            need(tuple(pack)==SEEDS and target.shape==(30,2) and target.dtype==np.float64)
            y[i]=target
            L=row['L']
            need(type(L) is int and L==len(w['candidate_ids']))
            t,p,top=pack[s]
            a=len(w['actions'])
            need(a==(32+31*L) if L else 1<=a<=32)
            need(w['actions'][0]['kind']=='S0' and all(v['kind']==('D' if j<32 else 'R')
                 for j,v in enumerate(w['actions'][1:],1)))
            need(t.dtype==p.dtype==np.float32 and t.shape==(a,6,30,2) and p.shape==(a,6))
            need(top.dtype==np.int16 and top.shape==(a,) and np.array_equal(p.argmax(axis=1),top))
            need(np.isfinite(p).all() and (p>=0).all() and (np.abs(p.sum(1,dtype=np.float64)-1)<=1e-6).all())
            six[i]=t[0];winners[i]=top[0]
            swaps.append(t[np.arange(32,a),top[32:]])
        by[s]=six,winners,swaps
    result=compute(core,ids,days,main.v0,y,by,eligible=eligible)
    for s in SEEDS:
        need(np.allclose(result[s]['H'][0][eligible[s]],main.data[s]['H'][eligible[s]],rtol=0,atol=1e-9))
    return result

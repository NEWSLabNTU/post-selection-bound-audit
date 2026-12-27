"""WF nuPlan 7b supplementary 3(a), private PC candidate, no I/O or approval.
Trusted host alone retains the minimal arrays before finish,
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
    pools=core.donor_pools(tiers,days,j0,keys)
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

def compute(core,keys,days,v0,y,by_seed):
    """Trusted parent authenticates the complete aligned host support before calling.
    keys: original serialized window keys, not row numbers. days: vehicle_day.
    y: shared original frame targets [n,30,2] metres. v0: anchor m/s [n].
    by_seed[int]=(S0 six [n,6,30,2], S0 probability winner INDEX [n],
                  sequence of legal R Top1 arrays [31*L_i,30,2], empty [0,30,2]).
    Private output only. pool=False means empty_pool for both arms; H' is NaN.
    Any other error is isolated at the caller. No retries or support reordering.
    """
    keys=tuple(keys); days=tuple(days)
    n=len(keys)
    need(n>0 and len(set(keys))==n==len(days) and all(type(k) is str and k for k in keys+days))
    need(tuple(by_seed)==SEEDS and core.K==31 and core.SCORE_FRAMES==30)
    need(core.R_DONOR==core.N_NEAREST==20 and core.SPEED_CUTS==(.5,5.))
    y=np.asarray(y,dtype=np.float64)
    v0=np.asarray(v0,dtype=np.float64)
    need(y.shape==(n,30,2) and np.isfinite(y).all())
    need(v0.shape==(n,) and np.isfinite(v0).all() and (v0>=0).all())
    tiers=[core.speed_tier(v) for v in v0]
    lens=tuple(len(r) for r in by_seed[SEEDS[0]][2])
    need(all(tuple(len(r) for r in by_seed[s][2])==lens for s in SEEDS))
    rank={i:k for k,i in enumerate(sorted(range(n),key=lambda j:keys[j].encode('utf8')))}
    return {s:_one(core,keys,days,tiers,y,*by_seed[s],j,rank) for j,s in enumerate(SEEDS)}

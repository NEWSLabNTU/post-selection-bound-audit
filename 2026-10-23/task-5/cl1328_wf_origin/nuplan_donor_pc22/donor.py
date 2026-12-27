"""WF nuPlan 7b supplementary 3(a), private PC candidate, no I/O or approval.
Trusted host alone retains a shallow tuple of original S3 buffers before finish,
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

def _sample(row,seed,L):
    y,pack=row
    need(tuple(pack)==SEEDS and y.shape==(30,2) and y.dtype==np.float64 and not y.flags.writeable)
    t,p=pack[seed]
    n=len(t)
    need(n==(32+31*L) if L else 1<=n<=32)
    need(t.shape==(n,6,30,2) and p.shape==(n,6) and t.dtype==p.dtype==np.float32)
    need(not t.flags.writeable and not p.flags.writeable)
    # Original S3 checked finite, probabilities, top1, action order and signed IDs.
    return y,t,p

def _one(main,retained,core,si,seed,keys,rank):
    n=len(keys)
    rows=main.rows[seed]
    ledger=main.packages[seed]['windows']
    need(len(rows)==len(ledger)==len(main.issues[seed])==n)
    days=[]; tiers=[]; origins=np.empty((n,30,2)); errors=np.empty_like(origins)
    for i,(row,w,sample) in enumerate(zip(rows,ledger,retained)):
        need(main.issues[seed][i] is None and row['key']==keys[i])
        need(row['vehicle_day']==w['vehicle_day'] and row['window_id']==w['window_id'])
        L=row['L']
        need(type(L) is int and L==len(w['candidate_ids']))
        y,t,p=_sample(sample,seed,L)
        need(len(t)==len(w['actions']) and w['actions'][0]['kind']=='S0')
        need(all(a['kind']==('D' if j<32 else 'R') for j,a in enumerate(w['actions'][1:],1)))
        days.append(row['vehicle_day'])
        tiers.append(core.speed_tier(main.v0[i]))
        origins[i]=t[0,p[0].argmax()]
        errors[i]=origins[i]-y
    j0=1000.*np.linalg.norm(errors,axis=-1).sum(axis=-1)/30
    need(np.isfinite(j0).all() and np.allclose(j0,main.data[seed]['J'],rtol=0,atol=1e-9))
    pools=core.donor_pools(tiers,days,j0,keys)
    out={'swap':[],'native':[]}
    for i,pool in enumerate(pools):
        y,(t,p)=retained[i][0],retained[i][1][seed]
        y0=origins[i]
        empty=len(pool)==0
        targets=y[None]
        if not empty:
            draw=_draw(si,rank[i],pool)
            pseudo=y0-core.scaled_donor_fields(errors[draw],j0[i])
            targets=np.concatenate((targets,pseudo))
        # No swaps for L=0. In a nonempty pool both swap gains then equal zero.
        top=p[32:].argmax(axis=1)
        swap=t[np.arange(32,len(t)),top].astype(np.float64)
        for arm,options in (('swap',swap),('native',t[0].astype(np.float64))):
            gains=_gain(core,y0,options,targets)
            h=float(gains[0])
            if arm=='swap':
                need(abs(h-main.data[seed]['H'][i])<=1e-9)
            out[arm].append(dict(H=h,H_prime=None if empty else float(gains[1:].mean()),
                                 empty=empty,reason='empty_pool' if empty else None))
    return out

def compute(main,retained,core):
    """Only after authenticated primary private commit. Return original-order private
    rows in mm, never IDs, coordinates, donor indices or scores for individual draws.
    Do not subset failed support or resample. Caller isolates faults and continues (b).
    """
    need(main.complete and main.next==main.n==len(retained)==len(main.keys)>0)
    need(tuple(main.packages)==SEEDS and core.K==31 and core.SCORE_FRAMES==30)
    need(core.R_DONOR==core.N_NEAREST==20 and core.SPEED_CUTS==(.5,5.))
    need(np.isfinite(main.v0).all() and len(main.v0)==main.n)
    keys=tuple(main.keys)
    need(len(set(keys))==main.n and all(type(x) is str and x for x in keys))
    # Plan L42 uses full window KEYS. Not S3's ledger-ID iteration order.
    rank={i:k for k,i in enumerate(sorted(range(main.n),key=lambda j:keys[j].encode('utf8')))}
    return {s:_one(main,retained,core,j,s,keys,rank) for j,s in enumerate(SEEDS)}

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

def _one(core,keys,days,tiers,y,six,top,swaps,si,rank,observer=None,positions=None):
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
            if observer is not None and getattr(observer,"tap",None) is not None and observer.fault is None:
                observer.tap.drawn(observer.seed,positions[i],draw)
            pseudo=origins[i]-core.scaled_donor_fields(errors[draw],j0[i])
            targets=np.concatenate((targets,pseudo))
        for arm,options in (('H',r),('H_nat',six[i])):
            gains=_gain(core,origins[i],options,targets)
            true,placebo=out[arm]
            true[i]=gains[0]
            if valid[i]:placebo[i]=gains[1:].mean()
        # Carry the actual v2 draw, in order, before leaving this window.
        if observer is not None:
            observer.visit(positions[i],origins[i],r,y[i],errors,draw if valid[i] else None)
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

def compute(core,keys,days,v0,y,by_seed,*,eligible=None,observers=None):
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
                   y[ix],np.asarray(six)[ix],np.asarray(top)[ix],[swaps[i] for i in ix],j,[rank[i] for i in ix],
                   None if observers is None else observers[s],ix)
            for arm in ('H','H_nat'):
                for dest,src in zip(res[arm],v[arm]):dest[ix]=src
            res['pool'][ix]=v['pool']
        res['nonfinite_v0']=int(np.count_nonzero(mask & ~np.isfinite(v0)))
        res['empty_pool']=int(np.count_nonzero(mask & np.isfinite(v0) & (v0>=0) & ~res['pool']))
        out[s]=res
    return out

def from_buffers(main,retained,core,*,observers=None):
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
    result=compute(core,ids,days,main.v0,y,by,eligible=eligible,observers=observers)
    for s in SEEDS:
        need(np.allclose(result[s]['H'][0][eligible[s]],main.data[s]['H'][eligible[s]],rtol=0,atol=1e-9))
    return result

# Extra output contract: columns 0/1 match v2 in memory; column 2 is additional.
COLUMNS=('H','H_nat','H_C')
REASONS=('ok','mask','missing','nonfinite','nonfinite_v0','empty_pool','calculation_failure')

def _calibrated(c,p,v,y,errors,draw,box=None):
    # Input metres. Preserve C+(V-P) order. New direction and objective in mm.
    cm=c*1000.
    choices=(c+(v-p))*1000.
    target=y*1000.
    jc=np.linalg.norm(cm-target,axis=1).mean()
    if draw is None:
        targets=target[None]
    else:
        e=errors[draw]*1000.
        norm=np.linalg.norm(e,axis=2).mean(axis=1)
        need(norm.shape==(20,) and (norm>0).all())
        u=e/norm[:,None,None]
        pseudo=cm-jc*u
        need(np.allclose(np.linalg.norm(cm-pseudo,axis=2).mean(axis=1),jc,atol=1e-9,rtol=0))
        targets=np.concatenate((target[None],pseudo))
    # The unchanged trajectory participates even with an empty menu.
    best=np.full(len(targets),jc)
    for j in range(0,len(choices),128):
        loss=np.linalg.norm(choices[None,j:j+128]-targets[:,None],axis=-1).mean(axis=-1)
        best=np.minimum(best,loss.min(axis=1))
    gain=jc-best
    need(np.isfinite(gain).all() and (gain>=0).all())
    if box is not None:box.append((cm,choices,targets[1:],draw))
    return float(gain[0]),np.nan if draw is None else float(gain[1:].mean())

class _Observer:
    def __init__(self,main,s):
        self.main,self.seed=main,s
        self.tap=None
        self.true=np.full(main.n,np.nan)
        self.prime=np.full(main.n,np.nan)
        self.empty=np.zeros(main.n,bool)
        self.fault=None

    def visit(self,i,p,v,y,errors,draw):
        if self.fault is not None:return
        # Original custody/identity conflicts must not be swallowed as arithmetic faults.
        a=self.main.packages[self.seed]['private']
        need(np.array_equal(a['S0'][i],p))
        c=np.asarray(a['C_med'][i],dtype=np.float64)
        need(c.shape==(30,2) and np.isfinite(c).all())
        need(abs(1000.*np.linalg.norm(c-y,axis=1).sum()/30-self.main.data[self.seed]['C-med'][i])<=1e-9)
        self.empty[i]=len(v)==0
        box=[]
        try:
            with np.errstate(over='raise',invalid='raise',divide='raise'):
                self.true[i],self.prime[i]=_calibrated(c,p,v,y,errors,draw,box)
        except (ArithmeticError,ValueError) as exc:
            # Preserve the legacy numerical need() failures inside _calibrated.
            # Binding exceptions (including ValueError subclasses) must escape.
            if isinstance(exc,ValueError) and (type(exc) is not ValueError or
                    exc.args!=('donor input integrity',)):
                raise
            # Do not retain a traceback or shrink the eligible set after an error.
            self.fault=(type(exc).__name__,'_calibrated')
            self.true.fill(np.nan)
            self.prime.fill(np.nan)
            if self.tap is not None:
                self.tap.failed(self.seed,i,draw,self.fault)
        if self.fault is None and self.tap is not None:
            self.tap.window(self.seed,i,*box.pop(),self.prime[i])

    def finish(self,original,masks):
        scored=masks['scored']
        why=np.array([0 if r is None else REASONS.index(r) for r in self.main.issues[self.seed]],np.uint8)
        why[masks['speed_invalid']]=4
        why[masks['empty_pool']]=5
        reason=np.repeat(why[:,None],3,axis=1)
        if self.fault is None:
            need(np.array_equal(np.isfinite(self.true),scored))
        else:
            reason[scored,2]=6
        prime=np.column_stack((original['H'][1],original['H_nat'][1],self.prime))
        valid=reason==0
        need(np.array_equal(valid,np.isfinite(prime)) and np.isnan(prime[~valid]).all())
        return dict(H_C=self.true,prime=prime,valid=valid,reason=reason,
                    empty_menu=int(self.empty.sum()) if self.fault is None else None,fault=self.fault)

def run(main,retained,core,*,tap=None):
    """Sole combined call, replaces the separate donor_r5.from_buffers invocation.
    Only after verified prior commits. No persistence, auth or key serialization.
    Only prime/valid/reason are the proposed new per-window retention fields;
    the parent separately authenticates key order and seed, then disposes buffers.
    """
    for s in SEEDS:
        pkg=main.packages[s]
        need(pkg['system']==s and len(pkg['windows'])==main.n)
        need(pkg['private']['window_id']==tuple(w['window_id'] for w in pkg['windows']))
    observers={s:_Observer(main,s) for s in SEEDS}
    for observer in observers.values():observer.tap=tap
    original=from_buffers(main,retained,core,observers=observers)
    masks=support(original,main.v0)
    return original,{s:observers[s].finish(original[s],masks[s]) for s in SEEDS}

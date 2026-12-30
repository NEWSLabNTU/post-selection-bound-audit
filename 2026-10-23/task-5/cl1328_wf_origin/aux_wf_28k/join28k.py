"""CL787 and CL807 per-window handoff to the 28J estimators. Pure in memory.

No shard reader, state, grant, side effects, threshold choice or signal to
launch. Pass only bound, already-verified inputs inside the authorized process.
The caller is responsible for original gate decisions, custody, and one use.
"""
from collections import namedtuple
from math import fsum, isfinite
import numpy as np
import noise28j as j
import paired28j as stats
from wire28k import FIRST, CURVE, SEEDS, require, match_record, header_only, bind_indices

# Inputs from the existing decoder in the SAME invocation. A row is a
# selected cache frame, one target and a map from this batch's route to
# the original (record, arrays) pair or None for an omitted search shard.
Window = namedtuple("Window","frame target original positive")
# Bind the original ledger read to the precise expected cache window.
LedgerRow = namedtuple("LedgerRow","window_id shard_sha256 predictions")
Picked = namedtuple("Picked","frame physical")
Sources = namedtuple("Sources","seed layout cache windows picks")
Missing = namedtuple("Missing","seed reason")
Pair = namedtuple("Pair","native noisy")
Unit = namedtuple("Unit","kind seed layout source search pairs")
Fields = ('trajectory','probability','top1')


def losses(arrays, y, n, full):
    """Same Top-1 rule as readers39.native. Return mm, no trajectory retention."""
    require(type(arrays) is dict and set(arrays)==set(Fields),'ARRAY_KEYS')
    t,p,m=(arrays[k] for k in Fields)
    for a,dims,dtype in ((t,(n,6,60,5) if full else (n,6,30,2),np.float32),
                         (p,(n,6),np.float32),(m,(n,),np.int16)):
        require(type(a) is np.ndarray and a.dtype==dtype and a.shape==dims and np.isfinite(a).all(),'ARRAY')
    require((p>=0).all() and np.allclose(p.astype(float).sum(1),1.,atol=1.e-6,rtol=0.)
            and np.array_equal(p.argmax(1),m),'TOP1')
    pred=t[np.arange(n),m,:30,:2].astype(np.float64)
    val=1000.*np.linalg.norm(pred-y,axis=-1).mean(axis=-1)
    require(np.isfinite(val).all(),'LOSS')
    return val


def clean(mode,row,c,formal,y,kind):
    """No implicit fallback. An authorized pre-projected first row, the
    same-process native ledger or the minimal approved curve base only.
    """
    if mode=='BASE':
        require(kind=='W07','NEED_GRID')
        frame,b,h=row
        require(frame==c.frame and isfinite(b) and isfinite(h) and 0<=h<=b and
                (c.outs or h==0.),'BASE')
        return j.Scores(float(b),None,float(h),None)
    if mode=='FIRST':
        sid,slots,outs,keys,values=row  # paired_r3:31, NOT an entire reduced member
        require((sid,tuple(slots),tuple(outs))==(c.frame.recording_id,c.slots,c.outs),'FIRST_ID')
        expected=tuple((j.ORD.index(k[0]),)+k[1:] for k in j.menu(c))
        require(j.same_keys(tuple(keys),expected),'FIRST_KEYS')
    elif mode=='LEDGER':
        require(type(row) is LedgerRow and row.window_id==c.frame.window_id
                and row.shard_sha256==formal['shard_sha256'],'LEDGER_BINDING')
        require(type(row.predictions) is tuple and len(row.predictions)==3,'LEDGER_FIELDS')
        values=losses(dict(zip(Fields,row.predictions)),y,len(formal['actions']),True)
    else:
        raise ValueError('NO_SOURCE')
    return j.score(j.menu(c),values)


def search_row(base,method,L,loss):
    if L==0:
        return dict(h=base.peak,P=0.,signed=0.,worst=0.,available=False)
    gain=base.native-loss
    row=dict(h=base.peak,P=max(0.,float(gain.max())),signed=fsum(gain)/len(gain),
             worst=max(0.,-float(gain.min())),available=True)
    if L>=32:
        sub=gain.reshape(31,L)[:,:32] if method=='N1' else gain[:992]
        row['aligned']=max(0.,float(sub.max()))
    return row


def consume(bound,mode,rows):
    """One admitted seed and ONE batch, final order, one in-memory window at a time.

    Formal predictions are only needed in LEDGER mode. FIRST supplies already
    verified Top-1 rows. The two inputs may never be substituted after failure.
    """
    bound=bind_indices(bound.plan,bound.formal,bound.shares,
        tuple(dict(ordinal=c.frame.ordinal,window_id=c.frame.window_id,
                   input_sha256={'%s_a%d'%r[:2]:v for r,v in ev.items()})
              for c,ev in zip(bound.layout.cache,bound.evidence)),
        # Roster already checked against the caller's final ordering by bind_indices.
        Roster(tuple(bound.layout.cache[i].frame.recording_id for i in bound.layout.selected),
               bound.layout.selected))
    plan=bound.plan
    seed=plan.pins.seed
    require(mode in ('FIRST','LEDGER') or (plan.kind=='W07' and mode=='BASE'),'NEED_GRID')
    series={r:[] for r in plan.routes if r[0]!='N2'}
    pairs={r:[] for r in plan.routes if r[0]=='N2'}
    picks=[]
    frames=[]
    stream=iter(rows)
    for i in bound.layout.selected:
        c=bound.layout.cache[i]
        x=next(stream,None)
        require(type(x) is Window and x.frame==c.frame and type(x.frame.ordinal) is int,'FRAME')
        require(type(x.positive) is dict and set(x.positive)==set(plan.routes)
                and all(type(r[1]) is int for r in x.positive),'ROUTES')
        y=x.target
        require(type(y) is np.ndarray and y.shape==(30,2) and y.dtype==np.float64 and
                np.isfinite(y).all(),'TARGET_SHAPE')
        b=clean(mode,x.original,c,bound.formal['windows'][i],y,plan.kind)
        frames.append(c.frame)
        if plan.kind=='W06':
            picks.append(Picked(c.frame,b.winner.physical))
        for r in plan.routes:
            item=x.positive[r]
            if item is None:
                require(match_record(bound,r,i,None)==0,'NO_RECORD')
                val=None
            else:
                record,arrays=item
                n=match_record(bound,r,i,record)
                require(n>0,'EXTRA_RECORD')
                val=losses(arrays,y,n,r[0]=='N2')
            if r[0]=='N2':
                pairs[r].append(Pair(b,j.score(j.menu(c),val)))
            else:
                series[r].append(search_row(b,r[0],len(c.outs),val))
    end=object()
    require(next(stream,end) is end,'EXTRA_FRAME')
    search={r:j.Columns((seed,)+r,tuple(frames),tuple(v),(),(),{}) for r,v in series.items()}
    source=Sources(seed,bound.layout,plan.pins.cache,plan.pins.windows,tuple(picks)) if pairs else None
    return Unit(plan.kind,seed,bound.layout,source,search,{r:tuple(v) for r,v in pairs.items()})


Roster=namedtuple('Roster','ids store')


def incoming(unit,index,statuses):
    """Reprice both ORIGINAL source choices in the one target's two grids.
    All three statuses are explicit. Only winner keys cross the seed boundary.
    """
    require(unit.kind=='W06' and type(index) is int and index in (0,1),'N2_ONLY')
    route=FIRST[2+index]
    require(type(statuses) is tuple and all(type(o) in (Sources,Missing) for o in statuses)
            and tuple(o.seed for o in statuses)==SEEDS,'STATUSES')
    active={}
    missing=[]
    for o in statuses:
        if type(o) is Missing:
            require(o.seed!=unit.seed and type(o.reason) is str and o.reason.strip(),'MISSING')
            missing.append(o.seed)
            continue
        require(o.layout==unit.layout and o.cache==unit.source.cache and o.windows==unit.source.windows
                and len(o.picks)==len(unit.layout.selected),'SUPPORT')
        active[o.seed]=o.picks
    require(active[unit.seed]==unit.source.picks,'TARGET_SOURCE')
    counts={s:0 for s in active}
    rows=[]
    frames=[]
    require(len(unit.pairs[route])==len(unit.layout.selected),'TARGET_GRID')
    for pos,i in enumerate(unit.layout.selected):
        c=unit.layout.cache[i]
        keys=j.menu(c)
        by_key={a:k for k,a in enumerate(keys)}
        b,p=unit.pairs[route][pos]
        require(len(b.gains)==len(p.gains)==len(keys)==len(by_key),'GRID')
        row=dict(h=b.peak,hp=p.peak,native_abs=abs(b.native-p.native))
        for seed,picks in active.items():
            pick=picks[pos]
            a=pick.physical
            require(pick.frame==c.frame and a in by_key and a[0] in ('S0','R')
                    and j.same_keys((a,),(keys[by_key[a]],)),'WINNER_KEY')
            k=by_key[a]
            counts[seed]+=int(k!=0)
            row['d',seed]=b.gains[k]
            row['dp',seed]=p.gains[k]
        require(b.winner.physical==active[unit.seed][pos].physical
                and row['d',unit.seed]==b.peak,'SELF')
        if c.outs:
            a,z=b.gains[1+c.k:],p.gains[1+c.k:]
            row.update(same=int(b.winner.position!=0 and b.winner==p.winner),
                       rank=j.rankcorr(a,z),few=int(len(a)<2),
                       constant=int(len(a)>=2 and (len(set(a))==1 or len(set(z))==1)))
        rows.append(row)
        frames.append(c.frame)
    return j.Columns((unit.seed,)+route,tuple(frames),tuple(rows),
                     tuple(s for s in SEEDS if s!=unit.seed),tuple(missing),counts)


def ordinary_check(c):
    """Independent ordinary Q reference from already matched clean signed
    payoffs retained in the same process. No #7 intervals or archive access.
    """
    require(c.route[1]=='N2','NOT_N2')
    h=fsum(r['h'] for r in c.values)/len(c.values)
    if h==0:
        return {}
    return {s:(fsum(r['d',s] for r in c.values)/len(c.values))/h
            for s in c.sources if s not in c.missing}


def estimate(c,frames,common,prefix,ordinary):
    """Consume the original independently supplied ordinary point/prefix when
    required. Do not certify prefix identity with a self-generated reference.
    """
    expected=ordinary_check(c) if c.route[1]=='N2' else {}
    require(set(ordinary)==set(expected) and all(ordinary[s].swap==v for s,v in expected.items()),
            'ORIGINAL_Q')
    return stats.paired(c,frames,common,prefix,ordinary)


def three_points(estimates):
    """Three admitted matching arms only. Point average after individual ratios.
    A missing value stays missing. No pooling of numerators or construction of bands.
    """
    require(len(estimates)==3 and tuple(x.route[0] for x in estimates)==SEEDS and
            len({x.route[1:] for x in estimates})==1,'THREE_ROUTES')
    fields={k for k in estimates[0].point if type(k) is str}
    require(all({k for k in x.point if type(k) is str}==fields for x in estimates),'POINT_FIELDS')
    return {k:stats.both([x.point[k] for x in estimates]) for k in sorted(fields)}

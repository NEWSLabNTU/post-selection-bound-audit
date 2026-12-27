"""Private in-memory comparison. No launcher, credentials, files of data, or writes.
The custody boundary must supply independently cleared, immutable inputs.
Use complete for an authorized same-process invocation, never q or the row objects as output."""
import math,json
import numpy as np
import first27 as f
from first27 import check,S,N,G,SEEDS
GAIN_UNIT='mm; gain of each replacement against C-eval, window after window, in menu order; replacements = how many the window has'

def require_increment(row,arm,delta):
    check(delta.shape==row.t['baseline'].shape and np.isfinite(delta).all()
          and np.array_equal(delta,np.subtract(row.t[arm],row.t['baseline'])),'increment')

def gains(rows,arms):
    result={}
    for k in (S,*arms):
        changes=[]
        for row in rows:
            delta=row.t[k]-row.t['baseline']
            require_increment(row,k,delta)
            changes.append(delta)
        total=np.mean(np.stack([r.t[k] for r in rows]),axis=0)
        inc=np.mean(np.stack(changes),axis=0)
        check(np.isfinite(total).all() and np.isfinite(inc).all(),'gain-average')
        result[k]=(total,inc)
    return result

def native_mean(rows,verified):
    # Only an independently cleared original H cell attested as the native single-swap
    # mean with zero outside the same F_acted mask can enter here. No recovered zeros.
    if verified is None:return None
    check(set(verified)==set(SEEDS),'H-members')
    means=[]
    for row in rows:
        n=len(row.own)
        h=verified[row.seed]
        v=row.h['table']['H']
        check(type(h['n']) is int and h['n']==n==v['n'] and type(h['mean']) in (float,int)
              and math.isfinite(h['mean']) and h['mean']>=0
              and float(h['mean']).hex()==float(v['mean']).hex(),'H-identity')
        means.append(float(h['mean']))
    return float(np.mean(means))

def one_gain(row,auth,buffer,*,formal):
    s=row.seed
    receipts=auth['handed'][s]['receipts']
    k=f.P.latest(receipts,'F_gain')
    check(set(buffer)=={k},'gain-version')
    b=buffer[k]
    check(type(b) is bytes and f.P.digest(b)==receipts[k],'gain-sha')
    line,sep,payload=b.partition(b'\n')
    check(bool(sep),'gain-header')
    h=json.loads(line,object_pairs_hook=f.P.unique)
    check(h['arm']==k and h['version']==1 and h['seed']==s and h['source']==receipts['F']
          and h['index']==auth['index'] and h['gate']==row.h['gate']
          and h['order_sha256']==auth['order_sha256'],'gain-order')
    if formal:check(h['meaning']==GAIN_UNIT,'gain-unit')
    c=h['counts']
    m=c['replacements']
    n=len(row.own)
    check(type(m) is int and m>=0 and c['replaceable']==int(row.own.sum())
          and len(payload)==8*(m+n),'gain-count')
    a={}
    offset=0
    for key,shape in h['arrays']:
        check(key in ('replacements','gain') and key not in a and shape==[n if key=='replacements' else m],
              'gain-layout')
        a[key]=np.frombuffer(payload,'<f8',shape[0],offset)
        offset+=8*shape[0]
    check(set(a)=={'replacements','gain'} and offset==len(payload),'gain-fields')
    sizes=a['replacements']
    x=a['gain']
    check(np.isfinite(x).all() and np.isfinite(sizes).all() and np.equal(sizes,np.floor(sizes)).all()
          and (sizes>=0).all() and (sizes<=m).all() and np.array_equal(sizes>0,row.own)
          and int(sizes.sum())==m,'gain-support')
    # Baseline is an available action. Empty menus have zero further improvement.
    y=np.zeros(n)
    j=0
    for i,k in enumerate(sizes.astype(np.int64)):
        if k:y[i]=max(0.,float(x[j:j+k].max()))
        j+=int(k)
    check(j==m,'gain-offset')
    return y

def adjusted_max(rows,auth,buffers,formal):
    if buffers is None:return None
    check(set(buffers)==set(SEEDS),'gain-members')
    return np.mean(np.stack([one_gain(r,auth,buffers[r.seed],formal=formal) for r in rows]),axis=0)

def family(q,sup):
    arms=q.arms
    pts=np.array([q.cells[sup,k][0] for k in arms])
    draws=np.column_stack([q.cells[sup,k][2] for k in arms])
    check(all((q.cells[sup,k][1] is None)==(not np.isfinite(draws[:,j]).all())
              for j,k in enumerate(arms)),'strict-bands')
    if not np.isfinite(draws).all():
        # Same denominator for all members. Never discard an undefined draw.
        return None,[None]*len(arms)
    r=f.D.ding(pts,draws)
    check(math.isfinite(r['q']) and len(r['bands'])==len(arms)
          and np.isfinite(r['bands']).all(),'band-finite')
    return r['q'],r['bands']

def check_family(q,sup,v):
    check(tuple(v['pairs'])==q.arms and set(q.arms).isdisjoint(q.missing)
          and set(q.arms)|set(q.missing)==set(f.TEN),'family-labels')
    critical,intervals=family(q,sup)
    check(v['critical']==critical,'family-critical')
    check(v['coverage']==(len(q.arms) if critical is not None else 0),'family-size')
    for k,z in zip(q.arms,intervals):
        p,b,_=q.cells[sup,k]
        check(v['pairs'][k]==dict(point=p,ordinary95=b,simultaneous95=z),'family-row')

def mean_on(x,u):
    z=float(np.nanmean(np.where(u,x,np.nan)))
    check(math.isfinite(z),'cell-mean')
    return z
def ratio(x,y):
    if y is None or y==0:return None
    r=x/y
    check(math.isfinite(r),'share')
    return r

def tables(q,auth,native,gain,*,formal=False):
    starts=gains(q.rows,q.arms)
    h=native_mean(q.rows,native)
    c=adjusted_max(q.rows,auth,gain,formal)
    out={}
    for sup,u in q.masks.items():
        n=int(u.sum())
        if n<=4:
            out[sup]=dict(n=n)
            continue
        arms={k:dict(native=mean_on(t,u),increment=mean_on(d,u)) for k,(t,d) in starts.items()}
        counts={r.seed:{k:int((r.acted[k]&u).sum()) if k in r.acted else None
                        for k in (S,N,G)} for r in q.rows}
        # The own mean is a scaling of the original (rounded) all-window means,
        # not a claim to reproduce the floating order of a new per-window average.
        hn=None if h is None else h if sup=='all' else h*len(u)/n
        hc=None if c is None else mean_on(c,u)
        upper=dict(native=hn,calibrated=hc)
        reason=dict(native='native H not independently established or not cleared' if hn is None else
                    'verified H all-window mean' if sup=='all' else 'verified H rescaled, zero off support',
                    calibrated='F_gain not independently cleared or incomplete' if hc is None else
                    'C-eval plus best nonnegative single-replacement increment, reported as increment')
        shares={k:dict(native=ratio(arms[k]['native'],hn),calibrated=ratio(arms[k]['increment'],hc))
                if k in arms else None for k in (S,N,G)}
        crit,bands=family(q,sup)
        pairs={}
        for k,b in zip(q.arms,bands):
            p,ord95,_=q.cells[sup,k]
            pairs[k]=dict(point=p,ordinary95=ord95,simultaneous95=b)
        v=dict(n=n,n_replaceable=int((q.masks['own']&u).sum()),unit='mm',arms=arms,counts=counts,
               upper=upper,basis=reason,shares=shares,pairs=pairs,missing=q.missing,
               coverage=len(pairs) if crit is not None else 0,critical=crit,
               undefined_draws=int((~np.isfinite(q.cells[sup,q.arms[0]][2])).sum()))
        check_family(q,sup,v)
        out[sup]=v
    return out

def complete(auth,buffers,primary,native=None,gain=None):
    """Caller-supplied native and gain are optional. Absence is never treated as zero.
    Require the original custodian's independent source review before either can enter.
    Do not use a restored H slot, an action journal, a certificate or a fallback arm."""
    if native is not None:
        check(auth['native_verified']==dict(source='F_statistics.table.H',basis='single-swap-S0-mm',
              empty=0,linked_to_original_check=True,order_sha256=auth['order_sha256'],
              mask='F_acted.replaceable',held_excluded=True),'native-clearance')
    if gain is not None:
        check(auth['gain_verified']==dict(source='F_gain',basis='single-swap-C-eval-mm',
              linked_to_original_check=True,order_sha256=auth['order_sha256'],
              mask='F_acted.replaceable',held_excluded=True),'gain-clearance')
    return f.aggregate(auth,buffers,primary,lambda q:tables(q,auth,native,gain,formal=True))

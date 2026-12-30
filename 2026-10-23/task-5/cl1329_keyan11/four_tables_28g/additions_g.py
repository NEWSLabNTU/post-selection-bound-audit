"""In-domain second receipt. No reads from another model or fit."""
import numpy as np
import table2 as t
import extensions as e
from table2 import need,MODELS
import cells_g as cells

DECILES = tuple(k / 10.0 for k in range(1, 10))

def decile_cuts(v0_train):
    """Cut points of v0 deciles on the training windows (numpy default linear quantile, window-equal)."""
    return np.quantile(np.asarray(v0_train, dtype=np.float64), DECILES)


def stratum_p10(v0, cuts):
    """Layer 0..9: number of cut points <= v0 (searchsorted right)."""
    return np.searchsorted(np.asarray(cuts), np.asarray(v0, dtype=np.float64), side='right').astype(np.int64)

def history(data,ref):
    by=cells.unique((r['id'],(r['fold'],cells.number(r['speed']))) for r in cells.lines(data))
    need(set(by)==set(ref.ids),'speed-axis')
    need(all(by[k][0]==f and by[k][1]>=0 for k,f in zip(ref.ids,ref.folds)),'speed-fold')
    speed={k:by[k][1] for k in ref.ids}
    x=np.array(list(speed.values()),dtype=np.float64)
    own=np.array(ref.eligible['NDPNet'])
    folds=np.asarray(ref.folds)
    layer=np.full(len(x),-1,dtype=int)
    for a in range(5):
        source=own & (folds!=a)
        need(source.any(),'empty-training')
        cuts=decile_cuts(x[source])
        layer[folds==a]=stratum_p10(x[folds==a],cuts)
    return speed,tuple(e.Layer(k,'NDPNet',f,int(h)) for k,f,h in zip(ref.ids,ref.folds,layer))

def increments(ref,arms,baseline):
    cols=[]
    for m in MODELS:
        acc=[]
        for j,seed in enumerate(arms[m]):
            if not seed.passed:continue
            recs=e.index(seed.rows,ref.ids,e.Arm)
            v=np.array([(r.s,r.cg,r.n6) for r in recs],dtype=np.float64)
            if m!='Wayformer':
                v-=np.array([baseline[m][j][k] for k in ref.ids],dtype=np.float64)[:,None]
            acc.append(v)
        cols.append(np.mean(acc,axis=0))
    values=np.stack(cols,axis=1)
    need(np.isfinite(values).all(),'increment')
    return values

def compare(a,b):
    need(np.allclose(a,b,rtol=0,atol=1e-9,equal_nan=True),'paired-check')

def contrasts(z):
    return z[:,:,:1]-z[:,:,1:]

def column(z):
    return {m:{arm:t.stat(z[:,i,j]) for j,arm in enumerate(('S','CG(F0)','N6'))} for i,m in enumerate(MODELS)}

def per_scale(mask,n,g,w,M,v,paired,base):
    # Rows are always evaluated on original full draws, retaining duplicate scenes.
    target=mask & (n>31)
    if not target.any() or g is None or (g[target]>=w).any():return base
    freq=np.bincount(g[target],minlength=w)
    result={}
    total=np.zeros((len(M)+1,3,3))
    gap=False
    a=v.reshape(len(n),9)
    x=np.column_stack((a,paired))
    for k in np.flatnonzero(freq):
        layer=target & (g==k)
        lo,hi=layer & (n<=44),layer & (n>=65)
        def endpoint(which):
            z=t.means(M,x,which)
            arm=z[:,:9].reshape(len(z),3,3)
            contrast=z[:,9:].reshape(len(z),3,2)
            compare(contrasts(arm),contrast)
            return arm,contrast
        left,p=endpoint(lo)
        right,q=endpoint(hi)
        delta=right-left
        compare(contrasts(delta),q-p)
        if not lo.any() or not hi.any():gap=True
        total+=delta*(int(freq[k])/int(freq.sum()))
        row={'low_n':int(lo.sum()),'high_n':int(hi.sum()),'high_minus_low':column(delta)}
        if w==10:row.update(low=column(left),high=column(right))
        result[str(k)]=row
    if gap:
        need(base.get('missing')=='positive-weight-strata','missing-layer')
        return dict(by_layer=result,missing='positive-weight-strata')
    for i,m in enumerate(MODELS):
        for j,name in enumerate(e.CONTROLS):
            old=base['by_model'][m][name]
            check=t.stat(contrasts(total)[:,i,j])
            need(check['invalid_draws']==old['invalid_draws'],'support-draws')
            compare(check['point'],old['point'])
            if old['A95'] is not None:compare(check['A95'],old['A95'])
    return dict(by_layer=result,standardized_high_minus_low=column(total))

def extra(ref,M,state,pools,arms,baseline,anchors,proof):
    common=state[0]
    ctx=e.context(ref.ids,ref.folds,pools,anchors,proof,ref)
    n,physical,dec,_,_=ctx
    data=__import__('json').loads(e._from_state(ref,M,state,pools,anchors,proof,arms))
    if arms is None:return t.exact_payload(data)
    paired=e.arm_means(ref,arms)
    v=increments(ref,arms,baseline)
    compare(contrasts(v).reshape(len(n),6),paired)
    data['table3_arms']={tag:per_scale(common,n,g,w,M,v,paired,data['table3_4'][tag])
                         for tag,g,w in [('ten',dec,10),('physical',physical,3)]}
    return t.exact_payload(data)

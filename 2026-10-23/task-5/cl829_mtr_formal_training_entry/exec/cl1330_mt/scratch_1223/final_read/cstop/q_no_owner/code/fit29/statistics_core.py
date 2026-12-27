"""CL197 additions specified before outcomes; existing CL172 fits are imported unchanged."""
import hashlib,math
import numpy as np
from . import cl172_analysis as ADD
from . import cl155_posthoc as C155
# Dispatch 3(D) changes constants only for the unchanged CL155 sampler.
C155.SEED_HEAD=(20261114,155)

def pair_probability(effect,selected,side,subset=None,matched=False,ranks=None):
    effect=np.asarray(effect,dtype=float);selected=np.asarray(selected,dtype=bool)
    eligible=np.ones(len(effect),bool) if subset is None else np.asarray(subset,bool)
    pos=np.flatnonzero(selected & eligible);neg=np.flatnonzero(~selected & eligible)
    if not len(pos) or not len(neg):return None
    if matched:
        ranks=np.asarray(ranks)
        pairs=[(p,min(neg,key=lambda n:(abs(ranks[n]-ranks[p]),ranks[n]))) for p in pos]
        diff=np.array([effect[p]-effect[n] for p,n in pairs])
    else:diff=effect[pos,None]-effect[neg][None,:]
    if side=='out':diff=-diff
    return float(np.mean((diff>0)+.5*(diff==0)))

def additive(D,index):
    K,L=D.shape
    if L<2:return {},None
    fit=ADD.full_fit(D)
    values=dict(R2=fit['R2'],R2_above_09=None if fit['R2'] is None else float(fit['R2']>.9),
        interaction_rms=float(np.sqrt(fit['SSE']/(K*L))),
        row_only_rmse=float(np.sqrt(np.mean((D-fit['rowmean'][:,None])**2))),
        col_only_rmse=float(np.sqrt(np.mean((D-fit['colmean'][None,:])**2))),
        holdout_R2=None,holdout_unavailable=0.,holdout_undefined=0.)
    rng=np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261114,197,index])))
    n=max(1,int(np.floor(.2*K*L)));allc=np.arange(K*L)
    for _ in range(100):
        held=rng.choice(K*L,n,replace=False);train=np.setdiff1d(allc,held)
        if len(np.unique(train//L))==K and len(np.unique(train%L))==L:break
    else:values['holdout_unavailable']=1.;return values,fit
    pred=ADD.sample_fit(D.ravel(),K,L,train)
    truth=D.ravel()[held];sst=float(((truth-truth.mean())**2).sum())
    if sst==0:values['holdout_undefined']=1.
    else:values['holdout_R2']=1.-float(((truth-pred[held])**2).sum())/sst
    return values,fit

def candidate_alignment(D,deletions,index):
    if D.shape[1]<32:return {}
    colmax=D.max(axis=0)
    rng=np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261114,155,index,32])))
    maxima=np.array([colmax[rng.choice(D.shape[1],32,replace=False)].max() for _ in range(100)])
    registered_clamped,_=C155.sample_curve(colmax,D.min(axis=0),index,32,reps=100)
    out={}
    for suffix,clamp in [('raw',False),('abstain',True)]:
        transform=lambda x:np.maximum(x,0) if clamp else x
        vals=[float(transform(deletions.max())),math.fsum(transform(colmax).tolist())/len(colmax),
            registered_clamped if clamp else math.fsum(maxima.tolist())/100,float(transform(colmax.max()))]
        if clamp:assert abs(vals[2]-float(np.maximum(maxima,0).mean()))<=1e-9
        for key,v in zip(['D','U1','U32','Uall'],vals):out['alignment_'+suffix+'_'+key]=v
        for j,key in enumerate(['U1_minus_D','U32_minus_U1','Uall_minus_U32']):out['alignment_'+suffix+'_'+key]=vals[j+1]-vals[j]
    return out

def label_values(w,selected_ids,fit,cuts,index,D,deletions,best_swap,legal_delete):
    if selected_ids is None or fit is None:return {}
    out={};rng=np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261114,1973,index])))
    for side,objects,effect in [('in',w['outside'],fit['beta']),('out',w['context'],fit['alpha'])]:
        selected=np.array([o['track_id'] in selected_ids for o in objects],bool)
        ranks=np.array([o['rank'] for o in objects]);nv=np.array([o['history_valid_frames'] for o in objects])
        prefix='label_'+side+'_'
        out[prefix+'selected_rate']=float(selected.mean())
        out[prefix+'main']=pair_probability(effect,selected,side)
        out[prefix+'matched']=pair_probability(effect,selected,side,matched=True,ranks=ranks)
        out[prefix+'distance']=pair_probability(-ranks,selected,side)
        out[prefix+'distance_matched']=pair_probability(-ranks,selected,side,matched=True,ranks=ranks)
        out[prefix+'absolute']=pair_probability(np.abs(effect),selected,side)
        out[prefix+'absolute_matched']=pair_probability(np.abs(effect),selected,side,matched=True,ranks=ranks)
        for typ in ['VEHICLE','PEDESTRIAN','CYCLIST']:
            subset=np.array([o['object_type']==typ for o in objects])
            out[prefix+'type_'+typ]=pair_probability(effect,selected,side,subset)
        # Same [low,high) convention as CL155. Equal cutpoints yield an empty middle stratum.
        for j,subset in enumerate([nv<cuts[0],(nv>=cuts[0])&(nv<cuts[1]),nv>=cuts[1]]):
            out[prefix+'history_'+str(j+1)]=pair_probability(effect,selected,side,subset)
        if out[prefix+'main'] is not None:
            out[prefix+'permutation']=float(np.mean([pair_probability(effect,rng.permutation(selected),side) for _ in range(200)]))
        else:out[prefix+'permutation']=None
        if best_swap is not None:
            endpoint=best_swap[1] if side=='in' else best_swap[0]
            hit=float(selected[endpoint]) if side=='in' else float(not selected[endpoint])
            baseline=float(selected.mean()) if side=='in' else float((~selected).mean())
            out[prefix+'swap_endpoint_hit']=hit;out[prefix+'swap_hit_difference']=hit-baseline
        else:out[prefix+'swap_hit_difference']=None;out[prefix+'swap_endpoint_hit']=None
        # Rule 3.3 distance endpoint baseline is distinct from dispatch E's pairwise rank baseline.
        endpoint=0 if side=='in' else len(objects)-1
        hit=float(selected[endpoint]) if side=='in' else float(not selected[endpoint])
        base=float(selected.mean()) if side=='in' else float((~selected).mean())
        out[prefix+'distance_endpoint_hit']=hit;out[prefix+'distance_endpoint_difference']=hit-base
        if side=='out':
            if legal_delete and len(deletions) and deletions.max()>0:
                idx=int(np.argmax(deletions));out[prefix+'deletion_endpoint_hit']=float(not selected[idx])
                out[prefix+'deletion_hit_difference']=float(not selected[idx])-base
            else:out[prefix+'deletion_hit_difference']=None;out[prefix+'deletion_endpoint_hit']=None
    return out

def bootstrap(rows):
    """One shared PCG64 scenario resampling schedule, including paired differences."""
    N=len(rows)
    keys=sorted({k for r in rows for k,v in r.items() if isinstance(v,(int,float)) or v is None})
    exclude={'window_index','L','n_occ'};keys=[k for k in keys if k not in exclude]
    values=np.array([[np.nan if r.get(k) is None else r[k] for k in keys] for r in rows],float)
    rng=np.random.Generator(np.random.PCG64(20261114))
    indices=rng.integers(0,N,size=(2000,N))
    counts=np.array([np.bincount(idx,minlength=N) for idx in indices],dtype=float)
    finite=np.isfinite(values);den=counts@finite.astype(float)
    with np.errstate(divide='ignore',invalid='ignore'):
        boot=(counts@np.nan_to_num(values,nan=0))/den
    out={}
    for j,key in enumerate(keys):
        good=finite[:,j];n=int(good.sum())
        if not n:out[key]=dict(n=0,mean=None,ci95=None);continue
        lo,hi=np.nanquantile(boot[:,j],[.025,.975])
        vals=values[good,j]
        out[key]=dict(n=n,mean=float(vals.mean()),ci95=[float(lo),float(hi)],
            median=float(np.median(vals)),q25=float(np.quantile(vals,.25)),q75=float(np.quantile(vals,.75)))
        if key.startswith('label_'):out[key]['support']='无法判断' if n<150 else '至少150窗口'
    E=keys.index('E');H=keys.index('H');HC=keys.index('Hcomb')
    for key,j in [('H_over_E',H),('Hcomb_over_E',HC)]:
        ratio=boot[:,j]/boot[:,E]
        out[key]=dict(n=N,value=float(values[:,j].mean()/values[:,E].mean()),ci95=np.quantile(ratio,[.025,.975]).tolist())
    h=values[:,H];m=max(1,int(np.ceil(.05*N)))
    totals=h[indices].sum(axis=1);top=np.sort(h[indices],axis=1)[:,-m:].sum(axis=1)
    with np.errstate(divide='ignore',invalid='ignore'):shares=top/totals
    out['top_5pct_H_share']=dict(n=N,top_scenarios=m,value=float(np.sort(h)[-m:].sum()/h.sum()) if h.sum() else None,
        ci95=np.nanquantile(shares,[.025,.975]).tolist() if h.sum() else None)
    for key in ['E','H','Hdel','W','R2','holdout_R2']:
        j=keys.index(key) if key in keys else None
        if j is None or not finite[:,j].any():continue
        with np.errstate(invalid='ignore'):
            med=np.nanmedian(values[indices,j],axis=1)
        out[key]['median_ci95']=np.nanquantile(med,[.025,.975]).tolist()
    out['resampling']=dict(generator='numpy.random.Generator(PCG64(20261114))',replicates=2000,
        scenarios=N,indices_sha256=hashlib.sha256(indices.astype('<i8').tobytes()).hexdigest())
    return out

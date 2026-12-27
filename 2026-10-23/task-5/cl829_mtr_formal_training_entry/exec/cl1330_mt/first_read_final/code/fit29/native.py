"""CL1305 review copy. In-memory calculations behind a separate, still-unbound issuer.
The caller supplies previously verified modules and decoded records. Never serialize return objects.
"""
import math
from types import SimpleNamespace as NS
import numpy as np

def need(flag):
    if not flag: raise ValueError("incompatible native record")
def finite(value,shape):
    a=np.asarray(value,dtype=np.float64)
    need(a.shape==shape and np.isfinite(a).all())
    return a

def census_wf(eligible,expected_ids,cached,documented_exception):
    # eligible contains SDC scenes valid 21..50, derived independently before native filtering.
    q=list(eligible)
    need(len(q)==5867 and [x['sid'] for x in q]==list(expected_ids) and len(set(expected_ids))==len(q))
    success=[];excluded=[]
    for x in q:
        need(x['sdc_id']==x['source_sdc'] and x['anchor']==20 and
             np.array_equal(x['valid'][21:51],np.ones(30,dtype=bool)))
        if x['native_exception'] is None:success.append(x['sid'])
        else:
            need(documented_exception(x) is True) # authorized exact type, message, traceback and source
            excluded.append(x['sid'])
    need(len(excluded)<=len(q)//100 and len(success)==5858 and set(success)==set(cached) and len(cached)==len(success))
    return tuple(success),len(excluded)

def menu(slots,outs):
    need(len(slots)==32 and slots[0] is not None)
    ids=[k for k in slots if k is not None];m=len(ids)-1
    need(list(slots)==ids+[None]*(31-m) and (m==31 or not outs))
    need(all(isinstance(k,str) and k for k in ids+list(outs)) and len(set(ids+list(outs)))==len(ids)+len(outs))
    # (type, outgoing slot, incoming index, outgoing object, incoming object)
    return [(0,-1,-1,None,None)]+[(1,i,-1,ids[i],None) for i in range(1,m+1)]+[
        (2,i,j,ids[i],k) for i in range(1,m+1) for j,k in enumerate(outs)]

def decode(model,slots,outs,physical,raw):
    need(model in ('WF','MTR') and list(physical)==menu(slots,outs))
    n=len(physical);r=np.arange(n)
    if model=='WF':
        need(list(outs)==sorted(outs,key=lambda x:x.encode('utf8')))
        need(raw['trajectory'].dtype==raw['probability'].dtype==np.float32)
        q=finite(raw['trajectory'],(n,6,60,5))[:,:,:30,:2]
        p=finite(raw['probability'],(n,6))
        k=np.tile(np.arange(6),(n,1))
    else:
        q=finite(raw['traj'],(n,64,30,2));p=finite(raw['probs'],(n,64))
        k=np.asarray(raw['kept_ids'])
        need(k.shape==(n,6) and k.dtype.kind in 'iu' and np.all((k>=0)&(k<64)))
        need(np.all(np.diff(np.sort(k.astype(int),axis=1),axis=1)>0))
        need(np.array_equal(q[r[:,None],k],raw['kept_traj']))
        for j,f in enumerate(('a_type','o_slot','i_index')):
            need(np.array_equal(raw[f],[a[j] for a in physical]))
    need(np.all(p>=0) and np.allclose(p.sum(1),1,rtol=0,atol=1e-6))
    win=p.argmax(1)
    need(raw['top1'].dtype==np.int16 and np.array_equal(raw['top1'],win))
    return NS(q=q,p=p,k=k,win=win,Y=q[r,win],ix=r)

def losses(a,y):
    z=finite(y,(30,2));j=1000*np.linalg.norm(a.q-z,axis=-1).mean(axis=-1)
    kept=j[a.ix[:,None],a.k];best=kept.min(1)
    mode=np.where(kept==best[:,None],a.k,a.p.shape[1]).min(1)
    return NS(J=j[a.ix,a.win],weighted=(j*a.p).sum(1),minimum=best,best=mode,
              last=1000*np.linalg.norm(a.Y[:,-1]-z[-1],axis=-1))

def reduce_window(lib,model,meta,raw,y,cv,orders,cuts,index):
    # meta contains verified local-frame histories, physical identities, stage-0 objects and label eligibility.
    a=decode(model,meta.slots,meta.outs,meta.physical,raw)
    b=losses(a,y)
    L=len(meta.outs);m=sum(t is not None for t in meta.slots)-1
    kind,o,ii=np.array([r[:3] for r in meta.physical]).T
    common,ctx=lib.features.history_columns(meta.history,m+L,L)
    s0=a.Y[0];six=a.q[0,a.k[0]];v=common[4]
    p=a.p[0];gap=np.diff(np.sort(p)[-2:])[0]
    summary=np.r_[p[a.k[0]],gap,s0[[9,19,29]].ravel(),six[:,29].std(axis=0)]
    feature=finite(np.r_[ctx if L else np.zeros(18),common[2:],summary],(36,))
    # L=0 rows keep a mask, never contribute features to training or predictions.
    g=lib.items.cl152_quantities(b.J,b.weighted,b.minimum,kind,m,L)
    boundary=lib.items.boundary_swap(meta.stage,m,L,kind,o,ii,b.J[0]-b.J)
    cv_mm=None if cv is None else 1000*np.linalg.norm(finite(cv,(30,2))-y,axis=1).mean()
    order=finite(orders,(m,30,2))
    order_mm=1000*np.linalg.norm(order-y,axis=2).mean(1)
    base,flags=lib.items.window_row_items18(index,L,m,b.J,order_mm,cv_mm,g,boundary,lib.statistics,
                                            meta.objects,meta.selected_ids,cuts)
    k0=np.flatnonzero(a.k[0]==a.win[0])
    return NS(key=meta.sid,lex=meta.lexical,L=L,v=v,X=feature,kind=kind,Y=a.Y,M6=six,
              k0=int(k0[0]) if len(k0) else None,y=finite(y,(30,2)),base=base,flags=flags,loss=b)

def placebo(lib,rows,seed):
    c=lib.c240;n=len(rows);z=(20261006,20261007,20261008).index(seed)
    e=np.stack([a.Y[0]-a.y for a in rows])
    j0=1000*np.linalg.norm(e,axis=-1).mean(1)
    pools=c.donor_pools([c.speed_tier(a.v) for a in rows],list(range(n)),j0,[a.key for a in rows])
    keys=('true','sign','rot','donor')
    cells={(m,p):np.full(n,np.nan) for m in ('swap','native') for p in keys}
    draws=[]
    for i,a in enumerate(rows):
        def calculate(targets,name):
            d=c.gains(a.Y,0,targets)
            cells['swap',name][i]=np.mean(c.window_hw(d,a.kind,a.L)[0])
            origin=1000*np.linalg.norm(targets-a.Y[0],axis=-1).mean(1)
            best=1000*np.linalg.norm(targets[:,None]-a.M6,axis=-1).mean(2).min(1)
            cells['native',name][i]=np.maximum(origin-best,0).mean()
        calculate(a.y[None],'true')
        calculate((a.Y[0]+e[i])[None],'sign')
        calculate(a.Y[0]-np.stack([c.rot(e[i],1),c.rot(e[i],3)]),'rot')
        rng=np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261118,12,z,int(a.lex)])))
        pair=pools[i][rng.integers(0,len(pools[i]),20)] if len(pools[i]) else np.array([],int)
        draws.append(tuple(int(k) for k in pair))
        if len(pair):calculate(a.Y[0]-c.scaled_donor_fields(e[pair],j0[i]),'donor')
    return cells,draws

class Grid:
    SEL_TOL_MM=1e-6
    @staticmethod
    def grid_thresholds(s):
        rates=(.01,.02,.05,.10,.15,.25,.35,.50,.75)
        md=np.quantile(s,[1-x for x in rates]).tolist() if len(s) else [math.inf]*9
        return enumerate([math.inf]+md+[-math.inf,0.])
def average(dev,values,keep=None):
    x=finite(values,(dev.n,))
    return {'mean':float((x if keep is None else x[keep]).mean())}

def fit_seed(lib,rows,train,shared,seed):
    n=len(rows);keys=[r.key for r in rows];ix=np.arange(n)
    need(n==len(set(keys))==len(set(r.lex for r in rows)))
    folds=np.array([lib.features.scenario_fold(k) for k in keys]);L=np.array([a.L for a in rows])
    need(set(folds)==set(range(5)) and shared.shape==(20000,n))
    stats=lib.items.cl197_bootstrap([a.base for a in rows],shared[:2000])
    gate=lib.items.usability_gate(stats)
    if not gate['pass']:return NS(gate=gate,archive=stats)
    design=np.stack([r.X for r in rows]);speed=np.array([r.v for r in rows])
    dev=NS(n=n,day=ix,rec=ix,v0=speed,fold=folds,L=L,repl=L>=1,window_id=keys,
           superset_index=np.array([r.lex for r in rows]))
    donor=lib.c259.first_donor(lib.c243.stratum_p3(speed),ix,speed,keys,L>=1)
    origin=np.stack([r.Y[0] for r in rows])
    acts={i:dict(Y=r.Y,kind=r.kind,M6=r.M6,k0=r.k0) for i,r in enumerate(rows) if r.L}
    # Existing N4 fits on FIVE differences. No unsigned q-to-NMS substitution.
    if any(a['k0'] is None for a in acts.values()):
        raise ValueError("N4 basis outside offered set: hold affected joint fit, preserve support")
    external=None if train is None else lib.analysis.CorrectionTable(*train)
    result=lib.c298.score_ext(dev,design,origin,origin-np.stack([r.y for r in rows]),acts,donor,Grid,
                average,lambda a:folds!=a,strict_tables=True,workers=1,log=lambda _:None,
                external=external,n6_1se_units=lib.c298.scenario_units)
    t=result.totals
    return NS(gate=gate,W4=t['N6|F0']-result.baseline,W2=t['S|F0']-t['N6|F0'],
              W1=t['S|F0']-result.baseline,W3=result.external,stats=stats,fit=result,
              donor=donor,placebo=placebo(lib,rows,seed))

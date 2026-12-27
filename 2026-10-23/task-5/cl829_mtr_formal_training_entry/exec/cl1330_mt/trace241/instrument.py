"""Target only in memory. No loaders, files, grant or scheduling."""
import sys
import numpy as np

def need(v):
    if not v:raise ValueError('trace invariant')

def same(a,b):
    return a.shape==b.shape and a.dtype==b.dtype and a.tobytes()==b.tobytes()

def host(t):
    return t.detach().cpu().numpy().copy()

def run(adapter,agents,arrays,meta,j,fix=None):
    model=adapter.model
    enc=model.context_encoder
    dec=model.motion_decoder
    need(not model.training and enc.use_local_attn and len(enc.self_attn_layers)==6)
    need(sys.getprofile() is None and j in range(len(agents['obj_trajs'])))
    out={};maps=[];hooks=[]
    original=dec.apply_dynamic_map_collection
    local=enc.apply_local_attn.__func__.__code__
    mapper=original.__func__.__code__
    need('apply_dynamic_map_collection' not in vars(dec))
    def block(t,idx):
        rows=np.flatnonzero(idx==j)
        need(len(rows)>0 and int(rows[-1]-rows[0])+1==len(rows))
        return host(t[int(rows[0]):int(rows[-1])+1])
    def recorder(frame,event,result):
        if event!='return' or result is None:return
        if frame.f_code is local:
            a=frame.f_locals
            need(a['self'] is enc)
            idx=host(a['batch_idxs'])
            out['mask']=host(a['x_mask'][j])
            out['position']=host(a['x_pos'][j])
            out['knn']=block(a['index_pair'],idx)
            out['poly']=host(a['x'][j])
        if frame.f_code is mapper:
            a=frame.f_locals
            need(a['self'] is dec)
            maps.append(dict(mask=host(a['map_mask'][j]),base=host(a['base_map_idxs'][j]),
                             pre=host(a['dynamic_map_idxs'][j]),final=host(result[0][j]),
                             dist=host(a['dynamic_dist'][j]),way=host(a['pred_waypoints'][j])))
    def layer(i):
        def inspect(module,args,kw,result):
            idx=host(kw['index_pair_batch'])
            out['encoder'+str(i)]=block(result,idx)
        return inspect
    fixed=[]
    def replace(*args,**kwargs):
        pair,base=original(*args,**kwargs)
        if len(maps)-1==fix[0]:
            import torch
            need(pair.shape[0]==1 and tuple(pair.shape[1:])==fix[1].shape)
            pair=torch.from_numpy(fix[1][None].copy()).to(device=pair.device,dtype=pair.dtype)
            fixed.append(len(maps)-1)
        return pair,base
    try:
        for i,m in enumerate(enc.self_attn_layers):
            hooks.append(m.register_forward_hook(layer(i),with_kwargs=True))
        if fix is not None:dec.apply_dynamic_map_collection=replace
        sys.setprofile(recorder)
        result=adapter.forward(agents,arrays,meta)
    finally:
        sys.setprofile(None)
        if fix is not None and 'apply_dynamic_map_collection' in vars(dec):del dec.apply_dynamic_map_collection
        for h in hooks:h.remove()
    need(len(maps)==6 and len(out)==10 and fixed==([] if fix is None else [fix[0]]))
    for i,(scores,trajs) in enumerate(dec.forward_ret_dict['pred_list']):
        out['decoder'+str(i)]=host(trajs[j,:,:,:2])
        out['score'+str(i)]=host(scores[j])
    need(len(out)==22)
    return {k:v[j:j+1].copy() for k,v in result.items()},out,maps

def verify(stored,current,j):
    for k in ('traj','probs','top1','kept_ids','kept_traj'):
        if not same(stored[k][j:j+1],current[k]):raise ValueError('stored reproduction')

def diff(a,b):
    need(a.shape==b.shape and a.dtype==b.dtype and np.isfinite(a).all() and np.isfinite(b).all())
    return float(np.max(np.abs(a.astype(np.float64)-b.astype(np.float64))))

def candidates(a):
    d=a['dist'];m=a['mask']
    need(d.shape==(64,768) and m.shape==(768,) and np.isfinite(d).all())
    need(a['pre'].shape==(64,128) and a['base'].shape==(64,256) and a['final'].shape==(64,384))
    combo=np.concatenate([a['base'],a['pre']],axis=1)
    order=np.sort(combo,axis=1)
    dupe=order[:,1:]==order[:,:-1]
    order[:,1:][dupe]=-1
    need(np.array_equal(order,a['final']))
    for ar in [combo,a['final']]:
        need(ar.min()>=-1 and ar.max()<768 and m[ar[ar>=0]].all())
    ds=np.sort(d,axis=1).astype(np.float64)
    return ds[:,128]-ds[:,127]

def compare(F,C):
    f,x,l=F;c,y,r=C
    need(same(x['mask'],y['mask']) and same(x['position'],y['position']))
    need(x['knn'].shape==y['knn'].shape==(int(x['mask'].sum()),7))
    for z in (x,y):need(z['knn'].min()>=-1 and z['knn'].max()<len(z['knn']))
    continuous=['poly']+['encoder'+str(i) for i in range(6)]+['decoder'+str(i) for i in range(6)]
    diffs=[diff(x[k],y[k]) for k in continuous]
    knn=not same(x['knn'],y['knn'])
    need(len(l)==len(r)==6)
    flags=[];fix=None
    for i,(a,b) in enumerate(zip(l,r)):
        need(same(a['mask'],b['mask']))
        ga,gb=candidates(a),candidates(b)
        def changed(u,v):return np.any(u!=v,axis=1)
        base=changed(np.sort(a['base']),np.sort(b['base']))
        pre=changed(np.sort(a['pre']),np.sort(b['pre']))
        final=changed(a['final'],b['final'])
        effective=changed(np.sort(a['final']),np.sort(b['final']))
        way=diff(a['way'],b['way'])
        # Record only boundary margins on rows whose proposed membership differs.
        gap=[float(g[pre].min()) if pre.any() else None for g in (ga,gb)]
        flags.append(dict(layer=i,base=int(base.sum()),pre=int(pre.sum()),slots=int(final.sum()),
                          effective=int(effective.sum()),gap=gap,way=way,
                          max_distance_delta=diff(a['dist'],b['dist'])))
        if effective.any() and not knn and not any(s['base'] or s['slots'] for s in flags[:-1]) and not base.any():
            fix=(i,a['final'])
    return dict(first_effective=next((e['layer'] for e in flags if e['effective']),None),first_continuous=next((name for name,d in zip(continuous,diffs) if d),None),
                max_abs=diffs,knn_changed=knn,branches=flags,peak_mm=diff(f['traj'],c['traj'])*1000),fix

def paired(adapter,agents,arrays,meta,j,fx,cx,phase):
    phase('formal')
    F=run(adapter,agents,arrays,meta,j)
    verify(fx,F[0],0)
    solo={k:v[j:j+1].copy() for k,v in agents.items()}
    phase('certificate')
    C=run(adapter,solo,arrays,meta,0)
    verify(cx,C[0],0)
    summary,fix=compare(F,C)
    if fix is not None:
        phase('clamp')
        X=run(adapter,solo,arrays,meta,0,fix)
        for k in C[1]:
            if k.startswith(('score','decoder')) and int(k[-1])>=fix[0]:continue
            need(same(C[1][k],X[1][k]))
        for a,b in zip(C[2][:fix[0]+1],X[2][:fix[0]+1]):
            need(all(same(a[k],b[k]) for k in a))
        summary.update(clamp_layer=fix[0],clamped_peak_mm=diff(F[0]['traj'],X[0]['traj'])*1000)
    return summary


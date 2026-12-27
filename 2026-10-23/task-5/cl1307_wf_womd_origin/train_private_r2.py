"""WF-T implementation draft. One authorized training traversal. No CLI, credentials, or live parent."""
from wayformer.binding import need,SEEDS,bound
from wayformer.sources import training_inputs,train_list
import numpy as np
from collections import Counter
from hashlib import sha256
import json,io,os
SHARDS='1965287ebc2bd2bc05165b6cf4f150ea69f9372d00c82681a53a9c1363e169b4'
def text(v):
    a=np.asarray(v);need(a.size==1)
    s=a.reshape(()).item()
    if isinstance(s,bytes):return s.decode('utf8',errors='strict')
    need(isinstance(s,str));return s
def inventory(f,src,root,bindings,expected):
    ids={}
    for sid,sdc in src:
        need(type(sid)==type(sdc)==str and sid not in ids)
        ids[sid]=sdc
    exp=Counter(bindings);seen=Counter();ego=[];found=set()
    names=list(f)
    order=sorted(names,key=lambda name:f.id.links.get_info(name.encode('utf8')).u)
    for name in order:
        g=f[name];sid=text(g['scenario_id'][()]);tid=text(g['center_objects_id'][()])
        need(sid in ids)
        seen[(root,sid,0,tid)]+=1
        if tid==ids[sid]:
            need(sid not in found);found.add(sid);ego.append(name)
    need(sum(seen.values())==len(names)==expected)
    # Reuse the accepted P8 multiset via its lossless P9 and pinned 0.h5.
    # If the signed receipt includes the original counter, compare that too.
    if bindings is not None:need(seen==exp)
    return ego,dict(records=len(names),scenarios=len(ids),ego=len(ego),zero=len(ids)-len(ego))
def select(g,K,CB,c):
    ti=np.asarray(g['track_index_to_predict'][()]);need(ti.size==1 and ti.dtype.kind in 'iu' and ti.item()==0)
    a=g['obj_trajs'][()];m=g['obj_trajs_mask'][()]
    need(a.shape==(32,21,39) and m.shape==(32,21) and m.dtype==np.bool_)
    q=K.history_quantities(CB,a[0],m[0])
    fm=g['center_gt_trajs_mask'][:30];need(fm.shape==(30,) and np.isin(fm,[0,1]).all())
    bad=not fm.astype(bool).all();short=not q['hist_ok']
    c['fail_future30']+=int(bad);c['fail_hist1920']+=int(short);c['fail_both']+=int(bad and short)
    if bad or short:return
    if q['cv'] is None:c['cv_none']+=1;return
    need(np.isfinite(q['v0']))
    y=np.asarray(g['center_gt_trajs'][:30,:2],np.float64)
    need(y.shape==q['cv'].shape==(30,2) and np.isfinite(y).all() and np.isfinite(q['cv']).all())
    fields=dict(obj_trajs=a,obj_trajs_mask=m,track_index_to_predict=ti.reshape(()),
                map_polylines=g['map_polylines'][()],map_polylines_mask=g['map_polylines_mask'][()])
    c['included']+=1
    return fields,q,y
def predict(model,rows,bs):
    ans=[]
    for j in range(0,len(rows),bs):
        z=rows[j:j+bs]
        fields={k:np.stack([x[0][k] for x in z]) for k in z[0][0]}
        ans.append(model.forward(fields))
    return tuple(np.concatenate(x) for x in zip(*ans))
def private_write(dfd,nm,content):
    # Descriptor granted by the isolation owner. Never treat chmod as evidence of independent custody.
    fd=os.open(nm,os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_WRONLY,0o600,dir_fd=dfd)
    with os.fdopen(fd,'wb') as f:
        need(f.write(content)==len(content));f.flush();os.fsync(f.fileno())
    os.fsync(dfd)
    return sha256(content).hexdigest()
def run_private(site):
    # site enforces TRAIN only, the scoped CL268 technical check, the three systems and no public value output.
    need(site.claim_one_training_session(SEEDS,SHARDS,repeat200=True) is True)
    K,CB,P,C=site.pinned_cl254_modules()
    roots=train_list(site.root_tsv,site.config_bytes)
    models={s:bound(site,'TRAIN',s) for s in SEEDS}
    pending=[];meta=[];counts=[];private={s:[] for s in SEEDS};cvsum=0.
    def consume(gate):
        nonlocal cvsum
        yy=np.stack([a[2] for a in pending]);cv=np.stack([a[1]['cv'] for a in pending])
        cvsum+=float(C.ade_mm(cv,yy).sum(dtype=np.float64))
        for seed in SEEDS:
            need(site.live_guard(seed) is True)
            t,p,b=predict(models[seed],pending,128)
            if gate:
                need(len(pending)==200)
                other,_,bi=predict(models[seed],pending,50)
                need(np.max(np.abs(t[...,:2].astype('f8')-other[...,:2].astype('f8')))<=1e-3 and np.array_equal(b,bi))
            x=K.model_quantities(t,p,yy)
            need(np.array_equal(x['k0'],b) and all(np.isfinite(x[k]).all() for k in ('e','e_mix','ade')))
            private[seed].append((x['e'],x['e_mix'],x['ade']))
        pending.clear()
    gated=False
    for ri,r in enumerate(roots):
        with training_inputs(r,site.accepted_lzf(ri,r)) as (f,ids,targets):
            groups,c=inventory(f,ids,r['root_id'],targets,int(r['h_count']))
            c.update(root_index=ri,fail_future30=0,fail_hist1920=0,fail_both=0,cv_none=0,included=0)
            for nm in groups:
                v=select(f[nm],K,CB,c)
                if v is None:continue
                _,q,y=v
                meta.append((ri,nm,q['v0'],q['a0'],q['tier'],y-q['cv']))
                pending.append(v)
                if len(pending)==(128 if gated else 200):
                    consume(not gated);gated=True
            counts.append(c)
    need(gated and sum(c['scenarios']for c in counts)==48379 and sum(c['records']for c in counts)==486484)
    if pending:consume(False)
    ri,nm,v,a,tiers,u=zip(*meta);v=np.asarray(v,'f8');n=len(v)
    rec=dict(root_index=np.asarray(ri,'i8'),group=np.asarray(nm,dtype=str),v0=v,a0=np.asarray(a,'f8'),
             a0_tier=np.asarray(tiers,'i8'),tier_p3=P.stratum_p3(v).astype('i8'),u=np.stack(u).astype('f8'))
    means={'n':n,'mean_ade_cv_mm':cvsum/n,'mean_ade_top1_mm':{}}
    for s in SEEDS:
        for key,parts in zip(('e','e_mix','ade'),zip(*private[s])):
            arr=np.concatenate(parts).astype('f8')
            need(arr.shape==((n,) if key=='ade' else (n,30,2)))
            rec[key+'_'+str(s)]=arr
        means['mean_ade_top1_mm'][str(s)]=float(rec['ade_'+str(s)].mean())
    need(n==sum(c['included']for c in counts) and n<=48379)
    means['better_than_cv']={s:bool(float(v)<means['mean_ade_cv_mm']) for s,v in means['mean_ade_top1_mm'].items()}
    buf=io.BytesIO();np.savez(buf,**rec)
    hashes={}
    with site.single_private_output() as fd:
        for nm,b in [('RECORDS.npz',buf.getvalue()),('GATE_VALUES.json',json.dumps(means,allow_nan=False).encode())]:
            hashes[nm]=private_write(fd,nm,b)
        listed=''.join(h+'  '+nm+'\n' for nm,h in hashes.items()).encode()
        hashes['SEALED_SHA256SUMS.txt']=private_write(fd,'SEALED_SHA256SUMS.txt',listed)
    need(site.confirm_closed_training_only(SEEDS,hashes) is True)
    fast=v[v>=.5]
    return dict(counts=counts,sha256=hashes,v0=dict(n=n,below_half=int((v<.5).sum()),
        p3_counts=[int((rec['tier_p3']==i).sum()) for i in range(3)],
        quantiles=np.quantile(v,[.01,.05,.10,.25,.50,.75,.90,.95,.99]).tolist(),
        deciles_ge_half=np.quantile(fast,np.arange(1,10)/10).tolist() if len(fast) else None))
def guarded(site):
    # Outer supervisor must also suppress native diagnostics, stderr, repr and crash dumps.
    try:return run_private(site)
    except BaseException:
        try:site.lock_incomplete()
        finally:raise SystemExit(41) from None

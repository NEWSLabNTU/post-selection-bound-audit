"""Separate CPU training pair domain. No model or prediction generation."""
from types import SimpleNamespace
from history import need,plans,checked,identity,value,scalar
from itertools import zip_longest
import numpy as np

def pairs(site,pin,roots,train,K,CB):
    material=[checked(site.training_bytes(f,pin['run_identity']),pin[h]) for f,h in
              [('order','order'),('membership','membership'),('config','run_config_sha256')]]
    keep=train.bind(*material,pin,roots)
    index={r['root_id']:r for r in roots}
    prev=-1
    counts=dict(all=0,hist_bad=0,future_bad=0,both_bad=0,cv_missing=0,eligible=0)
    with site.closed_predictions(pin) as predictions,site.approved_ego_index(pin) as roster:
        # Independently attested training-only keys in root and physical address order.
        from contextlib import ExitStack
        with ExitStack() as stack:
            for key,p in zip_longest(roster,predictions):
                need(key is not None and p is not None and key==p.key and key in keep)
                rid,scene,ego=key
                i=list(index).index(rid)
                if i!=prev:
                    need(i>prev)
                    stack.close()
                    h=stack.enter_context(site.training_snapshot(index[rid],role='pair'))
                    need(h.mode=='r' and h.filename==index[rid]['train_mtr_241'])
                    prev=i
                    addr=-1
                name=keep[key]['record_key']
                need(name and '/' not in name and name not in ('.','..'))
                link=h.id.links.get_info(name.encode())
                need(link.type==0 and link.u>addr)
                addr=link.u
                g=h[name]
                need(identity(g)==(scene,ego) and scalar(value(g,'track_index_to_predict'))==0)
                import h5py
                def ego_row(field,shape,dtype):
                    need(isinstance(g.get(field,getlink=True),h5py.HardLink))
                    ds=g[field]
                    need(isinstance(ds,h5py.Dataset) and not ds.is_virtual and not ds.external)
                    need(ds.shape==shape and ds.dtype==dtype)
                    return ds[0,...]
                t=ego_row('obj_trajs',(32,21,39),np.float32)
                mask=ego_row('obj_trajs_mask',(32,21),np.bool_)
                need(t.shape==(21,39) and mask.shape==(21,))
                q=K.history_quantities(CB,t,mask)
                field='center_gt_trajs_mask'
                need(isinstance(g.get(field,getlink=True),h5py.HardLink))
                ds=g[field]
                need(not ds.is_virtual and not ds.external)
                valid=ds[:30]
                need(valid.shape==(30,) and np.isin(valid,[0,1]).all())
                past=bool(q['hist_ok'])
                future=bool(valid.all())
                counts['all']+=1
                counts['hist_bad']+=int(not past)
                counts['future_bad']+=int(not future)
                counts['both_bad']+=int(not past and not future)
                y=None
                if past and future:
                    if q['cv'] is None: counts['cv_missing']+=1
                    else:
                        # Only the registered 30-frame training target is projected.
                        field='center_gt_trajs'
                        need(isinstance(g.get(field,getlink=True),h5py.HardLink))
                        ds=g[field]
                        need(not ds.is_virtual and not ds.external)
                        y=np.asarray(ds[:30,:2],dtype=np.float64)
                        need(y.shape==(30,2) and np.isfinite(y).all())
                        counts['eligible']+=1
                yield key,p,SimpleNamespace(key=key,past_19_20=past,future_first30=future,
                    cv=q['cv'],speed=q['v0'],y=y)
        need(counts['all']==site.expected_ego_count(pin))
        site.private_pair_counts(pin,counts)

def calibrate(site,train,check_train,K,CB,bindings,roots,seed):
    pin,rows=plans(bindings,roots,seed)
    site.require_training_role('pair',pin)
    tolerances=site.approved_numeric_tolerances(pin)
    with site.exclusive_residuals(pin) as sink:
        def stream():
            for r in train.residuals(pairs(site,pin,rows,train,K,CB)):
                need(sink.append(*r) is True)
                yield r
        cuts,values,n=check_train.dual_table(stream(),train,*tolerances)
        return sink.close_with_table(cuts,values,n)

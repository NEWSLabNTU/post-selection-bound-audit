"""Grouped, train-only fitting and observable-only deployment of context skill.

The frozen VAE and latent statistics are reused without weight updates. Internal
validation chooses only the update budget; the final predictor is initialized
again and fitted on every supplied training group for that budget. Outer test
and inner cross-fit held-out IDs must never be supplied in train_ids.
"""
import time
from pathlib import Path
import numpy as np
from .core import require, read, write, sha, digest, cv_predictions, skill_to_world
from .context import build_context, pack_context, make_model


def _seed(torch, c, stage):
    # The same reproducible initialization is used in selection and scratch refit.
    value = int(c['protocol']['seed'])
    torch.manual_seed(value); torch.cuda.manual_seed_all(value)


def _assets(c, device):
    from skill_future_selector_v1_1.learning import vae_and_stats
    return vae_and_stats(c, device)


def _records(root, c, ids):
    from .data import scene_inputs, scene_targets
    answer = {}
    for sid in sorted(ids):
        inp = scene_inputs(root, sid)
        target = scene_targets(root, sid)
        complete = np.asarray(target['complete_vehicle'], bool)
        require(complete.shape == (len(inp['pool']),), 'Motion supervision mask/domain mismatch')
        require(np.all(~complete | np.asarray(inp['skill_eligible'],bool)),
                'Training target is not a currently observed vehicle')
        y = np.asarray(target['future_local'],np.float32).copy()
        require(y.shape == (len(complete),30,2) and np.isfinite(y[complete]).all(),
                'Invalid complete future supervision')
        # Unsupervised future slots never enter an arithmetic loss term, even if
        # a later dataset uses nonfinite placeholders for unavailable futures.
        y[~complete]=0.
        answer[sid] = dict(context=build_context(inp,int(c['protocol']['context_neighbors'])),
                           complete=complete, y=y)
    return answer


def _batch(records, ids, torch, device, vae, zm, zs):
    rows = [records[sid] for sid in ids]
    batch = pack_context([r['context'] for r in rows],torch,device)
    n = batch['candidate_mask'].shape[1]
    y = np.zeros((len(rows),n,30,2),np.float32)
    mask = np.zeros((len(rows),n),bool)
    for j,r in enumerate(rows):
        count = len(r['complete']); y[j,:count] = r['y']; mask[j,:count] = r['complete']
    yt = torch.as_tensor(y,device=device); mt = torch.as_tensor(mask,device=device)
    require(bool(mt.any()), 'Motion batch has no complete vehicle target')
    with torch.no_grad():
        zt = torch.zeros((len(rows),n,8),dtype=torch.float32,device=device)
        zt[mt] = (vae.encode(yt[mt])[0]-zm)/zs
    return batch,yt,mt,zt


def _objective(torch, q, predicted, y, mask, ztarget, protocol):
    latent = (q-ztarget).square().mean(-1)
    trajectory = torch.nn.functional.smooth_l1_loss(predicted,y,reduction='none').mean((-1,-2))
    w = mask.to(q.dtype) / mask.sum(-1,keepdim=True).clamp_min(1)
    has = mask.any(-1)
    loss = ((float(protocol.get('latent_weight',1.))*latent +
             float(protocol['trajectory_weight'])*trajectory)*w).sum(-1)[has].mean()
    return loss


def _evaluate(model, records, ids, torch, device, vae, zm, zs, protocol):
    model.eval(); ade=[]; losses=[]
    population=len(ids)
    ids=[sid for sid in ids if records[sid]['complete'].any()]
    size=int(protocol.get('motion_batch_scenes',4))
    with torch.no_grad():
        for offset in range(0,len(ids),size):
            batch,y,mask,zt=_batch(records,ids[offset:offset+size],torch,device,vae,zm,zs)
            q=model(batch); predicted=vae.decode((q*zs+zm).reshape(-1,8)).reshape(*q.shape[:2],30,2)
            require(bool(torch.isfinite(predicted).all()), 'Nonfinite validation trajectory')
            a=torch.linalg.vector_norm(predicted-y,dim=-1).mean(-1)
            for j in range(len(batch['candidate_mask'])):
                if bool(mask[j].any()):
                    ade.append(float(a[j,mask[j]].mean()))
                    losses.append(float(_objective(torch,q[j:j+1],predicted[j:j+1],y[j:j+1],
                                                   mask[j:j+1],zt[j:j+1],protocol)))
    require(bool(ade), 'No supervised validation scene')
    return dict(trajectory_ADE_m=float(np.mean(ade)), loss=float(np.mean(losses)),
                supervised_scenes=len(ade), supplied_scenes=population,
                scenes_without_complete_vehicle=population-len(ids))


def _split(c, ids):
    entries={e['scene_id']:e for e in c['entries']}
    require(all(sid in entries for sid in ids),'Motion training ID absent from protocol')
    groups=sorted({entries[sid]['group'] for sid in ids},
                  key=lambda g:digest([c['protocol']['seed'],'motion_internal_validation_v2',g]))
    require(len(groups)>=5,'At least five training groups required for motion validation')
    n=max(1,int(round(len(groups)*float(c['protocol'].get('motion_validation_fraction',.2)))))
    require(n<len(groups)-1,'Too few fitting groups after internal validation')
    validation=set(groups[:n])
    fit_ids=sorted(sid for sid in ids if entries[sid]['group'] not in validation)
    val_ids=sorted(sid for sid in ids if entries[sid]['group'] in validation)
    require(set(fit_ids).isdisjoint(val_ids) and set(fit_ids)|set(val_ids)==set(ids),
            'Internal train/validation coverage mismatch')
    return fit_ids,val_ids,dict(fitting_groups=[g for g in groups if g not in validation],
                               validation_groups=sorted(validation))


def _train(c,records,fit_ids,val_ids,device,max_updates,min_updates,select):
    import torch
    p=c['protocol']; vae,zm,zs=_assets(c,device)
    _seed(torch,c,'fit'); model=make_model(torch,p).to(device)
    opt=torch.optim.AdamW(model.parameters(),lr=float(p['motion_lr']),
                          weight_decay=float(p['weight_decay']))
    curves=[];best=float('inf');best_update=None;wait=0
    supervised=sorted(sid for sid in fit_ids if records[sid]['complete'].any())
    require(len(supervised)>=max(3,len(fit_ids)//2),'Too few fitting logs with complete vehicle targets')
    batch_size=int(p.get('motion_batch_scenes',4));every=int(p.get('motion_eval_interval',25))
    # Each optimizer update traverses every supervised fitting scene. Four-scene
    # microbatches keep activation memory bounded; gradients are accumulated with
    # exact scene-equal weights before a single optimizer step. This preserves
    # the old full-batch-update semantics and does not silently reduce exposure.
    batches=[]
    for offset in range(0,len(supervised),batch_size):
        picked=supervised[offset:offset+batch_size]
        tensors=_batch(records,picked,torch,device,vae,zm,zs)
        batches.append((tensors,len(picked)/len(supervised)))
    for update in range(1,max_updates+1):
        model.train();opt.zero_grad(set_to_none=True)
        for (batch,y,mask,zt),weight in batches:
            q=model(batch);pred=vae.decode((q*zs+zm).reshape(-1,8)).reshape(*q.shape[:2],30,2)
            loss=_objective(torch,q,pred,y,mask,zt,p)*weight
            require(bool(torch.isfinite(loss)),'Nonfinite context-motion training loss')
            loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(),5.);opt.step()
        if update%every==0 or update==max_updates:
            train_metrics=_evaluate(model,records,supervised,torch,device,vae,zm,zs,p)
            val_metrics=_evaluate(model,records,val_ids,torch,device,vae,zm,zs,p) if val_ids else None
            curves.append(dict(update=update,training=train_metrics,validation=val_metrics))
            print('  context motion %s update %d/%d | train ADE %.5f%s' %
                  ('select' if select else 'refit',update,max_updates,
                   train_metrics['trajectory_ADE_m'],'' if val_metrics is None else
                   ' | inner validation ADE %.5f'%val_metrics['trajectory_ADE_m']),flush=True)
            if select and update>=min_updates:
                score=val_metrics['trajectory_ADE_m']
                if score<best-1e-5:
                    best=score;best_update=update;wait=0
                else:
                    wait+=1
                if wait>=int(p.get('motion_patience',6)):
                    break
    require(all(param.grad is None for param in vae.parameters()),'Frozen VAE acquired gradients')
    require(all(not param.requires_grad for param in vae.parameters()),'VAE weight became trainable')
    if select:
        require(best_update is not None,'No eligible internal-validation checkpoint')
    else:
        best_update=max_updates
    return model,curves,best_update


def fit(root,c,train_ids,path,device,smoke_updates=None):
    """Choose update count using only supplied training groups, then scratch refit."""
    import torch
    ids=sorted(set(train_ids));require(len(ids)==len(train_ids),'Duplicate motion training scene')
    expected=dict(signature=c['signature'],train_ids=ids,kind='context_motion_v2',
                  smoke_updates=smoke_updates,protocol_digest=digest(c['protocol']))
    meta=Path(path).with_suffix('.json')
    if meta.exists():
        record=read(meta)
        require(record['contract']==expected and sha(path)==record['sha256'],'Context motion cache mismatch')
        return load(path,c,device)
    require(not Path(path).exists(),'Uncommitted motion checkpoint exists; preserve and inspect it')
    start=time.perf_counter();records=_records(root,c,ids)
    supervised=[sid for sid in ids if records[sid]['complete'].any()]
    require(len(supervised)>=max(3,len(ids)//2),'Too few complete vehicle supervision logs')
    selection_curve=[];split=None
    if smoke_updates is None:
        fit_ids,val_ids,split=_split(c,ids)
        require(any(records[sid]['complete'].any() for sid in val_ids), 'Internal validation has no complete target')
        temporary,selection_curve,budget=_train(c,records,fit_ids,val_ids,device,
            int(c['protocol']['motion_max_updates']),int(c['protocol']['motion_min_updates']),True)
        del temporary
    else:
        require(int(smoke_updates)==smoke_updates and smoke_updates>0,'Invalid smoke update budget')
        budget=int(smoke_updates)
    model,refit_curve,_=_train(c,records,ids,[],device,budget,budget,False)
    state=dict(model=model.cpu().state_dict())
    from skill_future_selector_v1_1.learning import save_state
    save_state(path,state)
    write(meta,dict(contract=expected,sha256=sha(path),selected_updates=budget,
        internal_split=split,selection_curve=selection_curve,refit_curve=refit_curve,
        training_logs=len(ids),supervised_logs=len(supervised),
        training_vehicles=sum(int(records[s]['complete'].sum()) for s in ids),
        parameter_count=sum(p.numel() for p in model.parameters()),elapsed_s=time.perf_counter()-start,
        update_semantics='One scene-equal full-fitting-population optimizer step; four-scene gradient accumulation',
        selection_metric='Scene-equal ADE of complete vehicle futures on training-only internal groups',
        no_outer_or_crossfit_heldout_label_access=True))
    return load(path,c,device)


def load(path,c,device):
    import torch
    state=torch.load(path,map_location=device,weights_only=True)
    model=make_model(torch,c['protocol']).to(device)
    model.load_state_dict(state['model'],strict=True);model.eval()
    vae,zm,zs=_assets(c,device)
    return dict(model=model,vae=vae,zmean=zm,zstd=zs,device=device,
                protocol=c['protocol'],checkpoint_path=str(path))


def predict(bundle,inputs):
    """Observable-only deployment. Every token is encoded in one shared pass.

    All candidates receive a latent output; current available vehicles use the
    decoded skill forecast. Other classes/unavailable present states retain the
    unchanged CV fallback, determined without future visibility.
    """
    import torch
    predicted=cv_predictions(inputs).astype(np.float32)
    mask=np.asarray(inputs['skill_eligible'],bool)
    require(mask.shape==(len(predicted),),'Skill eligibility/domain mismatch')
    if mask.any():
        context=build_context(inputs,int(bundle['protocol']['context_neighbors']))
        batch=pack_context([context],torch,bundle['device'])
        bundle['model'].eval()
        with torch.no_grad():
            q=bundle['model'](batch)[0]
            selected=torch.as_tensor(mask,device=bundle['device'])
            local=bundle['vae'].decode(q[selected]*bundle['zstd']+bundle['zmean']).cpu().numpy()
        require(np.isfinite(local).all(),'Nonfinite context skill forecast; no silent fallback')
        predicted[mask]=skill_to_world(local,inputs['present'][mask])
    return predicted

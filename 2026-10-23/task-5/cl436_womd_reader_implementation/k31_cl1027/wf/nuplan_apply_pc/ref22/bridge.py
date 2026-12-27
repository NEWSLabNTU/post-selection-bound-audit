"""In-process application adapter only. No file, join, unlock or reporting entry."""
import numpy as np
from handoff import load,HandoffError
from actions import apply_system
from cl449.inputs import s0_summary,S0S_NAMES
from cl162 import core as pc,features_v1 as fv
import cl259_core as core

def need(ok):
    if not ok:raise HandoffError('Wayformer application identity')

def apply_private(system,*,handoff_ctx):
    # In-process only. Verification and construction live in apply_session.
    from apply_session import _Handoff
    from speed import native as anchor_speed,complete
    need(type(handoff_ctx) is _Handoff)
    batch,windows,ledger,blob,receipt=handoff_ctx.take(system)
    need(receipt['system']==system)
    arrays,identity,_=load(blob,receipt['handoff_sha256'])
    need(receipt['status']=='SUCCESS' and identity['system']==receipt['system'] and
         identity['mode']=='real' and identity['entry_version']=='cl1025-wf-blindfit-1.0' and
         identity['binding_sha256']==receipt['binding_sha256'] and
         identity['code_manifest_sha256']==receipt['code_manifest_sha256'])
    seed=identity['system']
    need(seed in (20261006,20261007,20261008) and
         identity['checkpoint']==dict(run_id='formal-s%d-v1'%seed,sha256=ledger.header['model']['checkpoint_sha256']))
    names=['ctx_'+x for x in fv.CTX_NAMES]+['N_w_div100','L_w_div100','ego_speed_t0_mps_cache_anchor']+S0S_NAMES
    need(identity['f0_columns']==names and identity['pdiff_columns']==names[:20] and core.C.K==31)
    n=len(batch.keys)
    need(len(set(batch.keys))==len(ledger.windows)==len(windows)==n)
    speeds=[]
    ids=[]
    def get(i):
        row=ledger.windows[i]
        traj,p,top=ledger.read_predictions(row)
        kind=np.array([{'S0':core.C.A_S0,'D':core.C.A_DEL,'R':core.C.A_REP}[a['kind']] for a in row['actions']],dtype=np.int64)
        need(kind[0]==core.C.A_S0 and np.sum(kind==core.C.A_REP)==31*batch.excess[i])
        need(np.array_equal(top,np.argmax(p.astype(np.float64),axis=1)))
        return kind,traj[:,:,:30,:2],p
    native=np.empty((n,30,2),np.float64)
    features=[]
    import json
    for i,w in enumerate(windows):
        rec,t,center=json.loads(batch.keys[i])
        need(ledger.windows[i]['key']==w.key==dict(recording_id=rec,anchor_us=t,center_id=center))
        need(batch.recording[i]==rec and batch.day[i]==w.vehicle_day)
        need(w.identity==ledger.windows[i]['window_id'])
        ids.append(w.identity)
        speeds.append(anchor_speed(w))
        _,modes,probs=get(i)
        native[i]=modes[0,np.argmax(probs[0])]
        L=len(w.candidate_ids)
        need(L==batch.excess[i])
        if L:
            need(w.occupancy==31)
            ctx=fv.ctx_vec(w.s0['obj_trajs'],w.s0['obj_trajs_mask'])
            features.append(np.concatenate([ctx,[(31+L)/100.,L/100.,speeds[i]],s0_summary(modes[0],probs[0])]))
    F=np.asarray(features,dtype=np.float64).reshape(-1,36)
    need(np.isfinite(F).all())
    batch=complete(batch,speeds,handoff_ctx)
    # Serialized triples remain the alignment keys. Only the two orderings use ledger IDs.
    from dataclasses import replace
    need(len(set(ids))==n and batch.speed is handoff_ctx.v0)
    batch=replace(batch,keys=tuple(ids))
    return apply_system(batch,arrays,F,native,get,core,pc)

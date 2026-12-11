"""Meaningful CPU semantic checks plus server-only actual Torch/CUDA gates."""
import argparse
from pathlib import Path
import numpy as np
from .core import *
from .context import build_context, pack_context, make_model, _causal_dynamics

def numeric_checks(inputs):
    from skill_future_selector_v1_1.core import ego_body_velocity_to_forward_y
    checks=[]
    require(np.array_equal(ego_body_velocity_to_forward_y([3.,1.]),[-1.,3.]),'Ego body coordinate regression')
    checks.append('corrected_ego_body_frame')
    times=np.array([-2.,-1.7,-1.,-.6,-.1,0.]);v=np.array([2.,3.]);xy=times[:,None]*v+np.array([4.,5.])
    heading=.2+.4*times;observed=np.array([True,True,False,True,True,True])
    vel,acc,yaw,vm,am=_causal_dynamics(xy,heading,times,observed,v)
    require(np.allclose(vel[vm],v,atol=1e-12) and np.allclose(acc[am],0.,atol=1e-12),
            'Irregular/missing-frame constant velocity derivative failed')
    require(np.allclose(yaw[vm],.4,atol=1e-12),'Yaw-rate wrap/time derivative failed')
    changed=xy.copy();changed[-2:]+=10
    later=_causal_dynamics(changed,heading,times,observed,v)
    require(np.array_equal(vel[:-2],later[0][:-2]) and np.array_equal(acc[:-2],later[1][:-2]),'Derivative reads later observation')
    checks+=['irregular_time_missing_frames','past_only_derivatives']
    context=build_context(inputs);n=len(inputs['pool'])
    require(context['history'].shape==(n+1,21,19),'History shape changed')
    require(np.all(context['history'][~context['history_mask']]==0),'Missing history creates unmasked features')
    require(np.all(context['edge_index'][:,0]==0) and np.all(context['edge_mask'][:,0]),'Ego is not an always-present context')
    for q in range(n):
        peers=context['edge_index'][q][context['edge_mask'][q]][1:]
        require(q+1 not in peers and len(np.unique(peers))==len(peers),'Self/duplicate peer edge')
        require(np.all(inputs['present'][peers-1,5]==1),'Unobserved peer in current neighbor domain')
    checks+=['missing_history_mask','all_candidate_domain','ego_always_context','legal_observed_peer_domain']
    perm=np.arange(n)[::-1];p=dict(inputs)
    for key in ('pool','present','motion','skill_eligible'):p[key]=inputs[key][perm]
    other=build_context(p);token_perm=np.r_[0,perm+1]
    for key in ('history','history_mask','current'):
        require(np.array_equal(context[key][token_perm],other[key]),'Candidate-order dependent '+key)
    require(np.array_equal(context['edge_geometry'][perm],other['edge_geometry']) and
            np.array_equal(context['edge_mask'][perm],other['edge_mask']),'Candidate-order dependent peer geometry')
    require(np.array_equal(token_perm[other['edge_index']],context['edge_index'][perm]),'Candidate-order dependent peer identity')
    checks.append('candidate_permutation_equivariance')
    class Poison:
        def __array__(self,*a,**kw):raise AssertionError('Future/gain read by observable feature builder')
    poisoned=dict(inputs,targets=Poison(),future_local=Poison(),gains=Poison(),complete_vehicle=Poison())
    poison=build_context(poisoned)
    for key in context:require(np.array_equal(context[key],poison[key]),'Observable features depend on hidden supervision')
    checks.append('no_future_or_gain_in_online_features')
    score=np.full(18*(n-18),-.1);ix,subset=action(score,n)
    require(ix is None and subset==tuple(range(18)),'Negative scores fail no-op')
    score[-1]=.1;ix,subset=action(score,n)
    require(ix==len(score)-1 and len(subset)==len(set(subset))==18 and n-1 in subset,'Swap domain/K18 changed')
    checks.append('one_swap_or_noop_K18')
    return checks

def gpu_checks(bundle,c,inputs,device):
    import torch
    checks=numeric_checks(inputs)
    model=bundle['model'];model.eval();base=build_context(inputs,c['protocol']['context_neighbors'])
    # Actual Torch forward alone and padded with a bigger fake-observation scene.
    more=dict(inputs);extra=3
    for key in ('pool','present','motion','skill_eligible'):
        more[key]=np.concatenate([inputs[key],inputs[key][-extra:].copy()],axis=0)
    # Added duplicate candidates are legitimate extra peers only in the OTHER scene.
    large=build_context(more,c['protocol']['context_neighbors'])
    solo=pack_context([base],torch,device);padded=pack_context([base,large],torch,device)
    with torch.no_grad():
        a=model(solo)[0];b=model(padded)[0,:len(a)]
        error=float((a-b).abs().max())
        require(error<=2e-5,'Scene padding/cross-scene context changed prediction')
        padding=model(padded)[0,len(a):]
        require(torch.isfinite(padding).all() and torch.count_nonzero(padding)==0,'Padded queries are not exactly masked')
        no_peers={k:v.clone() for k,v in solo.items()}
        no_peers['edge_mask'][:,:,1:]=False
        require(torch.isfinite(model(no_peers)).all(),'All-peer-masked attention produces NaN')
        # Force one edge for the connectivity check: tiny learned attention on
        # a real scene is not evidence that a computational path is disconnected.
        ego_reference=model(no_peers)
        ego_changed={k:v.clone() for k,v in no_peers.items()}
        ego_changed['history'][:,0,:,0]+=.1
        ego_delta=float((model(ego_changed)-ego_reference).abs().max())
        require(ego_delta>1e-8,'Interaction graph does not use ego history')
        peer_delta=None
        real_peer=int(base['edge_index'][0,1]) if base['edge_mask'][0,1] else 0
        if real_peer:
            peer_only={k:v.clone() for k,v in solo.items()}
            peer_only['edge_mask'][0,0,:]=False;peer_only['edge_mask'][0,0,1]=True
            peer_reference=model(peer_only)[0,0]
            peer_changed={k:v.clone() for k,v in peer_only.items()}
            peer_changed['history'][:,real_peer,:,0]+=.1
            peer_delta=float((model(peer_changed)[0,0]-peer_reference).abs().max())
            require(peer_delta>1e-8,'Interaction query does not use peer history')
    checks+=['torch_padding_invariance','padded_queries_zero','masked_attention_finite','ego_context_connected']
    if peer_delta is not None:checks.append('peer_context_connected')
    # Fresh training graph; test gradients without changing weights or optimizer state.
    model.zero_grad(set_to_none=True);q=model(solo);sel=torch.as_tensor(inputs['skill_eligible'],device=device)
    y=bundle['vae'].decode(q[0,sel]*bundle['zstd']+bundle['zmean']);y.square().mean().backward()
    grad=sum(float(p.grad.abs().sum()) for p in model.parameters() if p.grad is not None)
    require(grad>0 and all(p.grad is None or torch.isfinite(p.grad).all() for p in model.parameters()),'No finite motion gradient')
    require(all(p.grad is None and not p.requires_grad for p in bundle['vae'].parameters()),'Frozen VAE mutated/trainable')
    model.zero_grad(set_to_none=True)
    checks+=['decoder_gradient_reaches_frontend','vae_stays_frozen']
    return dict(checks=checks,padding_max_error=error,ego_context_change=ego_delta,peer_context_change=peer_delta,
                connectivity_check_scope='Forced single valid ego/peer edge verifies computational connection; not attribution of learned real-scene importance',
                trainable_gradient_l1=grad)

def local_audit(prepared):
    root=Path(prepared);rows=read(root/'prepared.json')['scenes'];passed=0;actions=0
    import ast
    for file in Path(__file__).parent.glob('*.py'):
        ast.parse(file.read_text(encoding='utf-8'),feature_version=(3,9))
    for row in rows:
        sid=row['scene_id']
        for name,h in row['files'].items():require(sha(root/'prepared'/sid/name)==h,'Prepared input checksum mismatch')
        inputs=load_npz(root/'prepared'/sid/'inputs.npz');checks=numeric_checks(inputs)
        actions+=18*(len(inputs['pool'])-18);passed+=1
    c=read(root/'protocol.json');require(len(set(c['folds'].values()))==5,'Missing outer folds')
    from .motion import _split
    for fold in range(5):
        training=[e['scene_id'] for e in c['entries'] if c['folds'][e['scene_id']]!=fold]
        valset={e['scene_id'] for e in c['entries'] if c['folds'][e['scene_id']]==fold}
        # New split helper accepts only supplied train IDs; no label files are read.
        wrapped=dict(c,protocol=PROTOCOL)
        fitting,tuning,_=_split(wrapped,training)
        require(not(set(fitting)|set(tuning))&valset,'Internal budget split includes outer heldout IDs')
        inner=folds([e for e in c['entries'] if e['scene_id'] in training],4,'inner-'+str(fold))
        for k in range(4):
            ids=[sid for sid in training if inner[sid]!=k];predict_ids={sid for sid in training if inner[sid]==k}
            fitting,tuning,_=_split(wrapped,ids)
            require(not(set(fitting)|set(tuning))&(valset|predict_ids),'Internal split leaks crossfit/outer labels')
    return dict(real_scenes=passed,original_r1_actions=actions,numeric_checks_per_scene=checks,
                all25_grouped_motion_budget_splits_checked=True,python39_syntax=True,
                torch_forward_gradient_replay_latency='Pending actual server smoke and full GPU run')

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--prepared',required=True)
    parser.add_argument('--save');args=parser.parse_args();result=local_audit(args.prepared)
    if args.save:write(args.save,result)
    print(result)

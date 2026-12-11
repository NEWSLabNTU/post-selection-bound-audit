"""Read-only native-mode diagnostics for the worst held-out scene; no selector changes."""
from pathlib import Path
import numpy as np
from cross_backbone.common import config,read,write
from cross_backbone.panel import panel,scene
from cross_backbone.adapters import create

c=config('config.server.json');p=panel(c);a=create(c,'WF');sid='aefc75dc572356d4__0'
entry=next(e for e in p['entries'] if e['scene_id']==sid);s=scene(c,entry,'WF');tokens=a.get_candidate_pool(s)

def mode_info(selected):
    m=a.mapping(s,selected);torch=a.torch
    with torch.inference_mode():
        memory,mask=a.model.model.encoder([m['agents']],[m['matrix']],a.device)
        h=torch.as_tensor(m['agents'][None,0,:,:8],device=a.device,dtype=torch.float32)
        scores,trajs=a.model.model.decoder(memory,mask,histories=h)
    logit=scores[0].cpu().numpy();pred=trajs[0,:,:,:2].cpu().numpy().astype(np.float64)
    gt=s['arrays']['labels'][None,:,:2].astype(np.float64)
    ade=np.linalg.norm(pred-gt,axis=-1).mean(-1);order=torch.topk(scores,k=3,dim=1).indices[0].cpu().numpy()
    return dict(top_mode=int(order[0]),top3_modes=order.tolist(),top3_logits=logit[order].tolist(),
                top1_logit_margin=float(logit[order[0]]-logit[order[1]]),top1_ADE=float(ade[order[0]]),
                best_of_all_modes_ADE=float(ade.min()))

base=mode_info(a.get_native_topk(s));rows=[]
for seed in c['training']['seeds']:
    actions=read(Path(c['run_root'])/'training/WF'/str(seed)/str(p['folds'][sid])/'decisions.json')['rows']
    d=next(x for x in actions if x['scene_id']==sid);selected=tuple(tokens[j] for j in d['selected_ranks'])
    result=mode_info(selected)
    rows.append(dict(seed=seed,action_index=d['action_index'],max_selector_score=d['max_score'],
                     outgoing_tokens=sorted(set(a.get_native_topk(s))-set(selected)),
                     incoming_tokens=sorted(set(selected)-set(a.get_native_topk(s))),
                     mode_changed=result['top_mode']!=base['top_mode'],**result))
report=dict(scene_id=sid,same_candidate_membership=True,baseline=base,selected=rows,
            scope='Post-hoc native mode observation; does not justify deleting the scene or changing J')
write(Path(c['run_root'])/'audit/WF_tail_mode_probe.json',report);print(report,flush=True)

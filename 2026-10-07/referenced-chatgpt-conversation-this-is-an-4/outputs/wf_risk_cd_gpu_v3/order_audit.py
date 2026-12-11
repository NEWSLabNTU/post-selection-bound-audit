"""Observable-only full candidate tensor permutation audit, fixed audit RNG."""
import os,sys
os.environ['CUDA_VISIBLE_DEVICES']='0';os.environ['CUBLAS_WORKSPACE_CONFIG']=':4096:8'
from common import *
# Import only IO functions; restore isolated GPU worker before importing torch.
from native import load
os.environ['CUDA_VISIBLE_DEVICES']='0'
def main():
 register();tm=read(ROOT/'teacher_manifest.json');result=read(ROOT/'results/complete.json');sys.path.insert(0,str(ROOT.parent/'selector_selection_conditioned_v1/dev_vendor'));import numpy as np,torch
 from cross_backbone.adapters import WayformerAdapter
 from screen import action_subset
 assert torch.cuda.is_available();adapter=WayformerAdapter(tm['WF_spec'],'cuda:0',20261006);torch.set_num_threads(1);rng=np.random.default_rng(1729);rows=[]
 for row in result['rows']:
  if row['status']!='passed':continue
  sid=row['scene_id'];wr=read(ROOT/'native/WF'/sid/'complete.json');a=load(ROOT/'native/WF'/sid/'inputs.npz');tokens=wr['tokens'];perm=rng.permutation(len(tokens));b=dict(a,pool=a['pool'][perm]);shuffled=[tokens[i] for i in perm];original=dict(entry=dict(scene_id=sid,scenario_token=sid.split('__')[0]),arrays=a,metadata=dict(agent_tokens=tokens,native_order=tokens));perturbed=dict(original,arrays=b,metadata=dict(agent_tokens=shuffled,native_order=tokens));sets=[tuple(tokens[:19])];p=row['policies'][0]
  if p['Top1_index'] is not None:sets.append(action_subset(tokens,p['Top1_index']))
  errors=[]
  for subset in sets:
   x=adapter.predict_subset(original,subset);y=adapter.predict_subset(perturbed,tuple(reversed(subset)));delta=float(np.max(np.abs(x-y)));assert delta<=1e-5;errors.append(delta)
  rows.append(dict(scene_id=sid,baseline_and_first_policy_errors=errors,candidate_permutation=perm.tolist()))
 assert len(rows)==result['passed_scenes'];write(ROOT/'results/random_candidate_order_audit.json',dict(passed=True,rows=rows,cases=len(rows),seed=1729,max_prediction_difference=max(max(r['baseline_and_first_policy_errors']) for r in rows),native_order_restored=True,model_or_labels_changed=False,GT_not_used=True,actual_device=str(adapter.device)));print('RANDOM_CANDIDATE_ORDER_AUDIT_PASSED',len(rows),flush=True)
if __name__=='__main__':main()

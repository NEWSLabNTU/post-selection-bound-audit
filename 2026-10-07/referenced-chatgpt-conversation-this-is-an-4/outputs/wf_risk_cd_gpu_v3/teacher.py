"""Checkpoint/config and policy-source audit; no model inference."""
import os,sys
os.environ['CUDA_VISIBLE_DEVICES']=''
from common import *
def main():
 register();base=ROOT.parent/'selector_listwise_v1';sc=ROOT.parent/'selector_selection_conditioned_v1';p=read(sc/'development/plan.json');panel=read(base/'inputs/panel.json');entries={e['scene_id']:e for e in panel['entries']};dev=set(p['development_groups']);reserved=set(p['reserved_confirmation_groups']);selected=read(base/'results/selected_steps.json');assert selected['outer_test_read'] is False
 rows=[];donors=[]
 for f in range(5):
  ids=set(panel['splits'][str(f)]['outer_train']);groups={entries[s]['group'] for s in ids};assert not groups&(dev|reserved)
  donor=sc/'motion80'/(str(f)+'.pt');meta=read(donor.with_suffix('.json'));assert meta['sha256']==sha(donor) and set(meta['contract']['train_ids'])==ids
  donors.append(dict(fold=f,path=str(donor),sha256=sha(donor),train_scene_ids=sorted(ids),train_recordings=sorted(groups)))
  step=next(r['step'] for r in selected['choices'] if (r['objective'],r['model'],r['outer_fold'])==('B','WF',f))
  for seed in [20261006,20261007,20261008]:
   root=base/'results/refit/B/WF'/str(f)/'all'/str(seed);meta=read(root/'complete.json');pt=root/str(step)/'ranker.pt';assert set(meta['train_ids'])==ids and meta['no_outer_test_gain_access'] is True and meta['continuous_updates']==step and sha(pt)==meta['files'][pt.relative_to(base).as_posix()]
   rows.append(dict(policy_id=f'WF_B80_f{f}_s{seed}',fold=f,seed=seed,step=step,checkpoint=str(pt),sha256=sha(pt),train_scene_ids=sorted(ids),train_recordings=sorted(groups),checkpoint_selection_scene_ids=sorted(ids),motion_donor_fold=f))
 project=sc/'direct_wayformer';spec=dict(p['models']['WF'],project_root=str(project),checkpoint=str(project/'output/wayformer.1/version_0/checkpoints/last.ckpt'));assert sha(spec['checkpoint'])==spec['checkpoint_sha256']
 for n,h in spec['source_sha256'].items():assert sha(project/n)==h
 sys.path.insert(0,str(project));import torch
 cfg=torch.load(spec['checkpoint'],map_location='cpu',weights_only=False)['hyper_parameters']['config'];assert cfg.NUM_AGENTS==19 and cfg.DIM_T==20 and cfg.pred_horizon==30
 fields={k:getattr(cfg,k,None) for k in ['NUM_AGENTS','DIM_T','pred_horizon','USE_HISTORY','OPTION','NUM_BLOCKS','HIDDEN_SIZE']};assert len(rows)==15
 write(ROOT/'teacher_manifest.json',dict(passed=True,policies=rows,donors=donors,WF_spec=spec,native_config=fields,native_config_source='saved_checkpoint_hyper_parameters/config plus hashed Wayformer/wayformer_config.py',native_config_json_missing_not_fabricated=True,source_selected_steps_sha256=sha(base/'results/selected_steps.json'),source_panel_sha256=sha(base/'inputs/panel.json'),development_groups=sorted(dev),confirmation_groups=sorted(reserved),model_inference=False,new_recordings_unseen_by_teacher_and_motion=True));print('TEACHER_GATE_PASSED',flush=True)
if __name__=='__main__':main()

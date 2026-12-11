"""Metadata/checksum-only WF teacher and motion-donor registration, no torch import."""
from pathlib import Path
import os
os.environ['CUDA_VISIBLE_DEVICES']=''
from common import ROOT,read,sha,write,register
REMOTE=Path('/root/autodl-tmp');SC=REMOTE/'selector_selection_conditioned_v1';BASE=REMOTE/'selector_listwise_v1'
def main():
 register();old=read(SC/'development/plan.json');panel=read(BASE/'inputs/panel.json');entry={e['scene_id']:e for e in panel['entries']};dev=set(old['development_groups']);reserved=set(old['reserved_confirmation_groups']);assert not dev&reserved
 selection=read(BASE/'results/selected_steps.json');assert selection['outer_test_read'] is False and selection['criterion_only_raw_mean_U'] is True
 rows=[];donors=[]
 for f in range(5):
  expected=set(panel['splits'][str(f)]['outer_train']);groups={entry[s]['group'] for s in expected};assert not groups&dev and not groups&reserved
  dp=SC/'motion80'/(str(f)+'.pt');dm=read(dp.with_suffix('.json'));assert set(dm['contract']['train_ids'])==expected;assert sha(dp)==dm['sha256']
  donors.append(dict(fold=f,path=str(dp),sha256=dm['sha256'],metadata_sha256=sha(dp.with_suffix('.json')),train_scene_ids=sorted(expected),train_recordings=sorted(groups),held_new_recordings=sorted(dev),unseen_new_recordings=True,old_internal_selection_only=True))
  chosen=next(r for r in selection['choices'] if (r['objective'],r['model'],r['outer_fold'])==('B','WF',f))
  for seed in [20261006,20261007,20261008]:
   p=BASE/'results/refit/B/WF'/str(f)/'all'/str(seed);m=read(p/'complete.json');assert set(m['train_ids'])==expected and m['no_outer_test_gain_access'] is True and m['continuous_updates']==chosen['step'];pt=p/str(chosen['step'])/'ranker.pt';h=sha(pt);assert h==m['files'][pt.relative_to(BASE).as_posix()]
   rows.append(dict(policy_id=f'WF_B80_f{f}_s{seed}',fold=f,seed=seed,selected_step=chosen['step'],checkpoint=str(pt),checkpoint_sha256=h,metadata_sha256=sha(p/'complete.json'),train_scene_ids=sorted(expected),checkpoint_selection_scene_ids=sorted(expected),train_recordings=sorted(groups),checkpoint_selection_recordings=sorted(groups),new_recordings_unseen_by_training_and_selection=True,motion_donor_fold=f))
 assert len(rows)==15
 ckpt=SC/'direct_wayformer/output/wayformer.1/version_0/checkpoints/last.ckpt';assert sha(ckpt)==old['models']['WF']['checkpoint_sha256']
 cfg=SC/'direct_wayformer/config/wayformer.1.json';raw=read(cfg)
 def budgets(v):
  if isinstance(v,dict):return [x for k,x in v.items() if k=='NUM_AGENTS']+sum([budgets(x) for x in v.values()],[])
  if isinstance(v,list):return sum([budgets(x) for x in v],[])
  return []
 assert 19 in budgets(raw)
 write(ROOT/'teacher_manifest.json',dict(passed=True,policies=rows,motion_donors=donors,policy_count=15,frozen_backbone_checkpoint=str(ckpt),frozen_backbone_sha256=sha(ckpt),native_config=str(cfg),native_config_sha256=sha(cfg),K_agents=19,ego_additional=True,source_selected_steps_sha256=sha(BASE/'results/selected_steps.json'),source_panel_sha256=sha(BASE/'inputs/panel.json'),new_scene_teacher_is_out_of_sample_not_new_crossfit=True,prospective_risk_folds_need_feature_teacher_isolation=True,no_model_load_or_inference=True,confirmation_labels_access=False,raw_new_data_transferred=False))
 print('WF_TEACHER_METADATA_VERIFIED',len(rows),len(donors),flush=True)
if __name__=='__main__':main()

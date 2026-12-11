"""Freeze complete A/B policy and donor provenance before new labels."""
import os,sys
os.environ['CUDA_VISIBLE_DEVICES']=''
from common import *
def main():
 register();old=read(V3/'teacher_manifest.json');p=read(SC/'development/plan.json');panel=read(BASE/'inputs/panel.json');selected=read(BASE/'results/selected_steps.json');assert not selected['outer_test_read']
 e={x['scene_id']:x for x in panel['entries']};dev=set(p['development_groups']);reserved=set(p['reserved_confirmation_groups']);assert dev.isdisjoint(reserved)
 donors=old['donors'];rows=[]
 for f in range(5):
  ids=set(panel['splits'][str(f)]['outer_train']);groups={e[s]['group'] for s in ids};assert groups.isdisjoint(dev|reserved)
  d=donors[f];assert d['fold']==f and sha(d['path'])==d['sha256'] and set(d['train_scene_ids'])==ids
  for name in ['SF','WF']:
   for arm in ['A','B']:
    step=next(x['step'] for x in selected['choices'] if (x['objective'],x['model'],x['outer_fold'])==(arm,name,f))
    for seed in [20261006,20261007,20261008]:
     folder=BASE/'results/refit'/arm/name/str(f)/'all'/str(seed);meta=read(folder/'complete.json');pt=folder/str(step)/'ranker.pt'
     assert set(meta['train_ids'])==ids and meta['no_outer_test_gain_access'] and meta['continuous_updates']==step
     digest=sha(pt);assert digest==meta['files'][pt.relative_to(BASE).as_posix()]
     if name=='WF' and arm=='B':assert digest==next(x['sha256'] for x in old['policies'] if (x['fold'],x['seed'])==(f,seed))
     rows.append(dict(policy_id=f'{name}_{arm}80_f{f}_s{seed}',model=name,objective=arm,fold=f,seed=seed,step=step,checkpoint=str(pt),sha256=digest,train_ids=sorted(ids),train_recordings=sorted(groups),checkpoint_selection_excludes_all_development=True,donor_sha256=d['sha256']))
 specs=dict(SF=p['models']['SF'],WF=old['WF_spec'])
 for spec in specs.values():
  assert sha(spec['checkpoint'])==spec['checkpoint_sha256']
  for n,h in spec['source_sha256'].items():assert sha(Path(spec['project_root'])/n)==h
 assert len(rows)==60
 queue=read(V3/'D_preparation/queue.json');cohort=[q for q in queue if read(V3/'gains'/q['scene_id']/'complete.json')['status']=='passed'];assert len(cohort)==64
 for q in cohort:assert q['group'] in dev and q['group'] not in reserved
 write(ROOT/'teacher_manifest.json',dict(passed=True,policies=rows,donors=donors,specs=specs,source_selected_steps_sha256=sha(BASE/'results/selected_steps.json'),source_panel_sha256=sha(BASE/'inputs/panel.json'),old_teacher_sha256=sha(V3/'teacher_manifest.json'),cohort=cohort,development_groups=sorted(dev),confirmation_groups=sorted(reserved),all_new_recordings_unseen=True,no_new_checkpoint_selection=True))
 print('TEACHER_GATE',len(rows),len(cohort),flush=True)
if __name__=='__main__':main()

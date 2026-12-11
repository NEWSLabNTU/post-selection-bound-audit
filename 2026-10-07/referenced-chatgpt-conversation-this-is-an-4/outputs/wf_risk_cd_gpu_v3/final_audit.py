"""Read-only acceptance against sealed files and every acquired policy/action identity."""
import sys,math,collections,statistics,time
from common import *
from native import load
from screen import action_subset,policy_queries

def main():
 register();result=read(ROOT/'results/complete.json');queue=read(ROOT/'D_preparation/queue.json');tm=read(ROOT/'teacher_manifest.json');staging=read(ROOT/'STAGING_MANIFEST.json');assert result['complete'] and not result['confirmation_used'];assert len(queue)==453
 assert sha(ROOT/'D_preparation/queue.json')==staging['source_queue_sha256'];reserved=set(staging['reserved_confirmation_groups']);groups=set(staging['development_groups']);assert not groups&reserved
 for file in staging['files']:
  q=ROOT/file['relative'];assert q.stat().st_size==file['bytes'] and sha(q)==file['sha256'];assert file.get('group') not in reserved
 assert read(ROOT/'CODE_DEPENDENCY_GATE.json')['passed']
 restored=read(ROOT/'RESTORED_DEPENDENCY.json');assert restored['passed'] and sha(restored['path'])==restored['sha256'];assert read(ROOT/'FEATURE_REPLAY_GATE.json')['passed']
 for path,h in read(ROOT/'CODE_DEPENDENCY_GATE.json')['files'].items():assert sha(path)==h
 for row in tm['policies']+tm['donors']:
  q=row.get('checkpoint',row.get('path'));assert sha(q)==row['sha256'];assert not set(row['train_recordings'])&(groups|reserved)
 import numpy as np
 policies={r['policy_id']:r for r in tm['policies']};positive=[];utility=[];checked_files=0;legal=queried=executed=cats=0;allrows=[]
 for item in queue[:result['attempted_scenes']]:
  sid=item['scene_id'];row=read(ROOT/'gains'/sid/'complete.json');assert row['scene_id']==sid and row['queue_index']==item['queue_index'] and row['group']==item['group'];allrows.append(row)
  for mode in ['WF','SF']:
   meta=read(ROOT/'native'/mode/sid/'complete.json')
   for n,h in meta.get('files',{}).items():assert sha(ROOT/'native'/mode/sid/n)==h;checked_files+=1
  fm=read(ROOT/'features'/sid/'complete.json')
  for n,h in fm.get('files',{}).items():assert sha(ROOT/'features'/sid/n)==h;checked_files+=1
  if row['status']!='passed':assert not row['policies'];continue
  wr=read(ROOT/'native/WF'/sid/'complete.json');n=wr['N'];count=19*(n-19);gain=load(ROOT/'gains'/sid/'gains.npz');assert gain['D'].shape==(count,) and gain['queried_mask'].shape==(count,);assert np.isnan(gain['D'][~gain['queried_mask']]).all() and np.isfinite(gain['D'][gain['queried_mask']]).all();assert sha(ROOT/'gains'/sid/'gains.npz')==row['files']['gains.npz'];checked_files+=1
  assert {p['policy_id'] for p in row['policies']}==set(policies) and len(row['policies'])==15;wanted=set();primary=set()
  for p in row['policies']:
   score=load(ROOT/'features'/sid/(p['policy_id']+'.npz'))['scores'];top,near=policy_queries(score);assert top==p['Top1_index'] and near==p['near_indices'];wanted.update(near)
   if top is None:assert p['D']==0 and not p['B_executed']
   else:
    primary.add(top);wanted.add(top);assert gain['queried_mask'][top] and abs(float(gain['D'][top])-p['D'])<1e-12;assert p['B_executed'] and len(action_subset(wr['tokens'],top))==19;executed+=1
   assert p['catastrophic']==(p['D']<-.5);cats+=p['catastrophic'];assert abs(p['J0']-float(gain['J0']))<1e-12
  assert np.array_equal(gain['action_indices'],np.asarray(sorted(wanted),np.int64)) and np.array_equal(gain['primary_indices'],np.asarray(sorted(primary),np.int64));assert row['selected_dangerous']==any(p['catastrophic'] for p in row['policies']);legal+=count;queried+=len(wanted);utility.append(float(np.mean([p['D'] for p in row['policies']])))
  if row['selected_dangerous']:positive.append(item)
  sanity=row['sanity'];assert sanity['same_K'] and sanity['ordering_restored'] and max(sanity['baseline_repeat_error'],sanity['membership_permutation_error'],sanity['native_prediction_error'])<=1e-5;assert sanity['GPU_peak_allocated_bytes']>0
 assert len(positive)==result['selected_dangerous_scenes'];assert result['stopping_reason'] in ['five_closed_new_operational_ADE_harm_episodes','frozen_development_queue_exhausted','predeclared_deadline'];assert result['attempted_scenes']%50==0 or result['attempted_scenes']==453
 sorted_u=sorted(utility);trim=int(.1*len(sorted_u));trimmed=sorted_u[trim:len(sorted_u)-trim] if trim else sorted_u
 observations=[read_json for read_json in [__import__('json').loads(s) for s in (ROOT/'GPU_OBSERVATION.jsonl').read_text().splitlines()] if read_json['compute_processes']];assert observations,'No actual CUDA process observed'
 failures=collections.Counter(row['status'] for row in allrows if row['status']!='passed');mode_differences=[c['absolute_difference'] for r in allrows if r['status']=='passed' for c in r['sanity']['Top1_singleton_checks']]
 summary=dict(passed=True,checked_files=checked_files,attempted_scenes=result['attempted_scenes'],passed_scenes=len(utility),failed_scenes=result['technical_or_frontend_failures'],failure_status_counts=dict(failures),dangerous_scenes=len(positive),closed_operational_episodes=result['closed_operational_episodes'],dangerous_recordings=result['selected_dangerous_recordings'],dangerous_scene_ids=[x['scene_id'] for x in positive],legal_actions=legal,queried_actions=queried,unknown_action_labels_missing=True,executed_policy_actions=executed,catastrophic_policy_actions=cats,descriptive_development_mean_policy_averaged_U_m=statistics.mean(utility) if utility else None,descriptive_development_bilateral10pct_trimmed_U_m=statistics.mean(trimmed) if trimmed else None,max_singleton_batch_J_difference=max(mode_differences,default=0),actual_CUDA_process_observations=len(observations),not_natural_distribution_performance=True,not_statistical_independence_threshold=True,all_source_and_data_hashes_verified=True,confirmation_read=False,new_risk_training=False,stopping_reason=result['stopping_reason'])
 write(ROOT/'results/final_audit.json',summary);print('FINAL_AUDIT_PASSED',summary,flush=True)
if __name__=='__main__':main()

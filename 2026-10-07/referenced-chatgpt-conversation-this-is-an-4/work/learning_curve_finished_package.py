"""Audit and archive completed results only; never runs a model or opens sealed inputs."""
import csv,hashlib,json,math,statistics,zipfile
from pathlib import Path
R=Path('/root/autodl-tmp/data_size_learning_curve_v1')
def read(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert read(R/'STATUS.json')['status']=='complete'
assert read(R/'ACCEPTANCE.json')['passed'] and read(R/'TESTS.json')['passed']
plan=read(R/'plan.json');reg=read(R/'REGISTRATION.json');repairs=read(R/'CODE_REPAIRS.json');checked=0
for n,h in reg['files_SHA256'].items():assert sha(R/n)==repairs.get(n,{}).get('current_SHA256',h)
for name in plan['models']:
 assert read(R/(name+'_data_complete.json'))['windows']==994
 assert read(R/(name+'_evaluation_complete.json'))['passed']
assert read(R/'inner_complete.json')['trajectories']==360 and read(R/'refit_complete.json')['trajectories']==90
for stage,count in [('inner',360),('refit',90)]:
 paths=list((R/'results'/stage).rglob('complete.json'));assert len(paths)==count
 for p in paths:
  m=read(p);f=m['fold'];design=plan['outer_splits'][str(f)]['sizes'][str(m['size'])];outer=set(plan['outer_splits'][str(f)]['test'])
  assert not outer&set(m['train_groups']);assert set(m['train_groups'])<=set(design['train']);assert not set(m['train_groups'])&set(m['validation_groups']);assert m['outer_test_labels_accessed'] is False
  if stage=='inner':assert not outer&set(m['validation_groups']) and m['step']==1000
  else:assert set(m['validation_groups'])==outer and set(m['train_groups'])==set(design['train'])
  for n,h in m['files'].items():assert sha(R/n)==h;checked+=1
for name in plan['models']:
 for q in plan['queue']:
  e=read(R/'evaluation'/name/q['scene_id']/'complete.json');assert e['outer_checkpoint_preselected'] and len(e['policies'])==9
  for n,h in e['files'].items():assert sha(R/'evaluation'/name/q['scene_id']/n)==h;checked+=1
result=read(R/'RESULTS.json')
with (R/'tables/recording_utilities.csv').open(encoding='utf-8-sig',newline='') as f:table=list(csv.DictReader(f))
for row in result['summary']:
 vals=[float(v['U']) for v in table if v['model']==row['model'] and v['size']==str(row['size'])]
 assert len(vals)==80 and abs(statistics.mean(vals)-row['mean'])<1e-12 and abs(statistics.stdev(vals)-row['SD'])<1e-12
ci_pass=all(s['CI95'][0]>0 for s in result['summary'] if s['size']==64)
assert result['joint_development_positive_U']==ci_pass and result['criterion_registry']['development_joint_positive_U']['passed']==ci_pass
main_pass=all(c['CI95'][0]>0 for c in result['contrasts'] if c['role']=='primary_expansion');assert result['joint_expansion_signal']==main_pass
audit=dict(passed=True,inner_complete=360,refit_complete=90,per_model_evaluated_windows=994,hashed_files_checked=checked,independent_development_recordings=80,sealed_access=False,new_model_forward=False,new_training=False,source_hashes=True,group_isolation=True,mean_SD_recalculated=True,criterion_aliases_share_one_test=True)
(R/'DELIVERY_AUDIT.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
archive=R.parent/'data_size_learning_curve_v1_results.zip'
roots=[p for p in R.iterdir() if p.is_file() and p.suffix in ['.py','.json','.md','.png','.svg','.log']]
files=roots+[p for folder in ['tables','results','evaluation','source_history'] for p in (R/folder).rglob('*') if p.is_file()]
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in files:z.write(p,'data_size_learning_curve_v1/'+p.relative_to(R).as_posix())
delivery=dict(passed=True,archive=str(archive),archive_SHA256=sha(archive),archive_bytes=archive.stat().st_size,files=len(files),contains_raw_nuplan=False,contains_backbone_weights=False,contains_selector_checkpoints=True,sealed_access=False,GPU_tasks_complete=True)
(R/'DELIVERY.json').write_text(json.dumps(delivery,indent=2),encoding='utf-8')
print(json.dumps(dict(audit=audit,delivery=delivery)))

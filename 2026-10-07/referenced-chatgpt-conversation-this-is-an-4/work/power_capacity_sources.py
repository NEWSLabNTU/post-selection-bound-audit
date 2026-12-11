import csv,json,pathlib,sys
R=pathlib.Path('/root/autodl-tmp')
OUT=R/'power_capacity_audit_v1'; OUT.mkdir(exist_ok=True)
tm=json.loads((R/'selector_generalization_v4/teacher_manifest.json').read_text())
with (OUT/'old64_actions.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['scene_id','group','model','objective','fold','seed','U']);w.writeheader()
 for model in ['SF','WF']:
  for q in tm['cohort']:
   p=R/'selector_generalization_v4/evaluation'/model/q['scene_id']/'complete.json'
   v=json.loads(p.read_text())
   if v['status']=='passed':
    for a in v['policies']:
     w.writerow(dict(scene_id=v['scene_id'],group=v['group'],model=model,objective=a['objective'],fold=a['fold'],seed=a['seed'],U=a['D']))
for name,spec in tm['specs'].items():
 print('PROJECT',name,spec['project_root'])
 for rel in ['Wayformer/wf_dataset.py','Wayformer/utils.py','config/wayformer.1.json']:
  p=pathlib.Path(spec['project_root'])/rel
  if p.exists(): (OUT/(name+'_'+p.name)).write_bytes(p.read_bytes())
for root in sys.path:
 p=pathlib.Path(root)/'nuplan/planning/scenario_builder/nuplan_db/nuplan_scenario.py'
 if p.exists():
  for rel in ['planning/scenario_builder/nuplan_db/nuplan_scenario.py','planning/scenario_builder/nuplan_db/nuplan_scenario_utils.py','database/nuplan_db/nuplan_scenario_queries.py','planning/scenario_builder/scenario_utils.py']:
   f=pathlib.Path(root)/'nuplan'/rel
   if f.exists(): (OUT/f.name).write_bytes(f.read_bytes())
print('EXPORTED_OLD_ACTIONS_AND_STATIC_SOURCES',OUT)

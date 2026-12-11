"""Copy explicitly scoped source and provenance evidence; never model/result arrays."""
import os,sys,json,hashlib,shutil,csv
sys.dont_write_bytecode=True
os.environ['CUDA_VISIBLE_DEVICES']=''
from pathlib import Path
B=Path('/root/autodl-tmp');O=B/'time_source_audit_v1';S=O/'inputs/source_snapshot'
rows=[]
def copy(p,label):
 p=Path(p)
 if not p.is_file():return
 assert p.suffix in ['.py','.md','.json','.yaml','.yml','.txt','.csv']
 assert p.name not in ['complete.json','RESULTS.json','metrics.csv','STATUS.json']
 data=p.read_bytes();q=S/label;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(data)
 rows.append(dict(path=str(p),snapshot=label,sha256=hashlib.sha256(data).hexdigest(),bytes=len(data)))
tm=json.loads((B/'data_size_learning_curve_v1/teacher_manifest.json').read_text())
for name,spec in tm['specs'].items():
 root=Path(spec['project_root'])
 for folder in ['Wayformer','utils','diagnostics']:
  if (root/folder).exists():
   for p in sorted((root/folder).rglob('*.py')):copy(p,f'{name}/{p.relative_to(root)}')
 for namefile in ['train_wf.py','nuplan_data_processor.py','train_VAE.py','eval.py']:copy(root/namefile,f'{name}/{namefile}')
 for p in sorted(root.glob('output/*/*/hparams.yaml')):copy(p,f'{name}/{p.relative_to(root)}')
for rel in ['data_size_learning_curve_v1/data.py','data_size_learning_curve_v1/common.py','data_size_learning_curve_v1/teacher_manifest.json','data_expansion_audit_v1/WSL_TRAINING_EVIDENCE.json','data_expansion_audit_v1/model_provenance.json','data_expansion_audit_v1/SF_CHECKPOINT_METADATA.json','data_expansion_audit_v1/WF_CHECKPOINT_METADATA.json','data_expansion_audit_v1/source_history/SF_data_manifest.json','local_source_scope_audit_v3/OFFICIAL_MINI_CATALOG.json','h_precount_v2/precount2.py','catalog_identifiability_v1/catalog_ident.py','autobot_readonly_v1/report.md']:
 copy(B/rel,rel)
for base in ['selector_listwise_v1/cross_backbone','selector_listwise_v1/skill_context_selector_v2','selector_selection_conditioned_v1/dev_vendor/skill_context_selector_v2','selector_selection_conditioned_v1/cross_backbone','confirmation_experiment_v1/confirmation_experiment_v1','confirmation_experiment_v1']:
 root=B/base
 if root.exists():
  for p in root.glob('*.py'):copy(p,base+'/'+p.name)
for base in ['selector_selection_conditioned_v1','selector_listwise_v1']:
 copy(B/base/'dev_acquisition.py',base+'/dev_acquisition.py')
for repo in ['UniTraj','scenarionet','nuplan-devkit']:
 root=B/'autobot_readonly_v1/repos'/repo
 print('REPO',repo,root.exists())
 if root.exists():
  patterns={'UniTraj':['unitraj/datasets/*.py','unitraj/models/__init__.py','unitraj/models/autobot/*.py','unitraj/configs/*.yaml','unitraj/configs/method/autobot.yaml'], 'scenarionet':['scenarionet/converter/nuplan/*.py','scenarionet/converter/utils.py'], 'nuplan-devkit':['nuplan/planning/scenario_builder/nuplan_db/nuplan_scenario.py','nuplan/planning/scenario_builder/nuplan_db/nuplan_scenario_utils.py','nuplan/database/nuplan_db/nuplan_scenario_queries.py','nuplan/database/utils/pointclouds/lidar.py']}[repo]
  for pat in patterns:
   for p in root.glob(pat):copy(p,f'{repo}/{p.relative_to(root)}')
with (O/'SOURCE_SNAPSHOT.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=['path','snapshot','sha256','bytes']);w.writeheader();w.writerows(rows)
print('SOURCES',len(rows))
for p in sorted((B/'data_expansion_audit_v1/source_history').glob('*')):print('HISTORY',p.name)
for q in [B/'autobot_readonly_v1/repos',B/'mini_training_assets_v1',B/'controlled_seed_training_v1_1',B/'confirmation_assets_v1',B/'new_log_seed_workspace_v1']:
 if q.is_dir():print('TOP',str(q),sorted(p.name for p in q.iterdir())[:45])
import zipfile
with zipfile.ZipFile(O/'source_snapshot.zip','w',zipfile.ZIP_DEFLATED) as z:
 for r in rows:z.write(S/r['snapshot'],r['snapshot'])

import sys,os,json,hashlib,csv,zipfile
sys.dont_write_bytecode=True;os.environ['CUDA_VISIBLE_DEVICES']=''
from pathlib import Path
B=Path('/root/autodl-tmp');O=B/'time_source_audit_v1';S=O/'inputs/source_snapshot'
rows=list(csv.DictReader((O/'SOURCE_SNAPSHOT.csv').open()))
def copy(p,label):
 p=Path(p)
 if not p.is_file():return
 data=p.read_bytes();q=S/label;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(data)
 rows.append(dict(path=str(p),snapshot=label,sha256=hashlib.sha256(data).hexdigest(),bytes=len(data)))
for base in ['selector_selection_conditioned_v1/dev_vendor/cross_backbone','selector_risk_veto_v1/vendor/skill_context_selector_v2','controlled_seed_training_v1_1']:
 for p in (B/base).glob('*.py'):copy(p,base+'/'+p.name)
for rel in ['data_expansion_audit_v1/source_history/SF_training_contract.json','new_log_seed_workspace_v1/received/training_data_manifest.json','new_log_seed_workspace_v1/received/training_contract.json','selector_risk_veto_v1/assets/motion_protocol.json','selector_selection_conditioned_v1/development/plan.json']:
 copy(B/rel,rel)
sdk=B/'confirmation_assets_v1/nuplan-devkit'
for rel in ['nuplan/planning/scenario_builder/scenario_utils.py','nuplan/planning/scenario_builder/nuplan_db/nuplan_scenario.py','nuplan/planning/scenario_builder/nuplan_db/nuplan_scenario_utils.py','nuplan/database/nuplan_db/nuplan_scenario_queries.py','nuplan/database/utils/boxes/box3d.py']:
 copy(sdk/rel,'active_devkit/'+rel)
repo=B/'autobot_readonly_v1/repos/UniTraj'
for p in (repo/'unitraj/models').rglob('*.py'):copy(p,'UniTraj/'+str(p.relative_to(repo)))
for p in (repo/'unitraj/utils').glob('*.py'):copy(p,'UniTraj/'+str(p.relative_to(repo)))
hist=json.loads((B/'data_expansion_audit_v1/source_history/SF_training_complete.json').read_text())
safe={k:hist[k] for k in ['seed','contract_signature','completed_epochs','optimizer_updates','checkpoint','checkpoint_sha256','checkpoint_selection','VAE_z_unchanged']}
(O/'SF_TRAINING_COMPLETION_PROJECTION.json').write_text(json.dumps(safe,indent=2))
with (O/'SOURCE_SNAPSHOT.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=['path','snapshot','sha256','bytes']);w.writeheader();w.writerows(rows)
with zipfile.ZipFile(O/'source_snapshot.zip','w',zipfile.ZIP_DEFLATED) as z:
 for q in S.rglob('*'):
  if q.is_file():z.write(q,str(q.relative_to(S)))
print('SOURCES',len(rows))

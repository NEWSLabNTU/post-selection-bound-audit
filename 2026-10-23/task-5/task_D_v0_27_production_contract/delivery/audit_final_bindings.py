"""Local byte/AST/plan audit; no server, service or native workload."""
import argparse,ast,hashlib,json
from pathlib import Path

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def save(p,v):
    with p.open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False,sort_keys=True,indent=2);f.write('\n')
def nodes(p):return {x.name:ast.dump(x,include_attributes=False) for x in ast.parse(Path(p).read_text(encoding='utf-8')).body if isinstance(x,(ast.FunctionDef,ast.ClassDef))}

def main():
    p=argparse.ArgumentParser();p.add_argument('--official',type=Path,required=True);a=p.parse_args()
    here=Path(__file__).resolve().parent;out=here/'outputs_final';plan=load(out/'MACHINE_PLAN_V0_27.json')
    inventory=load(out/'DEPLOYMENT_INVENTORY.json');checks=[]
    for row in inventory['files']:
        checks.append({'path':row['remote_path'],'sha256':row['sha256'],'pass':sha(row['local_source'])==row['sha256']})
    assert all(r['pass'] for r in checks)
    e12=a.official/'task_E/v0_12_tiny_artifact_binding';e13=a.official/'task_E/v0_13_external_approval'
    handoff=load(e13/'HANDOFF.json')
    assert all(sha(e13/'code'/n)==v for n,v in handoff['code_sha256'].items())
    before=nodes(e12/'code/run_dynamic_autobot_sample.py');after=nodes(e13/'code/run_dynamic_autobot_sample.py')
    functions=('native_write','BoundedFile','Quota','limits_for','native_inputs','validate_gate','validate_cohort','expectations')
    unchanged={n:before[n]==after[n] for n in functions}
    unchanged['checker_evaluate']=nodes(e12/'code/corrected_target_gate.py')['evaluate']==nodes(e13/'code/corrected_target_gate.py')['evaluate']
    assert all(unchanged.values())
    prior=load(here.parent/'task_D_v0_26_actual_adapters/server_evidence/config/PLAN.json')
    assert plan['native_C']['code_sha256']==prior['native_C']['code_sha256']
    formal=load(a.official/'task_D_v0_24_frozen_sample_runtime_binding/outputs/MACHINE_PLAN_V0_24.json')
    assert plan['batch_ids']==[b['batch_id'] for b in formal['batches'][1:]]
    assert all(v is False for v in plan['authorization'].values())
    approval=load(out/'PRODUCTION_APPROVAL_PENDING.json');assert approval['approved'] is False and approval['plan_sha256']==sha(out/'MACHINE_PLAN_V0_27.json')
    selected=formal['batches'][1:]
    counts={'full_20_anchors':sum(b['anchors'] for b in formal['batches']),
      'full_20_targets':sum(b['all_targets_per_model'] for b in formal['batches']),
      'continuation_anchors':sum(b['anchors'] for b in selected),
      'continuation_recordings':sum(b['recordings'] for b in selected),
      'continuation_full_targets':sum(b['all_targets_per_model'] for b in selected),
      'sample_anchors_expected':sum(b['sample_anchors'] for b in selected),
      'sample_targets_expected':sum(b['sample_targets_per_model'] for b in selected),
      'sample_ego_targets_expected':sum(b['sample_ego_training_targets'] for b in selected),
      'scene_sdc_mappings_expected_not_observed':sum(b['expected_scene_sdc_mappings'] for b in selected)}
    result={'status':'PASS','plan_sha256':sha(out/'MACHINE_PLAN_V0_27.json'),'file_checks':checks,
      'E_handoff_sha256':sha(e13/'HANDOFF.json'),'unchanged_native_ast':unchanged,
      'C_nine_code_hashes_unchanged_from_real_v026_E2E':True,'counts':counts,
      'approval_sha256':sha(out/'PRODUCTION_APPROVAL_PENDING.json'),'approval_is_false':True,
      'entry_sha256':sha(here/'code/production_cli.py'),
      'production_deployment_or_execution':False,'server_access':False,
      'unverified_until_authorized_launch':['fresh PID/start_ticks/code/config/openers and exact HELD proof',
        'fresh df/stage caps/fixed overhead and completion budget','actual deployed package hash inventory',
        'formal 2-20 conversion/preprocessing, including 556 scene SDC mappings']}
    save(out/'FINAL_BINDING_AUDIT.json',result)
    print(json.dumps({'status':'PASS','bound_files':len(checks),'plan_sha256':result['plan_sha256'],'counts':counts}))

if __name__=='__main__':main()

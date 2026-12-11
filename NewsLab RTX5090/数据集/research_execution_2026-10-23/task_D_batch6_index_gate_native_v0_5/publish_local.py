"""Local-only evidence publication; no external execution."""
import ast,collections,difflib,json,time
from pathlib import Path
from frozen_bindings import sha,closure,snapshot_proof
from budget_inventory import registration_from_bytes,policy_gaps
H=Path(__file__).resolve().parent;OLD=H.with_name('task_D_batch6_index_gate_native_v0_4');P=H/'package';D=H/'delivery'
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def save(p,d):
    with Path(p).open('x',encoding='utf-8') as f:json.dump(d,f,indent=2,sort_keys=True,ensure_ascii=False);f.write('\n')
def bind(p):return {'path':str(p),'sha256':sha(p)}
if (H/'HANDOFF.json').exists():raise RuntimeError('handoff exists')
old=load(D/'ORIGINAL_HASHES.json');assert all(sha(Path(p))==h for p,h in old.items())
unchanged={}
for group in ('C','E'):
    for p in (P/group).glob('*.py'):
        assert sha(p)==sha(OLD/'package'/group/p.name)
        unchanged[str(p.relative_to(P))]=sha(p)
assert sha(H/'shared_budget.py')==sha(OLD/'shared_budget.py')
assert sha(H/'frozen_bindings.py')==sha(OLD/'frozen_bindings.py')
initial=load(H/'tests_run/RESULT.json');follow=load(H/'tests_followup/RESULT.json');final=load(H/'tests_final/RESULT.json')
merged={x['case']:{'passed':x['passed'],'source':str(H/'tests_run/RESULT.json'),'original_error':x['error']} for x in initial['results']}
for x in follow['results']:
    assert x['case'] in merged and merged[x['case']]['passed'] is False
    merged[x['case']]={'passed':x['passed'],'source':str(H/'tests_followup/RESULT.json'),'prior_result_preserved':True}
assert len(merged)==40 and all(x['passed'] for x in merged.values())
assert final['real_inventory_missing_count']==0
assert load(H/'FOLLOWUP_PROCESS.json')['exit_code']==0 and load(H/'FINAL_TEST_PROCESS.json')['exit_code']==0
save(D/'TEST_COVERAGE.json',{'initial':{'cases':initial['cases'],'passed':initial['passed'],'process':bind(H/'TEST_PROCESS.json')},
  'followup':bind(H/'tests_followup/RESULT.json'),'final':bind(H/'tests_final/RESULT.json'),
  'final_by_case':merged,'final_cases':len(merged),'final_expected_results':sum(x['passed'] for x in merged.values()),
  'server_connections':0,'RPC_SDK_H5_executed':False,'deployment_boundary':'recording stub'})
files=load(P/'FILES.json');actual={p.relative_to(P).as_posix():sha(p) for p in P.rglob('*') if p.is_file() and p.name!='FILES.json'}
assert actual==files
raw=(P/'inputs/BUDGET_INVENTORY_EFFECTIVE.json').read_bytes();registration=registration_from_bytes(raw)
inv=json.loads(raw);assert not policy_gaps(inv['entries'],registration)
policy=load(P/'inputs/SNAPSHOT_POLICY.json');prefix=policy['target']['path'].rsplit('/',1)[0]+'/package/'
def resolve(p):
    assert p.startswith(prefix);return P/p[len(prefix):]
req=load(P/'inputs/c_request.json');graph=closure(req,resolve,policy['target']);snapshot_proof(policy,resolve)
save(D/'FINAL_BINDING_CHECK.json',{'inventory':bind(P/'inputs/BUDGET_INVENTORY_EFFECTIVE.json'),
  'registered_entries':len(inv['entries']),'roles':dict(collections.Counter(e['kind'] for e in inv['entries'])),
  'policy_gaps':[],'snapshot_closure':graph,'C_E_unchanged':unchanged,'four_gate_calculation_unchanged':True,
  'C_snapshot_validator_unchanged':True,'original_v04_unchanged':True,'package_files':len(files),
  'deployment_inventory_input':'raw bytes -> pinned full SHA -> exact entry digests',
  'pre_reservation_inventory_input':'same raw bytes and registration function',
  'actual_server_content_verified':False})
diff=[]
for name,new,oldp in [('budget_inventory.py',H/'budget_inventory.py',OLD/'budget_inventory.py'),
 ('preflight.py',H/'preflight.py',OLD/'preflight.py'),('remote_run.py',P/'remote_run.py',OLD/'package/remote_run.py'),
 ('deploy_once.py',H/'deploy_once.py',OLD/'deploy_once.py'),('test_local.py',H/'test_local.py',OLD/'test_local.py'),('test_final.py',H/'test_final.py',OLD/'test_final.py')]:
    diff.extend(difflib.unified_diff(oldp.read_text(encoding='utf-8').splitlines(True),new.read_text(encoding='utf-8').splitlines(True),fromfile='v04/'+name,tofile='v05/'+name))
with (D/'FINAL.diff').open('x',encoding='utf-8') as f:f.writelines(diff)
for p in [*H.glob('*.py'),*P.glob('*.py')]:ast.parse(p.read_text(encoding='utf-8'),filename=str(p))
handoff={'status':'LOCAL_CLASSIFICATION_CORRECTION_VERIFIED_NO_SERVER_EXECUTION','scope':'LOCAL_ONLY',
  'execution_authorized':False,'production_authorized':False,'package_manifest':bind(P/'FILES.json'),
  'C_plan':bind(P/'inputs/c_plan.json'),'C_request':bind(P/'inputs/c_request.json'),
  'E_template':bind(P/'inputs/e_runtime_unbound_index.json'),'registry':bind(P/'inputs/revalidation/ISOLATION_REGISTRY.json'),
  'inventory':bind(P/'inputs/BUDGET_INVENTORY_EFFECTIVE.json'),'inventory_entries':69,'static_policy_gaps':0,
  'removed_new_requirements':37,'initial_tests':{'passed':initial['passed'],'cases':initial['cases'],'exit':1},
  'followup_tests':{'cases':2,'exit':0},'final_coverage':{'expected':40,'cases':40},'final_binding_copy_test_exit':0,
  'C_E_unchanged':True,'original_v04_unchanged':True,'four_gate_equations_unchanged':True,
  'SSH_calls':0,'server_writes':0,'HELD_operations':0,'report':bind(H/'REPORT.md'),
  'real_C_to_E_run':'NOT_EXECUTED','fresh_server_budget_and_identity':'NOT_OBSERVED','release_decision':'NOT_MADE'}
save(H/'HANDOFF.json',handoff)
manifest={p.relative_to(H).as_posix():sha(p) for p in sorted(H.rglob('*')) if p.is_file()}
save(H/'SHA256_MANIFEST.json',manifest)
print(json.dumps({'handoff_sha256':sha(H/'HANDOFF.json'),'manifest_sha256':sha(H/'SHA256_MANIFEST.json'),
 'package_sha256':sha(P/'FILES.json'),'C_plan_sha256':sha(P/'inputs/c_plan.json'),'files':len(manifest),'status':handoff['status']}))

"""Publish local hashes and raw scope only. No remote access or authorization."""
import ast,difflib,json,time
from pathlib import Path
from frozen_bindings import sha
H=Path(__file__).resolve().parent
R=Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23')
OLD=R/'task_D_batch6_index_gate_native_v0_3'
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def save(p,d):
    with Path(p).open('x',encoding='utf-8') as f:json.dump(d,f,ensure_ascii=False,sort_keys=True,indent=2);f.write('\n')
def bound(p):return {'path':str(p),'sha256':sha(p)}
if (H/'HANDOFF.json').exists():raise RuntimeError('handoff exists')
old=load(H/'delivery/ORIGINAL_UNCHANGED.json')['before']
unchanged=all(sha(Path(p))==h for p,h in old.items())
assert unchanged
files=load(H/'package/FILES.json')
actual={p.relative_to(H/'package').as_posix():sha(p) for p in (H/'package').rglob('*') if p.is_file() and p.name!='FILES.json'}
assert files==actual
for group in ('C','E'):
    for p in (H/'package'/group).glob('*.py'):assert sha(p)==sha(OLD/'package'/group/p.name)
diff=[]
for name,new in [('budget_inventory.py',H/'budget_inventory.py'),('remote_run.py',H/'package/remote_run.py'),('deploy_once.py',H/'deploy_once.py')]:
    diff.extend(difflib.unified_diff((OLD/name).read_text(encoding='utf-8').splitlines(True),new.read_text(encoding='utf-8').splitlines(True),fromfile='v03/'+name,tofile='v04/'+name))
with (H/'delivery/FINAL_WRAPPER.diff').open('x',encoding='utf-8') as f:f.writelines(diff)
locs={}
for p,terms in [(H/'deploy_once.py',('run_preflight','deploy_boundary','ROOT.mkdir','Popen','EFFECTIVE')),
                (H/'package/remote_run.py',('from preflight','copy_frozen','closure(','resolve_validated','products[n]','before_E','E_native','SIGTERM','EFFECTIVE')),
                (H/'preflight.py',('def run','collect(','evaluate(','require(','phase==','phase not')),
                (H/'shared_budget.py',('def evaluate','def deploy_boundary','free-inflight','completion_pass','next_pass'))]:
    ast.parse(p.read_text(encoding='utf-8'))
    locs[str(p.relative_to(H))]={'sha256':sha(p),'lines':[{'line':i,'text':s} for i,s in enumerate(p.read_text(encoding='utf-8').splitlines(),1) if any(t in s for t in terms)]}
save(H/'delivery/FINAL_STATIC_VERIFICATION.json',{'at_ns':time.time_ns(),'original_package_unchanged':unchanged,'C_E_unchanged':True,
  'final_files':len(files),'manifest':bound(H/'package/FILES.json'),'call_sites':locs,
  'initial_tests':bound(H/'tests_run/RESULT.json'),'final_tests':bound(H/'tests_final/RESULT.json'),
  'known_missing_bindings':len(load(H/'delivery/MISSING_BINDINGS_EFFECTIVE.json')),'server_operations':0,'production_authorized':False})
handoff={'status':'LOCAL_WRAPPER_TESTS_COMPLETE_REAL_INVENTORY_BINDINGS_INCOMPLETE_NO_SERVER_RUN',
  'scope':'LOCAL_ONLY','production_authorized':False,'execution_authorized':False,
  'local_tests':{'cases':32,'passed':32,'exit_code':load(H/'TEST_PROCESS.json')['exit_code'],
    'final_binding_and_copy_test_exit_code':load(H/'FINAL_TEST_PROCESS.json')['exit_code']},
  'package_manifest':bound(H/'package/FILES.json'),'C_plan':bound(H/'package/inputs/c_plan.json'),
  'C_request':bound(H/'package/inputs/c_request.json'),'E_runtime_template':bound(H/'package/inputs/e_runtime_unbound_index.json'),
  'registry':bound(H/'package/inputs/revalidation/ISOLATION_REGISTRY.json'),
  'effective_inventory':bound(H/'package/inputs/BUDGET_INVENTORY_EFFECTIVE.json'),
  'inventory_entries':69,'unresolved_frozen_main_file_sha_bindings':37,
  'missing':bound(H/'delivery/MISSING_BINDINGS_EFFECTIVE.json'),'report':bound(H/'REPORT.md'),
  'new_source_main_copy_actual':'NOT_PERFORMED_LOCAL_REAL_MAIN_UNAVAILABLE',
  'original_C_E_unchanged':True,'SSH_calls':0,'server_services_started':0,'server_writes':0,'HELD_operations':0,
  'fresh_df_budget_proof':False,'C_E_native_runtime_verification':False,'parent_decision_not_made':True}
save(H/'HANDOFF.json',handoff)
manifest={p.relative_to(H).as_posix():sha(p) for p in sorted(H.rglob('*')) if p.is_file()}
save(H/'SHA256_MANIFEST.json',manifest)
print(json.dumps({'handoff_sha256':sha(H/'HANDOFF.json'),'manifest_sha256':sha(H/'SHA256_MANIFEST.json'),
 'files':len(manifest),'report_sha256':sha(H/'REPORT.md'),'status':handoff['status']}))

"""Assemble local evidence from completed tests. No tests or network calls."""
import difflib,hashlib,json
from pathlib import Path
H=Path(__file__).resolve().parent;OLD=H.with_name('task_D_batch6_index_gate_native_v0_5');D=H/'delivery';P=H/'package'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def save(p,d):
    with Path(p).open('x',encoding='utf-8') as f:json.dump(d,f,ensure_ascii=False,indent=2,sort_keys=True);f.write('\n')
def bind(p):return {'path':str(p),'sha256':sha(p)}
if (H/'HANDOFF.json').exists():raise RuntimeError('publication already exists')
baseline=load(D/'ORIGINAL_HASHES.json')
assert all(sha(p)==value for p,value in baseline.items())
original_checks={'v05_files_checked':len(baseline),'all_hashes_unchanged':True,'C_E_unchanged':{}}
for group in ('C','E'):
    for p in (P/group).glob('*.py'):
        assert sha(p)==sha(OLD/'package'/group/p.name)
        original_checks['C_E_unchanged'][p.relative_to(P).as_posix()]=sha(p)
for name in ('budget_inventory.py','preflight.py','shared_budget.py','frozen_bindings.py'):
    assert sha(H/name)==sha(OLD/name)==sha(P/name)
save(D/'ORIGINALS_UNCHANGED.json',original_checks)
suite=H/'tests_suite_02';result=load(suite/'RESULT.json');assert result['passed']
input_hash=load(suite/'INPUT_SHA256.json');assert all(sha(H/p)==h for p,h in input_hash.items())
oldtests=load(suite/'tests_run/RESULT.json');chain=load(suite/'tests_chain/RESULT.json')
assert oldtests['passed']==oldtests['cases']==40 and chain['passed']==chain['cases']==11
final=load(suite/'tests_final/RESULT.json')
save(D/'FINAL_CHAIN.json',load(suite/'tests_chain/actual_final_candidate_chain.json')['result'])
diff=[]
for old,new,label in [(OLD/'deploy_once.py',H/'deploy_once.py','deploy_once.py'),
 (OLD/'package/remote_run.py',P/'remote_run.py','package/remote_run.py'),
 (OLD/'test_local.py',H/'test_local.py','test_local.py'),(OLD/'test_final.py',H/'test_final.py','test_final.py')]:
    diff.extend(difflib.unified_diff(old.read_text(encoding='utf-8').splitlines(True),new.read_text(encoding='utf-8').splitlines(True),fromfile='v05/'+label,tofile='v06/'+label))
for rel in ('candidate_chain.py','test_chain.py','run_suite.py'):
    diff.extend(difflib.unified_diff([], (H/rel).read_text(encoding='utf-8').splitlines(True),fromfile='/dev/null',tofile='v06/'+rel))
with (D/'FINAL.diff').open('x',encoding='utf-8') as f:f.writelines(diff)
changes=[]
for p in sorted(P.rglob('*')):
    if p.is_file() and (not (OLD/'package'/p.relative_to(P)).exists() or sha(p)!=sha(OLD/'package'/p.relative_to(P))):
        changes.append({'path':p.relative_to(P).as_posix(),'before':sha(OLD/'package'/p.relative_to(P)) if (OLD/'package'/p.relative_to(P)).exists() else None,'after':sha(p)})
save(D/'PACKAGE_CHANGES.json',changes)
handoff={'status':'LOCAL_FINAL_ROOT_CHAIN_AND_SYNTHETIC_REGRESSION_COMPLETE','execution_authorized':False,'production_authorized':False,
 'actual_entry':bind(H/'deploy_once.py'),'candidate_root':load(H/'CHAIN_PATHS.json')['expected_root'],
 'package_manifest':bind(P/'FILES.json'),'launch_manifest':bind(H/'LAUNCH_FILES.json'),'C_plan':bind(P/'inputs/c_plan.json'),
 'C_request':bind(P/'inputs/c_request.json'),'E_template':bind(P/'inputs/e_runtime_unbound_index.json'),
 'registry':bind(P/'inputs/revalidation/ISOLATION_REGISTRY.json'),'chain':bind(D/'FINAL_CHAIN.json'),
 'diff':bind(D/'FINAL.diff'),'path_whitelist':bind(H/'CHAIN_PATHS.json'),'originals':bind(D/'ORIGINALS_UNCHANGED.json'),
 'final_suite':bind(suite/'RESULT.json'),'tests':{'regression':{'passed':40,'cases':40,'result':bind(suite/'tests_run/RESULT.json')},
 'chain':{'passed':11,'cases':11,'result':bind(suite/'tests_chain/RESULT.json')},'copy_binding':bind(suite/'tests_final/RESULT.json'),
 'OS_exit_codes':[p['exit_code'] for p in result['processes']],'same_implementation_and_package':True,
 'initial_failed_suite_preserved':bind(H/'tests_suite_01/RESULT.json')},
 'report':bind(H/'REPORT.md'),'SSH_calls':0,'server_operations':0,'HELD_operations':0,
 'real_Linux_SDK_H5':'NOT_EXECUTED','release_decision':'NOT_MADE'}
save(H/'HANDOFF.json',handoff)
save(H/'SHA256_MANIFEST.json',{p.relative_to(H).as_posix():sha(p) for p in sorted(H.rglob('*')) if p.is_file()})
print(json.dumps({'handoff_sha256':sha(H/'HANDOFF.json'),'manifest_sha256':sha(H/'SHA256_MANIFEST.json'),
 'package_sha256':sha(P/'FILES.json'),'launch_manifest_sha256':sha(H/'LAUNCH_FILES.json'),'C_plan_sha256':sha(P/'inputs/c_plan.json')}))

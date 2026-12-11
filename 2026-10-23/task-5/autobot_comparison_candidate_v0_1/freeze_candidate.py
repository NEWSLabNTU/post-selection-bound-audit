"""Mechanical local hash assembly; no networking, subprocesses or scientific imports."""
import ast
import difflib
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
BASE=ROOT.parent/'real_candidate_v0_7'

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def put(path,value):path.write_text(json.dumps(value,ensure_ascii=True,indent=2)+'\n',encoding='ascii')

def functions(path):
    text=path.read_text(encoding='utf-8');lines=text.splitlines(keepends=True)
    return {n.name:''.join(lines[n.lineno-1:n.end_lineno]) for n in ast.parse(text).body
            if isinstance(n,(ast.FunctionDef,ast.ClassDef))}

def main():
    if (ROOT/'FILES.json').exists():raise FileExistsError('candidate already frozen')
    original=json.loads((BASE/'FILES.json').read_text(encoding='utf-8'))
    assert sha(BASE/'FILES.json')=='26e3ce9327dc57d6e54d7dad3a381a7887a7a8c21bd9a0812ea7bde909cc045c'
    for name,digest in original['files'].items():assert sha(BASE/name)==digest,name
    plan_path=ROOT/'comparison/COMPARISON_PLAN.json'
    plan=json.loads(plan_path.read_text(encoding='utf-8'))
    for name in plan['inputs']:plan['inputs'][name]=sha(ROOT/'comparison'/name)
    put(plan_path,plan)
    from contract import plan_scope,CASES,UNITS
    scope=plan_scope(plan)
    pairs=json.loads((ROOT/'comparison/pairs.json').read_text(encoding='utf-8'))
    assert len(pairs)==151 and sum(len(p['targets']) for p in pairs)==1463
    preserved=['protocol.py','linux_kernel.py','cases.py','v0_basis.py','real_comparison_entry.py','TRANSPORT_ASCII.json',
        'comparison/exact_inputs.py','comparison/native_memory.py','comparison/single_directory.py',
        'comparison/autobot_read_config.json','comparison/wayformer_read_config.json',
        'comparison/autobot_model_config.json','comparison/wayformer_model_config.json',
        'comparison/pairs.json','comparison/plan.json','comparison/CONSUMER_BINDINGS.json']
    identical={n:{'old_sha256':sha(BASE/n),'new_sha256':sha(ROOT/n),
                  'byte_equal':(BASE/n).read_bytes()==(ROOT/n).read_bytes()} for n in preserved}
    assert all(r['byte_equal'] for r in identical.values())
    guarded={
      'contract.py':['profile','choose_cpu','check_affinity','check_limits','properties','check_scope','check_terminal_scope','check_abrupt_exit_evidence','scope_argv'],
      'remote.py':['deadline','bounded_child','decode_child','scope_stage','preflight','stage'],
      'validation_entry.py':['verify_files','pinned_ed25519_keys','ssh_argv','TransportFailure','transport','_transport','archive_transport_failure'],
      'launch_once.py':['sha','case_summary','entry_argv','record_entry'],
      'comparison/compare_worker.py':['install_selected_packages','audit_selected_imports','sha','report_value','report_bytes','Events','check_pairs','check_batch_identity','load_dependencies'],
      'comparison/forward_capture.py':['AtForward','capture_forward']}
    unchanged={}
    for name,names in guarded.items():
        a,b=functions(BASE/name),functions(ROOT/name)
        unchanged[name]={n:a[n]==b[n] for n in names}
        assert all(unchanged[name].values()),name
    # Resource constants/profiles/scope identities precede first function: byte-equivalent text.
    for name in ('contract.py','remote.py'):
        a=(BASE/name).read_text(encoding='utf-8').split('\ndef ',1)[0]
        b=(ROOT/name).read_text(encoding='utf-8').split('\ndef ',1)[0]
        if name=='remote.py':
            a='\n'.join(x for x in a.splitlines() if not x.startswith('from contract import'))
            b='\n'.join(x for x in b.splitlines() if not x.startswith('from contract import'))
        assert a==b,name+' resource/bootstrap constants'
    put(ROOT/'SAFETY_EQUIVALENCE.json',{'base_manifest_sha256':sha(BASE/'FILES.json'),
        'whole_files_byte_identical':identical,'unchanged_function_source':unchanged,
        'changed_shared_files':['contract.py','remote.py','prepare_stdin.py','validation_entry.py','launch_once.py'],
        'changed_shared_scope':'fixed model scope, approval projection and result/count acceptance only; no safety logic change',
        'scope_units_unchanged':UNITS,'native_linux_retested':False})
    names=[str(p.relative_to(ROOT)).replace('\\','/') for p in ROOT.rglob('*') if p.is_file()]
    names=sorted(n for n in names if n not in ('FILES.json','FINAL.diff')
        and not n.startswith(('local_checks','local_run','assembly_history/','APPROVAL_PENDING_')))
    manifest={'schema':'local-unified-comparison-candidate-v1','files':{n:sha(ROOT/n) for n in names}}
    put(ROOT/'FILES.json',manifest)
    for mode,entry,cases in [('REAL','real_comparison',['REAL']),('VALIDATION','validation_v1_v8',list(CASES))]:
        put(ROOT/('APPROVAL_PENDING_'+mode+'.json'),dict(approved=False,server_execution_approved=False,
            production_authorized=False,entry=entry,cases=cases,manifest_sha256=sha(ROOT/'FILES.json'),
            comparison_plan_sha256=sha(plan_path),approval_basis=None,**scope))
    diff=[]
    for name in names:
        old=(BASE/name).read_text(encoding='utf-8') if (BASE/name).exists() else ''
        new=(ROOT/name).read_text(encoding='utf-8')
        if old!=new:diff.extend(difflib.unified_diff(old.splitlines(True),new.splitlines(True),
            fromfile='real_candidate_v0_7/'+name,tofile='autobot_comparison_candidate_v0_1/'+name))
    (ROOT/'FINAL.diff').write_text(''.join(diff),encoding='utf-8')
    print(json.dumps({'manifest_sha256':sha(ROOT/'FILES.json'),'plan_sha256':sha(plan_path),
        'pending_real_sha256':sha(ROOT/'APPROVAL_PENDING_REAL.json'),'fixed_scope':scope,
        'files':len(names),'SSH_started':False,'USER_approval_generated':False}))

if __name__=='__main__':main()

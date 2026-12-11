"""One local evidence finalization. No server, subprocess, SDK or Linux calls."""
import ast
import difflib
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
OLD=ROOT.parent/'task_D_order_compare_kernel_candidate_v0_1'


def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(name,value):
    p=ROOT/name
    if p.exists():raise FileExistsError(p)
    p.write_text(value if isinstance(value,str) else json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


def main():
    from contract import CASES,UNITS
    from prepare_stdin import bundle,payload
    run=json.loads((ROOT/'local_tests_final_02/RUN.json').read_text())
    if run['exit_code']!=0 or not run['same_implementation']:raise RuntimeError('final tests failed or changed')
    for name,digest in run['implementation_after'].items():
        if sha(ROOT/name)!=digest:raise RuntimeError('code changed after tests '+name)
    original=json.loads((OLD/'FILES.json').read_text())['files']
    checked=[]
    for name,digest in original.items():
        actual=sha(OLD/name)
        if actual!=digest:raise RuntimeError('old candidate differs '+name)
        checked.append({'path':str(OLD/name),'sha256':actual,'unchanged':True})
    frozen=['comparison/'+p.name for p in (OLD/'comparison').iterdir() if p.is_file()]
    frozen+=['v0_basis.py','protocol.py','prepare_stdin.py','real_comparison_entry.py',
             'SOURCE_BINDINGS.json','SOURCE_CONTRACT_EXCERPTS.md']
    for name in frozen:
        if sha(ROOT/name)!=sha(OLD/name):raise RuntimeError('out of scope source change '+name)
    put('ORIGINALS_UNCHANGED.json',{'v0_1_manifest_sha256':sha(OLD/'FILES.json'),
        'v0_1_files_checked':checked,'copied_sources_byte_equal':frozen})
    graph=[]
    for p in sorted(ROOT.rglob('*.py')):
        tree=ast.parse(p.read_text(encoding='utf-8'))
        graph.append({'file':p.relative_to(ROOT).as_posix(),'sha256':sha(p),'functions':[
            {'name':n.name,'line':n.lineno,'end_line':n.end_lineno}
            for n in ast.walk(tree) if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef))]})
    put('CALL_GRAPH.json',{'entry_graph':'CALL_GRAPH.md','code':graph,'native_execution':'NOT_RUN',
                         'local_pipe_test':'actual _transport + real local Python child, no SSH'})
    put('PAYLOAD_HASHES.json',{'sources':bundle(ROOT)['sha256'],'server_execution_approved':False,
        'cases':{case:{'scope':UNITS[case],'pending_stdin_bytes':len(payload(ROOT,case)),
            'pending_stdin_sha256':hashlib.sha256(payload(ROOT,case)).hexdigest()} for case in CASES}})
    selected=['validation_entry.py','contract.py','linux_kernel.py','remote.py','cases.py',
              'tests_local.py','tests_revision.py','run_local_tests.py','REQUEST.md','MISSING_ITEMS.json',
              'DECISIONS.md','README.md','CALL_GRAPH.md','finalize_revision.py']
    diff=[]
    for name in selected:
        before=(OLD/name).read_text(encoding='utf-8').splitlines(True) if (OLD/name).exists() else []
        diff.extend(difflib.unified_diff(before,(ROOT/name).read_text(encoding='utf-8').splitlines(True),
                                      fromfile='v0_1/'+name,tofile='v0_2/'+name))
    put('FINAL.diff',''.join(diff))
    wanted={'validation_entry.py':['transport','_transport','validate_result'],
            'contract.py':['check_terminal_scope','check_sigkill_evidence'],
            'cases.py':['operation','fixture','path_result','allowed_ops','denied_ops','exec_python_ops','shell_write','v2'],
            'remote.py':['scope_stage'],'linux_kernel.py':['run_namespace']}
    lines=[]
    for name,names in wanted.items():
        source=(ROOT/name).read_text(encoding='utf-8');parts=source.splitlines()
        for node in ast.parse(source).body:
            if isinstance(node,ast.FunctionDef) and node.name in names:
                lines+=['## '+name+' '+node.name+' lines '+str(node.lineno)+'-'+str(node.end_lineno),
                        'SHA256 '+sha(ROOT/name),'','```python',
                        '\n'.join(parts[node.lineno-1:node.end_lineno]),'```','']
    put('KEY_FUNCTIONS.md','\n'.join(lines)+'\n')
    stdout=(ROOT/'local_tests_final_02/stdout.txt').read_text(encoding='utf-8')
    events=[json.loads(line) for line in stdout.splitlines() if line.startswith('{')]
    put('ACTUAL_LOCAL_TRACES.json',events)
    count=__import__('re').search(r'Ran (\d+) tests',(ROOT/'local_tests_final_02/stderr.txt').read_text(encoding='utf-8')).group(1)
    put('REPORT.md',f'''# v0_2 local correction result

Final local tests: {count}, exit0; implementation hashes before and after equal. Raw argv/time/exit/hashes are in local_tests_final_02/RUN.json; stdout/stderr retained unchanged. ACTUAL_LOCAL_TRACES.json mechanically extracts printed real pipe and mocked entry records.

Initial local_tests_final run retained: 68 tests, one failing test expected POSIX string literals when the Windows Path fixture produced backslashes. Only that test expectation was corrected to the supplied Path representation; server/runtime implementation files were unchanged between the two runs. The finalizer was updated to reference the new retained test directory. The initial real short-frame pipe test already passed.

The short-frame test invokes actual _transport with a real local standard-library Python child. Its flushed readiness is observed while child.poll is None and before final/EOF. The real validation entry's nine-case sequencing and first-failure stop use explicit transport/systemctl stubs. V2 local tests cover the actual mkdir function on a local temporary fixture and mocked exec/shell return boundaries; no actual /bin/sh, fork, Landlock or Linux namespace is run locally. V7 tests use synthetic marker/wait/counter/query records and actual validators, not real SIGKILL/OOM/SSH faults.

V8 parent decision is recorded in DECISIONS.md. The wire protocol is byte-identical to v0_1. Resources, stages and lifecycle remain unchanged. Added memory.events reads serve only to exclude OOM as V7a's intended signal outcome. A deployed unshare behavior different from the bound expected -9 convention is UNKNOWN/failure.

All V1–V8 Linux effects remain NOT_RUN. Server authorization is false. Real comparison stays BLOCKED_NOT_RUN because exact deployed Trainer/DataLoader/Lightning device/precision path is absent. No code/config/identity/starting_frame change in the comparison subtree. No SSH, SDK, actual scientific data, H5 or training operation this turn.

Original v0_1 was checked against its existing FILES manifest. FINAL.diff is the complete selected source/test/document delta; it contains no expanded embedded bundle repr. KEY_FUNCTIONS.md contains the actual changed boundary functions with hashes and ranges. Pending approval binds FILES.json and does not approve execution.
''')
    excluded={'FILES.json','HANDOFF.json','APPROVAL_PENDING.json'}
    listing={p.relative_to(ROOT).as_posix():sha(p) for p in sorted(ROOT.rglob('*'))
             if p.is_file() and p.name not in excluded and '__pycache__' not in p.parts}
    put('FILES.json',{'schema':'local-kernel-candidate-files-v1','server_execution_approved':False,'files':listing})
    put('APPROVAL_PENDING.json',{'approved':False,'server_execution_approved':False,'production_authorized':False,
        'entry':'validation_v1_v8','manifest_sha256':sha(ROOT/'FILES.json'),'cases':list(CASES),
        'real_comparison_authorized':False,'scope':'PENDING_SEPARATE_REVIEW_NOT_AN_EXECUTION_APPROVAL'})
    put('HANDOFF.json',{'status':'LOCAL_REVIEW_CANDIDATE_ONLY','root':str(ROOT),'local_tests':int(count),
        'test_exit_code':run['exit_code'],'implementation_before_after_equal':run['same_implementation'],
        'FILES_sha256':sha(ROOT/'FILES.json'),'pending_sha256':sha(ROOT/'APPROVAL_PENDING.json'),
        'request_sha256':sha(ROOT/'REQUEST.md'),'diff_sha256':sha(ROOT/'FINAL.diff'),
        'test_record_sha256':sha(ROOT/'local_tests_final_02/RUN.json'),
        'key_functions_sha256':sha(ROOT/'KEY_FUNCTIONS.md'),'actual_local_traces_sha256':sha(ROOT/'ACTUAL_LOCAL_TRACES.json'),
        'server_actions':0,'linux_validation':'NOT_RUN','comparison':'BLOCKED_NOT_RUN',
        'missing_items_sha256':sha(ROOT/'MISSING_ITEMS.json')})
    print((ROOT/'HANDOFF.json').read_text())


if __name__=='__main__':main()

"""Local-only deterministic evidence/diff/manifest writer. No subprocess/network."""
import ast
import difflib
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).parent
RESEARCH=Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23')
CL50=RESEARCH/'task_CL_v0_50_memory_compare_resume/package'
V53=ROOT.parent/'task_D_v0_53_v0_only_candidate_v0_2'
D48=RESEARCH/'task_D_v0_48_streaming_feasibility/sources'


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def put(name,value):
    target=ROOT/name
    if target.exists():raise FileExistsError('preserve existing '+str(target))
    text=value if isinstance(value,str) else json.dumps(value,ensure_ascii=False,indent=2)+'\n'
    target.write_text(text,encoding='utf-8')


def main():
    from contract import CASES,UNITS
    from prepare_stdin import bundle,payload
    run=json.loads((ROOT/'local_tests_final/RUN.json').read_text())
    if run['exit_code']!=0 or not run['same_implementation']:raise RuntimeError('final local run failed/changed')
    for name,digest in run['implementation_after'].items():
        if sha(ROOT/name)!=digest:raise RuntimeError('implementation changed after final local tests: '+name)
    originals={
        str(CL50/'exact_inputs.py'):'a57ce01327af32ee964603c24024d223e7011a94a56a8b31ed050cb79a6fa63e',
        str(CL50/'pairs.json'):'4257fc06a7eeabd2d42f75abd4c1227bd5b07c2d4dcbcbeac1d24a4364362d31',
        str(CL50/'native_memory.py'):'941865b690cb28dc5f13fac4ad35d39b5e69faef87426d6e8c1bd7fe0b9cb41a',
        str(CL50/'compare_worker.py'):'b1f95026118e0b3909b222b8be9bb18b06999277b8bf42bcbb9d4943dd68d25c',
        str(CL50/'plan.json'):'c9247777267e35152667be13237d31ed1959e697e28197e18902ce22150c5cfe',
        str(CL50/'autobot_read_config.json'):'c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103',
        str(CL50/'wayformer_read_config.json'):'48b71851d765b871d8501a55a8fd345ae85f3013861add3c2dd0fda6e75d1a97',
        str(V53/'v0_collect.py'):'29c9b1b862dd475a49fc610a23a33908a8954aa6d22f5f2a3213397764608486',
        str(V53/'V0_STDIN.py'):'32eb242e125d8c51c538ea086d9de37bb9c2d37565f8ac46e2b9a711e6968025',
        str(V53/'execution_01/TERMINAL_FRAME.json'):'5589691f7542653311b68a26b5c99eb618b477db7ae865f93cad41024984fc91',
        str(ROOT.parent/'task_D_v0_53_v0_only_candidate_v0_1/PROMPT_CL_v0_52_REVISED_V0_SEPARATE_DRAFT.md'):'0b216d168de81083f9b09135c6417f54a95352eba67594ea9b1f01a72ef4a6b3',
    }
    original_rows=[]
    for path,expected in originals.items():
        p=Path(path);actual=sha(p)
        if actual!=expected:raise RuntimeError('original source hash changed: '+path)
        original_rows.append({'path':path,'bytes':p.stat().st_size,'sha256':actual,'expected_sha256':expected,'equal':True})
    put('ORIGINALS_UNCHANGED.json',original_rows)
    bound=[]
    for p in sorted(D48.rglob('*.py')):
        bound.append({'path':str(p),'bytes':p.stat().st_size,'sha256':sha(p)})
    put('SOURCE_BINDINGS.json',{'originals':original_rows,'known_local_native_sources':bound,
        'deployed_lightning_distribution_version':'UNKNOWN_IN_BOUND_LOCAL_MATERIAL',
        'source_scope':'Only known CL50/V53/D48 paths; no server/latest-upstream/global search'})
    excerpts=[]
    targets=[(D48/'unitraj/datasets/base_dataset.py',[(35,65),(156,180),(470,515)]),
             (D48/'unitraj/models/base_model/base_model.py',[(1,75)])]
    for path,ranges in targets:
        lines=path.read_text(encoding='utf-8').splitlines()
        excerpts += ['## '+str(path),'SHA256 '+sha(path),'']
        for first,last in ranges:
            excerpts+=['```text']+[str(i)+': '+lines[i-1] for i in range(first,min(last,len(lines))+1)]+['```','']
    excerpts+=['## Missing exact consumer path',
        'Known source directory inventory is SOURCE_BINDINGS.json. No matching project Trainer/DataLoader entry or deployed Lightning distribution sources are present in that bound set. Exact package/version is UNKNOWN; no upstream substitute was used.',
        'Required existing material: actual entry/config (accelerator, devices, precision, DataLoader settings); matching installed Lightning loop/strategy/precision/batch-transfer hooks before step/forward. Filenames cannot be invented until distribution/version is known.',
        'BaseModel direct self.forward(batch) is not proof of intervening identity transfer. Dataset capture therefore remains below requested final endpoint.']
    put('SOURCE_CONTRACT_EXCERPTS.md','\n'.join(excerpts)+'\n')
    graph=[]
    for path in sorted(ROOT.rglob('*.py')):
        if any(part.startswith('local_tests') for part in path.relative_to(ROOT).parts):continue
        tree=ast.parse(path.read_text(encoding='utf-8'))
        graph.append({'file':path.relative_to(ROOT).as_posix(),'sha256':sha(path),'functions':[
            {'name':node.name,'line':node.lineno,'end_line':node.end_lineno}
            for node in ast.walk(tree) if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef))]})
    put('CALL_GRAPH.json',{'entry_graph':'CALL_GRAPH.md','code':graph,'native_execution':'NOT_RUN'})
    pbind={case:{'scope':UNITS[case],'pending_stdin_bytes':len(payload(ROOT,case)),
                'pending_stdin_sha256':hashlib.sha256(payload(ROOT,case)).hexdigest()} for case in CASES}
    put('PAYLOAD_HASHES.json',{'sources':bundle(ROOT)['sha256'],'cases':pbind,'server_execution_approved':False})
    patches=[]
    for path in sorted(ROOT.rglob('*.py')):
        name=path.relative_to(ROOT).as_posix()
        if name in ('comparison/exact_inputs.py','v0_basis.py'):continue
        old=CL50/'native_memory.py' if name=='comparison/native_memory.py' else None
        # dataset_capture is displayed separately against original worker to make removal
        # of the old ledger/guard shell and retained scientific loop visible.
        if name=='comparison/dataset_capture.py':old=CL50/'compare_worker.py'
        text=old.read_text(encoding='utf-8').splitlines(True) if old else []
        patches.append(''.join(difflib.unified_diff(text,path.read_text(encoding='utf-8').splitlines(True),
            fromfile=str(old) if old else '/dev/null',tofile=name)))
    put('FINAL.diff','\n'.join(patches))
    put('DIFF_GROUPS.json',{'unchanged':['comparison/exact_inputs.py','comparison/pairs.json','comparison/plan.json',
        'comparison/autobot_read_config.json','comparison/wayformer_read_config.json','v0_basis.py'],
        'adapter_modified':['comparison/native_memory.py'],'native_algorithm_not_modified':True,
        'new_kernel_transport':['contract.py','protocol.py','linux_kernel.py','cases.py','remote.py','prepare_stdin.py','validation_entry.py'],
        'prepared_blocked_comparison':['comparison/single_directory.py','comparison/dataset_capture.py','real_comparison_entry.py'],
        'original_worker_diff_caveat':'Original C guard/ledger execution shell is not invoked; comparison function stays unreachable from server entry pending endpoint source closure.'})
    exclude={'FILES.json','HANDOFF.json','APPROVAL_PENDING.json'}
    files={p.relative_to(ROOT).as_posix():sha(p) for p in sorted(ROOT.rglob('*')) if p.is_file() and p.name not in exclude and '__pycache__' not in p.parts}
    put('FILES.json',{'schema':'local-kernel-candidate-files-v1','server_execution_approved':False,'files':files})
    pending={'approved':False,'server_execution_approved':False,'production_authorized':False,
        'entry':'validation_v1_v8','manifest_sha256':sha(ROOT/'FILES.json'),'cases':list(CASES),
        'real_comparison_authorized':False,'scope':'PENDING_SEPARATE_REVIEW_NOT_AN_EXECUTION_APPROVAL'}
    put('APPROVAL_PENDING.json',pending)
    put('HANDOFF.json',{'status':'LOCAL_REVIEW_CANDIDATE_ONLY','root':str(ROOT),
        'FILES_sha256':sha(ROOT/'FILES.json'),'pending_sha256':sha(ROOT/'APPROVAL_PENDING.json'),
        'final_test_record':'local_tests_final/RUN.json','final_test_record_sha256':sha(ROOT/'local_tests_final/RUN.json'),
        'final_test_exit_code':run['exit_code'],'implementation_before_after_equal':True,
        'server_actions_this_turn':0,'linux_validation':'NOT_RUN','comparison':'BLOCKED_NOT_RUN',
        'missing_items_sha256':sha(ROOT/'MISSING_ITEMS.json'),'request_sha256':sha(ROOT/'REQUEST.md'),
        'diff_sha256':sha(ROOT/'FINAL.diff'),'parent_decision_not_delegated':True})
    print((ROOT/'HANDOFF.json').read_text(encoding='utf-8'))


if __name__=='__main__':main()

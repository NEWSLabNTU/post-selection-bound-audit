"""Mechanical local binding assembly; no SDK imports or network."""
import difflib
import hashlib
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
OLD=ROOT.parent/'real_candidate_v0_5'
READ=ROOT.parent/'readonly_selected_model_imports_20261026'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,obj):p.write_text(json.dumps(obj,ensure_ascii=True,indent=2)+'\n',encoding='ascii')
def main():
    if (ROOT/'APPROVAL_PENDING_REAL.json').exists():raise FileExistsError('already frozen')
    old=json.loads((OLD/'FILES.json').read_text(encoding='utf-8'))
    assert all(sha(OLD/n)==h for n,h in old['files'].items())
    report=json.loads((READ/'READBACK.json').read_text(encoding='utf-8'))
    assert sha(READ/'READBACK.json')=='6499793562d6ed0006ccbe78060e737769894783986f2700b0196423cccdd779'
    bindings=json.loads((ROOT/'comparison/CONSUMER_BINDINGS.json').read_text(encoding='utf-8'))
    bypath={r['path']:r for r in bindings['files']}
    excluded={'unitraj/models/base_model/waymo_eval.py','unitraj/models/base_model/av2_eval.py'}
    for row in report['files']:
        if row['relative'] in excluded:continue
        local=READ/'originals'/row['relative']
        assert sha(local)==row['sha256'] and row['stable']
        if row['path'] in bypath:assert bypath[row['path']]['sha256']==row['sha256']
        else:bypath[row['path']]={'path':row['path'],'sha256':row['sha256'],'local_evidence':str(local),
            'source_observation':'2026-10-26 selected model read-only retrieval; stable before/after stat'}
    bindings['files']=list(bypath.values())
    bindings['absent_paths']=[{'path':report['source_root']+'/unitraj/__init__.py',
                             'observation':'ABSENT','evidence_sha256':sha(READ/'READBACK.json')}]
    put(ROOT/'comparison/CONSUMER_BINDINGS.json',bindings)
    plan=json.loads((ROOT/'comparison/COMPARISON_PLAN.json').read_text(encoding='utf-8'))
    plan['inputs']['CONSUMER_BINDINGS.json']=sha(ROOT/'comparison/CONSUMER_BINDINGS.json')
    for name in ('compare_worker.py','forward_capture.py'):plan['inputs'][name]=sha(ROOT/'comparison'/name)
    plan['selected_package_loading']={'root':report['source_root'],
        'shell_packages':['unitraj','unitraj.datasets','unitraj.models'],
        'skipped_registry_initializers':['unitraj/datasets/__init__.py','unitraj/models/__init__.py'],
        'factories_used':False,'native_leaf_imports':True,'preexisting_unitraj_modules':'reject',
        'root_initializer':'must remain absent','source_and_class_audit':True,
        'scope':'comparison imports only; no claim of identical full-training import side effects',
        'evidence_sha256':sha(READ/'READBACK.json')}
    put(ROOT/'comparison/COMPARISON_PLAN.json',plan)
    graph=json.loads((ROOT/'CALL_GRAPH.json').read_text(encoding='utf-8'))
    graph['revision']='v06 selected package loading; common shell byte-identical to v05'
    graph['selected_loading']=plan['selected_package_loading']
    graph['validation_evidence']={'root':'real_candidate_v0_5/execution_validation_attempt1',
        'READBACK_sha256':'c888c89d3fb2f05274a831c324ca160dad132d5dcbfe9ac37ce6bf802ef13b56',
        'SUMMARY_sha256':'dded0f1954b066ed0b86453fa59fafe34894d0e95d850955354f8a741811cedc',
        'reuse_basis':'per-file common runtime equality; no v06 native execution claimed'}
    for step in graph['steps']:
        if step['consumer']=='compare_worker.run/load_dependencies':
            step['effect']='source SHA -> three selected package paths -> native imports -> module/class origin audit'
    put(ROOT/'CALL_GRAPH.json',graph)
    names=list(old['files'])+['finalize_v06.py','basic_checks_v06.py']
    put(ROOT/'FILES.json',{'schema':old['schema'],'files':{n:sha(ROOT/n) for n in names}})
    for mode in ('REAL','VALIDATION'):
        p=json.loads((OLD/('APPROVAL_PENDING_'+mode+'.json')).read_text(encoding='utf-8'))
        p.update(approved=False,server_execution_approved=False,production_authorized=False,
                 manifest_sha256=sha(ROOT/'FILES.json'),
                 comparison_plan_sha256=sha(ROOT/'comparison/COMPARISON_PLAN.json'),approval_basis=None)
        put(ROOT/('APPROVAL_PENDING_'+mode+'.json'),p)
    runtime=['contract.py','protocol.py','linux_kernel.py','cases.py','v0_basis.py','remote.py',
             'prepare_stdin.py','validation_entry.py','real_comparison_entry.py','launch_once.py','TRANSPORT_ASCII.json']
    same={n:{'v05':sha(OLD/n),'v06':sha(ROOT/n),'equal':sha(OLD/n)==sha(ROOT/n)} for n in runtime}
    assert all(r['equal'] for r in same.values())
    put(ROOT/'SHELL_UNCHANGED.json',same)
    diff=[]
    for n in names+['FILES.json','APPROVAL_PENDING_REAL.json','APPROVAL_PENDING_VALIDATION.json']:
        a=(OLD/n).read_text(encoding='utf-8').splitlines(True) if (OLD/n).exists() else []
        b=(ROOT/n).read_text(encoding='utf-8').splitlines(True)
        diff.extend(difflib.unified_diff(a,b,fromfile='v05/'+n,tofile='v06/'+n))
    (ROOT/'FINAL.diff').write_text(''.join(diff),encoding='utf-8')
    print(json.dumps({'FILES':sha(ROOT/'FILES.json'),'PLAN':sha(ROOT/'comparison/COMPARISON_PLAN.json'),
                     'changed_existing':[n for n,h in old['files'].items() if sha(ROOT/n)!=h]}))
if __name__=='__main__':main()

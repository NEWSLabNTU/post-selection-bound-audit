"""Mechanical local hash/binding assembly only; no SDK/network."""
import difflib
import hashlib
import json
from pathlib import Path
import shutil
import sys

ROOT=Path(__file__).resolve().parent
OLD=ROOT.parent/'real_candidate_v0_6'
V05=ROOT.parent/'real_candidate_v0_5'
RUNTIME=('contract.py','protocol.py','linux_kernel.py','cases.py','v0_basis.py','remote.py',
         'prepare_stdin.py','validation_entry.py','real_comparison_entry.py','launch_once.py','TRANSPORT_ASCII.json')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,obj):p.write_text(json.dumps(obj,ensure_ascii=True,indent=2)+'\n',encoding='ascii')

def main():
    if (ROOT/'FILES.json').exists():
        if sys.argv[1:]!=['--final-freeze']:raise FileExistsError('already frozen; explicit final local freeze required')
        archive=ROOT/'local_freeze_02';archive.mkdir()
        for n in ('FILES.json','comparison/COMPARISON_PLAN.json','APPROVAL_PENDING_REAL.json',
                  'APPROVAL_PENDING_VALIDATION.json','FINAL.diff','BINDING_ASSEMBLY.json'):
            destination=archive/n;destination.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(ROOT/n,destination)
    old=json.loads((OLD/'FILES.json').read_text(encoding='utf-8'))
    assert sha(OLD/'FILES.json')=='12ed954b7f68da22bd9733fe734ad7ed1862d00205bca3922cce3a9432dd79b7'
    assert all(sha(OLD/n)==h for n,h in old['files'].items())
    plan=json.loads((ROOT/'comparison/COMPARISON_PLAN.json').read_text(encoding='utf-8'))
    plan['inputs']['compare_worker.py']=sha(ROOT/'comparison/compare_worker.py')
    plan['report_contract']={'schema':'comparison-report-json-v1','conversion':'strict non-mutating report boundary',
        'numpy_scalars':['bool_','int8','int16','int32','int64','uint8','uint16','uint32','uint64'],
        'arrays':'rejected, never expanded','other_numpy_scalars':'rejected with field path',
        'python_float':'finite binary64 retained without cast; nonfinite rejects',
        'target_pairs':'fully serialized/written/flushed target events, equal or different, not attempted',
        'outcomes':['EXACT_MATCH_ALL','DIFFERENCES_BRANCH_3','STOPPED'],
        'shared_writer_receiver':'unchanged','scientific_predicate':'unchanged'}
    put(ROOT/'comparison/COMPARISON_PLAN.json',plan)
    graph=json.loads((ROOT/'CALL_GRAPH.json').read_text(encoding='utf-8'))
    graph['revision']='v07 strict comparison-layer report boundary; common shell byte-identical to v06/v05'
    graph['report_contract']=plan['report_contract']
    put(ROOT/'CALL_GRAPH.json',graph)
    names=list(old['files'])+['REPORT_CONTRACT.md','report_checks_v07.py','finalize_v07.py','run_local_v07.py']
    put(ROOT/'FILES.json',{'schema':old['schema'],'files':{n:sha(ROOT/n) for n in names}})
    for mode in ('REAL','VALIDATION'):
        value=json.loads((OLD/('APPROVAL_PENDING_'+mode+'.json')).read_text(encoding='utf-8'))
        value.update(approved=False,server_execution_approved=False,production_authorized=False,
            manifest_sha256=sha(ROOT/'FILES.json'),comparison_plan_sha256=sha(ROOT/'comparison/COMPARISON_PLAN.json'),approval_basis=None)
        put(ROOT/('APPROVAL_PENDING_'+mode+'.json'),value)
    same={n:{'v05':sha(V05/n),'v06':sha(OLD/n),'v07':sha(ROOT/n),
             'equal':sha(ROOT/n)==sha(OLD/n)==sha(V05/n)} for n in RUNTIME}
    assert all(row['equal'] for row in same.values())
    put(ROOT/'SHELL_UNCHANGED.json',same)
    preserved=[n for n in old['files'] if n.startswith('comparison/') and n not in (
        'comparison/compare_worker.py','comparison/COMPARISON_PLAN.json')]
    assert all(sha(ROOT/n)==old['files'][n] for n in preserved)
    diff=[]
    for n in names+['FILES.json','APPROVAL_PENDING_REAL.json','APPROVAL_PENDING_VALIDATION.json']:
        a=(OLD/n).read_text(encoding='utf-8').splitlines(True) if (OLD/n).exists() else []
        b=(ROOT/n).read_text(encoding='utf-8').splitlines(True)
        diff.extend(difflib.unified_diff(a,b,fromfile='v06/'+n,tofile='v07/'+n))
    (ROOT/'FINAL.diff').write_text(''.join(diff),encoding='utf-8')
    info={'FILES':sha(ROOT/'FILES.json'),'PLAN':sha(ROOT/'comparison/COMPARISON_PLAN.json'),
          'changed_existing':[n for n,h in old['files'].items() if sha(ROOT/n)!=h],
          'unchanged_science':preserved,'common_runtime_count':len(same),'no_user_approval':not list(ROOT.glob('USER_*APPROVAL*'))}
    put(ROOT/'BINDING_ASSEMBLY.json',info);print(json.dumps(info))
if __name__=='__main__':main()

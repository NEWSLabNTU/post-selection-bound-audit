"""Mechanical local candidate binding and diff; never imports SDK or connects."""
import difflib
import hashlib
import json
from pathlib import Path
import shutil
import sys

ROOT=Path(__file__).resolve().parent
OLD=ROOT.parent/'real_candidate_v0_7'
RUNTIME=('contract.py','protocol.py','linux_kernel.py','cases.py','v0_basis.py','remote.py',
         'prepare_stdin.py','validation_entry.py','real_comparison_entry.py','launch_once.py','TRANSPORT_ASCII.json')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,obj):p.write_text(json.dumps(obj,ensure_ascii=True,indent=2)+'\n',encoding='ascii')

def main():
    if (ROOT/'FILES.json').exists():
        if sys.argv[1:]!=['--final-freeze']:raise FileExistsError('candidate already frozen')
        archive=ROOT/'prior_freeze_02';archive.mkdir()
        for n in ('FILES.json','comparison/COMPARISON_PLAN.json','APPROVAL_PENDING_REAL.json',
                  'APPROVAL_PENDING_VALIDATION.json','FINAL.diff','BINDING_ASSEMBLY.json'):
            dest=archive/n;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/n,dest)
    old=json.loads((OLD/'FILES.json').read_text(encoding='utf-8'))
    assert sha(OLD/'FILES.json')=='26e3ce9327dc57d6e54d7dad3a381a7887a7a8c21bd9a0812ea7bde909cc045c'
    assert all(sha(OLD/n)==h for n,h in old['files'].items())
    original=json.loads((OLD/'comparison/pairs.json').read_text(encoding='utf-8'))
    put(ROOT/'comparison/pairs.json',original[:1])
    plan=json.loads((OLD/'comparison/COMPARISON_PLAN.json').read_text(encoding='utf-8'))
    plan['schema']='cl52-first-scene-readonly-diagnostic-v1'
    plan['expected']={'scene_pairs':1,'target_pairs':{'autobot':7,'wayformer':7},'total_target_pairs':14}
    plan['outcome_scope']='first frozen scene only; full_comparison_pass always false'
    plan['diagnostic']={'source_full_pairs_sha256':sha(OLD/'comparison/pairs.json'),
        'source_plan_sha256':sha(OLD/'comparison/COMPARISON_PLAN.json'),'selected_original_pair_index':0,
        'raw_source_paths':original[0], 'observer_source_sha256':'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3',
        'max_objects':1024,'max_id_characters':256,'history_shape_per_object':[21,10],
        'copy_bytes_per_array':2097152,'copy_bytes_per_observer':4194304,
        'coordinates_per_array_per_target':16,'preferred_slots':[18,19],
        'same_id_history':'diagnostic only; original slot comparator authoritative',
        'no_difference_status':'DIAGNOSTIC_SCOPE_COMPLETE_NOT_FULL_VALIDATION',
        'no_difference_expected_shell_nonpass':True,'shell_acceptance_unchanged':True}
    plan['report_contract']['outcomes']=['DIFFERENCES_BRANCH_3','DIAGNOSTIC_SCOPE_COMPLETE_NOT_FULL_VALIDATION','STOPPED']
    legacy=json.loads((OLD/'comparison/plan.json').read_text(encoding='utf-8'))
    # Retain external source hashes and compatibility fields; obsolete old totals
    # are explicitly provenance, not current Linux resource authorization.
    legacy.update(schema='first-scene-native-memory-diagnostic-v1',scene_pairs=1,targets_per_model=7,
        source_pairs_sha256=sha(ROOT/'comparison/pairs.json'),parent_full_pairs_sha256=sha(OLD/'comparison/pairs.json'),
        endpoint=plan['endpoint'],scope='first frozen scene only',full_comparison_pass=False,
        runtime_guard_scope='current shared kernel shell; historical reservation figures below are not active accounting')
    put(ROOT/'comparison/plan.json',legacy)
    for n in plan['inputs']:plan['inputs'][n]=sha(ROOT/'comparison'/n)
    put(ROOT/'comparison/COMPARISON_PLAN.json',plan)
    same={n:{'v05':sha(ROOT.parent/'real_candidate_v0_5'/n),'v07':sha(OLD/n),'candidate':sha(ROOT/n)} for n in RUNTIME}
    assert all(len(set(v.values()))==1 for v in same.values())
    put(ROOT/'SHELL_UNCHANGED.json',same)
    science=[n for n in old['files'] if n.startswith('comparison/')]
    names=list(RUNTIME)+science+['REQUEST.md','observer_fixture.py','diagnostic_checks.py','freeze_diagnostic.py','run_local_diagnostic.py','SHELL_UNCHANGED.json']
    put(ROOT/'FILES.json',{'schema':'local-first-scene-diagnostic-candidate-v1','files':{n:sha(ROOT/n) for n in names}})
    for mode in ('REAL','VALIDATION'):
        pending=json.loads((OLD/('APPROVAL_PENDING_'+mode+'.json')).read_text(encoding='utf-8'))
        pending.update(approved=False,server_execution_approved=False,production_authorized=False,
            manifest_sha256=sha(ROOT/'FILES.json'),comparison_plan_sha256=sha(ROOT/'comparison/COMPARISON_PLAN.json'),approval_basis=None)
        put(ROOT/('APPROVAL_PENDING_'+mode+'.json'),pending)
    diff=[]
    for n in names+['FILES.json','APPROVAL_PENDING_REAL.json','APPROVAL_PENDING_VALIDATION.json']:
        a=(OLD/n).read_text(encoding='utf-8').splitlines(True) if (OLD/n).exists() else []
        b=(ROOT/n).read_text(encoding='utf-8').splitlines(True)
        diff.extend(difflib.unified_diff(a,b,fromfile='v07/'+n,tofile=ROOT.name+'/'+n))
    (ROOT/'FINAL.diff').write_text(''.join(diff),encoding='utf-8')
    info={'FILES':sha(ROOT/'FILES.json'),'PLAN':sha(ROOT/'comparison/COMPARISON_PLAN.json'),
        'changed_runtime':[],'changed_science':[n for n in science if sha(ROOT/n)!=old['files'][n]],
        'unchanged_science':[n for n in science if sha(ROOT/n)==old['files'][n]],'source_v07_files':sha(OLD/'FILES.json')}
    put(ROOT/'BINDING_ASSEMBLY.json',info);print(json.dumps(info))
if __name__=='__main__':main()

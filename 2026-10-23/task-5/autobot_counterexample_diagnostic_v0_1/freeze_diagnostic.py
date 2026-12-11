"""Mechanical local candidate binding and diff; never imports SDK or connects."""
import difflib
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
OLD=ROOT.parent/'first_scene_diagnostic_candidate_v0_1'
AB=ROOT.parent/'autobot_comparison_candidate_v0_1'
RUNTIME=('contract.py','protocol.py','linux_kernel.py','cases.py','v0_basis.py','remote.py',
         'prepare_stdin.py','validation_entry.py','real_comparison_entry.py','launch_once.py','TRANSPORT_ASCII.json')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,obj):p.write_text(json.dumps(obj,ensure_ascii=True,indent=2)+'\n',encoding='ascii')

def main():
    if (ROOT/'FILES.json').exists():raise FileExistsError('candidate already frozen')
    old=json.loads((OLD/'FILES.json').read_text(encoding='utf-8'))
    assert sha(OLD/'FILES.json')=='faa1364d249959b8d232f4d4a2961b7e24d645d045dcc4a4165cf40235827275'
    assert sha(AB/'FILES.json')=='12e63900e7657ddb17edf5e629ef6430aaa1fed31b1aa0ee3e58140391a1030f'
    assert all(sha(OLD/n)==h for n,h in old['files'].items())
    ab=json.loads((AB/'FILES.json').read_text(encoding='utf-8'))
    assert all(sha(AB/n)==h for n,h in ab['files'].items())
    assert sha(AB/'comparison/pairs.json')=='4257fc06a7eeabd2d42f75abd4c1227bd5b07c2d4dcbcbeac1d24a4364362d31'
    original=json.loads((AB/'comparison/pairs.json').read_text(encoding='utf-8'));assert len(original)==151
    pair=original[13]
    assert pair['identity']==['2021.08.25.17.55.51_veh-41',1629914490000122]
    assert pair['targets']==['28b16d36213d5ca0','ego'] and pair['scenario_id']=='34adbac142005c59'
    assert pair['old']['sha256']=='257688441abe1e282da5b49906257d1c35ecbf13e081d644def2a65c8099cb42'
    assert pair['new']['sha256']=='e433bd26498e4e63c647534ddf2e4a341d2263691f9dbfd060159c8f4964fabd'
    put(ROOT/'comparison/pairs.json',[pair])
    plan=json.loads((OLD/'comparison/COMPARISON_PLAN.json').read_text(encoding='utf-8'))
    plan['schema']='cl52-fixed-autobot-scene14-diagnostic-v1';plan['model_scope']=['autobot']
    plan['expected']={'scene_pairs':1,'target_pairs':{'autobot':2},'total_target_pairs':2}
    plan['outcome_scope']='original frozen pair index13 (scene14), AutoBot only, two fixed targets'
    plan['diagnostic']={'source_full_pairs_sha256':sha(AB/'comparison/pairs.json'),
        'source_full_pairs_path':str(AB/'comparison/pairs.json'),
        'source_plan_sha256':sha(AB/'comparison/COMPARISON_PLAN.json'),'selected_original_pair_index':13,
        'inherited_observer_manifest':sha(OLD/'FILES.json'),
        'raw_source_paths':pair, 'observer_source_sha256':'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3',
        'max_objects':1024,'max_id_characters':256,'history_shape_per_object':[21,10],
        'copy_bytes_per_array':2097152,'copy_bytes_per_observer':4194304,
        'coordinates_per_array_per_target':16,'mask_coordinate_limit':34,'preferred_slots':[11,13,14],
        'expected_agent_slots':15,'expected_targets':2,
        'candidate_identity_groups':'actual native distances/topk; numeric ties in encounter order, no re-sort',
        'same_id_history':'diagnostic only; original slot comparator authoritative',
        'no_difference_status':'DIAGNOSTIC_SCOPE_COMPLETE_NOT_FULL_VALIDATION',
        'no_difference_expected_shell_nonpass':True,'shell_acceptance_unchanged':True}
    plan['report_contract']['outcomes']=['DIFFERENCES_BRANCH_3','DIAGNOSTIC_SCOPE_COMPLETE_NOT_FULL_VALIDATION','STOPPED']
    legacy=json.loads((OLD/'comparison/plan.json').read_text(encoding='utf-8'))
    # Retain external source hashes and compatibility fields; obsolete old totals
    # are explicitly provenance, not current Linux resource authorization.
    legacy.update(schema='fixed-autobot-scene14-native-memory-diagnostic-v1',scene_pairs=1,targets_per_model=2,
        model_scope=['autobot'],selected_original_pair_index=13,
        difference_policy='finish both fixed AutoBot targets then branch3; no recovery',
        source_pairs_sha256=sha(ROOT/'comparison/pairs.json'),parent_full_pairs_sha256=sha(AB/'comparison/pairs.json'),
        endpoint=plan['endpoint'],scope=plan['outcome_scope'],full_comparison_pass=False,
        runtime_guard_scope='current shared kernel shell; historical reservation figures below are not active accounting')
    put(ROOT/'comparison/plan.json',legacy)
    for n in plan['inputs']:plan['inputs'][n]=sha(ROOT/'comparison'/n)
    put(ROOT/'comparison/COMPARISON_PLAN.json',plan)
    assert sha(ROOT/'comparison/forward_capture.py')==sha(AB/'comparison/forward_capture.py')
    same={n:{'v05':sha(ROOT.parent/'real_candidate_v0_5'/n),'first_scene_observer':sha(OLD/n),'candidate':sha(ROOT/n)} for n in RUNTIME}
    assert all(len(set(v.values()))==1 for v in same.values())
    put(ROOT/'SHELL_UNCHANGED.json',same)
    science=[n for n in old['files'] if n.startswith('comparison/')]
    names=list(RUNTIME)+science+['REQUEST.md','observer_fixture.py','diagnostic_checks.py','freeze_diagnostic.py','run_local_diagnostic.py','SHELL_UNCHANGED.json']
    put(ROOT/'FILES.json',{'schema':'local-fixed-autobot-scene14-diagnostic-v1','files':{n:sha(ROOT/n) for n in names}})
    for mode in ('REAL','VALIDATION'):
        pending=json.loads((OLD/('APPROVAL_PENDING_'+mode+'.json')).read_text(encoding='utf-8'))
        pending.update(approved=False,server_execution_approved=False,production_authorized=False,
            manifest_sha256=sha(ROOT/'FILES.json'),comparison_plan_sha256=sha(ROOT/'comparison/COMPARISON_PLAN.json'),approval_basis=None)
        if mode=='REAL':pending.update(model_scope=['autobot'],expected=plan['expected'],diagnostic_scope=plan['outcome_scope'])
        put(ROOT/('APPROVAL_PENDING_'+mode+'.json'),pending)
    diff=[]
    for n in names+['FILES.json','APPROVAL_PENDING_REAL.json','APPROVAL_PENDING_VALIDATION.json']:
        a=(OLD/n).read_text(encoding='utf-8').splitlines(True) if (OLD/n).exists() else []
        b=(ROOT/n).read_text(encoding='utf-8').splitlines(True)
        diff.extend(difflib.unified_diff(a,b,fromfile=OLD.name+'/'+n,tofile=ROOT.name+'/'+n))
    (ROOT/'FINAL.diff').write_text(''.join(diff),encoding='utf-8')
    info={'FILES':sha(ROOT/'FILES.json'),'PLAN':sha(ROOT/'comparison/COMPARISON_PLAN.json'),
        'changed_runtime':[],'changed_science':[n for n in science if sha(ROOT/n)!=old['files'][n]],
        'unchanged_science':[n for n in science if sha(ROOT/n)==old['files'][n]],'source_observer_files':sha(OLD/'FILES.json'),
        'original_pairs_sha256':sha(AB/'comparison/pairs.json'),'pair_index':13,'pair':pair,
        'forward_capture_exact_AB_version':sha(ROOT/'comparison/forward_capture.py')}
    put(ROOT/'BINDING_ASSEMBLY.json',info);print(json.dumps(info))
if __name__=='__main__':main()

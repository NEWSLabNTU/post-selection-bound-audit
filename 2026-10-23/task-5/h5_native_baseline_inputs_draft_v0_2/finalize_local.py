"""Basic metadata/AST validation and packaging. Does not import candidate code."""
import ast
import csv
import difflib
import gzip
import hashlib
import io
import json
import time
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent
OUT=Path(__file__).resolve().parent
NEW=ROOT/'autobot_native_baseline_h5_candidate_v0_3'
OLD=ROOT/'autobot_native_baseline_h5_candidate_v0_2'

def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def enc(x):return (json.dumps(x,ensure_ascii=True,sort_keys=True,indent=2)+'\n').encode('ascii')
def put(p,v):
    with Path(p).open('xb') as f:f.write(enc(v))
def doc(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def main():
    started=time.time_ns();rows=[]
    manifest=doc(OUT/'INPUT_MANIFEST.json')
    for x in manifest['reads']:assert sha(x['path'])==x['sha256'],x['path']
    rows.append({'name':'all_read_source_SHA_unchanged','result':'PASS','unique_files':len({x['path'] for x in manifest['reads']})})
    oldmanifest=doc(OLD/'FILES.json');same=[]
    for name,digest in oldmanifest['files'].items():
        assert sha(OLD/name)==digest
        assert sha(NEW/name)==digest
        same.append({'path':name,'old_sha256':digest,'new_sha256':sha(NEW/name),'equal':True})
    rows.append({'name':'old_candidate_and_all_cloned_original_files_unchanged','result':'PASS','files':len(same)})
    syntax=[]
    for p in list(NEW.glob('*.py'))+list(OUT.glob('*.py')):
        tree=ast.parse(p.read_bytes(),filename=str(p),feature_version=9)
        compile(tree,str(p),'exec') # code object only, never exec/import
        syntax.append(str(p))
    rows.append({'name':'python39_compatible_syntax_compile_only','result':'PASS','files':len(syntax),
                 'SDK_imported':False,'candidate_functions_called':False})
    projections=doc(OUT/'A_PROJECTIONS.json');src=projections['source_A'];assert sha(src['path'])==src['sha256']
    with gzip.open(src['path'],'rt',encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f);headers=reader.fieldnames;original=list(reader)
    positions={};total_targets=0
    for p in projections['projections']:
        path=OUT/p['path'];assert sha(path)==p['sha256'];d=doc(path)
        assert d['source_A']==src and d['headers']==headers
        for r in d['rows']:
            line=r['csv_physical_row'];assert line not in positions
            assert r['row']==original[line-2]
            assert r['row']['recording_id']==d['recording_id']
            assert r['identity']==[r['row']['recording_id'],int(r['row']['actual_anchor_timestamp_us'])]
            canonical=(json.dumps(r['row'],ensure_ascii=True,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode('ascii')
            assert hashlib.sha256(canonical).hexdigest()==r['row_sha256']
            positions[line]=1;total_targets+=len(json.loads(r['row']['eligible_vehicle_track_ids_json']))
    assert set(positions)==set(range(2,len(original)+2))
    rows.append({'name':'A_projection_exact_rows_and_original_physical_identity_roundtrip','result':'PASS',
                 'recordings':len(projections['projections']),'rows':len(positions),'registered_targets':total_targets})
    association=doc(OUT/'ASSOCIATION_EVIDENCE.json');assert not association['conflicts']
    for split in ('TRAIN','DEV'):
        before=doc(ROOT/'h5_native_baseline_inputs_draft_v0_1'/('PARTIAL_REGISTRY_'+split+'.json'))
        after=doc(OUT/('PARTIAL_REGISTRY_'+split+'.json'))
        assert before['recordings']==after['recordings'] # no new associations proved
        assert after['approved'] is False and after['production_authorized'] is False
    rows.append({'name':'partial_registry_no_unproved_association_or_target_change','result':'PASS','new_joins':0})
    blocked={'status':'DENIED_NOT_EXECUTED_NO_RETRY','action':'apply_patch integration',
        'targets':['h5_budget.py','h5_cli.py','h5_contract.py'],
        'reason_exact':'This patch changes the candidate’s budget and contract execution paths, including ledger reservation accounting and future-byte semantics, contrary to the explicitly authorized read-only/no-ledger-semantics-change scope.',
        'target_SHA_checked_equal_to_v0_2':True,'retry_attempted':False,'workaround_attempted':False,
        'already_completed_before_denial':'new future_obligations.py only; not imported by CLI/budget/contract',
        'remaining':['actual CLI budget integration','independent complete obligation documents and execution binding',
                     'budget functional synthetic checks (not run; module is syntax-only draft)']}
    put(NEW/'BUDGET_INTEGRATION_DENIED.json',blocked)
    status={'status':'PARTIAL_LOCAL_HANDOFF_BUDGET_INTEGRATION_DENIED','production_authorized':False,
        'candidate_executable':False,'new_module':'future_obligations.py',
        'module_reached_by_actual_CLI':False,'candidate_execution_files_unchanged_from':'v0_2',
        'plan_permissions_unchanged_false':True,'future_scope_omission_in_actual_CLI_still_present':True,
        'dependency_runtime_block_not_resolved':True,'actual_byte_semantics_or_guard_changed':False,
        'SDK_Linux_ledger_network_tests':'NOT_RUN','budget_behavior_tests':'NOT_RUN_DUE_TO_INTEGRATION_BLOCK',
        'input_materials':str(OUT),'rejection_evidence':'BUDGET_INTEGRATION_DENIED.json'}
    put(NEW/'LOCAL_STATUS.json',status)
    put(NEW/'UNCHANGED_V0_2_FILES.json',{'source_manifest_sha256':sha(OLD/'FILES.json'),'files':same})
    results={'status':'LOCAL_METADATA_AND_SYNTAX_ONLY','started_ns':started,'finished_ns':time.time_ns(),
             'results':rows,'exit_code':0,'budget_integration':blocked,
             'server_SDK_H5_ledger_or_real_scene_execution':False}
    put(OUT/'BASIC_CHECKS.json',results)
    put(NEW/'BASIC_CHECKS.json',results)
    # Diff only actual files; no attempt to materialize or apply the denied patch.
    parts=[]
    for p in sorted(NEW.iterdir()):
        if not p.is_file() or p.suffix not in ('.py','.json','.txt','.md'):continue
        prior=OLD/p.name
        before=prior.read_text(encoding='utf-8').splitlines(keepends=True) if prior.exists() else []
        after=p.read_text(encoding='utf-8').splitlines(keepends=True)
        if before!=after:parts.extend(difflib.unified_diff(before,after,fromfile='v0_2/'+p.name,tofile='v0_3/'+p.name))
    with (NEW/'FINAL.diff').open('xb') as f:f.write(''.join(parts).encode('utf-8'))
    for folder in (NEW,OUT):
        files={p.relative_to(folder).as_posix():{'sha256':sha(p),'bytes':p.stat().st_size}
               for p in sorted(folder.rglob('*')) if p.is_file() and p.name!='FILES.json'}
        if folder==NEW:
            put(folder/'FILES.json',{'schema':'h5-candidate-files-v1',
                'status':'DRAFT_NOT_EXECUTION_AUTHORIZATION','files':{n:r['sha256'] for n,r in files.items()}})
        else:
            put(folder/'FILES.json',{'status':'DRAFT_NOT_EXECUTION_AUTHORIZATION','files':files})
    print(json.dumps({'exit_code':0,'checks':rows,'candidate_manifest_sha256':sha(NEW/'FILES.json'),
        'input_manifest_sha256':sha(OUT/'FILES.json'),'budget_integration':'DENIED_NOT_EXECUTED'},ensure_ascii=True))

if __name__=='__main__':main()

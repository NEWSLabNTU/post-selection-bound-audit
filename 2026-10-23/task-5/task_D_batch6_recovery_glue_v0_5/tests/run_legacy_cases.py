"""Actual CLI, real small historical evidence; synthetic RPC/SDK/H5 boundaries.

Only fixture files are mutated. No original objects, approval or production state
is changed. Existing historical approvals are read, never newly granted.
"""
import copy
import json
import os
import subprocess
import sys
from pathlib import Path
sys.dont_write_bytecode=True
import run_cases as fixtures
from bound_io import binding,load_bound,write_new
import recovery_glue as rec

ROOT=Path(__file__).resolve().parents[1]
DELIVERY=Path(os.environ['D_GLUE_DELIVERY_ROOT'])

def put(path,value):write_new(path,value);return binding(path)

def main():
    out=ROOT/'test_results'/('legacy_actual_cli'+os.environ.get('D_TEST_SUFFIX',''));out.mkdir(parents=True,exist_ok=False)
    original=load_bound(binding(DELIVERY/'MACHINE_PLAN_CANDIDATE.json'))
    proof=load_bound(original['recovery_contract']['completed_batch_evidence'][rec.BATCHES[0]])
    rec.validate_completed_prefix(original)
    put(out/'ACTUAL_FIVE_BATCH_VALIDATION.json',{'all_five_actual_indices':original['recovery_contract']['completed_batch_evidence'],
      'validator':binding(ROOT/'code/recovery_glue.py'),'result':'VALIDATED_EXISTING_SMALL_EVIDENCE',
      'server_or_scene_H5_reads':0})
    cases=['legacy_positive','adoption_false','adoption_plan_hash_wrong',
           'reuse_index_hash_wrong','reuse_manifest_hash_wrong','reuse_corrected_evidence_hash_wrong',
           'reuse_scene_identity_hash_wrong','corrected_count_wrong','legacy_kind_on_batch2']
    results=[]
    for case in cases:
        d=out/case;pb,ab,hb=fixtures.fixture(d,'positive_boundary')
        p=load_bound(pb);a=load_bound(ab);q=copy.deepcopy(proof)
        loc=q['local_evidence_paths']
        adoption=load_bound(q['adoption_plan'],loc)
        aa=load_bound(q['adoption_approval'],loc)
        expected_error=None
        if case=='adoption_false':
            aa['approved']=False;expected_error='adoption approval/plan mismatch'
        if case=='adoption_plan_hash_wrong':
            aa['plan_sha256']='0'*64;expected_error='adoption approval/plan mismatch'
        if case.startswith('reuse_'):
            key={'reuse_index_hash_wrong':'batch_index','reuse_manifest_hash_wrong':'manifest',
              'reuse_corrected_evidence_hash_wrong':'corrected_gate_evidence',
              'reuse_scene_identity_hash_wrong':'scene_identity_evidence'}[case]
            adoption['first_batch_reuse'][key]['sha256']='0'*64
            expected_error='adoption binding differs: '+key
        if case=='corrected_count_wrong':
            result=load_bound(q['corrected_result'],loc);result['training_targets']['actual']=291
            q['corrected_result']=put(d/'MUTATED_CORRECTED_RESULT_SYNTHETIC.json',result)
            ev=load_bound(q['corrected_gate_evidence'],loc)
            ev['corrected_result_sha256']=q['corrected_result']['sha256']
            q['corrected_gate_evidence']=put(d/'MUTATED_CORRECTED_EVIDENCE_SYNTHETIC.json',ev)
            adoption['first_batch_reuse']['scene_identity_evidence']=q['corrected_result']
            adoption['first_batch_reuse']['corrected_gate_evidence']=q['corrected_gate_evidence']
            expected_error='corrected identity counts differ'
        if case.startswith('reuse_') or case=='corrected_count_wrong':
            q['adoption_plan']=put(d/'MUTATED_ADOPTION_PLAN_SYNTHETIC.json',adoption)
            aa['plan_sha256']=q['adoption_plan']['sha256']
        if case!='legacy_positive' and case!='legacy_kind_on_batch2':
            q['adoption_approval']=put(d/'MUTATED_HISTORICAL_APPROVAL_SYNTHETIC_ONLY.json',aa)
        qb=put(d/'LEGACY_CURRENT_EVIDENCE_INDEX.json',q)
        p['recovery_contract']['completed_batch_evidence'][rec.BATCHES[0]]=qb
        if case=='legacy_kind_on_batch2':
            p['recovery_contract']['completed_batch_evidence'][rec.BATCHES[1]]=qb
            expected_error='legacy first-batch evidence cannot authorize another batch'
        p['completed_batch_evidence']=list(p['recovery_contract']['completed_batch_evidence'].values())
        p['recovery_contract']['code_config_scope']=fixtures.auth.recovery_code_config_scope(p)
        pb=put(d/'LEGACY_PLAN_SYNTHETIC.json',p)
        a.update(plan_sha256=pb['sha256'],recovery_contract=p['recovery_contract'])
        ab=put(d/'LEGACY_APPROVAL_SYNTHETIC_ONLY.json',a)
        argv=[sys.executable,'-B',str(ROOT/'tests/local_cli_harness.py'),hb['path'],'run',
              '--plan',pb['path'],'--plan-sha256',pb['sha256'],'--approval',ab['path'],'--approval-sha256',ab['sha256']]
        proc=subprocess.run(argv,stdin=subprocess.DEVNULL,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=60)
        raw=load_bound(binding(d/'RAW_RESULT.json'))
        ops=[x['operation'] for x in raw['trace'] if x['operation']!='actual_C_index_validation_record']
        wanted=['index6','gate0006','dispatch0007'] if case=='legacy_positive' else []
        expected_exit=0 if case=='legacy_positive' else 1
        passed=(ops==wanted and proc.returncode==expected_exit and
                (expected_error is None or expected_error in proc.stderr))
        item={'case':case,'argv':argv,'exit_code':proc.returncode,'stdout':proc.stdout,'stderr':proc.stderr,
          'actual_calls':ops,'expected_calls':wanted,'expected_error':expected_error,'matched':passed,
          'plan':pb,'approval':ab,'raw':binding(d/'RAW_RESULT.json')}
        put(d/'CASE_RESULT.json',item);results.append(item)
    put(out/'RESULT.json',{'scope':'ACTUAL_CLI_WITH_HISTORICAL_EVIDENCE_SYNTHETIC_EXTERNAL_ACTIONS',
      'cases':results,'matched':sum(x['matched'] for x in results),'total':len(results),'production_authorized':False})
    print(json.dumps({'matched':sum(x['matched'] for x in results),'total':len(results),'output':str(out)}))
    return 0 if all(x['matched'] for x in results) else 1

if __name__=='__main__':raise SystemExit(main())

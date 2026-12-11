"""Bind unchanged frozen samples to the tested final checker/entry; no dispatch."""
from __future__ import annotations
import argparse, hashlib, json, sys
from pathlib import Path

def sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for chunk in iter(lambda:f.read(1<<20),b''):h.update(chunk)
    return h.hexdigest()

def bound(path):return {'path':str(path.resolve()),'sha256':sha(path)}

def write(path,data):
    with path.open('x',encoding='utf-8') as f:json.dump(data,f,ensure_ascii=False,sort_keys=True,indent=2);f.write('\n')

def main():
    p=argparse.ArgumentParser();p.add_argument('--delivery',type=Path,required=True);a=p.parse_args()
    pkg=Path(__file__).resolve().parents[1];out=pkg/'outputs'
    old=a.delivery/'task_D_v0_23_frozen_ordinary_samples/outputs/MACHINE_PLAN.json'
    if sha(old)!='e88931ba7bf737d8e64792650f1e63b704ae752265814686ca39461f87c4676e':raise ValueError('frozen plan hash mismatch')
    plan=json.loads(old.read_text(encoding='utf-8'))
    result=pkg/'server_results/FINAL_RESULT.json';run=json.loads(result.read_text())
    if run['status']!='PASS' or len(run['case_result']['cases'])!=3:raise ValueError('new binding test incomplete')
    oldrun=a.delivery/'task_D_v0_22_server_isolated_integration/server_results/FINAL_RESULT.json'
    if json.loads(oldrun.read_text())['status']!='PASS':raise ValueError('base integration incomplete')
    plan['schema']='task-d-frozen-continuation-plan-v0.24'
    plan['status']='FROZEN_PLAN_AND_ISOLATED_INTEGRATION_COMPLETE_PENDING_SEPARATE_PRODUCTION_APPROVAL'
    plan['previous_frozen_plan']=bound(old)
    plan['controller']=bound(pkg/'code/run_continuation.py')
    plan['checker']=bound(pkg/'code/corrected_target_gate.py')
    plan['service_adapter']=bound(pkg/'code/c17_services.py')
    plan['runtime_binding_integration_result']=bound(result)
    plan['base_integration_result']=bound(oldrun)
    plan['scenario_mapping_dependency']={
        'implemented_by':'corrected_target_gate.evaluate',
        'frozen_sample_unchanged':True,
        'first_batch':'existing frozen start token retained byte-for-byte',
        'ordinary_batches':'read separate hash-bound task-d-train-c-bound-v0.1 rows after conversion; never edit frozen sample',
        'required_checks':['binding schema and batch ID','complete exact membership/no duplicate',
                           'actual anchor token equals frozen A','expected timestamp hash equals A model timestamp hash',
                           'exact eligible target list equality','scenario metadata ID equals bound start token'],
        'sample_hash_in_C_receipt':'original frozen sample hash, not a rewritten runtime sample',
        'conversion_binding_hash':'separate runtime plan field; runtime plan SHA bound to C registration',
        'no_source_db_scan_for_this_step':True,'synthetic_branch_integration_verified':True,
        'ordinary_real_conversion_and_preprocessing_executed':False}
    plan['runtime_evidence_required_before_actual_gate']=['committed conversion binding and SHA',
        'exact scene manifest and artifact hashes','actual AutoBot sample target artifact and hash',
        'runtime plan referencing this frozen plan SHA and matching every immutable per-batch binding']
    plan['first_batch_evidence_scope']={
        'frozen_sample_anchors':8,'autobot_training_triplets':292,'eligible_ego_training_targets':7,'scene_sdc_mappings':8,
        'source':'task_D_v0_14_ego_gate_readonly_diagnosis and task_D_v0_18_autobot_close_and_continuation_rehearsal',
        'counts_apply_only_to_first_batch':True,'autobot_h5_ledger_state':'CLOSED_RESIDUAL_NOT_TRAINING_APPROVED',
        'shared_scene_content_fully_validated':False,'wayformer_gate':'DEFERRED_BEFORE_WAYFORMER_H5_BUILD'}
    path=out/'MACHINE_PLAN_V0_24.json';write(path,plan)
    sys.path.insert(0,str(pkg/'code'));from run_continuation import validate_plan,ContinuationRejected
    namespace=out/'validation_namespace';namespace.mkdir()
    envelope={'mode':'REAL_SNAPSHOT_ISOLATION','authorization':plan['authorization'],'execution':plan['execution'],
              'isolation_root':str(namespace),'budget_database':str(namespace/'budget.sqlite3'),
              'batch_database':str(namespace/'batch.sqlite3'),'output_root':str(namespace/'outputs'),
              'formal_plan_sha256':sha(path),'batches':plan['batches']}
    ev=out/'FINAL_BINDING_VALIDATION_ENVELOPE.json';write(ev,envelope);validate_plan(ev,sha(ev))
    for entry in plan['batches']:
        for model,blob in entry['models'].items():
            if sha(blob['path'])!=blob['sha256']:raise ValueError('model expectation hash mismatch')
            expected=json.loads(Path(blob['path']).read_text(encoding='utf-8'))
            if expected['model']!=model or expected['batch_id']!=entry['batch_id']:raise ValueError('model/batch cross-bind')
            if expected['sample_sha256']!=entry['sample']['sha256']:raise ValueError('sample expectation cross-bind')
            if len(expected['expected_training_triplets'])!=entry['sample_targets_per_model']:raise ValueError('wrong expected total')
    bad=json.loads(json.dumps(envelope));bad['batches'][1]['sample']['sha256']='0'*64
    neg=out/'FINAL_NEGATIVE_HASH_ENVELOPE.json';write(neg,bad)
    try:validate_plan(neg,sha(neg));raise AssertionError('negative accepted')
    except ContinuationRejected as exc:
        if 'sample hash mismatch' not in str(exc):raise
        negative_error=str(exc)
    final={'status':'PASS_PLAN_BINDINGS_AND_ISOLATED_INTEGRATION_ONLY','machine_plan_sha256':sha(path),
           'controller_sha256':plan['controller']['sha256'],'checker_sha256':plan['checker']['sha256'],
           'base_cases_passed':8,'new_binding_cases_passed':3,'negative_formal_sample_hash':negative_error,
           'ordinary_sample_totals':plan['ordinary_sample_totals'],'authorization':plan['authorization'],
           'ordinary_real_product_gates':'NOT_RUN_NO_PRODUCTION_AUTHORIZATION','dispatcher_calls_this_validation':0}
    write(out/'FINAL_VALIDATION.json',final);print(json.dumps(final,sort_keys=True))

if __name__=='__main__':main()

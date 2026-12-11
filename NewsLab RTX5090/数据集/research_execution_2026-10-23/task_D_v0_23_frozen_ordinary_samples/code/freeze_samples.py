"""Freeze the approved per-recording stress samples; never reads trajectories."""
from __future__ import annotations
import argparse, ast, collections, csv, gzip, hashlib, json, shutil, sys, types
from pathlib import Path

A_SHA='355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3'
DISPATCH_SHA='4434dc893660790a9751845c51966baf64896c67827c76a02a2f11b5029902d6'
FIRST_SHA='82844a6c52cd994c16edaa3af07e03bc579ed40af1346dde97a16d14e907dbfb'

def sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda:f.read(1<<20),b''): h.update(block)
    return h.hexdigest()

def write(path,value):
    with path.open('x',encoding='utf-8') as f:
        json.dump(value,f,ensure_ascii=False,sort_keys=True,indent=2);f.write('\n')

def bound(path):
    return {'path':str(Path(path).resolve()),'sha256':sha(path)}

def rows(path):
    with gzip.open(path,'rt',encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))

def key(row):return row['recording_id'],int(row['actual_anchor_timestamp_us'])

def main():
    p=argparse.ArgumentParser();p.add_argument('--delivery',type=Path,required=True);p.add_argument('--workspace',type=Path,required=True);a=p.parse_args()
    pkg=Path(__file__).resolve().parents[1];out=pkg/'outputs';out.mkdir();(out/'batches').mkdir();(out/'config').mkdir()
    full=a.delivery/'task_A/outputs/full_v1_0_2_final/train_anchors_stride_02s_cap500.csv.gz'
    dispatch=a.delivery/'task_D_v0_6_batch_plan_and_tiny_tests/outputs/anchor_dispatch.csv.gz'
    first=a.delivery/'task_D_v0_7_first_batch_limited_plan/morning_readback_v0_1/sample.json'
    for path,expected in ((full,A_SHA),(dispatch,DISPATCH_SHA),(first,FIRST_SHA)):
        if sha(path)!=expected:raise ValueError('source hash mismatch: '+str(path))
    ar=rows(full);dr=rows(dispatch);am={key(r):r for r in ar};dm={key(r):r for r in dr}
    if len(am)!=len(ar) or len(dm)!=len(dr) or set(am)!=set(dm):raise ValueError('full identity closure failed')
    for r in dr:
        original=am[key(r)]
        for field in ('actual_anchor_token','eligible_vehicle_target_count','eligible_vehicle_track_ids_json','member_path','model_timestamps_sha256'):
            if r[field]!=original[field]:raise ValueError('dispatch/A mismatch: '+field)
        ids=json.loads(r['eligible_vehicle_track_ids_json'])
        if len(ids)!=len(set(ids)) or len(ids)!=int(r['eligible_vehicle_target_count']):raise ValueError('invalid A targets')
        token=r['actual_anchor_token']
        if len(token)!=16 or token.lower()!=token or any(c not in '0123456789abcdef' for c in token):raise ValueError('canonical anchor token ambiguous')
    grouped=collections.defaultdict(list);recording_batches=collections.defaultdict(set)
    for r in dr:grouped[r['batch_id']].append(r);recording_batches[r['recording_id']].add(r['batch_id'])
    if any(len(x)!=1 for x in recording_batches.values()):raise ValueError('recording split across batches')
    expected_batches=[f'train-s02-batch-{i:04d}' for i in range(1,21)]
    if sorted(grouped)!=expected_batches:raise ValueError('fixed batch set changed')
    config_path=a.delivery/'task_A/config/eligibility_config_v1_0_1.json';eligibility=json.loads(config_path.read_text(encoding='utf-8'))
    if eligibility['model_equivalence']['same_training_eligibility'] is not True:raise ValueError('model target equivalence not established')
    # Extract the existing, reviewed literal read configuration, not a new model design.
    gate_script=a.delivery/'task_D_v0_12_held_preserving_gate_recovery/code/run_sample_h5_gate.py'
    assignments=[n for n in ast.walk(ast.parse(gate_script.read_text(encoding='utf-8'))) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='cfg' for t in n.targets)]
    if len(assignments)!=1:raise ValueError('read-config source is ambiguous')
    expr=compile(ast.Expression(assignments[0].value),str(gate_script),'eval');model_configs={}
    for model in ('autobot','wayformer'):
        cfg=eval(expr,{'__builtins__':{}},{'a':types.SimpleNamespace(model=model)})
        for field,value in eligibility['model_equivalence'][model].items():
            if cfg[field]!=value:raise ValueError('model eligibility/read config mismatch')
        path=out/'config'/f'{model}_read_config.json';write(path,cfg);model_configs[model]=bound(path)
    entries=[];ordinary_totals=collections.Counter();all_sample_keys=[]
    for ordinal,bid in enumerate(expected_batches,1):
        members=grouped[bid];rec=collections.defaultdict(list)
        for r in members:rec[r['recording_id']].append(r)
        bdir=out/'batches'/bid;bdir.mkdir()
        identities=bdir/'identities.json';write(identities,[[r['recording_id'],int(r['actual_anchor_timestamp_us'])] for r in members])
        selected=[];tie_count=0
        for rid in sorted(rec):
            ranked=sorted(rec[rid],key=lambda r:(-int(r['eligible_vehicle_target_count']),int(r['actual_anchor_timestamp_us']),r['actual_anchor_token']))
            if len(ranked)>1 and int(ranked[0]['eligible_vehicle_target_count'])==int(ranked[1]['eligible_vehicle_target_count']):tie_count+=1
            row=dict(ranked[0]);row['actual_anchor_timestamp_us']=int(row['actual_anchor_timestamp_us']);row['eligible_vehicle_target_count']=int(row['eligible_vehicle_target_count'])
            row['canonical_token_field']='actual_anchor_token';selected.append(row)
        sample_path=bdir/'sample.json'
        if ordinal==1:
            frozen=json.loads(first.read_text(encoding='utf-8'))
            if [key(r) for r in selected]!=[key(r) for r in frozen['anchors']]:raise ValueError('first sample would change')
            shutil.copyfile(first,sample_path);selected=frozen['anchors']
        else:
            write(sample_path,{'schema':'task-d-frozen-stress-sample-v1','batch_id':bid,'a_sha256':A_SHA,
                'selection_rule':'per recording max eligible target count; tie actual timestamp asc then canonical actual_anchor_token asc',
                'representative_sample':False,'anchors':selected,
                'scenario_mapping_status':'PENDING_CONVERSION_BINDING_NO_START_TOKEN_GUESSED'})
        triples=sorted([r['recording_id'],int(r['actual_anchor_timestamp_us']),target] for r in selected for target in json.loads(r['eligible_vehicle_track_ids_json']))
        ego=sum('ego' in json.loads(r['eligible_vehicle_track_ids_json']) for r in selected)
        if len(triples)!=len({tuple(t) for t in triples}):raise ValueError('duplicate expected target identity')
        model_bindings={}
        for model in ('autobot','wayformer'):
            expected=bdir/f'{model}_expected.json';write(expected,{'model':model,'batch_id':bid,'a_sha256':A_SHA,
                'sample_sha256':sha(sample_path),'read_config_sha256':model_configs[model]['sha256'],
                'expected_training_triplets':triples,'expected_target_count':len(triples),
                'expected_ego_training_targets':ego,'expected_scene_sdc_mappings':len(selected),
                'scene_identity_requirement':'metadata.sdc_id resolves to the canonical ego track; object_id/nuplan_id/type/81-frame state match, independently of training eligibility',
                'execution_authorized':False,'gate_timing':'after batch conversion before continuation' if model=='autobot' else 'before Wayformer H5 build; deferred'})
            model_bindings[model]=bound(expected)
        item={'batch_id':bid,'ordinal':ordinal,'recordings':len(rec),'anchors':len(members),
              'all_targets_per_model':sum(int(r['eligible_vehicle_target_count']) for r in members),
              'identities':bound(identities),'sample':bound(sample_path),'a_targets':bound(full),
              'models':model_bindings,'sample_anchors':len(selected),'sample_targets_per_model':len(triples),
              'sample_ego_training_targets':ego,'expected_scene_sdc_mappings':len(selected),
              'recordings_with_max_target_tie':tie_count,'scenario_mapping_status':'ALREADY_BOUND_FIRST_BATCH' if ordinal==1 else 'PENDING_CONVERSION_BINDING'}
        entries.append(item);all_sample_keys.extend(key(r) for r in selected)
        if ordinal>1:ordinary_totals.update(recordings=len(rec),anchors=len(selected),targets_per_model=len(triples),ego_training_targets=ego,scene_sdc_mappings=len(selected))
    if len(all_sample_keys)!=len(set(all_sample_keys)):raise ValueError('sample batches overlap')
    previous=a.delivery/'task_D_v0_6_batch_plan_and_tiny_tests/outputs/MACHINE_PLAN.json';previous_plan=json.loads(previous.read_text(encoding='utf-8'))
    integrated=a.delivery/'task_D_v0_22_server_isolated_integration'
    result=integrated/'server_results/FINAL_RESULT.json'
    if json.loads(result.read_text())['status']!='PASS':raise ValueError('server integration incomplete')
    machine={'schema':'task-d-frozen-continuation-plan-v0.23','status':'FROZEN_SAMPLES_REVIEW_ONLY_NO_PRODUCTION_APPROVAL',
             'mode':'REVIEW_ONLY','authorization':{k:False for k in ('production','continuation','wayformer','full_h5','training')},
             'execution':{'maximum_conversion_processes':1,'internal_threads':1,'gpu':False},
             'future_four_process_capability':'NOT_IMPLEMENTED_NOT_VERIFIED_NOT_ENABLED',
             'base_plan':bound(previous),'a_list':bound(full),'a_eligibility_config':bound(config_path),
             'fixed_dispatch':bound(dispatch),'sampling_implementation':bound(Path(__file__)),
             'controller':bound(integrated/'code/run_continuation.py'),'checker':bound(integrated/'code/corrected_target_gate.py'),
             'service_adapter':bound(integrated/'code/c17_services.py'),
             'c_interface':bound(a.delivery/'task_C_v1_7/code/thin_batch_control.py'),
             'shared_reservation_function':bound(a.delivery/'task_C_v1_7/code/reservation_semantics_v1.py'),
             'integration_result':bound(result),'read_configs':model_configs,'read_config_source':bound(gate_script),
             'runtime':{'environment':'unitraj_cu128','unitraj_commit':'dea7c7447bb5ea68d907ef7e6f50cbcad80e7476',
                        'base_dataset_sha256':'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'},
             'batches':entries,'ordinary_sample_totals':dict(ordinary_totals),
             'closure':{'status':'PASS','pairwise_disjoint':True,'union_exactly_A':True,'batch_count':len(entries),
                        'anchors':len(ar),'recordings':len(recording_batches),'targets_per_model':sum(int(r['eligible_vehicle_target_count']) for r in ar),
                        'first_sample_sha256_unchanged':sha(out/'batches/train-s02-batch-0001/sample.json')==FIRST_SHA},
             'budget':{'stage_caps_bytes':{'scenes':900000000000,'autobot_h5':1100000000000,'wayformer_h5':2250000000000},
                       'fixed_stage_overhead_bytes':4294967296,'disk_free_floor_bytes':4000000000000,
                       'strata':previous_plan['strata_and_budget'],
                       'stress_costs_update_ordinary_means':False,'old_exact_held_charged_bytes':1073741824},
             'stop_rules':['no production without separate approval','any hash/identity/metadata mismatch stops before dispatch',
                           'actual budget and disk gates before reserve','failure or timeout stops; no retry and no next batch',
                           'same ID with changed hash rejected','max one process; no automatic scale-up'],
             'gate_revision':{'autobot':'fixed per-recording stress samples only; not all map/non-target scene content',
                              'wayformer':'Correct Wayformer gate binding: deferred until before its H5 stage; no current run',
                              'full_target_identity_check':'705826 targets per model, later H5 stage; not replaced by samples',
                              'ego_evaluation_entry':'not executed; scene identity is not ego evaluation eligibility'},
             'scenario_mapping_dependency':{'ordinary_start_tokens':'not in frozen A; resolve only using the existing C-bound conversion rows',
                                            'checker_current_requirement':'start_token in read-time sample; binding adapter not implemented/tested in this turn',
                                            'no_guessing':True,'production_readiness':'NOT_READY_PENDING_SCENARIO_BINDING_ADAPTER_AND_APPROVAL'}}
    write(out/'MACHINE_PLAN.json',machine)
    # Verify formal sample/A attachments through the same entry's validation path.
    sys.path.insert(0,str(integrated/'code'));from run_continuation import validate_plan,ContinuationRejected
    from frozen_sample_expectations import build_expectations
    namespace=out/'validation_isolation';namespace.mkdir()
    envelope={'mode':'REAL_SNAPSHOT_ISOLATION','authorization':machine['authorization'],'execution':machine['execution'],
              'isolation_root':str(namespace),'budget_database':str(namespace/'budget.sqlite3'),
              'batch_database':str(namespace/'batch.sqlite3'),'output_root':str(namespace/'outputs'),
              'formal_plan_sha256':sha(out/'MACHINE_PLAN.json'),'batches':entries}
    envelope_path=out/'VALIDATION_ENVELOPE.json';write(envelope_path,envelope)
    validate_plan(envelope_path,sha(envelope_path))
    for item in entries:
        sample=json.loads(Path(item['sample']['path']).read_text(encoding='utf-8'))
        expected=build_expectations(a_list=full,a_sha256=A_SHA,sample=sample,batch_id=item['batch_id'],
                                    batch_identities={tuple(r) for r in json.loads(Path(item['identities']['path']).read_text())})
        if expected['target_count']!=item['sample_targets_per_model'] or expected['expected_ego_training_targets']!=item['sample_ego_training_targets']:raise ValueError('helper mismatch')
    negative=json.loads(json.dumps(envelope));negative['batches'][1]['sample']['sha256']='0'*64
    negative_path=out/'NEGATIVE_HASH_ENVELOPE.json';write(negative_path,negative)
    try:validate_plan(negative_path,sha(negative_path));raise AssertionError('hash negative accepted')
    except ContinuationRejected as exc:
        if 'sample hash mismatch' not in str(exc):raise
        negative_error=str(exc)
    report={'status':'PASS_FROZEN_BINDINGS_ONLY','ordinary_sample_totals':dict(ordinary_totals),
            'machine_plan_sha256':sha(out/'MACHINE_PLAN.json'),'formal_bindings_validated_via':'run_continuation.validate_plan',
            'expectation_helper_checked_batches':len(entries),'negative_sample_hash_rejected':negative_error,
            'dispatch_calls':0,'model_runs':0,'server_operations':0,'scenario_binding_adapter_verified':False}
    write(out/'VALIDATION_RESULT.json',report);print(json.dumps(report,sort_keys=True))

if __name__=='__main__':main()

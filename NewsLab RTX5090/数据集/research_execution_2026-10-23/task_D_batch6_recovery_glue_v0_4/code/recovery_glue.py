"""Fixed batch6 wiring only. No close, retry, conversion algorithm or H5 algorithm."""
import json
import os
import sys
from pathlib import Path
from bound_io import Rejected, binding, load_bound, load_module, read_bound, run_captured, write_new

TAG = 'batch6_recovery'
BATCHES = ['train-s02-batch-%04d' % i for i in range(1, 21)]
BATCH6 = BATCHES[5]
SHARED_SHA = 'e225a9439b8160b5212aa09df56e068a6d575158cc182a85b1cb909b640be304'


def is_recovery(plan):
    tagged = 'continuation_mode' in plan or 'recovery_contract' in plan
    if tagged and plan.get('continuation_mode') != TAG:
        raise Rejected('unknown/incomplete recovery mode; no ordinary fallback')
    return tagged


def shared(plan):
    root = Path(read_bound(plan['native_E']['entry'])).parent
    blob = {'path': str(root / 'external_approval_contract.py'), 'sha256': SHARED_SHA}
    sys.path.insert(0, str(root))
    try:
        return load_module(blob, 'd_fixed_recovery_authority')
    finally:
        sys.path.pop(0)


def authorize(plan, plan_sha, approval, approval_sha):
    return shared(plan).authorize(plan, plan_sha, approval, approval_sha)


def validate_inputs(plan, source, by_batch, a_rows):
    if plan['mode'] not in ('PRODUCTION', 'ISOLATION_E2E'):
        raise Rejected('fixed recovery requires explicit production or isolation environment')
    if plan['batch_ids'] != BATCHES[5:] or plan['already_completed_batch_ids'] != BATCHES[:5]:
        raise Rejected('fixed recovery range/completed prefix differs')
    if [b['batch_id'] for b in source['batches']] != BATCHES:
        raise Rejected('fixed twenty batch order differs')
    rec = plan['recovery_contract']
    m = shared(plan)
    if rec['schema'] != m.RECOVERY_SCHEMA or rec['batch_actions'] != m.RECOVERY_ACTIONS:
        raise Rejected('recovery schema/action matrix differs')
    if any(rec.get(k) is not False for k in ('general_resume','automatic_failed_resume','reconvert_completed_batches')):
        raise Rejected('general resume/reconversion is forbidden')
    if rec['code_config_scope'] != m.recovery_code_config_scope(plan):
        raise Rejected('recovery code/config scope differs')
    if plan['historical_revalidation_registry'] != rec['batch6_source_registry']:
        raise Rejected('recovery registry binding differs')
    read_bound(rec['batch6_source_registry'])
    read_bound(rec['source_213_risk']['evidence'])
    template = load_bound(plan['index_recovery_source'])
    if template['batch_id'] != BATCH6 or template['source']['revalidation_registry'] != rec['batch6_source_registry']:
        raise Rejected('index-only frozen source binding differs')
    for name in ('plan','dispatch_spec','failure_receipt','ledger_snapshot','revalidation_registry'):
        read_bound(template['source'][name])
    # C rechecks the original commit records, source trees and registry at execution.
    failure = load_bound(template['source']['failure_receipt'])
    ordered = list(dict.fromkeys(r for r, t in by_batch[BATCH6]))
    if [x['recording_id'] for x in failure['completed_recordings']] != ordered:
        raise Rejected('batch6 completed recording source order differs')
    if plan['mode'] == 'PRODUCTION' and (len(ordered) != 24 or len(by_batch[BATCH6]) != 3532):
        raise Rejected('production batch6 must remain 24 recordings/3532 anchors')
    projected = plan['batches']
    if [b['batch_id'] for b in projected] != BATCHES[5:]:
        raise Rejected('C projection batch range/order differs')
    for frozen, item in zip(source['batches'][5:], projected):
        if item['identities']['sha256'] != frozen['identities']['sha256']:
            raise Rejected('C identity projection hash differs')
        if load_bound(item['identities']) != load_bound(frozen['identities'], plan.get('relocations')):
            raise Rejected('C identity projection order differs')
    amap = {(str(r['recording_id']),int(r['actual_anchor_timestamp_us'])):r for r in a_rows}
    for bid in BATCHES[6:]:
        rows = load_bound(plan['runtime_cbound'][bid])
        rows = rows['rows'] if isinstance(rows, dict) else rows
        keys = [(str(r['recording_id']),int(r['actual_anchor_timestamp_us'])) for r in rows]
        if keys != by_batch[bid]:
            raise Rejected('frozen runtime rows identity/order differs')
        for row, key in zip(rows, keys):
            a = amap[key]
            for field in ('actual_anchor_token','member_path','eligible_vehicle_track_ids_json'):
                if row[field] != a[field]:
                    raise Rejected('runtime rows/A mismatch: '+field)
            if row['expected_timestamps_sha256'] != a['model_timestamps_sha256']:
                raise Rejected('runtime timestamp source mismatch')
    validate_completed_prefix(plan)


def validate_completed_prefix(plan):
    """Hash-bound historical approvals/receipts; never rerun completed batches."""
    records = plan['recovery_contract']['completed_batch_evidence']
    if set(records) != set(BATCHES[:5]):
        raise Rejected('completed evidence prefix differs')
    for bid in BATCHES[:5]:
        proof = load_bound(records[bid])
        locations = proof.get('local_evidence_paths', {})
        if proof.get('evidence_kind') == 'legacy_first_batch_corrected_reuse':
            if bid != BATCHES[0]:
                raise Rejected('legacy first-batch evidence cannot authorize another batch')
            from legacy_first_batch import validate_legacy_first_batch
            validate_legacy_first_batch(proof)
            continue
        if proof.get('schema') != 'task-d-completed-batch-binding-v1' or proof['batch_id'] != bid:
            raise Rejected('completed binding schema/batch missing')
        oldplan = read_bound(proof['plan'], locations)
        approval = load_bound(proof['approval'], locations)
        accepted = load_bound(proof['accepted_receipt'], locations)
        if approval.get('approved') is not True or approval.get('plan_sha256') != proof['plan']['sha256']:
            raise Rejected('historical approval/plan mismatch')
        if (accepted.get('status') != 'PASS' or accepted.get('batch_id') != bid
                or accepted.get('plan_sha256') != proof['plan']['sha256']):
            raise Rejected('historical accepted receipt mismatch')
        for field in ('manifest','index'):
            if accepted[field] != proof[field]:
                raise Rejected('historical accepted artifact binding differs')
            read_bound(proof[field], locations)
        read_bound(proof['gate_result'], locations)


def prepare_index_spec(plan, request):
    if request['batch_id'] != BATCH6 or request.get('operation') != 'index_only':
        raise Rejected('only fixed batch6 index-only is allowed')
    template = load_bound(plan['index_recovery_source'])
    spec = dict(template)
    spec.update(mode='PRODUCTION', continuation_mode=TAG, operation='index_only',
        plan=request['plan'], external_approval=request['approval'],
        ledger_config=plan['scheduler_config'], endpoint=plan['endpoint'],
        code_sha256=plan['native_C']['code_sha256'], held_exception=plan['held_exception'],
        output_root=str(Path(request['output_root'])/'index'),
        admission=load_bound(request['admission']), execution={'workers':1,'internal_threads':1,'gpu':False})
    spec['index']={'task_id':plan['run_id']+'-'+BATCH6+'-recovered-index',
        'component':'batch_index','allocation_policy':'five-file-rounded-plus-margin-v1',
        'maximum_reservation_bytes':plan['batch_limits'][BATCH6]['index_maximum_reservation_bytes']}
    if spec['source']['revalidation_registry'] != plan['historical_revalidation_registry']:
        raise Rejected('index source registry differs')
    return spec


def call_index_cli(plan, spec, work):
    # This actual subprocess boundary is the only index action replaced by local tests.
    if plan['mode'] != 'PRODUCTION':
        raise Rejected('fixed C production CLI cannot execute under an isolation approval')
    path=work/'index_only.request.json';write_new(path,spec)
    c=plan['native_C'];entry=Path(c['code_root'])/'index_only_entry.py'
    read_bound({'path':str(entry),'sha256':c['code_sha256'][entry.name]})
    env=dict(os.environ);env.update(CUDA_VISIBLE_DEVICES='',PYTHONDONTWRITEBYTECODE='1',
        OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',NUMEXPR_NUM_THREADS='1')
    code,out,err=run_captured([plan['components']['dispatcher']['python'],'-B',str(entry),
        '--request',str(path),'--request-sha256',binding(path)['sha256']],
        plan['components']['dispatcher']['timeout_seconds'],work,'index_only',env,binding(path)['sha256'])
    if code != 0:
        raise Rejected('index-only failed once; no retry: '+err.decode(errors='replace')[-2000:])
    return json.loads(out.decode())


def run_index(plan, request, work):
    spec=prepare_index_spec(plan,request)
    parent=Path(spec['output_root']).parent
    if parent.exists():raise Rejected('index parent already exists; no resume')
    parent.mkdir()
    native=call_index_cli(plan,spec,work)
    if (native.get('status')!='COMMITTED' or native.get('batch_id')!=BATCH6
            or native.get('plan_sha256')!=request['plan_sha256'] or native.get('new_recording_reservations')!=0):
        raise Rejected('index-only result binding/status/reuse mismatch')
    path=work/'INDEX_VALIDATION_RECORD.json';write_new(path,native['index_validation_record'])
    prods=native['products'];commit=native['index_commit']
    rows=[{'recording_id':r['recording_id'],'token':r['commit']['token'],
        'task_id':r['reservation']['task_id'],'output_root':r['output_root'],
        'committed_bytes':r['commit']['committed_bytes']} for r in native['referenced_recordings']]
    result={'schema':'task-c-recording-dispatch-result-v1','status':'PASS','batch_id':BATCH6,
        'plan_sha256':request['plan_sha256'],'recordings':rows,'runtime_reservations':[],
        'index_reservations':[{'token':commit['token'],'task_id':spec['index']['task_id'],
            'output_root':commit['path'],'committed_bytes':commit['committed_bytes']}],
        'index_validation_record':binding(path),'scene_manifest':prods['scene_manifest.json'],
        'batch_index':prods['production_manifest.json'],'conversion_binding':prods['conversion_binding.json'],
        'dataset_mapping':prods['dataset_mapping.pkl'],'scenario_root':native['scene_root'],
        'artifact_root':request['output_root'],'total_committed_bytes':commit['committed_bytes'],
        'native_receipt':native,'original_recording_reservations':0,'original_conversions':0}
    final=work/'recovered_index.result.json';write_new(final,result)
    return result,binding(final)


def validate_index(plan, request, scene, work):
    c=plan['native_C'];sys.path.insert(0,c['code_root'])
    try:
        m=load_module({'path':str(Path(c['code_root'])/'index_publisher.py'),
            'sha256':c['code_sha256']['index_publisher.py']},'d_actual_index_resolver')
        record=m.resolve_validated_index(scene['index_validation_record'],batch_id=request['batch_id'],
            plan_sha256=request['plan_sha256'],requested_root=str(work/'scenes'/'index'))
    finally:sys.path.pop(0)
    pairs={'batch_index':'production_manifest.json','scene_manifest':'scene_manifest.json',
           'conversion_binding':'conversion_binding.json','dataset_mapping':'dataset_mapping.pkl'}
    if any(scene[k]!=record['products'][v] for k,v in pairs.items()):
        raise Rejected('gate artifacts are not the new validated index products')
    manifest=load_bound(scene['batch_index'])
    if manifest.get('batch_id')!=request['batch_id'] or manifest.get('plan_sha256')!=request['plan_sha256']:
        raise Rejected('new manifest batch/final plan mismatch')


def validate_e_request(plan, request):
    shared(plan).validate_recovery_request(plan, {'continuation_mode':TAG}, request,
        request['batch_id'],request['plan_sha256'])


def validate_gate_binding(model, request):
    if (model.get('status')!='PASS' or model.get('batch_id')!=request['batch_id']
        or model.get('plan_sha256')!=request['plan_sha256']
        or model.get('source_index_binding')!=request['batch_index']
        or model.get('scene_manifest_binding')!=request['scene_manifest']):
        raise Rejected('gate result final plan/batch/validated index binding differs')

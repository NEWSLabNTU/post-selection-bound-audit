"""Actual serial continuation CLI. No implicit retries, DB writes or service starts.

Production is an executable mode, but requires a separately supplied exact
approval. This source never creates an approval. Synthetic adapters are refused
in production. C/E executable contracts must be bound before validation passes.
"""
from __future__ import annotations
import argparse
import collections
import csv
import gzip
import json
import os
import socket
import subprocess
import sys
import time
from pathlib import Path
from bound_io import Rejected, binding, configure_accounting, invoke, load_bound, load_module, read_bound, sha, under, write_new
from budget_forecast import Forecast
import recovery_glue as recovery


def key(row):
    return str(row['recording_id']), int(row['actual_anchor_timestamp_us'])


def csv_rows(path):
    with gzip.open(path, 'rt', encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def validate(plan_path, expected_sha):
    plan = load_bound({'path': str(plan_path), 'sha256': expected_sha})
    recovering = recovery.is_recovery(plan)
    if plan['schema'] != 'task-d-executable-continuation-v1':
        raise Rejected('unsupported executable plan')
    if plan['mode'] not in ('PRODUCTION', 'ISOLATION_E2E', 'SYNTHETIC_CLI'):
        raise Rejected('unsupported execution mode')
    if plan.get('isolation_stop_after_index') and (plan['mode']!='ISOLATION_E2E' or len(plan['batch_ids'])!=1):
        raise Rejected('index-only test stop requires exactly one real isolated microbatch')
    if not plan['authorization'] or any(v is not False for v in plan['authorization'].values()):
        raise Rejected('plan must not assert its own authorization')
    if plan['execution'] != {'maximum_conversion_processes': 1, 'internal_threads': 1,
                             'load_data_workers': 1, 'gpu': False, 'model': 'autobot'}:
        raise Rejected('execution scope differs')
    read_bound(plan['controller'])
    if Path(plan['controller']['path']).resolve() != Path(__file__).resolve():
        raise Rejected('this CLI is not the bound controller')
    for file in plan['controller_support_files']:
        read_bound(file)
        if Path(file['path']).resolve().parent != Path(__file__).resolve().parent:
            raise Rejected('controller support files must bind the actual imported directory')
    source = load_bound(plan['formal_plan'])
    locations = plan.get('relocations', {})
    full = read_bound(source['a_list'], locations)
    dispatch = read_bound(source['fixed_dispatch'], locations)
    ar, dr = csv_rows(full), csv_rows(dispatch)
    am, dm = {key(r): r for r in ar}, {key(r): r for r in dr}
    tiny = plan.get('cohort_kind') == 'REGISTERED_TINY_V0_6' and plan['mode']=='ISOLATION_E2E'
    locked = plan.get('cohort_kind') == 'LOCKED_COMPLETE_RECORDING_V039' and plan['mode']=='ISOLATION_E2E' and plan.get('isolation_stop_after_index') is True
    if len(am) != len(ar) or len(dm) != len(dr) or (not set(dm)<=set(am) if tiny or locked else set(am)!=set(dm)):
        raise Rejected('formal dispatch/A union or duplicates differ')
    if locked:
        lock=load_bound(plan['registered_complete_recording_lock'])
        if plan['registered_complete_recording_lock']['sha256']!='8c777f829e8f9a46ae728459f6a01faa3d9f8ad906a0f36968ae97620ecb33b9':
            raise Rejected('complete recording test lock changed')
        full=load_bound(plan['locked_expected_scenes'])
        companion=load_bound(plan['locked_companion'])['rows']
        if (plan['locked_expected_scenes']['sha256']!=lock['full_recording_expected_scenes']['sha256']
            or plan['locked_companion']['sha256']!=lock['tiny_companion']['sha256']):
            raise Rejected('locked test dependency changed')
        wanted=[key(r) for r in full['scenes']]+[key(r) for r in companion]
        if list(dm)!=wanted or len(source['batches'])!=1 or len(wanted)!=lock['anchors'] or len(companion)!=1:
            raise Rejected('complete recording plus original companion order differs')
    if tiny:
        original=load_bound(plan['registered_tiny_cohort'])
        wanted=[key(r) for b in original for r in b['anchors']]
        if list(dm)!=wanted or [b['test_batch_id'] for b in original]!=[b['batch_id'] for b in source['batches']]:
            raise Rejected('tiny cohort differs from original registered four identities/order')
        if plan['registered_tiny_cohort']['sha256']!='0d5ae773555cb97b2939fcc0bdb65bc98979e0203e2cb6f623a26c390b69b096':
            raise Rejected('tiny cohort version changed')
    by_batch, by_recording = {}, {}
    for r in dr:
        for field in ('actual_anchor_token', 'eligible_vehicle_track_ids_json',
                      'eligible_vehicle_target_count', 'model_timestamps_sha256', 'member_path'):
            if r[field] != am[key(r)][field]:
                raise Rejected('dispatch/A field mismatch: ' + field)
        by_batch.setdefault(r['batch_id'], []).append(key(r))
        prior = by_recording.setdefault(r['recording_id'], r['batch_id'])
        if prior != r['batch_id']:
            raise Rejected('recording split across batches')
    ordered = [b['batch_id'] for b in source['batches']]
    if len(ordered) != len(set(ordered)) or set(ordered) != set(by_batch):
        raise Rejected('formal batch set mismatch')
    chosen = plan['batch_ids']
    if not chosen or len(set(chosen)) != len(chosen):
        raise Rejected('empty/duplicate executable batches')
    index = ordered.index(chosen[0])
    if chosen != ordered[index:index+len(chosen)] or plan['already_completed_batch_ids'] != ordered[:index]:
        raise Rejected('batch order/skip binding differs')
    if plan['mode'] == 'PRODUCTION':
        if plan['formal_plan']['sha256'] != 'ce6cd0d19ee4b1bfcdaaaf8a600392c3ca42ba0d4df1cc0389913befc2e1e7a4':
            raise Rejected('production frozen plan version changed')
        if ordered != ['train-s02-batch-%04d' % i for i in range(1, 21)] or index != (5 if recovering else 1):
            raise Rejected('production must reuse first batch and retain fixed twenty-batch order')
        if source['a_list']['sha256'] != '355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3':
            raise Rejected('production A source changed')
    expected = {}
    for b in source['batches']:
        bid = b['batch_id']
        ids = [tuple(x) for x in load_bound(b['identities'], locations)]
        if len(ids) != len(set(ids)) or ids != by_batch[bid]:
            raise Rejected('formal batch identity/order mismatch: ' + bid)
        sample = load_bound(b['sample'], locations)
        keys = [key(r) for r in sample['anchors']]
        if sample['batch_id'] != bid or len(set(keys)) != len(keys) or not set(keys) <= set(ids):
            raise Rejected('frozen sample cross-binding failed: ' + bid)
        for r in sample['anchors']:
            if json.loads(r['eligible_vehicle_track_ids_json']) != json.loads(am[key(r)]['eligible_vehicle_track_ids_json']):
                raise Rejected('sample/A target IDs differ')
        if b['a_targets']['sha256'] != source['a_list']['sha256']:
            raise Rejected('batch A target source differs from full frozen A')
        read_bound(b['a_targets'], locations)
        triples = sorted([rid, ts, t] for rid, ts in keys
                         for t in json.loads(am[(rid, ts)]['eligible_vehicle_track_ids_json']))
        if len({tuple(t) for t in triples}) != len(triples):
            raise Rejected('duplicate frozen training target')
        models = {}
        for model, blob in b['models'].items():
            m = load_bound(blob, locations)
            config = source['read_configs'][model]
            read_bound(config, locations)
            if (m['batch_id'] != bid or m['model'] != model or m['a_sha256'] != source['a_list']['sha256']
                    or m['sample_sha256'] != b['sample']['sha256'] or m['read_config_sha256'] != config['sha256']
                    or m['expected_training_triplets'] != triples
                    or m['expected_target_count'] != len(triples)
                    or m['expected_ego_training_targets'] != sum(t[2] == 'ego' for t in triples)
                    or m['expected_scene_sdc_mappings'] != len(keys)):
                raise Rejected('model expectation/A/frozen sample binding differs: ' + bid)
            models[model] = m
        expected[bid] = {'triples': triples, 'sample_ids': keys, 'models': models}
    cfg = load_bound(plan['scheduler_config'])
    if cfg['endpoint'] != plan['endpoint']:
        raise Rejected('scheduler config endpoint mismatch')
    root = Path(plan['output_namespace']).resolve()
    if plan['mode'] != 'PRODUCTION':
        isolation = Path(plan['isolation_root']).resolve()
        for field in ('ledger_path',):
            under(cfg[field], isolation)
        if plan['endpoint']['kind'] == 'unix':
            under(plan['endpoint']['path'], isolation)
        under(root, isolation)
        for path in plan['forbidden_production_paths']:
            if Path(path).resolve() in (root, Path(cfg['ledger_path']).resolve()):
                raise Rejected('isolation overlaps production')
    else:
        project = Path('/mnt/disk1/thsxw/unitraj_av2_v1')
        under(root, project)
        if plan['gate_environment'] != 'unitraj_cu128':
            raise Rejected('wrong gate environment')
    for name in ('dispatcher', 'sample_writer'):
        comp = plan['components'][name]
        if comp.get('synthetic', False) and plan['mode'] != 'SYNTHETIC_CLI':
            raise Rejected('mock forbidden for real-data execution')
        read_bound(comp['entry'])
        for item in comp.get('support_files', []):
            read_bound(item)
        if not Path(comp['python']).is_file() or int(comp['timeout_seconds']) <= 0:
            raise Rejected('invalid component interpreter/timeout')
    semantics = load_module(plan['shared_reservation_function'], 'task_d_shared_sizing')
    for bid in chosen:
        limit = plan['batch_limits'][bid]
        actual = semantics.reservation_for_logical_limit(logical_limit_bytes=limit['autobot_logical_bytes'])
        if actual.reservation_bytes != limit['autobot_reservation_bytes']:
            raise Rejected('logical/reserved domains disagree')
        if plan['mode'] != 'SYNTHETIC_CLI':
            order = list(dict.fromkeys(rid for rid, ts in by_batch[bid]))
            if limit['recording_order'] != order or set(limit['recording_limits']) != set(order):
                raise Rejected('recording order/limits differ from frozen dispatch')
            for rid in order:
                rec = limit['recording_limits'][rid]
                capacity = semantics.reservation_for_logical_limit(logical_limit_bytes=rec['logical_limit_bytes'])
                if capacity.reservation_bytes != rec['reservation_bytes']:
                    raise Rejected('recording logical/reservation capacity mismatch')
                runtime=rec.get('runtime')
                if runtime is None or runtime['logical_limit_bytes']!=67108864 or runtime['reservation_bytes']!=semantics.reservation_for_logical_limit(logical_limit_bytes=runtime['logical_limit_bytes']).reservation_bytes:
                    raise Rejected('separate runtime exact initial=max binding missing')
            if limit['max_recording_reservation_bytes'] != max(r['reservation_bytes']+r['runtime']['reservation_bytes'] for r in limit['recording_limits'].values()):
                raise Rejected('recording admission capacity is not maximum')
            if type(limit.get('index_maximum_reservation_bytes')) is not int or limit['index_maximum_reservation_bytes']!=134217728:
                raise Rejected('index maximum must be explicitly bound 128 MiB RESERVED')
            if 'index_logical_bytes' in limit or 'index_reservation_bytes' in limit:
                raise Rejected('obsolete index capacity domain')
    if recovering:
        recovery.validate_inputs(plan, source, by_batch, ar)
    # Scope evidence must already exist; no rerun of the first-batch gate.
    if plan['mode'] != 'SYNTHETIC_CLI':
        for item in plan['completed_batch_evidence']:
            read_bound(item)
        read_bound(plan['corrected_checker'])
        validate_native_contract(plan, expected)
    if plan['mode'] == 'PRODUCTION' and not recovering:
        from completed_batch_proof import validate_completed
        validate_completed(plan, source, expected)
    return plan, source, by_batch, ar, expected, cfg


def validate_native_contract(plan, expected):
    """All shipped C/E/import/config bindings before even control-file reserve."""
    c=plan['native_C']; e=plan['native_E']
    read_bound(plan['sync_font_discovery'])
    read_bound(plan['readonly_maps'])
    for name,digest in c['code_sha256'].items():
        read_bound({'path':str(Path(c['code_root'])/name),'sha256':digest})
    entry=read_bound(e['entry'])
    for name,digest in e['code_sha256'].items():
        read_bound({'path':str(entry.parent/name),'sha256':digest})
    if (plan['components']['sample_writer']['entry']!=e['entry']
        or plan['components']['sample_writer']['python']!=e['python']
        or plan['components']['sample_writer']['timeout_seconds']!=e['timeout_seconds']
        or plan['corrected_checker']['path']!=str(entry.parent/'corrected_target_gate.py')
        or plan['corrected_checker']['sha256']!=e['code_sha256']['corrected_target_gate.py']):
        raise Rejected('native E component/checker/import binding differs')
    shared=plan['shared_reservation_function']['sha256']
    if any(x['code_sha256']['reservation_semantics_v1.py']!=shared for x in (c,e)):
        raise Rejected('C/E shared reservation implementation differs')
    template=load_bound(e['template']);read_bound(e['read_config'])
    for name,digest in e['unitraj']['source_sha256'].items():
        read_bound({'path':str(Path(e['unitraj']['root'])/name),'sha256':digest})
    if plan['mode']=='PRODUCTION':
        if template['mode']!='PRODUCTION' or template.get('cohort_kind','FORMAL_20')!='FORMAL_20':
            raise Rejected('production writer template still isolation-only')
        if not template['authorization'] or any(v is not False for v in template['authorization'].values()):
            raise Rejected('E template asserts authorization')
        if e.get('plan_overrides'):raise Rejected('production E runtime overrides are forbidden')
    sys.path.insert(0,str(entry.parent))
    try:module=load_module(e['entry'],'task_e_preflight_limits')
    finally:sys.path.pop(0)
    for bid in plan['batch_ids']:
        size=module.limits_for(len(expected[bid]['triples']),template['limits'])
        limits=plan['batch_limits'][bid]
        if size['logical_limit_bytes']!=limits['autobot_logical_bytes'] or size['reservation_bytes']!=limits['autobot_reservation_bytes']:
            raise Rejected('D/E operational capacity differs before first reserve: '+bid)


def authorize(plan, plan_sha, approval, approval_sha):
    if recovery.is_recovery(plan):
        return recovery.authorize(plan, plan_sha, approval, approval_sha)
    doc = load_bound({'path': str(approval), 'sha256': approval_sha})
    if (doc.get('approved') is not True or doc.get('plan_sha256') != plan_sha
            or doc.get('batch_ids') != plan['batch_ids'] or doc.get('mode') != plan['mode']
            or doc.get('endpoint') != plan['endpoint']
            or doc.get('scheduler_config_sha256') != plan['scheduler_config']['sha256']
            or doc.get('output_namespace') != plan['output_namespace']):
        raise Rejected('external approval is absent or not exactly bound')
    for field in ('wayformer', 'full_h5', 'training', 'retry', 'scheduler_restart', 'close_held'):
        if doc.get(field) is not False:
            raise Rejected('external approval has unsupported scope: ' + field)
    if plan.get('cohort_kind')=='LOCKED_COMPLETE_RECORDING_V039' and (plan['mode']!='ISOLATION_E2E' or doc.get('isolated_owned_runtime_residual_close') is not True):
        raise Rejected('explicit new owned isolated runtime close scope required')
    if any(type(doc.get(k)) is not int or doc[k]!=1 for k in ('cpu_processes','internal_threads','load_data_workers')):
        raise Rejected('approval resource limits differ')
    return doc


def status_rpc(plan):
    if plan['mode'] == 'SYNTHETIC_CLI':
        return load_bound(plan['synthetic_status'])
    endpoint = plan['endpoint']
    sock = socket.socket(socket.AF_UNIX if endpoint['kind'] == 'unix' else socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(int(plan['rpc_timeout_seconds']))
    try:
        sock.connect(endpoint['path'] if endpoint['kind'] == 'unix' else (endpoint['host'], endpoint['port']))
        sock.sendall(b'{"op":"status"}\n')
        with sock.makefile('rb') as f:
            response = json.loads(f.readline(8 << 20))
    finally:
        sock.close()
    if response.get('ok') is not True:
        raise Rejected('status RPC rejected: ' + str(response.get('error')))
    return response['result']


def server_preflight(plan, cfg, root):
    if plan['mode'] == 'SYNTHETIC_CLI':
        return {'status': 'SYNTHETIC_NO_SERVER_CHECK', 'real_resource_gate_verified': False}
    gpu = subprocess.run(['nvidia-smi'], stdin=subprocess.DEVNULL, capture_output=True, text=True,
                         timeout=30, check=True)
    identity = plan['scheduler_identity']
    from bound_io import proc_start
    observed = proc_start(identity['pid'])
    if observed['status'] != 'OBSERVED' or observed['start_ticks'] != identity['start_ticks']:
        raise Rejected('scheduler process identity changed')
    for file in identity['code_files']:
        read_bound(file)
    cmdline = (Path('/proc') / str(identity['pid']) / 'cmdline').read_bytes().split(b'\0')
    argv = [x.decode() for x in cmdline if x]
    if argv != identity['argv'] or str(read_bound(plan['scheduler_config'])) not in argv or 'serve' not in argv:
        raise Rejected('scheduler live command/config differs')
    paths = [cfg['ledger_path'], cfg['ledger_path'] + '-wal', cfg['ledger_path'] + '-shm']
    if plan['endpoint']['kind'] == 'unix':
        paths.append(plan['endpoint']['path'])
    openers = {}
    for name in paths:
        if not Path(name).exists():
            raise Rejected('required scheduler object missing: ' + name)
        proc = subprocess.run(['fuser', name], stdin=subprocess.DEVNULL, capture_output=True, text=True,
                              timeout=15, check=False)
        tokens = proc.stdout.split()
        if proc.returncode != 0 or not tokens or any(not x.isdigit() for x in tokens):
            raise Rejected('cannot verify scheduler object openers: ' + name)
        pids = sorted(set(map(int, tokens)))
        if pids != [identity['pid']]:
            raise Rejected('scheduler object has unexpected openers: ' + name)
        openers[name] = pids
    memory={}
    for line in Path('/proc/meminfo').read_text().splitlines():
        if line.startswith(('MemTotal:','MemAvailable:','SwapTotal:','SwapFree:')):
            k,v=line.split(':',1);memory[k]=v.strip()
    return {'status': 'PASS', 'scheduler_identity': identity, 'openers': openers,
            'shared_host_load_average':list(os.getloadavg()),'shared_host_memory':memory,
            'resource_policy':'one conversion/reader process, internal threads 1; no automatic scale-up',
            'nvidia_smi': {'stdout':gpu.stdout,'stderr':gpu.stderr,'exit_code':gpu.returncode,'gpu_used_by_D':False},
            'service_restarted': False, 'schema_migrated': False}


def quiescent(plan, cfg):
    status = status_rpc(plan)
    if plan['mode'] == 'SYNTHETIC_CLI':
        # Explicit synthetic fixture only; never substitutes for real-host proof.
        expected = plan['synthetic_old_held']
    elif plan.get('held_exception'):
        held = plan['held_exception']
        bridge = load_module(held['bridge'], 'task_d_c_held_bridge')
        validator = bridge.ExactHeldExceptionValidator.approved_d_v0_12(
            database=Path(cfg['ledger_path']), binding_path=read_bound(held['binding']),
            checker_module_path=read_bound(held['checker']))
        proof = validator.validate(require_baseline=False)
        if proof['other_unsettled_count'] != 0:
            raise Rejected('unsettled reservation outside exact exception')
        expected = load_bound(held['binding'])['reservation']
    else:
        if plan['mode']=='PRODUCTION':raise Rejected('production requires exact old HELD binding')
        if any(r['state'] in ('ACTIVE','HELD') for r in status['reservations']):
            raise Rejected('unexpected unsettled token in new isolated ledger')
        return status
    unsettled = [r for r in status['reservations'] if r['state'] in ('ACTIVE', 'HELD')]
    if len(unsettled) != 1 or any(unsettled[0].get(k) != v for k, v in expected.items() if k in unsettled[0]):
        raise Rejected('live status has new/changed unsettled reservation')
    for field in ('token', 'task_id', 'stage', 'component', 'output_root', 'state', 'actual_written_bytes', 'reserved_bytes'):
        if unsettled[0].get(field) != expected[field]:
            raise Rejected('old HELD exact field mismatch')
    return status


def committed_receipts(status, rows, expected_state='COMMITTED'):
    by_token = {r['token']: r for r in status['reservations']}
    if len({r['token'] for r in rows}) != len(rows):
        raise Rejected('duplicate submitted reservation token')
    for receipt in rows:
        row = by_token.get(receipt['token'])
        if row is None or row['state'] != expected_state:
            raise Rejected('artifact not actually committed in ledger')
        for key_name in ('task_id', 'output_root'):
            if row[key_name] != receipt[key_name]:
                raise Rejected('ledger/output/task binding differs')
        if row['actual_written_bytes'] != receipt['committed_bytes']:
            raise Rejected('ledger/receipt byte charge differs')


def validate_gate(result, expected, batch, checker_sha):
    if result.get('checker_sha256') != checker_sha:
        raise Rejected('actual checker code binding differs')
    gate = load_bound(result['checker_result'])
    if gate.get('batch_id') != batch['batch_id'] or gate.get('sample_sha256') != batch['sample']['sha256']:
        raise Rejected('gate sample/batch mismatch')
    if gate.get('a_sha256') != batch['a_targets']['sha256'] or gate.get('status') != 'PASS':
        raise Rejected('gate A/status mismatch')
    wanted = {tuple(t) for t in expected['triples']}
    rows = gate['identity_count_table']
    if len(rows) != len(wanted) or {tuple(r['identity']) for r in rows} != wanted:
        raise Rejected('complete training identity table differs from frozen A')
    if any(r['expected'] != 1 or r['actual'] != 1 for r in rows):
        raise Rejected('training identity multiplicity mismatch')
    if any(gate.get(k) != 0 for k in ('missing_count', 'unexpected_count', 'duplicate_identity_count', 'unmapped_count')):
        raise Rejected('gate identity differences nonzero')
    n_ego = sum(t[2] == 'ego' for t in wanted)
    if (gate.get('targets_expected') != len(wanted) or gate.get('targets_actual') != len(wanted)
            or gate.get('expected_ego_training_targets') != n_ego
            or gate.get('expected_ego_training_targets_present') != n_ego):
        raise Rejected('dynamic target/ego counts differ')
    scenes = gate['scene_sdc_evidence']
    if len(scenes) != len(expected['sample_ids']) or {tuple(r['identity']) for r in scenes} != set(expected['sample_ids']):
        raise Rejected('scene sdc identity set differs')
    for row in scenes:
        checks = row.get('checks', {})
        required = ('recording', 'canonical_sdc', 'track_present', 'track_type', 'object_id',
                    'nuplan_id', 'metadata_type', 'track_length', 'state_lengths')
        if row.get('pass') is not True or any(checks.get(k) is not True for k in required):
            raise Rejected('scene sdc track mapping incomplete/failed')
    return gate


def run(args):
    plan, source, by_batch, ar, expected, cfg = validate(args.plan, args.plan_sha256)
    if args.command == 'validate':
        return {'status': 'VALIDATED_NOT_EXECUTED', 'plan_sha256': args.plan_sha256,
                'batch_ids': plan['batch_ids'], 'production_approved': False}
    authorize(plan, args.plan_sha256, args.approval, args.approval_sha256)
    root = Path(plan['output_namespace']).resolve()
    if root.exists():
        raise Rejected('run namespace already exists; no automatic resume/retry')
    created_run=False
    completed = []
    forecast = Forecast(plan, source, by_batch, ar)
    try:
        preflight=server_preflight(plan,cfg,root)
        status = quiescent(plan, cfg)
        if plan['mode']=='PRODUCTION' and not recovery.is_recovery(plan):
            from completed_batch_proof import validate_completed
            validate_completed(plan, source, expected, status)
        initial_forecast=forecast.check(status)
        # No filesystem output or control-file reservation before all initial
        # read-only identity, exact HELD and resource/budget gates have passed.
        root.mkdir(parents=False)
        created_run=True
        if plan['mode']!='SYNTHETIC_CLI':
            from rpc_accounting import AccountedFiles
            semantics=load_module(plan['shared_reservation_function'],'task_d_control_accounting_sizing')
            configure_accounting(AccountedFiles(plan['endpoint'],root,args.plan_sha256,semantics))
        write_new(root/'SERVER_PREFLIGHT.json',preflight)
        write_new(root / 'initial_status.json', status)
        write_new(root / 'initial_forecast.json', initial_forecast)
        for batch in source['batches']:
            bid = batch['batch_id']
            if bid not in plan['batch_ids']:
                continue
            # Rehash exact top-level plan and this batch immediately before work.
            read_bound({'path': str(args.plan), 'sha256': args.plan_sha256})
            for name in ('sample', 'identities', 'a_targets'):
                read_bound(batch[name], plan.get('relocations'))
            work = root / bid
            work.mkdir()
            live = quiescent(plan, cfg)
            limit = plan['batch_limits'][bid]
            recovering_index = recovery.is_recovery(plan) and bid == recovery.BATCH6
            next_bytes = limit['index_maximum_reservation_bytes'] if recovering_index else limit['max_recording_reservation_bytes']
            admission={'state':'ADMITTED','next_batch_id':bid,'plan_sha256':args.plan_sha256,
                       'forecast':forecast.check(live,next_bytes)}
            if recovery.is_recovery(plan):
                admission['continuation_mode'] = recovery.TAG
            write_new(work / 'admission.json', admission)
            request = {'schema': 'task-d-dispatch-request-v1', 'plan_sha256': args.plan_sha256,
                       'plan': binding(args.plan), 'formal_plan': plan['formal_plan'], 'batch_id': bid,
                       'approval': {'path':str(args.approval),'sha256':args.approval_sha256},'admission':binding(work/'admission.json'),
                       'batch': batch, 'relocations': plan.get('relocations', {}),
                       'fixed_dispatch': source['fixed_dispatch'], 'a_list': source['a_list'],
                       'recording_order': list(dict.fromkeys(rid for rid, ts in by_batch[bid])),
                       'scheduler_config': plan['scheduler_config'], 'endpoint': plan['endpoint'],
                       'output_root': str(work / 'scenes'), 'work_root': str(work / 'conversion_work'),
                       'execution': plan['execution'], 'limits': limit, 'synthetic': plan['mode'] == 'SYNTHETIC_CLI'}
            if recovery.is_recovery(plan):
                request.update(continuation_mode=recovery.TAG,
                    operation='index_only' if recovering_index else 'original_conversion')
            if recovering_index:
                scene, scene_receipt = recovery.run_index(plan, request, work)
            else:
                scene, scene_receipt = invoke(plan['components']['dispatcher'], request, work, 'dispatch')
            if scene.get('hard_stop') is True:
                if plan['mode'] == 'PRODUCTION':
                    raise Rejected('mock boundary receipt forbidden in production')
                final = {'status': 'ISOLATED_DISPATCH_BOUNDARY_REACHED', 'actual_dispatch_invocations': 1,
                         'batch_id': bid, 'receipt': scene_receipt, 'production_submitted': False}
                write_new(root / 'FINAL.json', final)
                return final
            if scene.get('schema') != 'task-c-recording-dispatch-result-v1':
                raise Rejected('C result contract missing')
            if scene.get('synthetic', False) and plan['mode'] != 'SYNTHETIC_CLI':
                raise Rejected('synthetic conversion receipt forbidden')
            wanted_recordings = {rid for rid, ts in by_batch[bid]}
            if len(scene['recordings']) != len(wanted_recordings) or {r['recording_id'] for r in scene['recordings']} != wanted_recordings:
                raise Rejected('recording receipt coverage mismatch')
            for label in ('scene_manifest', 'batch_index', 'conversion_binding'):
                under(scene[label]['path'], work)
                read_bound(scene[label])
            manifest = load_bound(scene['scene_manifest'])
            if manifest['batch_id'] != bid:
                raise Rejected('manifest belongs to another batch')
            ids = [key(r) for r in manifest['scenes']]
            if len(ids) != len(set(ids)) or set(ids) != set(by_batch[bid]):
                raise Rejected('full scene identity closure failed')
            live = quiescent(plan, cfg)
            committed_receipts(live, scene['recordings'] + scene.get('index_reservations', []))
            runtime_rows=scene.get('runtime_reservations', [])
            if not recovering_index and (len(runtime_rows)!=len(scene['recordings']) or {r['recording_id'] for r in runtime_rows}!=wanted_recordings):
                raise Rejected('runtime terminal receipt coverage mismatch')
            committed_receipts(live,runtime_rows,'CLOSED_RESIDUAL')
            all_receipts=([] if recovering_index else scene['recordings'])+scene.get('index_reservations',[])+runtime_rows
            if recovering_index and runtime_rows:
                raise Rejected('recovery cannot create new recording runtime reservations')
            if len({r['token'] for r in all_receipts})!=len(all_receipts):
                raise Rejected('duplicated publication/runtime/index token')
            charged = sum(r['committed_bytes'] for r in all_receipts)
            if scene['total_committed_bytes'] != charged:
                raise Rejected('duplicate/missing committed charge')
            if recovering_index:
                forecast.completed.add(bid)  # original recordings already committed; only new index charged.
            else:
                forecast.record(bid, scene)
            if recovery.is_recovery(plan):
                recovery.validate_index(plan, request, scene, work)
            if plan.get('isolation_stop_after_index'):
                # Same real CLI/adapter/converter/commit path; no H5 authority.
                final={'status':'ISOLATED_REAL_CONVERSION_INDEX_COMPLETE','batch_id':bid,
                       'scene_receipt':scene_receipt,'index_validation_record':scene['index_validation_record'],
                       'recordings':len(scene['recordings']),'scenes':len(ids),'retry_count':0,
                       'autobot_gate':'NOT_RUN_SCOPE_CONVERSION_AND_INDEX_ONLY','production_submitted':False}
                write_new(root/'FINAL.json',final)
                return final
            write_new(work / 'post_conversion_forecast.json', forecast.check(live, limit['autobot_reservation_bytes'], 'autobot_h5'))
            ereq = {'schema': 'task-d-autobot-request-v1', 'plan_sha256': args.plan_sha256,
                    'plan': binding(args.plan), 'batch_id': bid, 'batch': batch,
                    'approval':{'path':str(args.approval),'sha256':args.approval_sha256},
                    'external_approval':{'path':str(args.approval),'sha256':args.approval_sha256},
                    'admission':binding(work/'admission.json'),
                    'relocations': plan.get('relocations', {}), 'read_config': source['read_configs']['autobot'],
                    'scene_manifest': scene['scene_manifest'], 'batch_index': scene['batch_index'],
                    'conversion_binding': scene['conversion_binding'], 'scheduler_config': plan['scheduler_config'],
                    'scenario_root':scene.get('scenario_root'),'artifact_root':scene.get('artifact_root'),
                    'dataset_mapping':scene.get('dataset_mapping'),
                    'endpoint': plan['endpoint'], 'output_root': str(work / 'autobot_sample'),
                    'cache_root': str(work / 'cache'), 'work_root': str(work / 'gate_work'),
                    'logical_limit_bytes': limit['autobot_logical_bytes'],
                    'reservation_bytes': limit['autobot_reservation_bytes'],
                    'shared_reservation_function': plan['shared_reservation_function'],
                    'execution': plan['execution'], 'checker': plan['corrected_checker'],
                    'synthetic': plan['mode'] == 'SYNTHETIC_CLI'}
            if recovery.is_recovery(plan):
                ereq.update(continuation_mode=recovery.TAG, operation='autobot_frozen_sample_gate')
                if bid == recovery.BATCH6:
                    ereq['batch6_source_registry'] = plan['recovery_contract']['batch6_source_registry']
                    if bid in plan.get('readonly_scene_reuse_by_batch', {}):
                        ereq['readonly_scene_reuse'] = plan['readonly_scene_reuse_by_batch'][bid]
                recovery.validate_e_request(plan, ereq)
            if plan['mode']=='SYNTHETIC_CLI':
                model, model_receipt = invoke(plan['components']['sample_writer'], ereq, work, 'autobot')
            else:
                from e_writer_adapter import run_writer
                model, model_receipt = run_writer(plan,ereq,work)
            if recovery.is_recovery(plan):
                recovery.validate_gate_binding(model, ereq)
            if model.get('schema') != 'task-e-autobot-result-v1':
                raise Rejected('E result contract missing')
            if model.get('synthetic', False) and plan['mode'] != 'SYNTHETIC_CLI':
                raise Rejected('synthetic writer receipt forbidden')
            read_bound(model['target_artifact'])
            under(model['target_artifact']['path'], work)
            under(model['checker_result']['path'], work)
            if plan['mode'] != 'SYNTHETIC_CLI' and model['target_artifact'].get('format') != 'native_h5':
                raise Rejected('non-native H5 passed as actual preprocessing')
            gate = validate_gate(model, expected[bid], batch, plan['corrected_checker']['sha256'])
            live = quiescent(plan, cfg)
            committed_receipts(live, [model['reservation']])
            forecast.finished_h5.add(bid)
            receipt = {'status': 'PASS', 'batch_id': bid, 'plan_sha256': args.plan_sha256,
                       'sample_sha256': batch['sample']['sha256'], 'scene_receipt': scene_receipt,
                       'autobot_receipt': model_receipt, 'index': scene['batch_index'],
                       'manifest': scene['scene_manifest'], 'training_execution_authorized': False,
                       'wayformer': 'DEFERRED', 'scope': 'AutoBot fixed stress sample only'}
            write_new(work / 'ACCEPTED_BATCH.json', receipt)
            completed.append(bid)
            write_new(work / 'completion_forecast.json', forecast.check(live))
        final = {'status': 'COMPLETE', 'completed_batch_ids': completed, 'plan_sha256': args.plan_sha256,
                 'retry_count': 0, 'wayformer_run': False, 'full_h5_run': False, 'training_run': False}
        write_new(root / 'FINAL.json', final)
        return final
    except Exception as exc:
        if created_run:
            write_new(root / 'FAILED.json', {'status': 'FAILED_NO_CONTINUATION', 'error': type(exc).__name__ + ': ' + str(exc),
                      'completed_batch_ids': completed, 'plan_sha256': args.plan_sha256, 'retry': False,
                      'new_reservation_cleanup_attempted': False, 'next_batch_dispatched': False})
        raise


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('command', choices=('validate', 'run'))
    p.add_argument('--plan', type=Path, required=True)
    p.add_argument('--plan-sha256', required=True)
    p.add_argument('--approval', type=Path)
    p.add_argument('--approval-sha256')
    args = p.parse_args()
    if args.command == 'run' and (args.approval is None or args.approval_sha256 is None):
        p.error('run requires separately hash-bound --approval and --approval-sha256')
    try:
        result = run(args)
    except Exception as exc:
        print(json.dumps({'status': 'REJECTED', 'error': type(exc).__name__ + ': ' + str(exc)}), file=sys.stderr)
        return 1
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

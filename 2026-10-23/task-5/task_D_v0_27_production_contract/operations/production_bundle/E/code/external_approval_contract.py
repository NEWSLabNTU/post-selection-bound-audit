"""Read-only D approval verification and deterministic E runtime derivation.

No approval creation, RPC, write, or synthetic bypass lives in this module.
authorize() is verbatim D v0.26, production_cli.py (AST parity tested).
The request is derivation evidence, NOT a second approval document.
"""
from __future__ import annotations

import json
from pathlib import Path

from frozen_sample_expectations import file_sha256

PROJECT = Path('/mnt/disk1/thsxw/unitraj_av2_v1')
EXECUTION = {'maximum_conversion_processes': 1, 'internal_threads': 1,
             'load_data_workers': 1, 'gpu': False, 'model': 'autobot'}


class Rejected(ValueError):
    pass


def realpath(path):
    path = Path(path)
    if not path.is_absolute():
        raise Rejected('absolute path required: ' + str(path))
    for item in (path, *path.parents):
        if item.is_symlink() or (hasattr(item, 'is_junction') and item.is_junction()):
            raise Rejected('linked path forbidden: ' + str(item))
    return path.resolve()


def read_bound(blob, relocations=None):
    path = realpath((relocations or {}).get(blob['sha256'], blob['path']))
    if not path.is_file() or file_sha256(path) != blob['sha256']:
        raise Rejected('missing/changed bound file: ' + str(path))
    return path


def load_bound(blob):
    return json.loads(read_bound(blob).read_text(encoding='utf-8'))


def authorize(plan, plan_sha, approval, approval_sha):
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
    if doc.get('cpu_processes') != 1 or doc.get('internal_threads') != 1 or doc.get('load_data_workers') != 1:
        raise Rejected('approval resource limits differ')
    return doc


def same(actual, expected, label):
    if actual != expected:
        raise Rejected('approved derivation differs: ' + label)


def under(path, root):
    path, root = realpath(path), realpath(root)
    if root not in path.parents:
        raise Rejected('path must be strictly inside namespace: ' + str(path))
    return path


def validate_production(runtime, batch, approval, approval_sha, entry):
    """Verify D's SAME external approval, then independently derive E runtime.

Called before writer session construction, reserve/authorize RPC, or mkdir.
All inputs are read-only. Native production has no fixture/test escape flag.
"""
    if approval is None or approval_sha is None:
        raise Rejected('PRODUCTION requires D external --approval and --approval-sha256')
    controller_binding = runtime['controller_plan']
    plan = load_bound(controller_binding)
    same(plan['schema'], 'task-d-executable-continuation-v1', 'D plan schema')
    same(plan['mode'], 'PRODUCTION', 'D plan mode')
    authorize(plan, controller_binding['sha256'], approval, approval_sha)
    if not plan['authorization'] or any(v is not False for v in plan['authorization'].values()):
        raise Rejected('D plan must not assert its own authorization')
    same(plan['execution'], EXECUTION, 'AutoBot-only execution')
    same(plan['gate_environment'], 'unitraj_cu128', 'gate environment')
    same(runtime['cohort_kind'], 'FORMAL_20', 'production cohort')
    bid = batch['batch_id']
    source = load_bound(plan['formal_plan'])
    ordered = [b['batch_id'] for b in source['batches']]
    same(ordered, ['train-s02-batch-%04d' % i for i in range(1, 21)], 'formal batch order')
    selected = plan['batch_ids']
    if not selected or selected != ordered[1:1+len(selected)] or bid not in selected:
        raise Rejected('batch outside approved contiguous continuation range')
    same(plan['already_completed_batch_ids'], ordered[:1], 'completed batch prefix')
    for component in plan['components'].values():
        if component.get('synthetic', False):
            raise Rejected('synthetic component forbidden in production')
    read_bound(plan['controller'])
    for item in plan['controller_support_files']:
        read_bound(item)

    native = plan['native_E']
    same(read_bound(native['entry']), realpath(entry), 'actual E entry')
    for name, digest in native['code_sha256'].items():
        if Path(name).name != name:
            raise Rejected('invalid deployed code filename')
        read_bound({'path': str(Path(entry).parent / name), 'sha256': digest})
    same(native['entry']['sha256'], native['code_sha256'][Path(entry).name], 'entry code hash')
    same(read_bound(plan['corrected_checker']), realpath(Path(entry).parent / 'corrected_target_gate.py'), 'checker path')
    same(plan['corrected_checker']['sha256'], native['code_sha256']['corrected_target_gate.py'], 'checker hash')
    read_bound(native['read_config'])
    same(native['read_config']['sha256'], source['read_configs']['autobot']['sha256'], 'frozen config hash')
    template = load_bound(native['template'])
    effective = {**template, **native.get('plan_overrides', {})}
    same(effective['mode'], 'PRODUCTION', 'template execution mode')
    same(native['artifact_root_field'], 'batch_artifact_root', 'artifact root field')

    request = load_bound(runtime['controller_request'])
    same(request['schema'], 'task-d-autobot-request-v1', 'D request schema')
    same(request['external_approval'], {'path': str(approval), 'sha256': approval_sha},
         'same D external approval file')
    same(request['plan'], controller_binding, 'request full D plan binding')
    same(request['plan_sha256'], controller_binding['sha256'], 'request full D plan hash')
    same(request['batch_id'], bid, 'request batch')
    same(request['synthetic'], False, 'request synthetic')
    same(request['execution'], EXECUTION, 'request execution')
    for key, expected in (('endpoint', plan['endpoint']), ('scheduler_config', plan['scheduler_config']),
                          ('checker', plan['corrected_checker']), ('read_config', source['read_configs']['autobot']),
                          ('shared_reservation_function', plan['shared_reservation_function']),
                          ('relocations', plan.get('relocations', {}))):
        same(request[key], expected, 'request ' + key)
    frozen = next(b for b in source['batches'] if b['batch_id'] == bid)
    same(request['batch'], frozen, 'frozen batch including sample/A/target bindings')
    expected_batch = dict(frozen)
    locations = plan.get('relocations', {})
    for key in ('sample', 'identities', 'a_targets'):
        blob = frozen[key]
        expected_batch[key] = {**blob, 'path': str(read_bound(blob, locations))}
    expected_batch['models'] = {m: {**v, 'path': str(read_bound(v, locations))}
                                for m, v in frozen['models'].items()}

    work = realpath(plan['output_namespace']) / bid
    for key, path in (('output_root', work / 'autobot_sample'), ('artifact_root', work / 'scenes'),
                      ('scenario_root', work / 'scenes' / 'index'), ('cache_root', work / 'cache'),
                      ('work_root', work / 'gate_work')):
        same(realpath(request[key]), realpath(path), 'request ' + key)
    # These hashes are generated by C after approval, but only inside the bound
    # batch artifact tree; native_inputs/checker still verify every identity.
    for key in ('scene_manifest', 'conversion_binding', 'dataset_mapping', 'batch_index'):
        under(read_bound(request[key]), work / 'scenes' / 'index')
    limits = plan['batch_limits'][bid]
    same(request['logical_limit_bytes'], limits['autobot_logical_bytes'], 'logical limit')
    same(request['reservation_bytes'], limits['autobot_reservation_bytes'], 'reservation capacity')
    expected_batch.update(model_window_frames=81, writer_output_root=request['output_root'],
        scene_manifest=request['scene_manifest'], conversion_binding=request['conversion_binding'],
        scenario_root=request['scenario_root'], dataset_mapping=request['dataset_mapping'],
        batch_artifact_root=request['artifact_root'], logical_limit_bytes=request['logical_limit_bytes'],
        reservation_bytes=request['reservation_bytes'])
    expected_runtime = {**effective, 'replace_before_run': False, 'python': native['python'],
        'isolation_root': plan.get('isolation_root'), 'ledger_config': plan['scheduler_config'],
        'read_config': native['read_config'], 'unitraj': native['unitraj'], 'code_sha256': native['code_sha256'],
        'formal_plan': plan['formal_plan'], 'batches': [expected_batch],
        'controller_plan': controller_binding, 'controller_request': runtime['controller_request']}
    same(runtime, expected_runtime, 'entire single-batch E runtime')
    return {'mode': 'PRODUCTION', 'contract': 'D_v0_26_external_approval',
            'controller_plan_sha256': controller_binding['sha256'],
            'controller_request_sha256': runtime['controller_request']['sha256'],
            'approval_sha256': approval_sha, 'approved_batch_ids': selected,
            'output_namespace': plan['output_namespace'], 'endpoint': plan['endpoint'],
            'scheduler_config_sha256': plan['scheduler_config']['sha256']}


def validate_boundary(runtime, batch, raw, approval_evidence):
    """Both modes stay inside project; isolation can never use production ledger."""
    output = realpath(batch['writer_output_root'])
    mode = runtime['mode']
    if mode == 'REAL_SNAPSHOT_ISOLATION':
        root = under(runtime['isolation_root'], PROJECT / 'isolation')
        if not root.is_dir():
            raise Rejected('isolation root must exist')
        under(output, root)
        under(raw['ledger_path'], root)
        under(raw['endpoint']['path'], root)
    elif mode == 'PRODUCTION':
        if approval_evidence.get('mode') != 'PRODUCTION':
            raise Rejected('production requires externally approved evidence')
        same(raw['endpoint'], approval_evidence['endpoint'], 'production ledger endpoint')
        root = under(approval_evidence['output_namespace'], PROJECT)
        same(output, root / batch['batch_id'] / 'autobot_sample', 'production output')
        for path in (root, realpath(raw['ledger_path']), realpath(raw['endpoint']['path'])):
            under(path, PROJECT)
            if path.is_relative_to(realpath(PROJECT / 'isolation')):
                raise Rejected('production cannot use isolation namespace/ledger/socket')
    else:
        raise Rejected('unsupported writer mode')
    if raw['endpoint']['kind'] != 'unix':
        raise Rejected('bound Unix ledger endpoint required')
    if output.exists() or not output.parent.is_dir():
        raise Rejected('output must be new with an existing parent')
    return output

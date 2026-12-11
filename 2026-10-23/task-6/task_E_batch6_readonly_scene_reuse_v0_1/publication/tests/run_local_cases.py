"""Local synthetic contract tests only. Never starts a writer, RPC or server.

Raw case files contain non-executable synthetic approvals (fake formal plan
hash). They are evidence, not approvals. Existing D/E sources are only read.
"""
import ast
import copy
import importlib.util
import io
import json
import sys
import traceback
import unittest
from pathlib import Path
from unittest.mock import patch

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
DELIVERY = Path('D:/Codex/NewsLab RTX5090/数据集/research_execution_2026-10-23')
ORIGINAL_E = DELIVERY / 'task_E/v0_13_external_approval'
D_ROOT = DELIVERY / 'task_D_v0_46_c1103_final_isolated_acceptance/package/D'
sys.path.insert(0, str(ROOT / 'code'))
import external_approval_contract as auth
import run_dynamic_autobot_sample as writer


def module_from(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


baseline = module_from(ORIGINAL_E / 'tests/test_external_approval.py', 'original_e13_tests')
baseline.ROOT = ROOT
dump, bind = baseline.dump, baseline.bind


class Fixture(baseline.ApprovalTests):
    def setUp(self, bid=auth.BATCH_IDS[5]):
        super().setUp()
        # The old fixture shares EXECUTION as a dict; fault injection must never
        # mutate the validator's exported constants or another test's inputs.
        self.plan = copy.deepcopy(self.plan)
        self.request = copy.deepcopy(self.request)
        self.template = copy.deepcopy(self.template)
        source = json.loads(Path(self.formal['path']).read_text())
        for b in source['batches']:
            blob = dump(self.root / (b['batch_id'] + '.json'),
                        {'SYNTHETIC_TEST_ONLY': True, 'expected_target_count': 42})
            for k in ('sample', 'identities', 'a_targets'):
                b[k] = blob
            b['models'] = {'autobot': blob}
        self.formal = dump(Path(self.formal['path']), source)
        self.bid, self.work = bid, self.root / 'run' / bid
        self.plan['formal_plan'] = self.formal
        self.plan['controller'] = bind(D_ROOT / 'production_cli.py')
        self.plan['components'] = {'sample_writer': {'synthetic': False, 'entry': bind(self.entry)}}
        self.plan['batch_ids'] = list(auth.RECOVERY_BATCH_IDS)
        self.plan['already_completed_batch_ids'] = list(auth.COMPLETED_BATCH_IDS)
        self.plan['continuation_mode'] = auth.RECOVERY_TAG
        self.template['continuation_mode'] = auth.RECOVERY_TAG
        self.plan['native_E']['template'] = dump(self.root / 'template.json', self.template)
        self.plan['batch_limits'] = {b: {'autobot_logical_bytes': 111214592,
                                      'autobot_reservation_bytes': 111280128} for b in auth.RECOVERY_BATCH_IDS}
        self.request.update(batch_id=bid, batch=source['batches'][auth.BATCH_IDS.index(bid)],
            output_root=str(self.work / 'autobot_sample'), artifact_root=str(self.work / 'scenes'),
            scenario_root=str(self.work / 'scenes/index'), cache_root=str(self.work / 'cache'),
            work_root=str(self.work / 'gate_work'), continuation_mode=auth.RECOVERY_TAG,
            operation='autobot_frozen_sample_gate')
        for key in ('scene_manifest', 'conversion_binding', 'dataset_mapping', 'batch_index'):
            self.request[key] = dump(self.work / 'scenes/index' / (key + '.json'),
                                     {'SYNTHETIC_TEST_ONLY': True, 'batch_id': bid})
        self.plan['recovery_contract'] = {
            'schema': auth.RECOVERY_SCHEMA, 'start_batch_id': auth.BATCH_IDS[5],
            'batch_actions': copy.deepcopy(auth.RECOVERY_ACTIONS),
            'general_resume': False, 'automatic_failed_resume': False, 'reconvert_completed_batches': False,
            'completed_batch_evidence': {b: dump(self.root / ('proof-' + b + '.json'),
                {'SYNTHETIC_TEST_ONLY': True, 'batch_id': b}) for b in auth.COMPLETED_BATCH_IDS},
            'batch6_source_registry': dump(self.root / 'synthetic_source_registry.json',
                {'SYNTHETIC_TEST_ONLY': True, 'production_authorized': False}),
            'source_213_risk': {'accepted': True, 'scene_count': 213,
                'evidence': dump(self.root / 'synthetic_risk.json', {'SYNTHETIC_TEST_ONLY': True})},
            'old_held_exact_exception': {'token': auth.OLD_HELD_TOKEN, 'state': 'HELD',
                'reserved_bytes': 1073741824, 'actual_written_bytes': 0,
                'binding': bind(DELIVERY / 'task_D_v0_12_held_preserving_gate_recovery/config/HELD_EXCEPTION_BINDING.json'),
                'close_or_release': False, 'broaden': False},
            'code_config_scope': copy.deepcopy(auth.recovery_code_config_scope(self.plan))}
        self.request['batch6_source_registry'] = self.plan['recovery_contract']['batch6_source_registry']
        self.refresh()

    def refresh(self):
        # Synthetic fixture generation only. No real pending/approval is touched.
        baseline.ApprovalTests.rebind(self)
        self.approval_doc.update(continuation_mode=auth.RECOVERY_TAG, gate_environment='unitraj_cu128',
            recovery_contract=copy.deepcopy(self.plan.get('recovery_contract')),
            general_resume=False, automatic_failed_resume=False, reconvert_completed_batches=False)
        self.approval = dump(self.root / 'SYNTHETIC_ONLY_APPROVAL.json', self.approval_doc)
        self.request['external_approval'] = self.approval
        self.request['approval'] = self.approval
        self.request['admission'] = dump(self.work / 'admission.json', {'state': 'ADMITTED',
            'next_batch_id': self.bid, 'plan_sha256': self.plan_binding['sha256'],
            'continuation_mode': auth.RECOVERY_TAG, 'SYNTHETIC_TEST_ONLY': True})
        self.request['batch_index'] = dump(Path(self.request['batch_index']['path']),
            {'batch_id': self.bid, 'plan_sha256': self.plan_binding['sha256'], 'SYNTHETIC_TEST_ONLY': True})
        self.persist_request()

    def persist_request(self):
        # Deliberately distinct from D.prepare_writer's e_writer.request.json.
        request_binding = dump(self.work / 'synthetic_auth_request.json', self.request)
        batch = copy.deepcopy(self.request['batch'])
        batch.update(model_window_frames=81, writer_output_root=self.request['output_root'],
            scene_manifest=self.request['scene_manifest'], conversion_binding=self.request['conversion_binding'],
            scenario_root=self.request['scenario_root'], dataset_mapping=self.request['dataset_mapping'],
            batch_artifact_root=self.request['artifact_root'], logical_limit_bytes=self.request['logical_limit_bytes'],
            reservation_bytes=self.request['reservation_bytes'])
        self.batch = batch
        self.runtime['batches'] = [batch]
        self.runtime['controller_request'] = request_binding

    def write_approval(self):
        self.approval = dump(Path(self.approval['path']), self.approval_doc)
        self.request['approval'] = self.request['external_approval'] = self.approval
        self.persist_request()


RAW = []
ORDINARY_RAW = []


def snapshot(f):
    files = []
    for p in sorted(f.root.rglob('*.json')):
        files.append({**bind(p), 'content': json.loads(p.read_text(encoding='utf-8'))})
    return {'runtime': copy.deepcopy(f.runtime), 'batch': copy.deepcopy(f.batch),
            'approval_argument': copy.deepcopy(f.approval), 'entry_argument': str(f.entry),
            'fixture_files': files,
            'external_files': 'Code/config are hash-bound in the package; frozen HELD evidence remains read-only at its recorded source path.'}


def case(name, mutate=None, accept=False, bid=None, action=None):
    f = Fixture('test_bound_approval_positive_and_not_production_usable')
    f.setUp(bid or auth.BATCH_IDS[5])
    record = {'name': name, 'synthetic_only': True, 'expected': 'ACCEPT' if accept else 'REJECT'}
    try:
        if mutate:
            mutate(f)
        record['input'] = snapshot(f)
        try:
            value = action(f) if action else f.check()
            record['actual'] = 'ACCEPT'
            record['output'] = value
        except Exception as exc:
            record.update(actual='REJECT', error_type=type(exc).__name__, error=str(exc),
                          traceback=traceback.format_exc())
        record['matched_expectation'] = record['actual'] == record['expected']
        RAW.append(record)
        print(json.dumps({k: record[k] for k in ('name', 'expected', 'actual', 'matched_expectation')}
                         | {'error': record.get('error')}, ensure_ascii=True))
    finally:
        f.doCleanups()


def plan_change(path, value=None, delete=False):
    def mutate(f):
        row = f.plan
        for key in path[:-1]:
            row = row[key]
        if delete:
            del row[path[-1]]
        else:
            row[path[-1]] = copy.deepcopy(value)
        f.refresh()
    return mutate


def approval_change(key, value):
    def mutate(f):
        f.approval_doc[key] = value
        f.write_approval()
    return mutate


def request_change(key, value):
    def mutate(f):
        f.request[key] = value
        f.persist_request()
    return mutate


def stale_receipt(key, field, value):
    def mutate(f):
        p = Path(f.request[key]['path'])
        doc = json.loads(p.read_text())
        doc[field] = value
        f.request[key] = dump(p, doc)
        f.persist_request()
    return mutate


def caller_checks(f):
    sys.path.insert(0, str(D_ROOT))
    d = module_from(D_ROOT / 'e_writer_adapter.py', 'actual_D046_adapter_local_test')
    # Baseline fixture created this name while constructing its legacy request;
    # only this freshly-owned synthetic file is removed before append-only D call.
    created_by_fixture = f.work / 'e_writer.request.json'
    if created_by_fixture.exists():
        created_by_fixture.unlink()
    calls = []
    def trace(frame, event, value):
        if frame.f_code is auth.validate_production.__code__ and event in ('call', 'return'):
            calls.append({'event': event, 'code_file': frame.f_code.co_filename,
                          'return_value': value if event == 'return' else None})
    sys.setprofile(trace)
    try:
        # Only path boundary root is remapped to a TemporaryDirectory. Approval,
        # hashing, runtime derivation and actual D.prepare_writer execute intact.
        with patch.object(auth, 'PROJECT', f.root):
            runtime, limits, entry, loaded_writer, proof = d.prepare_writer(f.plan, f.request, f.work)
        if loaded_writer.validate_production is not auth.validate_production:
            raise AssertionError('D loaded a different shared validation function')
        if writer.validate_production is not auth.validate_production:
            raise AssertionError('E loaded a different shared validation function')
        try:
            writer.execute(runtime, runtime['batches'][0], 'SYNTHETIC_NOT_A_TOKEN', 'SYNTHETIC_RUNTIME_HASH',
                           f.approval['path'], f.approval['sha256'])
            raise AssertionError('synthetic formal plan unexpectedly reached writer')
        except ValueError as exc:
            if str(exc) != 'unregistered D formal plan version':
                raise
            writer_stop = str(exc)
    finally:
        sys.setprofile(None)
    accepted = [c for c in calls if c['event'] == 'return' and isinstance(c['return_value'], dict)]
    if len(accepted) != 2 or accepted[0]['return_value'] != accepted[1]['return_value']:
        raise AssertionError('two actual callers did not receive same shared approval proof')
    return {'actual_D_prepare_writer': 'RETURNED_AFTER_LOCAL_SHARED_APPROVAL_AND_BOUNDARY',
            'actual_E_execute': 'SHARED_APPROVAL_ACCEPTED_THEN_EXPECTED_SYNTHETIC_FORMAL_REJECTION',
            'writer_stop_error_original': writer_stop, 'same_function_identity': True,
            'trace': calls, 'test_only_project_path_remap': str(f.root),
            'ledger_RPCS': 0, 'writer_started': False,
            'D_full_controller_CLI': 'STATIC_ONLY_NOT_RUN', 'real_glue': 'NOT_TESTED'}


def main():
    # Reuse all 15 ordinary-v0.13 tests without rewriting the fixture or checker.
    stream = io.StringIO()
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(baseline.ApprovalTests)
    ordinary_check = baseline.ApprovalTests.check
    def record_ordinary(f):
        record = {'test': f.id(), 'input': snapshot(f)}
        try:
            value = ordinary_check(f)
            record.update(actual='ACCEPT', output=value)
            return value
        except Exception as exc:
            record.update(actual='REJECT', error_type=type(exc).__name__, error=str(exc), traceback=traceback.format_exc())
            raise
        finally:
            ORDINARY_RAW.append(record)
    with patch.object(baseline.ApprovalTests, 'check', record_ordinary):
        ordinary = unittest.TextTestRunner(stream=stream, verbosity=2).run(suite)
    print(stream.getvalue())
    case('complete_recovery_batch6_gate', accept=True)
    case('complete_recovery_batch7_gate', accept=True, bid=auth.BATCH_IDS[6])
    case('complete_recovery_batch20_gate', accept=True, bid=auth.BATCH_IDS[19])
    case('missing_approval', action=lambda f: auth.validate_production(f.runtime, f.batch, None, None, f.entry))
    for key, value in (('approved', False), ('continuation_mode', 'unknown'), ('mode', 'ISOLATION_E2E'),
                       ('plan_sha256', '0'*64), ('gate_environment', 'other_env'),
                       ('scheduler_config_sha256', '0'*64), ('general_resume', True),
                       ('wayformer', True), ('full_h5', True), ('training', True), ('retry', True)):
        case('approval_' + key, approval_change(key, value))
    for name, path, value in (
        ('wrong_plan_tag', ['continuation_mode'], 'unknown'),
        ('wrong_schema', ['recovery_contract', 'schema'], 'wrong'),
        ('wrong_start', ['recovery_contract', 'start_batch_id'], auth.BATCH_IDS[6]),
        ('wrong_completed', ['already_completed_batch_ids'], auth.BATCH_IDS[:4]),
        ('wrong_range', ['batch_ids'], auth.BATCH_IDS[6:]),
        ('wrong_model', ['execution', 'model'], 'wayformer'),
        ('wrong_code_hash', ['native_E', 'code_sha256', 'run_dynamic_autobot_sample.py'], '0'*64),
        ('wrong_config_hash', ['scheduler_config', 'sha256'], '0'*64),
        ('wrong_source_hash', ['recovery_contract', 'batch6_source_registry', 'sha256'], '0'*64),
        ('risk_213_false', ['recovery_contract', 'source_213_risk', 'accepted'], False),
        ('risk_wrong_count', ['recovery_contract', 'source_213_risk', 'scene_count'], 212),
        ('wrong_old_held_token', ['recovery_contract', 'old_held_exact_exception', 'token'], 'other'),
        ('broaden_old_held', ['recovery_contract', 'old_held_exact_exception', 'broaden'], True),
        ('wrong_held_hash', ['recovery_contract', 'old_held_exact_exception', 'binding', 'sha256'], '0'*64),
        ('reconvert_batch6', ['recovery_contract', 'batch_actions', auth.BATCH_IDS[5]], ['original_conversion']),
        ('general_resume', ['recovery_contract', 'general_resume'], True)):
        case(name, plan_change(path, value))
    for name, path in (
        ('missing_plan_tag', ['continuation_mode']), ('missing_recovery_contract', ['recovery_contract']),
        ('missing_source_binding', ['recovery_contract', 'batch6_source_registry']),
        ('missing_completed_proof', ['recovery_contract', 'completed_batch_evidence', auth.BATCH_IDS[3]]),
        ('missing_code_scope', ['recovery_contract', 'code_config_scope'])):
        case(name, plan_change(path, delete=True))
    case('wrong_batch_completed', lambda f: f.batch.update(batch_id=auth.BATCH_IDS[4]))
    case('wrong_batch_after20', lambda f: f.batch.update(batch_id='train-s02-batch-0021'))
    case('wrong_gate_operation', request_change('operation', 'original_conversion'))
    case('wrong_request_tag', request_change('continuation_mode', 'unknown'))
    case('wrong_request_source', request_change('batch6_source_registry', {'path': '/wrong', 'sha256': '0'*64}))
    case('wrong_runtime_tag', lambda f: f.runtime.update(continuation_mode='unknown'))
    case('missing_runtime_tag', lambda f: f.runtime.pop('continuation_mode'))
    def changed_hash_with_matching_scope(f, kind):
        if kind == 'code':
            f.plan['native_E']['code_sha256']['run_dynamic_autobot_sample.py'] = '0'*64
        else:
            f.plan['scheduler_config']['sha256'] = '0'*64
        f.plan['recovery_contract']['code_config_scope'] = copy.deepcopy(auth.recovery_code_config_scope(f.plan))
        f.refresh()
    case('wrong_code_file_hash_with_scope_aligned', lambda f: changed_hash_with_matching_scope(f, 'code'))
    case('wrong_config_file_hash_with_scope_aligned', lambda f: changed_hash_with_matching_scope(f, 'config'))
    case('old_admission', stale_receipt('admission', 'plan_sha256', '0'*64))
    case('old_index_receipt', stale_receipt('batch_index', 'plan_sha256', '0'*64))
    case('wrong_index_batch', stale_receipt('batch_index', 'batch_id', auth.BATCH_IDS[4]))
    def strip_all(f):
        del f.plan['continuation_mode']
        del f.plan['recovery_contract']
        f.refresh()
        del f.approval_doc['continuation_mode']
        del f.approval_doc['recovery_contract']
        f.write_approval()
    case('all_profile_tags_omitted_cannot_resume', strip_all)
    case('two_actual_callers_share_validator_batch6', accept=True, action=caller_checks)
    case('two_actual_callers_share_validator_batch7', accept=True, bid=auth.BATCH_IDS[6], action=caller_checks)
    unchanged = {p.name: bind(p)['sha256'] == bind(ORIGINAL_E / 'code' / p.name)['sha256']
                 for p in (ROOT / 'code').glob('*.py')
                 if p.name not in ('external_approval_contract.py', 'run_dynamic_autobot_sample.py')}
    if auth.EXECUTION != {'maximum_conversion_processes': 1, 'internal_threads': 1,
                          'load_data_workers': 1, 'gpu': False, 'model': 'autobot'}:
        raise AssertionError('test mutated a validator constant')
    summary = {'schema': 'LOCAL_SYNTHETIC_RECOVERY_CONTRACT_TEST_RESULTS_v1',
        'production_authorized': False, 'real_glue_test': 'NOT_RUN',
        'ordinary_tests': ordinary.testsRun, 'ordinary_failures': len(ordinary.failures),
        'ordinary_errors': len(ordinary.errors), 'ordinary_stdout': stream.getvalue(),
        'recovery_cases': len(RAW), 'mismatches': [r['name'] for r in RAW if not r['matched_expectation']],
        'five_existing_E_files_unchanged': unchanged, 'ordinary_raw_calls': ORDINARY_RAW, 'cases': RAW,
        'regression_of': 'task_E_batch6_recovery_approval_v0_1; no readonly source field in these fixtures'}
    out = ROOT / 'outputs' / 'RAW_CASES_AND_RESULTS_FINAL.json'
    if out.exists():
        raise RuntimeError('result already exists; keep prior raw results')
    out.write_text(json.dumps(summary, ensure_ascii=True, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({k: v for k, v in summary.items() if k not in ('cases', 'ordinary_stdout', 'ordinary_raw_calls')}, indent=2))
    return 0 if ordinary.wasSuccessful() and not summary['mismatches'] and all(unchanged.values()) else 1


if __name__ == '__main__':
    raise SystemExit(main())

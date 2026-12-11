"""Stdlib-only authorization tests. No ledger, H5, GPU, server or native imports.

True approvals exist ONLY inside TemporaryDirectory fixtures. Their formal plan
has a synthetic hash rejected by the deployed validate_cohort; no fixture is a
usable production approval. Tests never call the successful writer path.
"""
import ast
import copy
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'code'))
import external_approval_contract as auth
import run_dynamic_autobot_sample as writer


def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, sort_keys=True), encoding='utf-8')
    return {'path': str(path), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}


def bind(path):
    return {'path': str(path), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}


class ApprovalTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='e13_synthetic_auth_')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.bid = 'train-s02-batch-0002'
        self.entry = ROOT / 'code' / 'run_dynamic_autobot_sample.py'
        hashes = {p.name: bind(p)['sha256'] for p in (ROOT / 'code').glob('*.py')}
        config = bind(ROOT / 'config' / 'autobot_read_config.json')
        source = {'read_configs': {'autobot': config}, 'batches': []}
        for i in range(1, 21):
            bid = 'train-s02-batch-%04d' % i
            blob = dump(self.root / (bid + '.json'), {'synthetic_only': True, 'i': i})
            source['batches'].append({'batch_id': bid, 'sample': blob, 'identities': blob,
                                     'a_targets': blob, 'models': {'autobot': blob}})
        self.formal = dump(self.root / 'synthetic_formal.json', source)
        self.template = {'mode': 'PRODUCTION', 'cohort_kind': 'FORMAL_20', 'replace_before_run': True,
            'authorization': {'production': False, 'continuation': False, 'wayformer': False,
                              'full_h5': False, 'training': False},
            'limits': {'h5_bytes_per_target_limit': 1048576, 'h5_fixed_limit_bytes': 65536,
                       'auxiliary_limit_bytes': 67108864, 'batch_logical_hard_limit_bytes': 2147483648},
            'checker_timeout_seconds': 600}
        template_bind = dump(self.root / 'template.json', self.template)
        self.raw = {'endpoint': {'kind': 'unix', 'path': str(self.root / 'production.sock')},
                    'ledger_path': str(self.root / 'production.json'),
                    'allocation_quantum_bytes': 4096, 'per_artifact_allocation_margin_bytes': 65536}
        scheduler = dump(self.root / 'scheduler.json', self.raw)
        self.plan = {'schema': 'task-d-executable-continuation-v1', 'mode': 'PRODUCTION',
            'authorization': {'production': False}, 'execution': auth.EXECUTION,
            'gate_environment': 'unitraj_cu128', 'formal_plan': self.formal,
            'batch_ids': [self.bid], 'already_completed_batch_ids': ['train-s02-batch-0001'],
            'components': {'sample_writer': {'synthetic': False}},
            'controller': bind(self.entry), 'controller_support_files': [],
            'scheduler_config': scheduler, 'endpoint': self.raw['endpoint'],
            'output_namespace': str(self.root / 'run'), 'relocations': {},
            'corrected_checker': bind(ROOT / 'code' / 'corrected_target_gate.py'),
            'shared_reservation_function': bind(ROOT / 'code' / 'reservation_semantics_v1.py'),
            'native_E': {'entry': bind(self.entry), 'code_sha256': hashes, 'template': template_bind,
                'plan_overrides': {}, 'read_config': config, 'artifact_root_field': 'batch_artifact_root',
                'python': '/synthetic/unitraj_cu128/bin/python', 'unitraj': {'synthetic_only': True}},
            'batch_limits': {self.bid: {'autobot_logical_bytes': 111214592, 'autobot_reservation_bytes': 111280128}}}
        self.work = self.root / 'run' / self.bid
        index = self.work / 'scenes' / 'index'
        self.request = {'schema': 'task-d-autobot-request-v1', 'batch_id': self.bid,
            'batch': source['batches'][1], 'synthetic': False, 'execution': auth.EXECUTION,
            'read_config': config, 'relocations': {}, 'endpoint': self.raw['endpoint'],
            'scheduler_config': scheduler, 'checker': self.plan['corrected_checker'],
            'shared_reservation_function': self.plan['shared_reservation_function'],
            'output_root': str(self.work / 'autobot_sample'), 'artifact_root': str(self.work / 'scenes'),
            'scenario_root': str(index), 'cache_root': str(self.work / 'cache'), 'work_root': str(self.work / 'gate_work'),
            'logical_limit_bytes': 111214592, 'reservation_bytes': 111280128}
        for field in ('scene_manifest', 'conversion_binding', 'dataset_mapping', 'batch_index'):
            self.request[field] = dump(index / (field + '.json'), {'synthetic_only': field})
        self.rebind()

    def rebind(self):
        self.plan_binding = dump(self.root / 'D_plan.json', self.plan)
        self.request.update(plan=self.plan_binding, plan_sha256=self.plan_binding['sha256'])
        self.request_binding = dump(self.work / 'e_writer.request.json', self.request)
        native = self.plan['native_E']
        self.batch = copy.deepcopy(self.request['batch'])
        self.batch.update(model_window_frames=81, writer_output_root=self.request['output_root'],
            scene_manifest=self.request['scene_manifest'], conversion_binding=self.request['conversion_binding'],
            scenario_root=self.request['scenario_root'], dataset_mapping=self.request['dataset_mapping'],
            batch_artifact_root=self.request['artifact_root'], logical_limit_bytes=self.request['logical_limit_bytes'],
            reservation_bytes=self.request['reservation_bytes'])
        self.runtime = {**self.template, **native['plan_overrides'], 'replace_before_run': False,
            'python': native['python'], 'isolation_root': self.plan.get('isolation_root'),
            'ledger_config': self.plan['scheduler_config'], 'read_config': native['read_config'],
            'unitraj': native['unitraj'], 'code_sha256': native['code_sha256'], 'formal_plan': self.formal,
            'batches': [self.batch], 'controller_plan': self.plan_binding, 'controller_request': self.request_binding}
        self.approval_doc = {'approved': True, 'plan_sha256': self.plan_binding['sha256'],
            'batch_ids': self.plan['batch_ids'], 'mode': self.plan['mode'], 'endpoint': self.plan['endpoint'],
            'scheduler_config_sha256': self.plan['scheduler_config']['sha256'],
            'output_namespace': self.plan['output_namespace'], 'wayformer': False, 'full_h5': False,
            'training': False, 'retry': False, 'scheduler_restart': False, 'close_held': False,
            'cpu_processes': 1, 'internal_threads': 1, 'load_data_workers': 1}
        self.approval = dump(self.root / 'SYNTHETIC_ONLY_APPROVAL.json', self.approval_doc)
        self.request['external_approval'] = self.approval
        self.request_binding = dump(self.work / 'e_writer.request.json', self.request)
        self.runtime['controller_request'] = self.request_binding

    def check(self):
        return auth.validate_production(self.runtime, self.batch, self.approval['path'],
                                        self.approval['sha256'], self.entry)

    def test_bound_approval_positive_and_not_production_usable(self):
        evidence = self.check()
        self.assertEqual(evidence['approved_batch_ids'], [self.bid])
        self.assertNotEqual(self.formal['sha256'], writer.FORMAL_PLAN_SHA)
        with self.assertRaisesRegex(ValueError, 'unregistered D formal plan'):
            writer.validate_cohort(self.runtime, self.batch)
        with patch.object(auth, 'PROJECT', self.root):
            self.assertEqual(auth.validate_boundary(self.runtime, self.batch, self.raw, evidence),
                             self.work / 'autobot_sample')

    def test_missing_approval(self):
        with self.assertRaisesRegex(auth.Rejected, 'requires D external'):
            auth.validate_production(self.runtime, self.batch, None, None, self.entry)

    def test_approval_negative_matrix(self):
        changes = {'approved': False, 'plan_sha256': '0'*64, 'batch_ids': ['train-s02-batch-0003'],
            'mode': 'ISOLATION_E2E', 'endpoint': {'kind': 'unix', 'path': '/wrong.sock'},
            'scheduler_config_sha256': '0'*64, 'output_namespace': '/wrong',
            'wayformer': True, 'full_h5': True, 'training': True, 'retry': True,
            'scheduler_restart': True, 'close_held': True, 'cpu_processes': 2,
            'internal_threads': 2, 'load_data_workers': 2}
        for field, value in changes.items():
            with self.subTest(field=field):
                doc = {**self.approval_doc, field: value}
                self.approval = dump(self.root / 'SYNTHETIC_ONLY_APPROVAL.json', doc)
                with self.assertRaises(auth.Rejected):
                    self.check()

    def test_wrong_approval_file_hash(self):
        self.approval['sha256'] = '0'*64
        with self.assertRaisesRegex(auth.Rejected, 'changed bound file'):
            self.check()

    def test_full_plan_tamper_after_approval(self):
        self.plan['native_E']['python'] = '/different/python'
        dump(Path(self.plan_binding['path']), self.plan)
        with self.assertRaisesRegex(auth.Rejected, 'changed bound file'):
            self.check()

    def test_out_of_scope_batch(self):
        self.batch['batch_id'] = 'train-s02-batch-0003'
        with self.assertRaisesRegex(auth.Rejected, 'outside approved'):
            self.check()

    def test_bad_batch_range(self):
        self.plan['batch_ids'] = ['train-s02-batch-0003', self.bid]
        self.rebind()
        with self.assertRaisesRegex(auth.Rejected, 'outside approved'):
            self.check()

    def test_runtime_negative_matrix(self):
        fields = {'limits': {}, 'checker_timeout_seconds': 999, 'unitraj': {},
                  'read_config': {}, 'code_sha256': {}, 'ledger_config': {}, 'python': '/wrong',
                  'cohort_kind': 'REGISTERED_TINY', 'authorization': {'production': True}}
        for field, value in fields.items():
            with self.subTest(field=field):
                original = self.runtime[field]
                self.runtime[field] = value
                with self.assertRaises(auth.Rejected):
                    self.check()
                self.runtime[field] = original

    def test_request_negative_matrix(self):
        fields = {'batch': {}, 'read_config': {}, 'checker': {}, 'endpoint': {}, 'external_approval': {},
                  'output_root': str(self.root / 'elsewhere'), 'artifact_root': str(self.root / 'elsewhere'),
                  'scenario_root': str(self.root / 'elsewhere'), 'logical_limit_bytes': 1,
                  'reservation_bytes': 1, 'synthetic': True, 'execution': {}, 'relocations': {}}
        for field, value in fields.items():
            if self.request[field] == value:
                continue
            with self.subTest(field=field):
                old = self.request[field]
                self.request[field] = value
                self.runtime['controller_request'] = dump(Path(self.request_binding['path']), self.request)
                with self.assertRaises(auth.Rejected):
                    self.check()
                self.request[field] = old

    def test_scene_binding_outside_artifact_root(self):
        self.request['scene_manifest'] = dump(self.root / 'outside.json', {})
        self.runtime['controller_request'] = dump(Path(self.request_binding['path']), self.request)
        with self.assertRaisesRegex(auth.Rejected, 'strictly inside'):
            self.check()

    def test_production_rejects_isolation_plan(self):
        self.plan['mode'] = 'ISOLATION_E2E'
        self.rebind()
        with self.assertRaisesRegex(auth.Rejected, 'D plan mode'):
            self.check()

    def test_autobot_only_and_no_self_approval(self):
        for key, value in [('execution', {**auth.EXECUTION, 'model': 'wayformer'}),
                           ('authorization', {'production': True})]:
            with self.subTest(field=key):
                old = self.plan[key]
                self.plan[key] = value
                self.rebind()
                with self.assertRaises(auth.Rejected):
                    self.check()
                self.plan[key] = old

    def test_isolation_boundary_and_cross_mode_negative(self):
        root = self.root / 'isolation' / 'tiny'
        (root / 'run').mkdir(parents=True)
        rt = {'mode': 'REAL_SNAPSHOT_ISOLATION', 'isolation_root': str(root)}
        batch = {'writer_output_root': str(root / 'run' / 'h5')}
        raw = {'ledger_path': str(root / 'ledger.json'), 'endpoint': {'kind': 'unix', 'path': str(root / 's.sock')}}
        with patch.object(auth, 'PROJECT', self.root):
            self.assertEqual(auth.validate_boundary(rt, batch, raw, {}), Path(batch['writer_output_root']))
            for field in ('ledger_path', 'endpoint'):
                bad = copy.deepcopy(raw)
                bad[field] = self.raw[field]
                with self.assertRaises(auth.Rejected):
                    auth.validate_boundary(rt, batch, bad, {})
            evidence = self.check()
            for field in ('ledger_path', 'endpoint'):
                bad = copy.deepcopy(self.raw)
                bad[field] = raw[field]
                with self.assertRaises(auth.Rejected):
                    auth.validate_boundary(self.runtime, self.batch, bad, evidence)
            Path(batch['writer_output_root']).mkdir()
            with self.assertRaisesRegex(auth.Rejected, 'must be new'):
                auth.validate_boundary(rt, batch, raw, {})

    def test_cli_required_rejections_exit2_no_writer_or_ledger(self):
        for case in ('missing', 'false', 'wrong_approval_hash', 'wrong_plan_hash', 'out_of_range'):
            with self.subTest(case=case):
                rt = copy.deepcopy(self.runtime)
                doc = copy.deepcopy(self.approval_doc)
                bid = self.bid
                if case == 'false':
                    doc['approved'] = False
                if case == 'wrong_plan_hash':
                    doc['plan_sha256'] = '0'*64
                if case == 'out_of_range':
                    bid = 'train-s02-batch-0003'
                    rt['batches'][0]['batch_id'] = bid
                approval = dump(self.root / 'SYNTHETIC_ONLY_APPROVAL.json', doc)
                runtime = dump(self.root / 'e_runtime.json', rt)
                args = [sys.executable, '-B', str(self.entry), '--plan', runtime['path'],
                    '--plan-sha256', runtime['sha256'], '--batch-id', bid,
                    '--reservation-token', 'SYNTHETIC_NON_TOKEN']
                if case != 'missing':
                    args += ['--approval', approval['path'], '--approval-sha256',
                             '0'*64 if case == 'wrong_approval_hash' else approval['sha256']]
                run = subprocess.run(args, capture_output=True, text=True)
                self.assertEqual(run.returncode, 2, run.stderr)
                result = json.loads(run.stdout)
                self.assertFalse(result['writer_started'])
                self.assertEqual(result['reservation_action'], 'D_MUST_HOLD_EXISTING_TOKEN_NO_AUTOCLOSE')
                self.assertFalse(Path(self.request['output_root']).exists())
                self.assertFalse(Path(self.raw['ledger_path']).exists())

    def test_isolation_cannot_consume_production_approval(self):
        rt = {**self.runtime, 'mode': 'REAL_SNAPSHOT_ISOLATION'}
        with self.assertRaisesRegex(ValueError, 'does not consume production approval'):
            writer.execute(rt, self.batch, 'NOT_A_TOKEN', '0'*64,
                           self.approval['path'], self.approval['sha256'])


class SourceParityTests(unittest.TestCase):
    @staticmethod
    def node(path, name):
        tree = ast.parse(path.read_text(encoding='utf-8-sig'))
        return next(n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef)) and n.name == name)

    def test_d_authorize_ast_verbatim(self):
        path = ROOT / 'upstream' / 'D_v0_26_production_cli.py'
        self.assertEqual(bind(path)['sha256'], '9a7fbc178fb796b1ffb7f37ec2927896208cbbc31480a552a74c02fff0dd1876')
        self.assertEqual(ast.dump(self.node(path, 'authorize')),
                         ast.dump(self.node(ROOT / 'code' / 'external_approval_contract.py', 'authorize')))

    def test_templates_bound_but_not_authorized(self):
        template = json.loads((ROOT / 'config' / 'runtime_production.template.json').read_text())
        actual = {p.name: bind(p)['sha256'] for p in (ROOT / 'code').glob('*.py')}
        self.assertEqual(template['code_sha256'], actual)
        self.assertEqual(len(actual), 7)
        self.assertEqual(writer.CHECKER_SHA, actual['corrected_target_gate.py'])
        self.assertTrue(template['replace_before_run'])
        self.assertTrue(all(v is False for v in template['authorization'].values()))
        approval = json.loads((ROOT / 'config' / 'D_EXTERNAL_APPROVAL.template.json').read_text())
        self.assertIs(approval['approved'], False)
        self.assertEqual(approval['batch_ids'], [])

    def test_native_and_checker_evaluate_unchanged(self):
        previous = ROOT.parent / 'v0_12_tiny_artifact_binding' / 'code'
        for name in ('limits_for', 'expectations', 'no_link_realpath', 'artifact_path', 'artifact_bound',
                     'native_inputs', 'Quota', 'BoundedFile', 'native_write', 'validate_gate', 'validate_cohort'):
            with self.subTest(name=name):
                self.assertEqual(ast.dump(self.node(previous / 'run_dynamic_autobot_sample.py', name)),
                                 ast.dump(self.node(ROOT / 'code' / 'run_dynamic_autobot_sample.py', name)))
        self.assertEqual(ast.dump(self.node(previous / 'corrected_target_gate.py', 'evaluate')),
                         ast.dump(self.node(ROOT / 'code' / 'corrected_target_gate.py', 'evaluate')))
        for name in ('ledger_client.py', 'native_h5_ledger_adapter.py', 'reservation_semantics_v1.py',
                     'frozen_sample_expectations.py'):
            self.assertEqual((previous / name).read_bytes(), (ROOT / 'code' / name).read_bytes())


if __name__ == '__main__':
    unittest.main(verbosity=2)

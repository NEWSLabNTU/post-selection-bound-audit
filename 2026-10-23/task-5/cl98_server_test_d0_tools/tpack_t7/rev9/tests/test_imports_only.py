"""CL v0.98 A1: the minimal configuration path of --mode segment --stop-after imports, against the same launcher and the same import checks."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

import fixture_factory as ff
import entry_config as ec
import entry_determinism as ed
import entry_launcher as launcher
import train_entry

T1_ENV = {'PYTHONHASHSEED': '20261006', 'CUDA_VISIBLE_DEVICES': ''}


def template():
    with open(os.path.join(ff.DELIVERY, 'RUN_CONFIG_TEMPLATE_v2.json'), encoding='utf-8') as handle:
        return json.load(handle)


class Base(unittest.TestCase):
    """A real file tree and a real process, the stand-ins as the runtime.  Every other template field stays pending."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl98')
        self.base = os.path.realpath(self.tmp.name)
        self.purelib = os.path.join(self.base, 'purelib')
        os.makedirs(self.purelib)
        self.pth = {}
        for name in ec.ACCEPTED_PTH:
            with open(os.path.join(self.purelib, name), 'w', encoding='utf-8') as handle:
                handle.write('# synthetic %s\n' % name)
            self.pth[name] = ff.sha_file(os.path.join(self.purelib, name))
        with open(os.path.join(self.purelib, 'bound.py'), 'w', encoding='utf-8') as handle:
            handle.write('# a synthetic bound import file\n')
        self.code = {}
        for name in sorted(os.listdir(ff.ROOT)):
            if name.endswith('.py'):
                self.code[name] = ff.sha_file(os.path.join(ff.ROOT, name))
        self.fx = ff.Fixture(os.path.join(self.base, 'fx'))
        self.root = self.fx.synthetic_values()['unitraj_root']
        self.sources = self.fx.synthetic_values()['bound_source_sha256']

    def tearDown(self):
        self.tmp.cleanup()

    def doc(self, **over):
        doc = template()
        doc['status'] = 'T1'
        values = {'run_phase': 'server_test', 'accelerator': 'cpu', 'approved_environment_exceptions': [], 'interpreter_path': sys.executable,
                  'site_pth_bindings': {'purelib': self.purelib, 'files': self.pth}, 'entry_code_sha256': self.code,
                  'bound_import_sha256': {'bound.py': ff.sha_file(os.path.join(self.purelib, 'bound.py'))}, 'required_process_env': dict(T1_ENV),
                  'unitraj_root': self.root, 'bound_source_sha256': self.sources}
        values.update(over)
        for name, value in values.items():
            doc['fields'][name]['value'] = value
        return doc

    def write(self, doc, name='t1.json'):
        path = os.path.join(self.base, name)
        with open(path, 'w', encoding='utf-8', newline='\n') as handle:
            json.dump(doc, handle, ensure_ascii=False, sort_keys=True)
        return path, ff.sha_file(path)

    def launch(self, doc, *extra, env=None, source=None):
        path, sha = self.write(doc)
        clean = {k: v for k, v in os.environ.items() if k not in ('CL94_LAUNCH_RECORD', 'CUDA_VISIBLE_DEVICES', 'PYTHONHASHSEED')}
        clean.update(env or {})
        clean['PYTHONIOENCODING'] = 'utf-8'
        done = subprocess.run([sys.executable, '-B', '-I', '-S', os.path.join(source or ff.ROOT, 'entry_launcher.py'), '--mode', 'segment', '--config', path, '--config-sha256', sha] + list(extra),
                              capture_output=True, encoding='utf-8', errors='replace', env=clean, timeout=300)
        rows = [x for x in done.stdout.splitlines() if x.startswith('{')]
        return done.returncode, (json.loads(rows[-1]) if rows else done.stdout + done.stderr)


class ResolveTests(Base):
    def test_only_the_named_fields_are_read(self):
        values = ec.resolve_imports_only(self.doc())
        self.assertEqual(set(values), set(ec.IMPORTS_ONLY_FIELDS))

    def test_template_really_leaves_training_fields_pending(self):
        fields = self.doc()['fields']
        for name in ('budget_reservation_bytes', 'output_dir', 'write_domain', 'run_identity', 'ledger_endpoint', 'test_application', 'train_roots', 'segment', 'seed', 'devices'):
            self.assertEqual(fields[name]['value'], ec.PENDING, name)

    def test_full_path_refuses_the_same_config(self):
        with self.assertRaises(ec.ConfigRefused) as caught:
            ec.resolve(self.doc(), 'segment')
        text = ' | '.join(caught.exception.problems)
        for name in ('budget_reservation_bytes', 'output_dir', 'ledger_endpoint'):
            self.assertIn(name, text)

    def test_each_used_field_is_required_and_validated(self):
        for name in ec.IMPORTS_ONLY_FIELDS:
            doc = self.doc()
            del doc['fields'][name]
            with self.assertRaises(ec.ConfigRefused, msg=name):
                ec.resolve_imports_only(doc)
            doc = self.doc()
            doc['fields'][name]['value'] = ec.PENDING
            with self.assertRaises(ec.ConfigRefused, msg=name):
                ec.resolve_imports_only(doc)

    def test_bad_values_refused(self):
        for over in ({'run_phase': 'other'}, {'accelerator': 'tpu'}, {'approved_environment_exceptions': 'all'}, {'approved_environment_exceptions': [{'kind': 'version_conflict'}]},
                     {'site_pth_bindings': {'purelib': self.purelib, 'files': {}}}, {'entry_code_sha256': {}}, {'bound_import_sha256': {'a': 'short'}}, {'required_process_env': {'A': 1}},
                     {'unitraj_root': ''}, {'bound_source_sha256': {}}):
            with self.assertRaises(ec.ConfigRefused, msg=over):
                ec.resolve_imports_only(self.doc(**over))

    def test_formal_phase_refused(self):
        with self.assertRaises(ec.FormalRefused):
            ec.resolve_imports_only(self.doc(run_phase='formal'))

    def test_gpu_refused_on_this_path(self):
        with self.assertRaises(ec.ConfigRefused) as caught:
            ec.resolve_imports_only(self.doc(accelerator='gpu'))
        self.assertIn('only takes accelerator cpu', caught.exception.problems[0])

    def test_validation_keys_and_unknown_fields_still_refused(self):
        doc = self.doc()
        doc['fields']['val_data_path'] = {'value': 'x'}
        with self.assertRaises(ec.ConfigRefused) as caught:
            ec.resolve_imports_only(doc)
        text = ' | '.join(caught.exception.problems)
        self.assertIn('validation input key refused', text)
        self.assertIn('unknown fields', text)

    def test_synthetic_values_refused(self):
        doc = self.doc()
        doc['synthetic_fixture'] = True
        doc['synthetic_test_values'] = {}
        with self.assertRaises(ec.ConfigRefused):
            ec.resolve_imports_only(doc)

    def test_wrong_schema_refused(self):
        doc = self.doc()
        doc['schema'] = 'other'
        with self.assertRaises(ec.ConfigRefused):
            ec.resolve_imports_only(doc)


class FlowTests(Base):
    def test_t1_runs_with_training_fields_missing(self):
        """The counterexample of the prompt: T1 without training fields runs as usual and reaches the import report."""
        doc = self.doc()
        for name in list(doc['fields']):
            if name not in ec.IMPORTS_ONLY_FIELDS:
                del doc['fields'][name]
        code, out = self.launch(doc, '--stop-after', 'imports')
        self.assertIn(code, (0, train_entry.EXIT_ENV_STOP), out)
        self.assertIn('import_report', out)
        self.assertIn('torch', out['import_report']['modules'])
        self.assertEqual(out['launch_record']['interpreter_args'], ['-B'])
        self.assertIn('side effects', out['notice'])
        self.assertEqual(out['import_report']['runtime_api']['device_api'], 'not read: accelerator is not gpu')
        self.assertNotIn('cudnn.version', out['import_report']['runtime_api'])
        self.assertNotIn('cuda.is_available', out['import_report']['runtime_api'])

    def test_t2_and_t3_missing_training_fields_still_refused(self):
        for stop in ('trainer', 'data'):
            code, out = self.launch(self.doc(), '--stop-after', stop)
            self.assertEqual(code, train_entry.EXIT_CONFIG, out)
            self.assertIn('budget_reservation_bytes', ' '.join(out['refused']))

    def test_no_stop_point_missing_training_fields_still_refused(self):
        code, out = self.launch(self.doc())
        self.assertEqual(code, train_entry.EXIT_CONFIG, out)
        self.assertIn('budget_reservation_bytes', ' '.join(out['refused']))

    def test_t1_integrity_bound_source_refused(self):
        rel = sorted(self.sources)[0]
        code, out = self.launch(self.doc(bound_source_sha256=dict(self.sources, **{rel: '0' * 64})), '--stop-after', 'imports')
        self.assertEqual(code, train_entry.EXIT_CONFIG, out)
        self.assertIn('bound source', out['refused'])

    def test_t1_integrity_bound_import_refused(self):
        code, out = self.launch(self.doc(bound_import_sha256={'bound.py': '0' * 64}), '--stop-after', 'imports')
        self.assertEqual(code, train_entry.EXIT_CONFIG, out)
        self.assertIn('imported files differ from the T0 binding', out['refused'])

    def test_t1_launcher_code_sha_refused(self):
        code, out = self.launch(self.doc(entry_code_sha256=dict(self.code, **{'train_entry.py': '0' * 64})), '--stop-after', 'imports')
        self.assertEqual(code, launcher.EXIT_LAUNCH, out)
        self.assertIn('entry code', out['refused'])

    def test_t1_pth_sha_refused(self):
        name = ec.ACCEPTED_PTH[0]
        code, out = self.launch(self.doc(site_pth_bindings={'purelib': self.purelib, 'files': dict(self.pth, **{name: '0' * 64})}), '--stop-after', 'imports')
        self.assertEqual(code, launcher.EXIT_LAUNCH, out)

    def test_t1_fifth_pth_refused(self):
        with open(os.path.join(self.purelib, 'extra.pth'), 'w', encoding='utf-8') as handle:
            handle.write('# x\n')
        code, out = self.launch(self.doc(), '--stop-after', 'imports')
        self.assertEqual(code, launcher.EXIT_LAUNCH, out)

    def test_t1_config_sha_refused(self):
        path, _sha = self.write(self.doc())
        done = subprocess.run([sys.executable, '-B', '-I', '-S', os.path.join(ff.ROOT, 'entry_launcher.py'), '--mode', 'segment', '--config', path, '--config-sha256', '0' * 64, '--stop-after', 'imports'],
                              capture_output=True, text=True, timeout=120)
        self.assertEqual(done.returncode, launcher.EXIT_LAUNCH, done.stdout)

    def test_t1_without_the_launcher_refused(self):
        path, sha = self.write(self.doc())
        clean = {k: v for k, v in os.environ.items() if k != 'CL94_LAUNCH_RECORD'}
        clean.update(T1_ENV)
        done = subprocess.run([sys.executable, '-B', os.path.join(ff.ROOT, 'train_entry.py'), '--mode', 'segment', '--config', path, '--config-sha256', sha, '--stop-after', 'imports'],
                              capture_output=True, text=True, env=clean, timeout=300)
        self.assertEqual(done.returncode, train_entry.EXIT_LAUNCH, done.stdout)
        self.assertIn('launcher did not run', done.stdout)

    def test_t1_empty_table_still_stops_with_nine(self):
        """The stand-ins sit outside this purelib and have no metadata, so the approval table has something to refuse."""
        code, out = self.launch(self.doc(), '--stop-after', 'imports')
        self.assertEqual(code, train_entry.EXIT_ENV_STOP, out)
        self.assertIs(out['not_continuable'], True)
        self.assertTrue(out['environment']['unmatched'])

    def test_t1_refuses_a_gpu_config_before_any_heavy_import(self):
        code, out = self.launch(self.doc(accelerator='gpu'), '--stop-after', 'imports')
        self.assertEqual(code, train_entry.EXIT_CONFIG, out)

    def test_t1_writes_nothing_in_its_config_or_root(self):
        before = sorted(os.listdir(self.base))
        self.launch(self.doc(), '--stop-after', 'imports')
        self.assertEqual(sorted(x for x in os.listdir(self.base) if x != 't1.json'), sorted(x for x in before if x != 't1.json'))


class LedgerUntouchedTests(Base):
    """In process: the ledger interface is poisoned.  T1 must never reach it, and T2 must."""

    def run_main(self, doc, *extra):
        path, sha = self.write(doc)
        startup = {'executable': sys.executable, 'launch_record_raw': 'unused'}
        with mock.patch.object(train_entry, 'STARTUP', startup), \
                mock.patch.object(train_entry.entry_env, 'check_startup', return_value={'state': 'test'}), \
                mock.patch.object(train_entry.entry_determinism, 'check_required_env'), \
                mock.patch.object(train_entry.entry_budget, 'backend_for', side_effect=AssertionError('backend built')) as backend, \
                mock.patch.object(train_entry, 'run_inner', return_value={'status': 'stopped_after_imports'}) as inner, \
                mock.patch('sys.stdout'):
            code = train_entry.main(['--mode', 'segment', '--config', path, '--config-sha256', sha] + list(extra))
        return code, backend, inner

    def test_t1_builds_no_backend_and_passes_none(self):
        code, backend, inner = self.run_main(self.doc(), '--stop-after', 'imports')
        self.assertEqual(code, 0)
        backend.assert_not_called()
        self.assertIsNone(inner.call_args[0][4])

    def test_test_mode_keeps_the_full_path(self):
        args = train_entry.parse_args(['--mode', 'test', '--test-submode', 'segment', '--config', 'x', '--config-sha256', 'y', '--stop-after', 'imports'])
        self.assertFalse(args.mode == 'segment' and args.stop_after == 'imports')

    def test_no_socket_or_rpc_in_a_real_t1(self):
        """The runtime through to the import report, with sockets and the ledger client refusing."""
        doc = self.doc()
        path, sha = self.write(doc)
        startup = dict(train_entry.STARTUP, launch_record_raw='x', heavy_modules_at_first_line=[])
        env = ff.STANDINS
        added = env not in sys.path  # an earlier test in this process may have put it there; a second entry is itself refused as several search paths
        if added:
            sys.path.insert(0, env)
        try:
            with mock.patch.object(train_entry, 'STARTUP', startup), \
                    mock.patch.object(train_entry.entry_env, 'check_startup', return_value={'state': 'test'}), \
                    mock.patch.object(train_entry.entry_determinism, 'check_required_env'), \
                    mock.patch.object(train_entry.entry_budget, 'backend_for', side_effect=AssertionError('backend built')), \
                    mock.patch('socket.socket', side_effect=AssertionError('socket opened')), \
                    mock.patch('sys.stdout'):
                code = train_entry.main(['--mode', 'segment', '--config', path, '--config-sha256', sha, '--stop-after', 'imports'])
        finally:
            if added:
                sys.path.remove(env)
        self.assertIn(code, (0, train_entry.EXIT_ENV_STOP))


class WhitelistTests(Base):
    """18:26 point 2 and the check asked for at dispatch: PYTHONHASHSEED=20261006 and CUDA_VISIBLE_DEVICES set to the empty string."""

    def test_both_names_are_on_the_entry_whitelist(self):
        self.assertIn('PYTHONHASHSEED', ed.ENV_WHITELIST)
        self.assertIn('CUDA_VISIBLE_DEVICES', ed.ENV_WHITELIST)

    def test_config_validator_takes_the_empty_string(self):
        self.assertIs(ec.FIELDS['required_process_env'][4](dict(T1_ENV)), None)

    def test_launcher_sets_both_when_unset(self):
        child, record = launcher.apply_env(dict(T1_ENV), {'PATH': 'x'})
        self.assertEqual(child['CUDA_VISIBLE_DEVICES'], '')
        self.assertEqual(child['PYTHONHASHSEED'], '20261006')
        self.assertEqual(record['CUDA_VISIBLE_DEVICES'], {'value': '', 'action': 'set'})

    def test_launcher_verifies_both_when_already_equal(self):
        _child, record = launcher.apply_env(dict(T1_ENV), dict(T1_ENV))
        self.assertEqual(record['CUDA_VISIBLE_DEVICES']['action'], 'verified')
        self.assertEqual(record['PYTHONHASHSEED']['action'], 'verified')

    def test_launcher_refuses_another_value_of_either(self):
        for name, other in (('CUDA_VISIBLE_DEVICES', '0'), ('PYTHONHASHSEED', '0')):
            with self.assertRaises(launcher.LaunchRefused):
                launcher.apply_env(dict(T1_ENV), {name: other})

    def test_empty_string_is_not_treated_as_unset_by_the_compare(self):
        ed.check_required_env({'CUDA_VISIBLE_DEVICES': ''}, {'CUDA_VISIBLE_DEVICES': ''})
        with self.assertRaises(ed.DeterminismRefused):
            ed.check_required_env({'CUDA_VISIBLE_DEVICES': ''}, {})
        self.assertEqual(ed.snapshot_env({'CUDA_VISIBLE_DEVICES': ''})['CUDA_VISIBLE_DEVICES'], {'state': 'set', 'value': ''})

    def test_real_process_sees_both_values(self):
        code, out = self.launch(self.doc(), '--stop-after', 'imports')
        self.assertIn(code, (0, train_entry.EXIT_ENV_STOP), out)
        env = out['startup']['env']
        self.assertEqual(env['CUDA_VISIBLE_DEVICES'], {'state': 'set', 'value': ''})
        self.assertEqual(env['PYTHONHASHSEED'], {'state': 'set', 'value': '20261006'})
        self.assertEqual(out['launch_record']['required_process_env']['CUDA_VISIBLE_DEVICES'], {'value': '', 'action': 'set'})
        self.assertEqual(out['launch_record']['required_process_env']['PYTHONHASHSEED'], {'value': '20261006', 'action': 'set'})

    def test_real_process_refuses_a_visible_gpu_already_set(self):
        code, out = self.launch(self.doc(), '--stop-after', 'imports', env={'CUDA_VISIBLE_DEVICES': '0'})
        self.assertEqual(code, launcher.EXIT_LAUNCH, out)
        self.assertIn('CUDA_VISIBLE_DEVICES', out['refused'])

    def test_hash_seed_really_takes_effect_in_the_child(self):
        """Launcher runs -I; the child under normal site must really hash with the seed."""
        code = 'import sys; print(sys.flags.hash_randomization, hash("cl98"))'
        env = {k: v for k, v in os.environ.items() if k != 'PYTHONHASHSEED'}
        env['PYTHONHASHSEED'] = '20261006'
        first = subprocess.run([sys.executable, '-B', '-c', code], capture_output=True, text=True, env=env, timeout=60).stdout
        second = subprocess.run([sys.executable, '-B', '-c', code], capture_output=True, text=True, env=env, timeout=60).stdout
        self.assertEqual(first, second)
        self.assertTrue(first.strip())


if __name__ == '__main__':
    unittest.main()

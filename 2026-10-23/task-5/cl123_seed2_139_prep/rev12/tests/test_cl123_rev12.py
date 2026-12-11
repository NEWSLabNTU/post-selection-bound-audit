"""CL123 rev12: the tests PROMPT_CL123 W9 asks for, and nothing more (the rev10 suite and the CL117 rev11 tests are the rest).
cpu_numerics_env: null behaves as rev11; a map that agrees passes; the environment differing, an unknown key, the capability differing
(torch mocked) and the field missing are each refused.  The launcher half: a map is written into the child environment; null leaves the
child exactly as rev11's launcher builds it.  Run from this directory as the rev10 suite is; CL123_REV11 may name rev11's directory."""
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import types
import unittest
from unittest import mock

import fixture_factory as ff
import entry_config as ec
import entry_determinism as ed
import entry_launcher as launcher
import train_entry
from test_flow_standin import run

HERE = os.path.dirname(os.path.abspath(__file__))
KEYS = ec.CPU_NUMERICS_KEYS
CAP_TO_ENV = {v: k for k, v in ec.CPU_CAPABILITY_EXPECTED.items()}


def rev11_dir():
    candidates = [os.environ.get('CL123_REV11'), os.path.join(os.path.dirname(ff.DELIVERY), 'rev11'),
                  os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(ff.DELIVERY))), 'cl117_port_entry', 'rev11')]
    for path in candidates:
        if path and os.path.isfile(os.path.join(path, 'tests', 'fixture_factory.py')) and os.path.isfile(os.path.join(path, 'src', 'entry_launcher.py')):
            return path
    raise AssertionError('rev11 directory not found; set CL123_REV11')


def clean_environ(**extra):
    """The test process's environment without the two CPU numerics names, plus `extra`."""
    env = {k: v for k, v in os.environ.items() if k not in KEYS}
    env.update(extra)
    return env


def driver(tests_dir, work, value, **env):
    out = subprocess.run([sys.executable, '-B', '-W', 'ignore', os.path.join(HERE, 'cl123_rev12_driver.py'), tests_dir, work, value],
                         capture_output=True, text=True, encoding='utf-8', env=clean_environ(PYTHONIOENCODING='utf-8', **env))
    rows = [x for x in out.stdout.splitlines() if x.startswith('{')]
    if not rows:
        raise AssertionError('driver failed: %s %s' % (out.stdout[-2000:], out.stderr[-3000:]))
    return json.loads(rows[-1])


class Tripwire(dict):
    """An environment that fails the test if anything reads it."""

    def _touched(self, *a, **k):
        raise AssertionError('the environment was read')

    __getitem__ = get = __contains__ = keys = items = __iter__ = __len__ = _touched


def fake_torch(capability):
    return types.SimpleNamespace(backends=types.SimpleNamespace(cpu=types.SimpleNamespace(get_cpu_capability=lambda: capability)))


class NullMatchesRev11Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(prefix='cl123n')
        cls.rev11 = driver(os.path.join(rev11_dir(), 'tests'), os.path.join(cls.tmp.name, 'a'), 'absent')
        cls.null = driver(HERE, os.path.join(cls.tmp.name, 'b'), 'null')

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_cpu_numerics_null_matches_rev11(self):
        self.assertEqual(self.rev11['exit'], 0, self.rev11)
        self.assertEqual(self.null['exit'], 0, self.null)
        for key in ('manifest_hex', 'shuffle_calls', 'step_rows', 'exposure', 'event_kinds', 'np_random_seed_calls', 'record_keys', 'import_report_keys', 'env_whitelist'):
            self.assertEqual(self.null[key], self.rev11[key], key)
        self.assertIsNone(self.null['cpu_numerics_record'])  # nothing recorded: the run record is rev11's but for the values
        self.assertEqual(sorted(set(self.null['values_keys']) - set(self.rev11['values_keys'])), ['cpu_numerics_env'])
        self.assertEqual(set(self.rev11['values_keys']) - set(self.null['values_keys']), set())

    def test_cpu_numerics_null_reads_no_environment(self):
        self.assertIsNone(ed.check_cpu_numerics_env(None, KEYS, environ=Tripwire()))
        self.assertIsNone(ed.check_cpu_capability(None, None, ec.CPU_CAPABILITY_EXPECTED))
        child = Tripwire()
        self.assertIsNone(launcher.apply_cpu_numerics(None, Tripwire(), child))
        self.assertIsNone(train_entry.check_cpu_numerics_after_import(types.SimpleNamespace(torch=None), {'cpu_numerics_env': None}))

    def test_cpu_numerics_null_launcher_child_equals_rev11(self):
        spec = importlib.util.spec_from_file_location('rev11_entry_launcher', os.path.join(rev11_dir(), 'src', 'entry_launcher.py'))
        rev11_launcher = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(rev11_launcher)
        with tempfile.TemporaryDirectory(prefix='cl123l') as tmp:
            fx = ff.Fixture(os.path.join(tmp, 'fx'))
            path, sha = fx.write_config(overrides={'cpu_numerics_env': None})
            argv = ['--mode', 'test', '--test-submode', 'train', '--config', path, '--config-sha256', sha]
            environ = {'ATEN_CPU_CAPABILITY': 'avx2', 'PATH': 'x'}  # null touches neither name: it passes through as in rev11
            child12, env12, rec12 = launcher.build(argv, environ, ff.ROOT)
            with mock.patch.object(rev11_launcher, 'check_code', lambda entry_dir, bound: None):  # rev11's launcher checks rev11's code
                child11, env11, rec11 = rev11_launcher.build(argv, environ, ff.ROOT)
        strip = lambda rec: {k: v for k, v in rec.items() if k != 'launcher_sha256'}
        self.assertEqual(child12, child11)
        self.assertEqual(strip(rec12), strip(rec11))
        self.assertEqual({k: v for k, v in env12.items() if k != launcher.RECORD_VARIABLE}, {k: v for k, v in env11.items() if k != launcher.RECORD_VARIABLE})
        self.assertNotIn('cpu_numerics_env', rec12)


class ObjectTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl123o')
        self.fx = ff.Fixture(os.path.join(self.tmp.name, 'fx'))

    def tearDown(self):
        self.tmp.cleanup()

    def run_with(self, spec, **env):
        path, sha = self.fx.write_config(overrides={'cpu_numerics_env': spec})
        with mock.patch.dict(os.environ, clean_environ(), clear=True):
            return run(path, sha, env=env)

    def test_cpu_numerics_object_consistent_passes(self):
        import torch
        actual = torch.backends.cpu.get_cpu_capability()
        if actual not in CAP_TO_ENV:
            self.skipTest('this process dispatches to %s, which has no ATEN_CPU_CAPABILITY name here' % actual)
        spec = {'ATEN_CPU_CAPABILITY': CAP_TO_ENV[actual], 'MKL_CBWR': 'COMPATIBLE'}
        code, payload = self.run_with(spec, ATEN_CPU_CAPABILITY=spec['ATEN_CPU_CAPABILITY'], MKL_CBWR='COMPATIBLE', CL89_STANDIN_STOP_AFTER_EPOCHS='2')
        self.assertEqual(code, 0, payload)
        with open(os.path.join(payload['run_dir'], 'run_record.json'), encoding='utf-8') as handle:
            record = json.load(handle)['import_report']['cpu_numerics_env']
        self.assertEqual(record['declared'], spec)
        self.assertEqual(record['cpu_capability'], actual)
        self.assertEqual(record['expected_cpu_capability'], actual)
        self.assertEqual(record['environ'], {'ATEN_CPU_CAPABILITY': {'state': 'set', 'value': spec['ATEN_CPU_CAPABILITY']}, 'MKL_CBWR': {'state': 'set', 'value': 'COMPATIBLE'}})

    def test_cpu_numerics_forced_default_in_a_fresh_process(self):
        """A real dispatch change: torch imported under ATEN_CPU_CAPABILITY=default in its own process.  torch 2.11 (the servers) reports
        DEFAULT and the run passes; an older torch that reports another name for it (2.8.0+cpu here reports 'NO AVX') is refused, since
        the expected name is the one PROMPT_CL123 W9 fixes (default -> DEFAULT)."""
        with tempfile.TemporaryDirectory(prefix='cl123d') as tmp:
            out = driver(HERE, tmp, json.dumps({'ATEN_CPU_CAPABILITY': 'default'}), ATEN_CPU_CAPABILITY='default')
        if out['process_cpu_capability'] == 'DEFAULT':
            self.assertEqual(out['exit'], 0, out)
            self.assertEqual(out['cpu_numerics_record']['cpu_capability'], 'DEFAULT')
            self.assertEqual(out['cpu_numerics_record']['environ']['MKL_CBWR'], {'state': 'unset'})
        else:
            self.assertEqual(out['exit'], 2, out)
            self.assertIn('cpu capability is %s, ATEN_CPU_CAPABILITY=default asks for DEFAULT' % out['process_cpu_capability'], out['payload']['refused'])
            self.assertFalse(out['output_exists'])

    def test_cpu_numerics_env_mismatch_refused(self):
        for spec, env, text in (({'MKL_CBWR': 'COMPATIBLE'}, {}, 'MKL_CBWR is None'),
                                ({'MKL_CBWR': 'COMPATIBLE'}, {'MKL_CBWR': 'AUTO'}, "MKL_CBWR is 'AUTO'"),
                                ({'MKL_CBWR': 'COMPATIBLE'}, {'MKL_CBWR': 'COMPATIBLE', 'ATEN_CPU_CAPABILITY': 'avx2'}, 'ATEN_CPU_CAPABILITY is set'),
                                ({}, {'ATEN_CPU_CAPABILITY': 'avx2'}, 'does not list it')):
            code, payload = self.run_with(spec, **env)
            self.assertEqual(code, 2, (spec, env, payload))  # rev10's configuration refusal: exit 2, before any reservation
            self.assertIn(text, payload['refused'])
            self.assertFalse(os.path.lexists(os.path.join(self.fx.base, 'out')), 'nothing may be written')

    def test_cpu_numerics_unknown_key_refused(self):
        for spec in ({'OMP_NUM_THREADS': '1'}, {'ATEN_CPU_CAPABILITY': 'avx2', 'MKL_ENABLE_INSTRUCTIONS': 'AVX2'}, {'ATEN_CPU_CAPABILITY': 'avx512_vnni'},
                     {'MKL_CBWR': 1}, 'avx2', ['ATEN_CPU_CAPABILITY']):
            self.assertIsNotNone(ec._cpu_numerics_problem(spec), spec)
            code, payload = self.run_with(spec)
            self.assertEqual(code, 2, (spec, payload))
            self.assertIn('cpu_numerics_env', json.dumps(payload))
        self.assertIsNone(ec._cpu_numerics_problem(None))
        self.assertIsNone(ec._cpu_numerics_problem({}))
        self.assertIsNone(ec._cpu_numerics_problem({'ATEN_CPU_CAPABILITY': 'avx512', 'MKL_CBWR': 'COMPATIBLE'}))

    def test_cpu_numerics_capability_mismatch_refused(self):
        spec = {'ATEN_CPU_CAPABILITY': 'avx512'}
        with self.assertRaises(ed.CpuNumericsRefused):
            ed.check_cpu_capability(spec, fake_torch('AVX2'), ec.CPU_CAPABILITY_EXPECTED)
        self.assertEqual(ed.check_cpu_capability(spec, fake_torch('AVX512'), ec.CPU_CAPABILITY_EXPECTED)['cpu_capability'], 'AVX512')
        self.assertIsNone(ed.check_cpu_capability({'MKL_CBWR': 'COMPATIBLE'}, fake_torch('AVX2'), ec.CPU_CAPABILITY_EXPECTED)['expected_cpu_capability'])
        with mock.patch.dict(os.environ, clean_environ(ATEN_CPU_CAPABILITY='avx512'), clear=True):
            with self.assertRaises(train_entry.Refused) as caught:
                train_entry.check_cpu_numerics_after_import(types.SimpleNamespace(torch=fake_torch('AVX2')), {'cpu_numerics_env': spec})
        self.assertEqual(caught.exception.code, train_entry.EXIT_CONFIG)
        import torch
        with mock.patch.object(torch.backends.cpu, 'get_cpu_capability', lambda: 'AVX2'):  # the whole entry, torch mocked: the map asks for avx512
            code, payload = self.run_with(spec, ATEN_CPU_CAPABILITY='avx512', CL89_STANDIN_STOP_AFTER_EPOCHS='2')
        self.assertEqual(code, 2, payload)
        self.assertIn('cpu capability is AVX2, ATEN_CPU_CAPABILITY=avx512 asks for AVX512', payload['refused'])
        self.assertFalse(os.path.lexists(os.path.join(self.fx.base, 'out')))

    def test_cpu_numerics_missing_refused(self):
        path, sha = self.fx.write_config(drop=('cpu_numerics_env',))
        code, payload = run(path, sha)
        self.assertEqual(code, 2)
        self.assertIn('cpu_numerics_env', json.dumps(payload))
        path, _sha = self.fx.write_formal_config(name='full.json', keep_pending=('cpu_numerics_env',))
        with open(path, encoding='utf-8') as handle:
            doc = json.load(handle)
        with self.assertRaises(ec.ConfigRefused) as caught:
            ec.resolve(doc, 'segment')
        self.assertIn('field still pending a decision: cpu_numerics_env', str(caught.exception))
        del doc['fields']['cpu_numerics_env']
        with self.assertRaises(ec.ConfigRefused) as caught:
            ec.resolve(doc, 'segment')
        self.assertIn('required field missing: cpu_numerics_env', str(caught.exception))


class LauncherTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl123p')
        self.fx = ff.Fixture(os.path.join(self.tmp.name, 'fx'))

    def tearDown(self):
        self.tmp.cleanup()

    def build(self, spec, environ):
        path, sha = self.fx.write_config(overrides={'cpu_numerics_env': spec})
        return launcher.build(['--mode', 'test', '--test-submode', 'train', '--config', path, '--config-sha256', sha], environ, ff.ROOT)

    def test_map_written_into_the_child_environment(self):
        _child, env, record = self.build({'ATEN_CPU_CAPABILITY': 'avx2', 'MKL_CBWR': 'COMPATIBLE'}, {'PATH': 'x'})
        self.assertEqual((env['ATEN_CPU_CAPABILITY'], env['MKL_CBWR']), ('avx2', 'COMPATIBLE'))
        self.assertEqual(record['cpu_numerics_env'], {'ATEN_CPU_CAPABILITY': {'value': 'avx2', 'action': 'set'}, 'MKL_CBWR': {'value': 'COMPATIBLE', 'action': 'set'}})
        _child, env, record = self.build({'MKL_CBWR': 'COMPATIBLE'}, {'MKL_CBWR': 'COMPATIBLE'})
        self.assertEqual(record['cpu_numerics_env'], {'ATEN_CPU_CAPABILITY': {'action': 'absent'}, 'MKL_CBWR': {'value': 'COMPATIBLE', 'action': 'verified'}})
        self.assertNotIn('ATEN_CPU_CAPABILITY', env)

    def test_launcher_refuses_a_conflicting_or_unlisted_name(self):
        for spec, environ in (({'ATEN_CPU_CAPABILITY': 'avx2'}, {'ATEN_CPU_CAPABILITY': 'avx512'}), ({'ATEN_CPU_CAPABILITY': 'avx2'}, {'MKL_CBWR': 'AUTO'}),
                              ({'OMP_NUM_THREADS': '1'}, {})):
            with self.assertRaises(launcher.LaunchRefused):
                self.build(spec, environ)


if __name__ == '__main__':
    unittest.main()

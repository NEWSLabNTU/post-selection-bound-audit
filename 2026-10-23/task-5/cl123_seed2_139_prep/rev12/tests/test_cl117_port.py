"""CL117 rev11: the tests PROMPT_CL117 P4 items 1-4 ask for, and nothing more.  Item 5 is the rev10 suite itself.
1 h5 path map, 2 local budget, 3 data_order_seed, 4 environment exceptions re-expressed for the target host.
Run from this directory as the rev10 suite is.  Item 3 runs the rev10 entry next to this one: CL117_REV10_TESTS may name rev10's tests directory."""
import json
import os
import subprocess
import sys
import tempfile
import types
import unittest
from unittest import mock

import fixture_factory as ff
import entry_budget as eb
import entry_config as ec
import entry_env
import entry_samples as es
from test_flow_standin import run

HERE = os.path.dirname(os.path.abspath(__file__))
OLD, NEW = '/mnt/disk1/thsxw/unitraj_av2_v1', '/mnt/evo/thsxw/unitraj_av2_v1'


def rev10_tests():
    candidates = [os.environ.get('CL117_REV10_TESTS'),
                  os.path.join(os.path.dirname(ff.DELIVERY), 'rev10', 'tests'),
                  os.path.join(os.path.dirname(os.path.dirname(ff.DELIVERY)), 'cl98_server_test_d0_tools', 'cl99_formal', 'rev10', 'tests')]
    for path in candidates:
        if path and os.path.isfile(os.path.join(path, 'fixture_factory.py')):
            return path
    raise AssertionError('rev10 tests directory not found; set CL117_REV10_TESTS')


# ---------------------------------------------------------------- 1. h5 path map


def fake_dataset(paths):
    """keys -> h5_path, as base_dataset leaves data_loaded after the build."""
    keys = ['k%03d' % i for i in range(len(paths))]
    return types.SimpleNamespace(data_loaded_keys=keys, data_loaded={k: {'h5_path': p, 'kalman_difficulty': None} for k, p in zip(keys, paths)})


def two_roots(n=3):
    return [{'root_id': 'r1', 'h5_dir': NEW + '/data/h5_trainorder/r1', 'h_count': n},
            {'root_id': 'r2', 'h5_dir': NEW + '/data/h5_trainorder/r2', 'h_count': n}]


MAP = {'from_prefix': OLD, 'to_prefix': NEW}


class H5MapTests(unittest.TestCase):
    def test_h5_map_all_mapped_passes(self):
        ds = fake_dataset([OLD + '/data/h5_trainorder/r1/0.h5'] * 3 + [OLD + '/data/h5_trainorder/r2/0.h5'] * 3)
        record = es.map_h5_paths(ds, two_roots(), MAP)
        self.assertEqual(record['problems'], [])
        self.assertEqual(record['mapped_per_root'], {'r1': 3, 'r2': 3})
        self.assertEqual(record['old_prefix_left'], 0)
        self.assertEqual(sorted({v['h5_path'] for v in ds.data_loaded.values()}), [NEW + '/data/h5_trainorder/r1/0.h5', NEW + '/data/h5_trainorder/r2/0.h5'])

    def test_h5_map_count_differs_refused(self):
        ds = fake_dataset([OLD + '/data/h5_trainorder/r1/0.h5'] * 3 + [OLD + '/data/h5_trainorder/r2/0.h5'] * 2)
        problems = es.map_h5_paths(ds, two_roots(), MAP)['problems']
        self.assertTrue(any('r2: 2 samples mapped, |H| is 3' in p for p in problems), problems)
        ds = fake_dataset([OLD + '/data/h5_trainorder/r1/0.h5'] * 4 + [OLD + '/data/h5_trainorder/r2/0.h5'] * 3)
        self.assertTrue(any('r1: 4 samples mapped' in p for p in es.map_h5_paths(ds, two_roots(), MAP)['problems']))

    def test_h5_map_target_not_bound_file_refused(self):
        ds = fake_dataset([OLD + '/data/h5_trainorder/r1/0.h5'] * 2 + [OLD + '/data/h5_trainorder/r1/1.h5'] + [OLD + '/data/h5_trainorder/r2/0.h5'] * 3)
        problems = es.map_h5_paths(ds, two_roots(), MAP)['problems']
        self.assertTrue(any('not the h5_dir/0.h5 of any bound root' in p for p in problems), problems)
        ds = fake_dataset([NEW + '/data/h5_trainorder/r1/0.h5'] + [OLD + '/data/h5_trainorder/r1/0.h5'] * 2 + [OLD + '/data/h5_trainorder/r2/0.h5'] * 3)
        problems = es.map_h5_paths(ds, two_roots(), MAP)['problems']  # already on the new prefix: not mapped, so not counted
        self.assertTrue(any('not under the old prefix' in p for p in problems) and any('r1: 2 samples mapped' in p for p in problems), problems)

    def test_h5_map_old_prefix_left_refused(self):
        ds = fake_dataset([OLD + '/data/h5_trainorder/r1/0.h5'] * 3 + [OLD + '/data/h5_trainorder/r2/0.h5'] * 2 + [OLD + 'x/data/h5_trainorder/r2/0.h5'])
        record = es.map_h5_paths(ds, two_roots(), MAP)
        self.assertEqual(record['old_prefix_left'], 1)
        self.assertTrue(any('still start with the old prefix' in p for p in record['problems']), record['problems'])

    def test_h5_map_null_does_nothing(self):
        ds = fake_dataset([OLD + '/data/h5_trainorder/r1/0.h5'] * 3)
        before = json.dumps(ds.data_loaded, sort_keys=True)
        self.assertIsNone(es.map_h5_paths(ds, two_roots(), None))
        self.assertEqual(json.dumps(ds.data_loaded, sort_keys=True), before)

    def test_h5_map_field_shape(self):
        self.assertIsNone(ec._h5_map_problem(None))
        self.assertIsNone(ec._h5_map_problem(MAP))
        for bad in ({'from_prefix': OLD}, {'from_prefix': OLD, 'to_prefix': OLD}, {'from_prefix': OLD + '/', 'to_prefix': NEW},
                    {'from_prefix': 'mnt/x', 'to_prefix': NEW}, {'from_prefix': OLD, 'to_prefix': NEW + '/../x'}):
            self.assertIsNotNone(ec._h5_map_problem(bad), bad)


# ---------------------------------------------------------------- 2. local budget


class FakeDisk:
    def __init__(self, free):
        self.free = free

    def __call__(self, path):
        return types.SimpleNamespace(free=self.free, total=0, used=0)


QUOTA, FLOOR = 64 << 20, 1 << 30


class LocalBudgetTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl117b')
        self.root = os.path.join(self.tmp.name, 'out')

    def tearDown(self):
        self.tmp.cleanup()

    def guard(self, free, quota=QUOTA, limit=1 << 20):
        disk = FakeDisk(free)
        backend = eb.LocalBudgetBackend(self.root, quota, FLOOR, self.tmp.name, disk)
        limits = eb.BudgetLimits(quota, limit, 2 << 20, 0, 1 << 20, 0)
        guard = eb.BudgetGuard(limits, backend, os.path.join(self.root, 'budget_log.jsonl'))
        return guard, disk

    def opened(self, free=FLOOR + QUOTA + (100 << 20), **kw):
        guard, disk = self.guard(free, **kw)
        files = eb.ControlledFiles(self.root, guard)
        guard.open(files)
        files.make_root()
        return guard, disk, files

    def test_local_budget_start_short_refused(self):
        guard, _disk = self.guard(FLOOR + QUOTA - 1)
        with self.assertRaises(eb.BudgetStop) as caught:
            guard.open(eb.ControlledFiles(self.root, guard))
        self.assertIn('the run does not start', str(caught.exception))
        self.assertFalse(os.path.lexists(self.root))

    def test_local_budget_before_save_over_quota_stops(self):
        guard, _disk, files = self.opened(quota=8 << 20, limit=2 << 20)
        with self.assertRaises(eb.BudgetStop) as caught:
            guard.before_save(1, needed=6 << 20)  # 2 MiB log + 1 MiB failure held back, 6 MiB more does not fit in 8 MiB
        self.assertIn('reservation', str(caught.exception))

    def test_local_budget_before_save_below_floor_stops(self):
        guard, disk, files = self.opened()
        disk.free = FLOOR + (1 << 20)
        with self.assertRaises(eb.BudgetStop) as caught:
            guard.before_save(1)
        self.assertIn('floor %d' % FLOOR, str(caught.exception))

    def test_local_budget_after_save_below_floor_stops(self):
        guard, disk, files = self.opened()
        guard.before_save(1)
        path = os.path.join(self.root, 'state.pt')
        with open(path, 'wb') as handle:
            handle.write(b'x' * 1000)
        disk.free = FLOOR - 1
        with self.assertRaises(eb.BudgetStop):
            guard.after_save(path, 1)
        row = [r for r in guard.history if r.get('event') == 'after_save'][-1]
        self.assertFalse(row['global_floor_ok'])
        self.assertFalse(row['passed'])

    def test_local_budget_normal_passes(self):
        guard, disk, files = self.opened()
        guard.before_save(1)
        path = os.path.join(self.root, 'state.pt')
        with open(path, 'wb') as handle:
            handle.write(b'x' * 1000)
        self.assertTrue(guard.after_save(path, 1)['passed'])
        self.assertTrue(guard.post_complete(1, 'a' * 64)['passed'])
        settled = guard.backend.settle_success('b' * 64)
        self.assertEqual(settled['state'], 'LOCAL_SETTLED')
        self.assertEqual(guard.floor_bytes(), FLOOR)

    def test_ledger_backends_keep_the_rev10_floor(self):
        guard = eb.BudgetGuard(eb.BudgetLimits(1 << 30, 100, 1 << 21, 0, 0, 0), eb.FixtureBudgetBackend(self.tmp.name, eb.FOUR_TB_FLOOR + 1))
        self.assertEqual(guard.floor_bytes(), eb.FOUR_TB_FLOOR)
        row = guard._gates(10)
        self.assertEqual(row['floor_bytes'], eb.FOUR_TB_FLOOR)
        os.makedirs(self.root)
        path = os.path.join(self.root, 'f')
        with open(path, 'wb') as handle:
            handle.write(b'x')
        self.assertNotIn('global_floor_ok', guard.after_save(path, 1))  # the after-save floor row exists only in the local mode

    def server_doc(self, overrides=None, keep_pending=('preregistered_recovery_reasons', 'first_seed_lineage_sha256')):
        fx = ff.Fixture(tempfile.mkdtemp(prefix='fx', dir=self.tmp.name))
        values = {'run_phase': 'server_test', 'local_budget': {'quota_bytes': 10_000_000_000, 'free_floor_bytes': FLOOR},
                  'ledger_endpoint': None, 'test_application': None, 'accelerator': 'cpu', 'devices': 1, 'train_batch_size': 1}
        values.update(overrides or {})
        path, _sha = fx.write_formal_config(overrides=values, keep_pending=keep_pending)
        with open(path, encoding='utf-8') as handle:
            return json.load(handle)

    def test_local_budget_config_and_backend(self):
        values = ec.resolve(self.server_doc(), 'segment')
        self.assertIsNone(values['ledger_endpoint'])
        self.assertIsNone(values['test_application'])
        with mock.patch.dict(sys.modules, {'entry_ledger': None}):  # the local mode never imports the ledger side
            backend = eb.backend_for('segment', values, values['output_dir'])
        self.assertIsInstance(backend, eb.LocalBudgetBackend)
        self.assertEqual((backend.quota_bytes, backend.floor_bytes, backend.disk_path), (10_000_000_000, FLOOR, values['write_domain']))
        with self.assertRaises(ec.ConfigRefused) as caught:
            ec.resolve(self.server_doc({'ledger_endpoint': {'kind': 'tcp', 'host': '127.0.0.1', 'port': 9}}), 'segment')
        self.assertIn('ledger_endpoint must be an explicit null', str(caught.exception))
        with self.assertRaises(ec.ConfigRefused) as caught:
            ec.resolve(self.server_doc({'local_budget': {'quota_bytes': 5, 'free_floor_bytes': FLOOR}}), 'segment')
        self.assertIn('differs from budget_reservation_bytes', str(caught.exception))

    def test_ledger_mode_backend_is_rev10_path(self):
        doc = self.server_doc({'local_budget': None, 'ledger_endpoint': {'kind': 'tcp', 'host': '127.0.0.1', 'port': 9},
                               'test_application': {'path': __file__, 'sha256': ff.sha_file(__file__)}})
        values = ec.resolve(doc, 'segment')
        import entry_ledger
        with mock.patch.object(entry_ledger, 'backend_from_values', return_value='ledger-backend') as called:
            self.assertEqual(eb.backend_for('segment', values, values['output_dir']), 'ledger-backend')
        called.assert_called_once_with(values)


# ---------------------------------------------------------------- 3. data_order_seed


def driver(tests_dir, work, seed_arg):
    out = subprocess.run([sys.executable, '-B', '-W', 'ignore', os.path.join(HERE, 'cl117_seed_driver.py'), tests_dir, work, seed_arg],
                         capture_output=True, text=True, encoding='utf-8', env=dict(os.environ, PYTHONIOENCODING='utf-8'))
    rows = [x for x in out.stdout.splitlines() if x.startswith('{')]
    if out.returncode != 0 or not rows:
        raise AssertionError('driver failed: %s %s' % (out.stdout[-2000:], out.stderr[-3000:]))
    return json.loads(rows[-1])


class DataOrderSeedTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(prefix='cl117s')
        cls.rev10 = driver(rev10_tests(), os.path.join(cls.tmp.name, 'a'), 'none')
        cls.equal = driver(HERE, os.path.join(cls.tmp.name, 'b'), '20261006')
        cls.other1 = driver(HERE, os.path.join(cls.tmp.name, 'c'), '20261007')
        cls.other2 = driver(HERE, os.path.join(cls.tmp.name, 'd'), '20261007')

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_data_order_seed_equal_matches_rev10_bytes(self):
        for run_ in (self.rev10, self.equal, self.other1):
            self.assertEqual(run_['exit'], 0, run_)
        self.assertEqual(self.equal['manifest_hex'], self.rev10['manifest_hex'])
        self.assertEqual(self.equal['shuffle_calls'], self.rev10['shuffle_calls'])
        self.assertEqual(self.equal['step_rows'], self.rev10['step_rows'])
        self.assertEqual(self.equal['exposure'], self.rev10['exposure'])
        self.assertEqual(self.equal['event_kinds'], self.rev10['event_kinds'])
        self.assertEqual(self.equal['np_random_seed_calls'], self.rev10['np_random_seed_calls'])  # no extra np.random.seed

    def test_data_order_seed_differs_changes_order_reproducibly(self):
        self.assertNotEqual(self.other1['manifest_hex'], self.rev10['manifest_hex'])
        self.assertEqual(self.other1['manifest_hex'], self.other2['manifest_hex'])
        self.assertEqual(self.other1['step_rows'], self.other2['step_rows'])
        self.assertEqual(self.other1['np_random_seed_calls'], self.rev10['np_random_seed_calls'] + [[20261007]])
        self.assertIn('data_order_seeded', self.other1['event_kinds'])
        self.assertEqual(sorted(self.other1['manifest_hex']), sorted(self.rev10['manifest_hex']))  # same members, other order

    def test_data_order_seed_missing_refused(self):
        with tempfile.TemporaryDirectory(prefix='cl117m') as tmp:
            fx = ff.Fixture(os.path.join(tmp, 'fx'))
            path, sha = fx.write_config(drop=('data_order_seed',))
            code, payload = run(path, sha)
            self.assertEqual(code, 2)
            self.assertIn('data_order_seed', json.dumps(payload))
            path, _sha = fx.write_formal_config(name='full.json', keep_pending=('data_order_seed',))
            with open(path, encoding='utf-8') as handle:
                doc = json.load(handle)
            del doc['fields']['data_order_seed']
            with self.assertRaises(ec.ConfigRefused) as caught:
                ec.resolve(doc, 'segment')
            self.assertIn('required field missing: data_order_seed', str(caught.exception))


# ---------------------------------------------------------------- 4. environment exceptions re-expressed


REAL = '/mnt/disk1/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/__init__.py'
SHA = 'ca707531ce36f05447e5c89f4507398bfcb11c907b8f613f5849212ba3b50524'


def issue(path, sha):
    return {'kind': 'outside_purelib', 'module': 'metadrive', 'raw_path': path, 'real_path': path, 'sha256': sha, 'version_attribute': None, 'metadata_version': '0.4.3'}


class EnvironmentReexpressTests(unittest.TestCase):
    def table(self, prefix):
        return [{'kind': 'outside_purelib', 'module': 'metadrive', 'real_path': REAL.replace(OLD, prefix), 'sha256': SHA}]

    def test_reexpressed_path_same_sha_passes(self):
        table = self.table(NEW)
        self.assertIsNone(entry_env.approved_entry_problem(table))
        result = entry_env.evaluate_environment([issue(REAL.replace(OLD, NEW), SHA)], table)
        self.assertEqual((len(result['matched']), result['unmatched'], result['unused_approved_entries']), (1, [], []))

    def test_reexpressed_path_other_sha_refused(self):
        result = entry_env.evaluate_environment([issue(REAL.replace(OLD, NEW), 'f' * 64)], self.table(NEW))
        self.assertEqual(len(result['unmatched']), 1)
        self.assertEqual(result['unmatched'][0]['unmatched_because'], 'no exact approved entry')

    def test_old_path_entry_does_not_match_the_target(self):
        result = entry_env.evaluate_environment([issue(REAL.replace(OLD, NEW), SHA)], self.table(OLD))
        self.assertEqual((len(result['unmatched']), len(result['unused_approved_entries'])), (1, 1))


class GpuBusTests(unittest.TestCase):
    """The one extra the PROMPT names next to points 1-5: the payload names the card by bus id."""

    def rt(self, **props):
        cuda = types.SimpleNamespace(get_device_properties=lambda device: types.SimpleNamespace(name='card', **props))
        return types.SimpleNamespace(torch=types.SimpleNamespace(cuda=cuda))

    def check(self, rt, want, accelerator='gpu'):
        import train_entry
        seen = []
        train_entry.check_gpu_bus(rt, {'accelerator': accelerator, 'gpu_bus_id': want}, seen.append)
        return seen

    def test_gpu_bus_matching_passes(self):
        rows = self.check(self.rt(pci_domain_id=0, pci_bus_id=4, pci_device_id=0), '00000000:04:00.0')
        self.assertEqual(rows[0]['bus_id'], '00000000:04:00.0')

    def test_gpu_bus_mismatch_refused(self):
        import train_entry
        with self.assertRaises(train_entry.Refused) as caught:
            self.check(self.rt(pci_domain_id=0, pci_bus_id=2, pci_device_id=0), '00000000:04:00.0')
        self.assertEqual(caught.exception.code, train_entry.EXIT_CONFIG)
        with self.assertRaises(train_entry.Refused):
            self.check(self.rt(), '00000000:04:00.0')  # no PCI ids on the properties: cannot be confirmed

    def test_gpu_bus_null_or_cpu_reads_nothing(self):
        self.assertEqual(self.check(None, None), [])
        self.assertEqual(self.check(None, '00000000:04:00.0', accelerator='cpu'), [])


if __name__ == '__main__':
    unittest.main()

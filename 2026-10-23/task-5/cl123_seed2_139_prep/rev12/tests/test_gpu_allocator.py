"""CL v0.98 rev8: the allocator limit and the memory peaks (T4-T6 draft item 5; the user's condition: only these two, not the training path, and nothing at all on cpu).  torch here is cpu only, so the cuda calls are recorded stand-ins:
the order and the arguments are shown, not what a real allocator does.  A real run on rev7 and rev8, on cpu, is compared at the end."""
import ast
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
import train_entry
from test_flow_standin import lines, run

MIB = 1 << 20
TOTAL = 32607 * MIB
HERE = os.path.dirname(os.path.abspath(__file__))
DELIVERY = os.path.dirname(HERE)
REV7 = os.environ.get('CL98_REV7') or os.path.join(os.path.dirname(os.path.dirname(DELIVERY)), 'tpack_r3', 'rev7')


class FakeCuda:
    def __init__(self, total=TOTAL, peak_error=None):
        self.total, self.peak_error, self.calls = total, peak_error, []

    def get_device_properties(self, device):
        self.calls.append(('get_device_properties', device))
        return types.SimpleNamespace(total_memory=self.total)

    def set_per_process_memory_fraction(self, fraction, device):
        self.calls.append(('set_fraction', fraction, device))

    def max_memory_allocated(self, device):
        self.calls.append(('max_allocated', device))
        if self.peak_error:
            raise self.peak_error
        return 111

    def max_memory_reserved(self, device):
        self.calls.append(('max_reserved', device))
        return 222


def runtime(cuda):
    return types.SimpleNamespace(torch=types.SimpleNamespace(cuda=cuda))


class Limit(unittest.TestCase):
    def test_fraction_is_the_limit_over_the_card_total_on_device_0(self):
        cuda, events = FakeCuda(), []
        train_entry.apply_gpu_allocator_limit(runtime(cuda), {'accelerator': 'gpu', 'gpu_allocator_limit_mib': 4096}, events.append)
        self.assertEqual(cuda.calls[-1][0], 'set_fraction')
        self.assertEqual(cuda.calls[-1][1], 4096 * MIB / TOTAL)
        self.assertEqual(cuda.calls[-1][2], 0)
        self.assertEqual(int(cuda.calls[-1][1] * TOTAL), 4096 * MIB)
        self.assertEqual(events[0]['kind'], 'gpu_allocator_limit')
        self.assertEqual((events[0]['limit_mib'], events[0]['device'], events[0]['total_memory_bytes']), (4096, 0, TOTAL))
        self.assertIn('not the CUDA context', events[0]['scope'])

    def test_the_fraction_follows_the_card_actually_reported(self):
        cuda, events = FakeCuda(total=16000 * MIB), []
        train_entry.apply_gpu_allocator_limit(runtime(cuda), {'accelerator': 'gpu', 'gpu_allocator_limit_mib': 4096}, events.append)
        self.assertEqual(cuda.calls[-1][1], 4096 / 16000)

    def test_a_limit_over_the_card_is_refused_before_anything_is_set(self):
        cuda, events = FakeCuda(total=1024 * MIB), []
        with self.assertRaises(train_entry.Refused):
            train_entry.apply_gpu_allocator_limit(runtime(cuda), {'accelerator': 'gpu', 'gpu_allocator_limit_mib': 4096}, events.append)
        self.assertFalse([c for c in cuda.calls if c[0] == 'set_fraction'])
        self.assertEqual(events, [])

    def test_nothing_on_cpu_and_nothing_without_a_value(self):
        for values in ({'accelerator': 'cpu', 'gpu_allocator_limit_mib': None}, {'accelerator': 'cpu', 'gpu_allocator_limit_mib': 4096}):
            cuda, events = FakeCuda(), []
            train_entry.apply_gpu_allocator_limit(runtime(cuda), values, events.append)
            train_entry.record_gpu_peak(runtime(cuda), values, events.append)
            self.assertEqual((cuda.calls, events), ([], []), values)
        cuda, events = FakeCuda(), []
        train_entry.apply_gpu_allocator_limit(runtime(cuda), {'accelerator': 'gpu', 'gpu_allocator_limit_mib': None}, events.append)
        self.assertEqual((cuda.calls, events), ([], []))

    def test_rev9_the_peaks_are_recorded_on_gpu_without_a_limit(self):
        cuda, events = FakeCuda(), []
        train_entry.record_gpu_peak(runtime(cuda), {'accelerator': 'gpu', 'gpu_allocator_limit_mib': None}, events.append)
        self.assertEqual((events[0]['kind'], events[0]['max_memory_allocated'], events[0]['max_memory_reserved']), ('gpu_memory_peak', 111, 222))

    def test_on_cpu_torch_cuda_is_not_even_looked_at(self):
        rt = types.SimpleNamespace()  # no torch at all: any touch raises
        train_entry.apply_gpu_allocator_limit(rt, {'accelerator': 'cpu', 'gpu_allocator_limit_mib': None}, None)
        train_entry.record_gpu_peak(rt, {'accelerator': 'cpu', 'gpu_allocator_limit_mib': None}, None)


class Peak(unittest.TestCase):
    def test_both_peaks_recorded(self):
        cuda, events = FakeCuda(), []
        train_entry.record_gpu_peak(runtime(cuda), {'accelerator': 'gpu', 'gpu_allocator_limit_mib': 4096}, events.append)
        self.assertEqual((events[0]['kind'], events[0]['max_memory_allocated'], events[0]['max_memory_reserved'], events[0]['device']), ('gpu_memory_peak', 111, 222, 0))

    def test_a_failed_read_is_recorded_and_raises_nothing(self):
        cuda, events = FakeCuda(peak_error=RuntimeError('no')), []
        train_entry.record_gpu_peak(runtime(cuda), {'accelerator': 'gpu', 'gpu_allocator_limit_mib': 4096}, events.append)
        self.assertIn('no', events[0]['problem'])

    def test_it_never_hides_the_error_of_the_fit(self):
        def broken(_row):
            raise OSError('disk')
        train_entry.record_gpu_peak(runtime(FakeCuda()), {'accelerator': 'gpu', 'gpu_allocator_limit_mib': 4096}, broken)


class Field(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl94')
        self.addCleanup(self.tmp.cleanup)
        self.fx = ff.Fixture(os.path.join(self.tmp.name, 'fx'))

    def resolved(self, **over):
        path, _sha = self.fx.write_config(overrides=over)
        with open(path, encoding='utf-8') as handle:
            return ec.resolve(json.load(handle), 'test')

    def test_field_rule(self):
        for bad in (0, -1, 1.5, '4096', True):
            with self.assertRaises(ec.ConfigRefused, msg=bad):
                self.resolved(gpu_allocator_limit_mib=bad)
        self.assertEqual(self.resolved(gpu_allocator_limit_mib=None)['gpu_allocator_limit_mib'], None)
        self.assertEqual(self.resolved(gpu_allocator_limit_mib=4096)['gpu_allocator_limit_mib'], 4096)

    def test_a_value_on_cpu_is_refused(self):
        values = self.resolved(gpu_allocator_limit_mib=4096)
        with self.assertRaises(ec.ConfigRefused) as caught:
            ec.check_flow(values, 'train', 'test')
        self.assertIn('gpu_allocator_limit_mib', str(caught.exception.problems))

    def test_the_field_is_required_with_a_value_or_null(self):
        path, _sha = self.fx.write_config(drop=('gpu_allocator_limit_mib',))
        with open(path, encoding='utf-8') as handle:
            with self.assertRaises(ec.ConfigRefused):
                ec.resolve(json.load(handle), 'test')


class Order(unittest.TestCase):
    """A whole run on stand-ins with accelerator gpu; only the cuda calls are recorded stand-ins."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl94')
        self.addCleanup(self.tmp.cleanup)
        self.fx = ff.Fixture(os.path.join(self.tmp.name, 'fx'))

    def flow(self, env=None):
        import torch
        cuda = FakeCuda()
        path, sha = self.fx.write_config(overrides={'accelerator': 'gpu', 'devices': [0], 'gpu_allocator_limit_mib': 4096})
        order = []
        real_fit = train_entry.run_fit

        def traced_fit(*args):
            order.append('fit')
            return real_fit(*args)

        def traced_set(fraction, device):
            order.append('limit')
            cuda.set_per_process_memory_fraction(fraction, device)
        with mock.patch.object(torch.cuda, 'get_device_properties', cuda.get_device_properties), mock.patch.object(torch.cuda, 'set_per_process_memory_fraction', traced_set), \
                mock.patch.object(torch.cuda, 'max_memory_allocated', cuda.max_memory_allocated), mock.patch.object(torch.cuda, 'max_memory_reserved', cuda.max_memory_reserved), mock.patch.object(train_entry, 'run_fit', traced_fit):
            code, payload = run(path, sha, env=dict({'CL89_STANDIN_STOP_AFTER_EPOCHS': '1'}, **(env or {})))
        return code, payload, order

    def test_the_limit_comes_before_the_fit_and_the_peak_after(self):
        code, payload, order = self.flow()
        self.assertEqual(code, 0, payload)
        self.assertEqual(order, ['limit', 'fit'])
        kinds = [r['kind'] for r in lines(payload['run_dir'], 'run_events.jsonl')]
        self.assertLess(kinds.index('gpu_allocator_limit'), kinds.index('reservation_opened') if 'reservation_opened' in kinds else len(kinds))
        self.assertEqual(kinds.count('gpu_allocator_limit'), 1)
        self.assertEqual(kinds.count('gpu_memory_peak'), 1)
        self.assertLess(kinds.index('gpu_allocator_limit'), kinds.index('gpu_memory_peak'))
        self.assertLess(kinds.index('gpu_memory_peak'), kinds.index('run_end'))

    def test_the_peak_is_recorded_after_a_failed_fit(self):
        import torch
        cuda = FakeCuda()
        path, sha = self.fx.write_config(overrides={'accelerator': 'gpu', 'devices': [0], 'gpu_allocator_limit_mib': 4096})

        def oom(*_args):
            raise RuntimeError('CUDA out of memory')
        with mock.patch.object(torch.cuda, 'get_device_properties', cuda.get_device_properties), mock.patch.object(torch.cuda, 'set_per_process_memory_fraction', cuda.set_per_process_memory_fraction), \
                mock.patch.object(torch.cuda, 'max_memory_allocated', cuda.max_memory_allocated), mock.patch.object(torch.cuda, 'max_memory_reserved', cuda.max_memory_reserved), mock.patch.object(train_entry, 'run_fit', oom):
            with self.assertRaisesRegex(RuntimeError, 'out of memory'):
                run(path, sha, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '1'})
        self.assertIn(('max_allocated', 0), cuda.calls)
        self.assertIn(('max_reserved', 0), cuda.calls)

    def test_a_refused_limit_leaves_no_reservation_and_no_root(self):
        import torch
        cuda = FakeCuda(total=1024 * MIB)
        path, sha = self.fx.write_config(overrides={'accelerator': 'gpu', 'devices': [0], 'gpu_allocator_limit_mib': 4096})
        with mock.patch.object(torch.cuda, 'get_device_properties', cuda.get_device_properties), mock.patch.object(torch.cuda, 'set_per_process_memory_fraction', cuda.set_per_process_memory_fraction):
            code, payload = run(path, sha)
        self.assertEqual(code, train_entry.EXIT_CONFIG, payload)
        self.assertFalse(os.path.exists(self.fx.synthetic_values()['output_dir']))


class RealCode(unittest.TestCase):
    def test_the_entry_code_differs_from_rev7_only_in_these_places(self):
        """Function by function: everything but the three new or wrapped ones is the same syntax tree as rev7."""
        def functions(path):
            with open(path, encoding='utf-8') as handle:
                tree = ast.parse(handle.read())
            return {n.name: ast.dump(n) for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef))}
        old = functions(os.path.join(REV7, 'src', 'train_entry.py'))
        new = functions(os.path.join(ff.ROOT, 'train_entry.py'))
        rev10_new = ['EarlyReturn', '_formal_end', 'terminal_state']  # CL v0.99 rev10: the formal terminal states
        rev10_changed = ['_settle_failure', 'main']  # rev10: completed epochs in the failure row; exit 11 and 12
        rev11_new, rev11_changed = ['check_gpu_bus'], ['build_data']  # CL117 rev11: the payload's GPU bus id; data_order_seed and the h5 path map
        rev11_new = rev11_new + ['check_cpu_numerics_after_import']  # CL123 rev12: the post-import CPU numerics check (run_inner and main were already listed as changed)
        self.assertEqual(sorted(set(new) - set(old)), sorted(['apply_gpu_allocator_limit', 'record_gpu_peak'] + rev10_new + rev11_new))
        self.assertEqual(set(old) - set(new), set())
        self.assertEqual(sorted(k for k in old if old[k] != new[k]), sorted(['_reserved_run', 'build_recorder', 'run_inner'] + rev10_changed + rev11_changed))

    def test_rev8_on_cpu_equals_rev7(self):
        """The same fixture run on cpu through both revisions: every recorded number the same, the same events, the same order.  Stand-in model and Lightning, real torch on cpu."""
        driver = os.path.join(HERE, 'cpu_compare_driver.py')
        out = {}
        for label, tests in (('rev7', os.path.join(REV7, 'tests')), ('rev8', HERE)):
            with tempfile.TemporaryDirectory(prefix='cl94') as tmp:
                done = subprocess.run([sys.executable, '-B', '-W', 'ignore', driver, tests, tmp], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=300, env=dict(os.environ, CUDA_VISIBLE_DEVICES=''))
                self.assertEqual(done.returncode, 0, done.stderr[-1500:])
                out[label] = json.loads(done.stdout.splitlines()[-1])
        self.assertEqual(out['rev7']['exit'], 0)
        for key in ('step_rows', 'exposure', 'event_kinds', 'checkpoint_epochs', 'trainer_kwargs', 'seeded'):
            self.assertEqual(out['rev7'][key], out['rev8'][key], key)
        self.assertGreater(len(out['rev8']['step_rows']), 2)
        self.assertNotIn('gpu_allocator_limit', out['rev8']['event_kinds'])
        self.assertNotIn('gpu_memory_peak', out['rev8']['event_kinds'])


if __name__ == '__main__':
    unittest.main()

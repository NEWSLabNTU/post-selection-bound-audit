# -*- coding: utf-8 -*-
"""CL v0.98 WK on the rev9 entry, bytes unchanged: the real launcher, config checks, train_entry, budget path and ledger semantics on loopback, with the stand-ins of rev9/tests for the model and Lightning and the real torch DataLoader of this machine.
B: the job's readers over what the entry writes for a window segment and for the 805-list runs, the real tpack_compare and compare_runs between them, and the real CPU consumer wk_cpu.py on the same fixture.
A: the T8 read-back, unchanged, over what the entry writes, judged by job_rb.py's own reader.
This proves the mechanism on one synthetic root.  It proves nothing about the 0007 root, real Lightning, a GPU or Linux DataLoader workers: on Windows the workers start by spawn, which the entry's dataset may not survive; that case is recorded, not assumed.
Run: python -B -W ignore tests/test_wk_entry.py -v"""
import ast
import json
import math
import os
import random
import shutil
import subprocess
import sys
import time
import unittest
from fractions import Fraction
from pathlib import Path

HERE = Path(os.environ.get('CL98_WK_UNDER_TEST') or Path(__file__).resolve().parent.parent)
REAL = Path(__file__).resolve().parent.parent
TOOLS = REAL.parent
REV9 = TOOLS / 'tpack_t7r1' / 'rev9'
sys.path.insert(0, str(REV9 / 'tests'))
sys.path.insert(1, str(TOOLS))
sys.path.insert(2, str(HERE))
sys.dont_write_bytecode = True
import fixture_factory as ff  # noqa: E402
import test_launcher_spec as ls  # noqa: E402
import train_entry  # noqa: E402
import run_wk as R  # noqa: E402

H, T7N, BATCH = 1100, 300, 128  # one root of 1,100; the 805 list stands as 0-299 (3 steps, tail 44)
WINDOW = random.Random(11).sample(range(H), 1024)  # 8 steps of 128, unsorted
SHAPE = {'samples': 1024, 'steps': 8, 'warmup': 2}
LIGHTNING_FABRIC = '''"""Stand-in for the one function wk_cpu.py takes from lightning_fabric: the bound data_connector.py line 507 calls it at fit."""
import functools
import os
CALLS = []


def _init(worker_id, rank):
    pass


def _auto_add_worker_init_fn(dataloader, rank):  # the stand-in Lightning's seed_everything sets no PL_SEED_WORKERS; this sets the function as the real one does after a real seed_everything(workers=True)
    CALLS.append(rank)
    if dataloader.worker_init_fn is None:
        dataloader.worker_init_fn = functools.partial(_init, rank=rank)
'''


def namespace(script, names, payload, **extra):
    tree = ast.parse((HERE / script).read_bytes().decode('utf-8'))
    ns = {'PAYLOAD': payload, 'DDIR': payload.get('deploy_dir'), 'WD': payload.get('write_domain'), 'ROOT': payload.get('root'), 'INPUTS': payload.get('inputs'), 'json': json, 'math': math, 'struct': __import__('struct'), 'os': os, 'Fraction': Fraction, 'Refused': ValueError, 'CHUNK': 1 << 20}
    ns.update(extra)
    exec(compile(ast.Module([n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in names], []), script, 'exec'), ns)
    return ns


class Base(unittest.TestCase):
    config = ls.ServerPhaseFlowTests.config
    launch = ls.ServerPhaseFlowTests.launch
    tearDown = ls.ServerPhaseFlowTests.tearDown

    def setUp(self):
        ls.ServerPhaseFlowTests.setUp(self)
        self.fx = ff.Fixture(os.path.join(self.project, 'fxwk'), roots=1, samples=H, shuffle=False)
        self.row_values = dict(self.row_values, devices=[0])
        names = ['b1', 'b1x', 'base', 'rep', 'part', 'rest', 'w2']
        self.application = self.fx.application([dict(self.row_values, run_identity=n, output_dir=os.path.join(self.fx.base, n)) for n in names], name='server_application.json')
        self.window = ff.write_json(os.path.join(self.fx.base, 'wk_window_indices.json'), WINDOW)
        self.t7 = ff.write_json(os.path.join(self.fx.base, 'segment_indices.json'), list(range(T7N)))

    def values(self, indices, epochs, workers=0, **over):
        segment = dict(self.fx.synthetic_values()['segment'], max_epochs=epochs, compare_checkpoint_epochs=[epochs], sample_indices_file=ff.binding(indices))
        values = dict(accelerator='gpu', devices=[0], train_batch_size=BATCH, exp_name='cl98-wk', write_domain=self.fx.base, gpu_allocator_limit_mib=None, train_shuffle=False, drop_last=False, float32_matmul_precision='medium', segment=segment, learning_rate=0.01, load_num_workers=workers)
        values.update(over)
        return values

    def run_entry(self, name, indices, epochs, workers=0, resume=None, extra=()):
        started = time.perf_counter()
        code, report = self.launch('resume' if resume else 'segment', *self.config(name, epochs, resume=resume, **self.values(indices, epochs, workers)), *extra)
        return code, report, {'started_perf_s': started, 'seen_ended_perf_s': time.perf_counter(), 'stdout_bytes': 0, 'stderr_bytes': 0}

    def manifest_sha(self, report):
        return [e for e in ls.lines(report['run_dir'], 'run_events.jsonl') if e.get('kind') == 'dataset_built'][0]['manifest_sha256']

    def payload(self, manifest):
        return {'batch': BATCH, 'root': {'h_count': H}, 'manifest_sha256': manifest, 'window': SHAPE, 'indices': {'window': {'values': WINDOW}, 't7': {'values': list(range(T7N))}}, 'common': {'load_num_workers': 0}}


class TheWindowSegment(Base):
    def test_one_window_epoch_through_the_job_readers(self):
        code, report, clock = self.run_entry('b1', self.window, 1)
        self.assertEqual(code, 0, report)
        ns = namespace('job_wk.py', ('jsonl_of', 'run_checks', 'event_problems', 'window_timing'), self.payload(self.manifest_sha(report)))
        run = {'indices': 'window', 'epochs': 1}
        self.assertEqual(ns['run_checks'](run, {}, report), [])
        events, problems = ns['event_problems'](report, 0)
        self.assertEqual(problems, [], events)
        self.assertEqual(events['sampler']['num_workers'], 0)
        self.assertIs(events['sampler']['persistent_workers'], False)
        if os.name == 'nt':  # Windows perf_counter counts from each process's start, so the entry's clock and this test's cannot be lined up here; on Linux it is one system-wide clock, which test_remote_wk.py checks
            rows = ls.lines(report['run_dir'], 'timing_rank0.jsonl')
            first = rows[0]['end_s'] - rows[0]['batch_s'] - rows[0]['before_batch_s']
            clock = dict(clock, started_perf_s=first - 1.0, seen_ended_perf_s=rows[-1]['end_s'] + 0.5)
        timing = ns['window_timing'](report, clock)
        self.assertEqual(timing['timing'], 'usable', timing)
        self.assertEqual(timing['timed_samples'], 6 * BATCH)
        self.assertGreater(timing['timed_s'], 0)
        self.assertGreater(timing['start_segment_s'], 0)
        exposure = [i for r in ls.lines(report['run_dir'], 'exposure_rank0.jsonl') for i in r['indices']]
        self.assertEqual(exposure, WINDOW, 'the entry takes the window in its drawn order')
        # the readers see what is wrong
        self.assertTrue(ns['event_problems'](report, 2)[1], 'another workers count')
        events_file = os.path.join(report['run_dir'], 'run_events.jsonl')
        kept = open(events_file, 'rb').read()
        rows_e = [json.loads(x) for x in kept.decode('utf-8').splitlines() if x.strip()]
        for e in rows_e:
            if e.get('kind') == 'sampler_record':
                e['persistent_workers'] = True
        os.chmod(events_file, 0o644)
        with open(events_file, 'w', encoding='utf-8', newline='\n') as handle:
            handle.write(''.join(json.dumps(e) + '\n' for e in rows_e))
        self.assertTrue(ns['event_problems'](report, 0)[1], 'persistent workers')
        with open(events_file, 'wb') as handle:
            handle.write(kept)
        self.assertTrue(namespace('job_wk.py', ('jsonl_of', 'event_problems'), self.payload('0' * 64))['event_problems'](report, 0)[1], 'another dataset')
        self.assertTrue(ns['run_checks']({'indices': 't7', 'epochs': 1}, {}, report), 'another list')
        self.assertEqual(ns['window_timing'](report, dict(clock, started_perf_s=clock['seen_ended_perf_s']))['timing'], 'not usable', 'clocks out of line')
        timing_file = os.path.join(report['run_dir'], 'timing_rank0.jsonl')
        rows = ls.lines(report['run_dir'], 'timing_rank0.jsonl')
        os.chmod(timing_file, 0o644)
        with open(timing_file, 'w', encoding='utf-8', newline='\n') as handle:
            handle.write(''.join(json.dumps(r) + '\n' for r in rows[:-1]))
        self.assertEqual(ns['window_timing'](report, clock)['timing'], 'not usable', 'a row missing')

    def test_a_sorted_window_is_another_order_to_the_job(self):
        sorted_path = ff.write_json(os.path.join(self.fx.base, 'sorted.json'), sorted(WINDOW))
        code, report, clock = self.run_entry('b1x', sorted_path, 1)
        self.assertEqual(code, 0, report)
        ns = namespace('job_wk.py', ('jsonl_of', 'run_checks'), self.payload(self.manifest_sha(report)))
        problems = ns['run_checks']({'indices': 'window', 'epochs': 1}, {}, report)
        self.assertTrue([p for p in problems if 'first at position' in p], problems)


class TheVerificationRuns(Base):
    def test_baseline_rep_part_rest_and_their_compares(self):
        code, base, _ = self.run_entry('base', self.t7, 2)
        self.assertEqual(code, 0, base)
        code, rep, _ = self.run_entry('rep', self.t7, 2)
        self.assertEqual(code, 0, rep)
        code, part, _ = self.run_entry('part', self.t7, 1)
        self.assertEqual(code, 0, part)
        origin = [r for r in train_entry.lineage_check.load_lines(part['lineage']) if r['kind'] == 'checkpoint_complete'][0]
        resume = self.fx.resume_values([('part', os.path.dirname(part['lineage']))])
        code, rest, _ = self.run_entry('rest', self.t7, 2, resume=resume, extra=('--resume-checkpoint', origin['checkpoint_path'], '--resume-sha256', origin['checkpoint_sha256'], '--resume-run-id', origin['run_id'], '--resume-root-id', 'part'))
        self.assertEqual(code, 0, rest)
        ns = namespace('job_wk.py', ('jsonl_of', 'run_checks', 'event_problems'), self.payload(self.manifest_sha(base)))
        for report, run, step in ((base, {'indices': 't7', 'epochs': 2}, {}), (rep, {'indices': 't7', 'epochs': 2}, {}), (part, {'indices': 't7', 'epochs': 1}, {}), (rest, {'indices': 't7', 'epochs': 2}, {'parent': 'part'})):
            self.assertEqual(ns['run_checks'](run, step, report), [], report['run_dir'])
            self.assertEqual(ns['event_problems'](report, 0)[1], [], report['run_dir'])
        steps = ls.lines(base['run_dir'], 'step_log_rank0.jsonl')
        self.assertEqual([r['indices_count'] for r in steps], [128, 128, 44] * 2)
        src = str(REV9 / 'src')
        env = dict(os.environ, CUDA_VISIBLE_DEVICES='', PYTHONIOENCODING='utf-8')
        spec = {'mode': 'runs', 'run_a': base['run_dir'], 'run_b': rep['run_dir'], 'lineage_a': base['lineage'], 'lineage_b': rep['lineage'], 'epochs': [1, 2], 'declared': R.COVERAGE}
        done = subprocess.run([sys.executable, '-B', os.path.join(src, 'tpack_compare.py'), '--spec', json.dumps(spec)], capture_output=True, encoding='utf-8', errors='replace', env=env, timeout=300)
        self.assertEqual(done.returncode, 0, done.stdout[-1500:] + done.stderr[-1500:])
        self.assertEqual(json.loads(done.stdout.splitlines()[-1])['differences'], [])
        spec = {'mode': 'resume', 'run_a': base['run_dir'], 'run_b': rest['run_dir'], 'lineage_a': base['lineage'], 'lineage_b': rest['lineage'], 'from_epoch': 2, 'final_epoch': 2, 'root_b': 'rest',
                'bound_roots': [{'root_id': n, 'path': os.path.dirname(r['lineage']), 'lineage_sha256': ff.sha_file(r['lineage'])} for n, r in (('part', part), ('rest', rest))]}
        done = subprocess.run([sys.executable, '-B', os.path.join(src, 'tpack_compare.py'), '--spec', json.dumps(spec)], capture_output=True, encoding='utf-8', errors='replace', env=env, timeout=300)
        self.assertEqual(done.returncode, 0, done.stdout[-1500:] + done.stderr[-1500:])
        # B2b: the order compare of wk_cpu.py, beside the entry's files
        deploy = Path(self.project) / 'deploy_order'
        shutil.copytree(src, deploy, ignore=shutil.ignore_patterns('__pycache__'))
        shutil.copy(HERE / 'wk_cpu.py', deploy / 'wk_cpu.py')
        done = subprocess.run([sys.executable, '-B', str(deploy / 'wk_cpu.py'), 'order', '--run-a', base['run_dir'], '--run-b', rep['run_dir']], capture_output=True, encoding='utf-8', errors='replace', env=env, timeout=300)
        self.assertEqual(done.returncode, 0, done.stdout[-1500:])
        self.assertEqual(json.loads(done.stdout.splitlines()[-1])['problems'], [])
        other = Path(self.project) / 'other_run'
        shutil.copytree(rep['run_dir'], other)
        rows = ls.lines(str(other), 'exposure_rank0.jsonl')
        rows[1]['indices'][0], rows[1]['indices'][1] = rows[1]['indices'][1], rows[1]['indices'][0]
        os.chmod(other / 'exposure_rank0.jsonl', 0o644)
        (other / 'exposure_rank0.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in rows), encoding='utf-8')
        done = subprocess.run([sys.executable, '-B', str(deploy / 'wk_cpu.py'), 'order', '--run-a', base['run_dir'], '--run-b', str(other)], capture_output=True, encoding='utf-8', errors='replace', env=env, timeout=300)
        self.assertEqual(done.returncode, 1, done.stdout[-1500:])
        self.assertTrue(json.loads(done.stdout.splitlines()[-1])['facts']['differences'])


class TheCpuConsumer(Base):
    def consumer(self, workers, manifest=None, sha=None):
        deploy = Path(self.project) / ('deploy_cpu_%d' % workers)
        if not deploy.exists():
            shutil.copytree(str(REV9 / 'src'), str(deploy), ignore=shutil.ignore_patterns('__pycache__'))
            shutil.copy(HERE / 'wk_cpu.py', deploy / 'wk_cpu.py')
            (deploy.parent / 'lf' / 'lightning_fabric' / 'utilities').mkdir(parents=True, exist_ok=True)
            for p in ('lightning_fabric/__init__.py', 'lightning_fabric/utilities/__init__.py'):
                (deploy.parent / 'lf' / p).write_text('')
            (deploy.parent / 'lf' / 'lightning_fabric' / 'utilities' / 'data.py').write_text(LIGHTNING_FABRIC)
        path, config_sha = self.config('b2a-w%d' % workers, 1, **self.values(self.t7, 1, workers))
        env = {k: v for k, v in os.environ.items() if k != 'CL94_LAUNCH_RECORD'}
        env.update(CUDA_VISIBLE_DEVICES='', PYTHONHASHSEED='20261006', PYTHONPATH=str(deploy.parent / 'lf'), PYTHONIOENCODING='utf-8')
        out_path = Path(self.project) / ('consumer_%d_%d.out' % (workers, time.monotonic_ns()))
        with open(out_path, 'wb') as out:  # a file, not a pipe: a worker left behind cannot hold this test on a pipe
            proc = subprocess.Popen([sys.executable, '-B', str(deploy / 'wk_cpu.py'), 'digest', '--config', path, '--config-sha256', sha or config_sha] + (['--expect-manifest', manifest] if manifest else []), stdin=subprocess.DEVNULL, stdout=out, stderr=out, env=env)
            try:
                code = proc.wait(timeout=300)
            except subprocess.TimeoutExpired:
                subprocess.run(['taskkill', '/T', '/F', '/PID', str(proc.pid)], capture_output=True)  # this test's own consumer and its workers, nothing else
                proc.wait()
                return None, 'timeout after 300 s: ' + out_path.read_bytes().decode('utf-8', 'replace')[-1500:]
        text = out_path.read_bytes().decode('utf-8', 'replace')
        lines = [x for x in text.splitlines() if x.startswith('{')]
        return code, (json.loads(lines[-1]) if lines else text[-3000:])

    def test_digest_every_leaf_on_the_entry_path(self):
        code, out = self.consumer(0)
        self.assertEqual(code, 0, out)
        facts = out['facts']
        self.assertEqual((facts['workers'], facts['batch_size'], facts['samples'], facts['indices']), (0, BATCH, H, T7N))
        self.assertEqual([b['indices'] for b in facts['batches']], [list(range(0, 128)), list(range(128, 256)), list(range(256, 300))])
        paths = {leaf[0] for b in facts['batches'] for leaf in b['leaves']}
        self.assertIn('$.cl89_sample_indices', paths)
        self.assertTrue(any(p.startswith('$.input_dict.') for p in paths), sorted(paths)[:10])
        self.assertTrue(all(leaf[1] != 'unknown' for b in facts['batches'] for leaf in b['leaves']))
        self.assertEqual(facts['shuffle_trace']['problems'], [])
        self.assertIn('pl_seed_workers', facts, 'recorded; the stand-in Lightning sets none, the real one sets 1')
        self.assertIn('partial', facts['worker_init_fn'], 'the worker init Lightning adds at fit')
        # the same pass again gives the same digests; the manifest binding shows
        code2, out2 = self.consumer(0, manifest=facts['manifest_sha256'])
        self.assertEqual(code2, 0, out2)
        self.assertEqual([b['digest'] for b in out2['facts']['batches']], [b['digest'] for b in facts['batches']])
        code3, out3 = self.consumer(0, manifest='0' * 64)
        self.assertEqual(code3, 1)
        self.assertTrue([p for p in out3['problems'] if 'manifest' in p], out3['problems'])
        code4, out4 = self.consumer(0, sha='0' * 64)
        self.assertEqual(code4, 1)
        self.assertTrue([p for p in out4['problems'] if 'config SHA' in p], out4['problems'])
        # the job's comparison over two real passes
        ns = namespace('job_wk.py', ('digest_difference',), {})
        self.assertIsNone(ns['digest_difference'](facts['batches'], out2['facts']['batches']))
        changed = json.loads(json.dumps(out2['facts']['batches']))
        changed[1]['leaves'][-1][4] = '0' * 64
        self.assertIsNotNone(ns['digest_difference'](facts['batches'], changed))

    def test_two_workers_where_this_machine_allows(self):
        """Windows starts DataLoader workers by spawn; the server (Linux, Python 3.10) by fork.  A pass here is the comparison on real workers; a failure is recorded as this machine's, not the server's."""
        code0, out0 = self.consumer(0)
        self.assertEqual(code0, 0, out0)
        code2, out2 = self.consumer(2)
        record = {'returncode': code2, 'problems': out2.get('problems') if isinstance(out2, dict) else str(out2)[-1500:]}
        (REAL / 'test_results').mkdir(exist_ok=True)
        (REAL / 'test_results' / 'wk_cpu_two_workers_windows.json').write_text(json.dumps(record, indent=1), encoding='utf-8')
        if code2 != 0:
            self.skipTest('workers on Windows spawn: %s' % str(record['problems'])[:400])
        ns = namespace('job_wk.py', ('digest_difference',), {})
        self.assertIsNone(ns['digest_difference'](out0['facts']['batches'], out2['facts']['batches']))
        self.assertEqual(out2['facts']['workers'], 2)


class TheLeaves(unittest.TestCase):
    def setUp(self):
        sys.path.insert(0, str(HERE))
        import importlib
        self.cpu = importlib.import_module('wk_cpu')
        import numpy
        import torch
        self.np, self.torch = numpy, torch

    def rows(self, value):
        return self.cpu.leaves(value, '$', [], self.torch, self.np)

    def test_every_kind_is_a_row_and_a_change_shows(self):
        np, torch = self.np, self.torch
        batch = {'batch_size': 3, 'input_dict': {'obj': torch.arange(6, dtype=torch.float32).reshape(3, 2), 'mask': torch.tensor([True, False, True]), 'center': np.ones((3, 2), dtype=np.float32), 'ids': np.array(['a', 'bb', 'c']), 'objs': np.array(['x', 1, None], dtype=object),
                                                 'scen': ['s1', 's2', 's3'], 'v': 1.5, 'n': None, 'i': np.int64(3), 'b': b'raw'}, 'cl89_sample_indices': [0, 1, 2]}
        rows = self.rows(batch)
        kinds = {r[0]: r[1] for r in rows}
        self.assertEqual(kinds['$.input_dict.obj'], 'tensor')
        self.assertEqual(kinds['$.input_dict.center'], 'ndarray')
        self.assertEqual(kinds['$.input_dict.objs'], 'ndarray_object')
        self.assertEqual((kinds['$.input_dict.objs[0]'], kinds['$.input_dict.objs[1]'], kinds['$.input_dict.objs[2]']), ('str', 'int', 'NoneType'))
        self.assertEqual(kinds['$.input_dict.i'], 'np_scalar')
        self.assertEqual(kinds['$.input_dict.v'], 'float')
        self.assertEqual(kinds['$.input_dict.b'], 'bytes')
        self.assertEqual(kinds['$.cl89_sample_indices[2]'], 'int')
        whole = self.cpu.batch_rows(batch, torch, np)[1]
        for change in (lambda b: b['input_dict']['obj'].__setitem__((0, 0), 9.0), lambda b: b['input_dict'].__setitem__('obj', b['input_dict']['obj'].double()), lambda b: b['input_dict'].__setitem__('mask', b['input_dict']['mask'][:2]),
                       lambda b: b['input_dict'].pop('n'), lambda b: b['input_dict']['scen'].__setitem__(1, 's9'), lambda b: b['input_dict'].__setitem__('v', 1.5000001), lambda b: b['input_dict'].__setitem__('center', np.ones((2, 3), dtype=np.float32)),
                       lambda b: b['input_dict'].__setitem__('objs', np.array(['x', 2, None], dtype=object)), lambda b: b.__setitem__('cl89_sample_indices', [0, 2, 1]), lambda b: b['input_dict'].__setitem__('i', np.int32(3))):
            other = {'batch_size': 3, 'input_dict': dict(batch['input_dict'], obj=batch['input_dict']['obj'].clone(), scen=list(batch['input_dict']['scen'])), 'cl89_sample_indices': list(batch['cl89_sample_indices'])}
            change(other)
            self.assertNotEqual(self.cpu.batch_rows(other, torch, np)[1], whole)
        same = {'batch_size': 3, 'input_dict': dict(batch['input_dict']), 'cl89_sample_indices': [0, 1, 2]}
        self.assertEqual(self.cpu.batch_rows(same, torch, np)[1], whole)
        self.assertNotEqual(self.cpu.batch_rows({'x': {}}, torch, np)[1], self.cpu.batch_rows({}, torch, np)[1], 'an empty dict is a row of its own')
        t = torch.arange(4, dtype=torch.float32)
        self.assertNotEqual(self.cpu.batch_rows({'x': t}, torch, np)[1], self.cpu.batch_rows({'x': t.view(torch.int32)}, torch, np)[1], 'the same bytes under another dtype')

    def test_what_cannot_be_read_stops(self):
        torch, np = self.torch, self.np
        with self.assertRaises(self.cpu.UnknownLeaf):
            self.rows({'x': torch.ones(2, dtype=torch.bfloat16)})
        with self.assertRaises(self.cpu.UnknownLeaf):
            self.rows({'x': object()})
        with self.assertRaises(self.cpu.UnknownLeaf):
            self.rows({1: 2})
        with self.assertRaises(self.cpu.UnknownLeaf):
            self.rows({'x': {1, 2}})


class TheReadBack(Base):
    """A: t8_readback.py as T8 shipped it, over a run of this entry, judged by job_rb.py's reader: what passes, and each fact that must not."""

    def test_readback_output_through_the_job_reader(self):
        code, report, _ = self.run_entry('b1', self.window, 1)
        self.assertEqual(code, 0, report)
        rows = train_entry.lineage_check.load_lines(report['lineage'])
        start = [r for r in rows if r['kind'] == 'run_start'][0]
        done = [r for r in rows if r['kind'] == 'checkpoint_complete'][0]
        spec = {'checkpoint': done, 'run_start': start, 'run_dir': report['run_dir'], 'seed': 20261006, 'rng_sources': ['python', 'numpy', 'torch', 'loader_generator'], 'roots': [{'root_id': r['root_id'], 'file_list': os.path.join(r['h5_dir'], 'file_list.pkl')} for r in self.fx.roots]}
        deploy = Path(self.project) / 'deploy_rb'
        shutil.copytree(str(REV9 / 'src'), str(deploy), ignore=shutil.ignore_patterns('__pycache__'))
        shutil.copy(TOOLS / 'tpack_t8r2' / 't8_readback.py', deploy / 't8_readback.py')
        env = dict(os.environ, CUDA_VISIBLE_DEVICES='', PYTHONIOENCODING='utf-8')
        out = subprocess.run([sys.executable, '-B', str(deploy / 't8_readback.py'), '--spec', json.dumps(spec)], capture_output=True, encoding='utf-8', errors='replace', env=env, timeout=600)
        self.assertEqual(out.returncode, 0, out.stdout[-1500:] + out.stderr[-1500:])
        result = json.loads(out.stdout.splitlines()[-1])
        inputs = {'steps': done['global_step'], 'samples': H, 'roots': spec['roots'], 'rng_sources': spec['rng_sources']}
        ns = namespace('job_rb.py', ('result_problems',), {'inputs': inputs})
        self.assertEqual(ns['result_problems'](0, result), [], result)
        for label, rc, changed in (('exit', 1, result), ('no output', 0, None), ('a problem', 0, dict(result, problems=['x'])),
                                   ('another step', 0, dict(result, state=dict(result['state'], facts=dict(result['state']['facts'], global_step=1)))),
                                   ('not replayed', 0, dict(result, order=dict(result['order'], facts=dict(result['order']['facts'], replayed=False)))),
                                   ('order differs', 0, dict(result, order=dict(result['order'], facts=dict(result['order']['facts'], order_equal=False)))),
                                   ('fewer samples', 0, dict(result, order=dict(result['order'], facts=dict(result['order']['facts'], samples=H - 1)))),
                                   ('other RNG sources', 0, dict(result, state=dict(result['state'], facts=dict(result['state']['facts'], rng_sources=['numpy']))))):
            self.assertTrue(ns['result_problems'](rc, changed), label)
        self.assertTrue([p for p in ns['result_problems'](None, result) if 'may still be running' in p])


if __name__ == '__main__':
    unittest.main()

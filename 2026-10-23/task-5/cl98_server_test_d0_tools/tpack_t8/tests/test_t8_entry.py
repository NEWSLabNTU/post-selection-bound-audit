# -*- coding: utf-8 -*-
"""CL v0.98 T8 on the rev9 entry, bytes unchanged: the real launcher, config checks, train_entry, budget path, checkpoint publisher and ledger semantics on loopback, with the stand-ins of rev9/tests for the model and Lightning.  The job's real readers and the real read-back step run over what the entry writes.
This proves the mechanism with 20 synthetic roots.  It proves nothing about the real list: the real mapping, 5,515 steps and tail 40 can only be shown by the final materials on the server.
Run: python -B -W ignore tests/test_t8_entry.py -v (from anywhere; about two minutes)."""
import ast
import hashlib
import importlib.util
import json
import math
import os
import shutil
import socket
import stat
import struct
import sys
import tempfile
import time
import unittest
from pathlib import Path

HERE = Path(os.environ.get('CL98_T8_UNDER_TEST') or Path(__file__).resolve().parent.parent)
REAL = Path(__file__).resolve().parent.parent
TOOLS = REAL.parent
REV9 = TOOLS / 'tpack_t7r1' / 'rev9'
sys.path.insert(0, str(REV9 / 'tests'))
sys.path.insert(1, str(TOOLS))
sys.path.insert(2, str(HERE))
sys.dont_write_bytecode = True
import fixture_factory as ff  # noqa: E402
import entry_budget as eb  # noqa: E402
import entry_config as ec  # noqa: E402
import test_launcher_spec as ls  # noqa: E402
import train_entry  # noqa: E402
import run_t8 as R  # noqa: E402

ROOTS, PER_ROOT = 20, 66  # 1,320 samples: with batch 128, 11 steps and a tail of 40, the shape of the real list on a small scale
SAMPLES = ROOTS * PER_ROOT
TEMPLATE = json.loads((REAL / 'RUN_CONFIG_TEMPLATE_T8.json').read_bytes().decode('utf-8'))
T1 = json.loads((TOOLS.parent / R.T1R2 / 'files' / 't1_config.json').read_bytes().decode('utf-8'))
ENTRIES = json.loads((TOOLS.parent / R.ENTRIES_REL).read_bytes().decode('utf-8'))
SP = {'project_root': '/p', 'interpreter': '/p/python', 'unitraj_root': '/p/ur', 'deploy_dir': '/p/code/t8', 'write_domain': '/p/runtime/t8', 'socket': '/p/s.sock', 'cache_path': '/p/data'}


def job_namespace(payload, ddir):
    """The job's own functions, from its text, with its module-level names set by hand: a stand-in writer must not hide a field the real entry names differently."""
    tree = ast.parse((HERE / 'job_t8.py').read_bytes().decode('utf-8'))
    names = {'jsonl_of', 'hash_file', 'environment_problem', 'step_problems', 'exposure_problems', 'identity_problems', 'event_problems', 'lineage_problems', 'budget_problems', 'measure', 'acceptance', 'run_config'}
    ns = {'PAYLOAD': payload, 'DDIR': ddir, 'WD': payload.get('write_domain'), 'ROOTS': payload['roots'], 'json': json, 'math': math, 'struct': struct, 'os': os, 'hashlib': hashlib, 'CHUNK': 1 << 20, 'Refused': ValueError}
    exec(compile(ast.Module([n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in names], []), 'job_readers', 'exec'), ns)
    return ns


def readback_module():
    spec = importlib.util.spec_from_file_location('t8_readback', HERE / 't8_readback.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Base(unittest.TestCase):
    config = ls.ServerPhaseFlowTests.config
    launch = ls.ServerPhaseFlowTests.launch
    tearDown = ls.ServerPhaseFlowTests.tearDown

    def setUp(self):
        ls.ServerPhaseFlowTests.setUp(self)
        self.fx = ff.Fixture(os.path.join(self.project, 'fxfull'), roots=ROOTS, samples=PER_ROOT, shuffle=False)
        self.row_values = dict(self.row_values, devices=[0])
        self.application = self.fx.application([dict(self.row_values, run_identity='t8-full', output_dir=os.path.join(self.fx.base, 't8-full'))], name='server_application.json')
        self.indices = ff.write_json(os.path.join(self.fx.base, 'indices_full.json'), list(range(SAMPLES)))
        self.ddir = os.path.join(self.project, 'deploy')
        os.makedirs(os.path.join(self.ddir, 'frozen'))
        shutil.copy(self.fx.frozen_path, os.path.join(self.ddir, 'frozen', 'frozen_h_manifest.jsonl'))

    def run_full(self, **over):
        segment = dict(self.fx.synthetic_values()['segment'], max_epochs=1, compare_checkpoint_epochs=[1], sample_indices_file=ff.binding(self.indices))
        values = dict(accelerator='gpu', devices=[0], train_batch_size=128, exp_name='fixed', write_domain=self.fx.base, gpu_allocator_limit_mib=None, train_shuffle=False, drop_last=False, float32_matmul_precision='medium', segment=segment, learning_rate=0.01)
        values.update(over)
        code, report = self.launch('segment', *self.config('t8-full', 1, **values))
        return code, report

    def payload(self):
        return {'samples': SAMPLES, 'batch': 128, 'roots': [{'root_id': r['root_id'], 'h_count': r['h_count']} for r in self.fx.roots], 'common': {'seed': 20261006, 'load_num_workers': 0, 'approved_environment_exceptions': []}}


class TheSegmentPathExpressesOneWholeEpoch(Base):
    def test_one_epoch_every_root_batch_128_checkpoint_epoch_1(self):
        code, report = self.run_full()
        self.assertEqual(code, 0, report)
        self.assertEqual(report['completed_epochs'], 1)
        steps = ls.lines(report['run_dir'], 'step_log_rank0.jsonl')
        self.assertEqual(len(steps), math.ceil(SAMPLES / 128))
        self.assertEqual([r['indices_count'] for r in steps], [128] * 10 + [40], 'the tail the DataLoader really gave')
        exposure = [i for r in ls.lines(report['run_dir'], 'exposure_rank0.jsonl') for i in r['indices']]
        self.assertEqual(exposure, list(range(SAMPLES)), 'each sample once, in the bound order')
        with open(os.path.join(report['run_dir'], 'coverage.json'), encoding='utf-8') as handle:
            coverage = json.load(handle)
        self.assertEqual(coverage['tail_batch'], {'sizes': [40]})
        self.assertEqual(coverage['checkpoint_save_restore']['saved_epochs'], [1])
        rows = train_entry.lineage_check.load_lines(report['lineage'])
        done = [r for r in rows if r['kind'] == 'checkpoint_complete']
        self.assertEqual([(r['epoch'], r['global_step']) for r in done], [(1, 11)])
        kinds = [r['kind'] for r in ls.lines(report['run_dir'], 'run_events.jsonl')]
        self.assertEqual(kinds.count('gpu_memory_peak'), 1, 'recorded with no limit')
        self.assertEqual(kinds.count('gpu_allocator_limit'), 0)
        status = self.sched.status()
        self.assertEqual({r['task_id']: r['state'] for r in status['reservations']}, {'autobot_training:t8-full': 'COMMITTED'})

    def test_the_job_readers_pass_on_what_the_entry_wrote(self):
        code, report = self.run_full()
        self.assertEqual(code, 0, report)
        ns = job_namespace(self.payload(), self.ddir)
        steps = ls.lines(report['run_dir'], 'step_log_rank0.jsonl')
        self.assertEqual(ns['step_problems'](steps), [])
        problems, facts = ns['exposure_problems'](report['run_dir'])
        self.assertEqual(problems, [])
        self.assertEqual((facts['samples_exposed'], facts['distinct'], facts['rows']), (SAMPLES, SAMPLES, 11))
        problems, facts = ns['identity_problems'](report['run_dir'])
        self.assertEqual(problems, [])
        self.assertEqual(sorted(facts['samples_per_root'].values()), [PER_ROOT] * ROOTS)
        problems, events = ns['event_problems'](report['run_dir'], 128)
        self.assertEqual(problems, [])
        self.assertEqual(events['manifest_sha256'], facts['manifest_sha256'])
        self.assertEqual(ns['lineage_problems'](report, facts['manifest_sha256'])[0], [])
        problems, record = ns['budget_problems'](report, {'reservation': self.row_values['budget_reservation_bytes']})
        self.assertEqual(problems, [], record)
        why, record, row, start = ns['acceptance']({'reservation': self.row_values['budget_reservation_bytes']}, report)
        self.assertEqual([w for w in why if not w.startswith('environment')], [], record)
        started = (time.perf_counter() - 600)
        measured = ns['measure'](report, [], {'started_perf_s': started, 'seen_ended_perf_s': time.perf_counter(), 'stdout_bytes': 1, 'stderr_bytes': 2})
        self.assertEqual(measured['timing'], 'usable', measured)
        self.assertEqual(measured['samples'], SAMPLES)
        self.assertGreater(measured['start_segment_s'], 0)
        self.assertGreaterEqual(measured['finish_segment_s'], 0)
        self.assertGreater(measured['epoch_segment_s'], 0)

    def test_the_read_back_step_on_what_the_entry_wrote(self):
        code, report = self.run_full()
        self.assertEqual(code, 0, report)
        rows = train_entry.lineage_check.load_lines(report['lineage'])
        start = [r for r in rows if r['kind'] == 'run_start'][0]
        done = [r for r in rows if r['kind'] == 'checkpoint_complete'][0]
        spec = {'checkpoint': done, 'run_start': start, 'run_dir': report['run_dir'], 'seed': 20261006, 'rng_sources': ['python', 'numpy', 'torch', 'loader_generator'], 'roots': [{'root_id': r['root_id'], 'file_list': os.path.join(r['h5_dir'], 'file_list.pkl')} for r in self.fx.roots]}
        rb = readback_module()
        import numpy
        import torch
        problems, facts = rb.check_state(torch, spec)
        self.assertEqual(problems, [], facts)
        self.assertEqual(facts['meta']['epoch_completed'], 1)
        self.assertEqual(facts['global_step'], 11)
        for key in ('state_dict', 'optimizer_states', 'lr_schedulers', 'cl89_rng', 'cl89_meta'):
            self.assertIn(key, facts['keys'])
        problems, facts = rb.replay_order(numpy, spec)
        self.assertEqual(problems, [], facts)
        self.assertEqual((facts['replayed'], facts['samples'], facts['order_equal']), (True, SAMPLES, True))
        # the GPU path saves one source more: its absence shows
        problems, _ = rb.check_state(torch, dict(spec, rng_sources=list(R.RNG_SOURCES)))
        self.assertTrue([p for p in problems if 'RNG sources' in p], problems)
        # another seed does not replay
        problems, facts = rb.replay_order(numpy, dict(spec, seed=20261007))
        self.assertTrue(problems)
        self.assertFalse(facts['replayed'])
        # the entry's own recovery check runs: another binding shows
        problems, _ = rb.check_state(torch, dict(spec, run_start=dict(start, binding_config_sha256='0' * 64)))
        self.assertTrue([p for p in problems if 'binding_config_sha256 differs' in p], problems)
        problems, _ = rb.check_state(torch, dict(spec, seed=20261007))
        self.assertTrue([p for p in problems if 'seed differs' in p], problems)
        # the saved step and identity against the completion line
        problems, _ = rb.check_state(torch, dict(spec, checkpoint=dict(done, global_step=99)))
        self.assertTrue([p for p in problems if 'global step differs' in p], problems)
        problems, _ = rb.check_state(torch, dict(spec, checkpoint=dict(done, root_id='x')))
        self.assertTrue([p for p in problems if 'identity differs' in p], problems)
        # the recorded states bind each shuffle
        events = os.path.join(report['run_dir'], 'run_events.jsonl')
        kept = open(events, encoding='utf-8').read()
        os.chmod(events, 0o644)
        rows_e = [json.loads(x) for x in kept.splitlines()]
        trace = [e for e in rows_e if e.get('kind') == 'shuffle_trace'][0]
        trace['calls'][3]['state_after'] = 'x'
        with open(events, 'w', encoding='utf-8', newline='\n') as handle:
            handle.write(''.join(json.dumps(e) + '\n' for e in rows_e))
        problems, _ = rb.replay_order(numpy, spec)
        self.assertTrue([p for p in problems if 'after its shuffle' in p], problems)
        trace['calls'][3]['state_after'] = trace['calls'][4]['state_before']
        trace['calls'][4]['state_before'] = 'y'
        with open(events, 'w', encoding='utf-8', newline='\n') as handle:
            handle.write(''.join(json.dumps(e) + '\n' for e in rows_e))
        problems, _ = rb.replay_order(numpy, spec)
        self.assertTrue([p for p in problems if 'before its shuffle' in p], problems)
        trace['calls'].pop()
        with open(events, 'w', encoding='utf-8', newline='\n') as handle:
            handle.write(''.join(json.dumps(e) + '\n' for e in rows_e))
        problems, _ = rb.replay_order(numpy, spec)
        self.assertTrue([p for p in problems if 'shuffle calls' in p], problems)
        with open(events, 'w', encoding='utf-8', newline='\n') as handle:
            handle.write(kept)
        # a tampered manifest order shows
        manifest = os.path.join(report['run_dir'], 'sample_manifest.jsonl')
        lines = open(manifest, encoding='utf-8').read().splitlines()
        os.chmod(manifest, 0o644)
        with open(manifest, 'w', encoding='utf-8', newline='\n') as handle:
            handle.write('\n'.join([lines[1], lines[0]] + lines[2:]) + '\n')
        problems, facts = rb.replay_order(numpy, spec)
        self.assertTrue([p for p in problems if 'position 0' in p], problems)
        # a wrong checkpoint shows
        path = done['checkpoint_path']
        os.chmod(path, 0o644)
        with open(path, 'ab') as handle:
            handle.write(b'x')
        problems, _ = rb.check_state(torch, spec)
        self.assertTrue([p for p in problems if 'differs from its completion' in p], problems)

    def test_a_list_short_of_the_whole_is_seen_by_the_job_not_the_entry(self):
        """The entry takes any list: the whole-list rule sits in the tool, which is why the job compares the exposure with N."""
        short = ff.write_json(os.path.join(self.fx.base, 'indices_short.json'), list(range(SAMPLES - 1)))
        segment = dict(self.fx.synthetic_values()['segment'], max_epochs=1, compare_checkpoint_epochs=[1], sample_indices_file=ff.binding(short))
        code, report = self.run_full(segment=segment)
        self.assertEqual(code, 0, report)
        ns = job_namespace(self.payload(), self.ddir)
        self.assertTrue(ns['exposure_problems'](report['run_dir'])[0])
        self.assertTrue(ns['step_problems'](ls.lines(report['run_dir'], 'step_log_rank0.jsonl')))

    def test_a_list_out_of_order_is_seen_by_the_job(self):
        order = list(range(SAMPLES))
        order[0], order[1] = order[1], order[0]
        swapped = ff.write_json(os.path.join(self.fx.base, 'indices_swapped.json'), order)
        segment = dict(self.fx.synthetic_values()['segment'], max_epochs=1, compare_checkpoint_epochs=[1], sample_indices_file=ff.binding(swapped))
        code, report = self.run_full(segment=segment)
        self.assertEqual(code, 0, report)
        ns = job_namespace(self.payload(), self.ddir)
        problems, _ = ns['exposure_problems'](report['run_dir'])
        self.assertTrue([p for p in problems if 'position 0' in p], problems)

    def test_a_missing_root_is_refused_before_any_byte(self):
        values = {'train_roots': self.fx.roots[:-1]}
        code, report = self.run_full(**values)
        self.assertEqual(code, train_entry.EXIT_MEMBERSHIP, report)
        self.assertFalse(os.path.exists(os.path.join(self.fx.base, 't8-full')))
        self.assertEqual(self.sched.status()['reservations'], [])


class TheRealConfig(unittest.TestCase):
    """The real T8 config rule through the real config checks, with nothing on disk."""

    def values(self, **over):
        roots = [{'batch': '%04d' % (i + 1), 'root_id': 'train-s02-batch-%04d-autobot-full' % (i + 1), 'h5_dir': '/p/data/h5/train-s02-batch-%04d-autobot-full' % (i + 1), 'train_data_path': 'data/train-s02-batch-%04d-autobot-full/h5' % (i + 1), 'h_count': 100, 'artifact_sha256': '%064x' % i} for i in range(20)]
        deploy = {n: {'sha256': 'a' * 64} for n in ('train_entry.py', 'entry_launcher.py', 'job_t8.py', 't8_readback.py')}
        payload = R.job_payload(SP, TEMPLATE, T1, ENTRIES, deploy, roots)
        ns = job_namespace(payload, SP['deploy_dir'])
        ctx = {'frozen_sha': {'test_application.json': 'a' * 64, 'frozen_h_manifest.jsonl': 'b' * 64, 'frozen_roots.json': 'c' * 64, 'segment_indices.json': 'd' * 64}}
        doc = ns['run_config'](payload['runs'][0], ctx)
        for key, value in over.items():
            doc['fields'][key]['value'] = value
        return doc, payload

    def test_resolves_in_the_segment_path(self):
        doc, payload = self.values()
        values = ec.resolve(doc, 'segment')
        ec.check_flow(values, 'segment', 'segment')
        self.assertEqual(values['segment']['max_epochs'], 1)
        self.assertEqual(values['segment']['compare_checkpoint_epochs'], [1])
        self.assertEqual(values['train_batch_size'], 128)
        self.assertEqual(len(values['train_roots']), 20)
        self.assertEqual(values['max_epochs'], 100, 'the ruled 100 stays in the config; the segment sets this run')
        for key, want in (('float32_matmul_precision', 'medium'), ('precision', '32-true'), ('load_num_workers', 0), ('learning_rate', 0.00075), ('lr_scale_with_batch', False), ('accumulate_grad_batches', 1), ('seed', 20261006), ('logger', 'none'), ('profiler', 'none'), ('train_shuffle', False), ('drop_last', False), ('gpu_allocator_limit_mib', None), ('run_phase', 'server_test'), ('strategy', 'auto'), ('debug', False)):
            self.assertEqual(values[key], want, key)
        self.assertEqual(values['devices'], [0])

    def test_f_only_fields_stay_pending_declared_and_are_resolved_for_a_test_run(self):
        doc, _ = self.values()
        for name in ec.STAGE_F_ONLY:
            self.assertEqual(doc['fields'][name]['value'], ec.PENDING, name)
        values = ec.resolve(doc, 'segment')
        self.assertIsNone(values['first_seed_lineage_sha256'])
        self.assertEqual(values['preregistered_recovery_reasons'], [])
        self.assertNotIn('formal_stage_cap_bytes', values)

    def test_a_filled_f_only_field_is_refused(self):
        for name, value in (('first_seed_lineage_sha256', None), ('preregistered_recovery_reasons', ['x'])):
            doc, _ = self.values(**{name: value})
            with self.assertRaises(ec.ConfigRefused):
                ec.resolve(doc, 'segment')

    def test_the_train_flow_and_formal_stay_refused(self):
        doc, _ = self.values()
        values = ec.resolve(doc, 'train')
        with self.assertRaises(ec.ConfigRefused):
            ec.check_flow(values, 'train', 'train')
        doc, _ = self.values(run_phase='formal')
        with self.assertRaises(ec.ConfigRefused):
            ec.check_flow(ec.resolve(doc, 'segment'), 'segment', 'segment')

    def test_another_batch_or_accumulation_stays_refused(self):
        for key, value in (('train_batch_size', 256), ('accumulate_grad_batches', 2), ('lr_scale_with_batch', True)):
            doc, _ = self.values(**{key: value})
            with self.assertRaises(ec.ConfigRefused):
                ec.check_flow(ec.resolve(doc, 'segment'), 'segment', 'segment')

    def test_the_template_differs_from_rev9_in_one_source_note_only(self):
        rev9 = json.loads((REV9 / 'RUN_CONFIG_TEMPLATE_v2.json').read_bytes().decode('utf-8'))
        ours = json.loads((REAL / 'RUN_CONFIG_TEMPLATE_T8.json').read_bytes().decode('utf-8'))
        self.assertEqual({k: v for k, v in ours.items() if k != 'fields'}, {k: v for k, v in rev9.items() if k != 'fields'})
        differs = [k for k in ours['fields'] if ours['fields'][k] != rev9['fields'][k]]
        self.assertEqual(differs, ['gpu_allocator_limit_mib'])
        self.assertEqual({k: v for k, v in ours['fields'][differs[0]].items() if k != 'source'}, {k: v for k, v in rev9['fields'][differs[0]].items() if k != 'source'})
        self.assertIn('RULINGS_2026-11-02_0940', ours['fields'][differs[0]]['source'])

    def test_the_entry_bytes_are_the_ones_t7_ran(self):
        src = REV9 / 'src'
        self.assertEqual({n: hashlib.sha256((src / n).read_bytes()).hexdigest() for n in R.import_closure(src)}, R.REV9_SHA)

    def test_the_whole_list_at_full_size(self):
        data = R.indices_bytes()
        rows = json.loads(data)
        self.assertEqual((len(rows), rows[0], rows[-1]), (705832, 0, 705831))
        self.assertLess(len(data), 8 << 20)
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, 'i.json')
            with open(path, 'wb') as handle:
                handle.write(data)
            loaded = train_entry.load_segment_indices({'segment': {'sample_indices_file': {'path': path, 'sha256': hashlib.sha256(data).hexdigest()}}})
        self.assertEqual(loaded, rows)
        self.assertEqual((math.ceil(len(rows) / 128), len(rows) % 128), (R.EXPECTED_STEPS, R.EXPECTED_TAIL))

    def test_the_real_loader_gives_5515_and_40_over_range(self):
        """The arithmetic through the real torch samplers.  Not the real data: that is for the run."""
        from torch.utils.data import BatchSampler, SequentialSampler
        sizes = [len(b) for b in BatchSampler(SequentialSampler(range(705832)), 128, False)]
        self.assertEqual((len(sizes), sizes[-1], set(sizes[:-1])), (5515, 40, {128}))


class TheBudget(unittest.TestCase):
    """T7's log reserve would have stopped the run, at the first write of the manifest; the bound one holds the same bytes.  The real guard and writer, with the fixture backend."""
    MANIFEST = 143 * 1000 * 1000

    def write(self, log_reserve):
        with tempfile.TemporaryDirectory() as tmp:
            root = os.path.join(tmp, 'r')
            backend = eb.FixtureBudgetBackend(root, free_bytes=9_000_000_000_000)
            limits = eb.BudgetLimits(R.RESERVATION, R.SUB_RESERVES['budget_save_hard_limit_bytes'], log_reserve, R.SUB_RESERVES['budget_recovery_copy_reserve_bytes'], R.SUB_RESERVES['budget_failure_retention_reserve_bytes'], R.SUB_RESERVES['budget_verification_reserve_bytes'])
            guard = eb.BudgetGuard(limits, backend, os.path.join(root, 'budget_log.jsonl'))
            files = eb.ControlledFiles(root, guard)
            guard.open(files)
            files.make_root()
            files.write_new(os.path.join(root, 'sample_manifest.jsonl'), b'x' * self.MANIFEST)
            for i in range(5515):
                files.append_row(os.path.join(root, 'exposure_rank0.jsonl'), {'indices': list(range(700000, 700128))})
            guard.before_save(1)
            return guard.spent['log']

    def test_the_t7_reserve_stops_at_the_manifest(self):
        with self.assertRaises(eb.BudgetStop):
            self.write(64 << 20)

    def test_the_bound_reserve_holds_a_whole_epoch_and_a_save(self):
        self.assertLess(self.write(R.SUB_RESERVES['budget_log_reserve_bytes']), R.SUB_RESERVES['budget_log_reserve_bytes'])


if __name__ == '__main__':
    unittest.main()

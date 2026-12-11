"""Stand-in integration: walks train_entry.py through stand-in Lightning, OmegaConf and h5py, reading fixture data through the
REAL bound base_dataset.py.  It does not cover the real H5 read, a real Lightning version or a GPU.  CPU torch only."""
import json
import os
import random
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

import numpy as np

import fixture_factory as ff
import compare_runs as cr
import entry_checkpoint as ck
import entry_determinism as ed
import lineage_check as lc
import train_entry

ENV_KEYS = ('CL89_STANDIN_STOP_AFTER_EPOCHS', 'CL89_STANDIN_STOP_AFTER_STEPS', 'CL89_STANDIN_PREFETCH',
            'CL89_STANDIN_DROP_SCHEDULER_STEP', 'CL89_STANDIN_NONDET_AT_BATCH', 'CL94_STANDIN_PRECISION_RESOLVES_TO',
            'CL94_STANDIN_EXTRA_MODEL_CHECKPOINT', 'CL94_LAUNCH_RECORD')
SEGMENT = {'train_batch_size': 1}


def run(path, sha, *extra, mode='test', sub='train', env=None):
    argv = ['--mode', mode, '--config', path, '--config-sha256', sha]
    if sub and mode == 'test':
        argv += ['--test-submode', sub]
    argv += list(extra)
    clean = {k: v for k, v in os.environ.items() if k not in ENV_KEYS}
    clean.update(env or {})
    with mock.patch.dict(os.environ, clean, clear=True):
        return ff.capture(train_entry.main, argv)


def lines(run_dir, name):
    with open(os.path.join(run_dir, name), encoding='utf-8') as handle:
        return [json.loads(x) for x in handle]


def events(run_dir, kind=None):
    rows = lines(run_dir, 'run_events.jsonl')
    return [r for r in rows if kind is None or r['kind'] == kind]


class FlowBase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl89')
        self.fx = ff.Fixture(os.path.join(self.tmp.name, 'fx'))

    def tearDown(self):
        self.tmp.cleanup()

    def pl(self):
        import pytorch_lightning as pl
        return pl

    def train(self, epochs=2, **config):
        path, sha = self.fx.write_config(**config)
        code, payload = run(path, sha, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': str(epochs)})
        self.assertEqual(code, 0, payload)
        return payload


class ControlFlowTests(FlowBase):
    def test_cli_modes_exist(self):
        parser_modes = train_entry.entry_config.MODES
        self.assertEqual(set(parser_modes), {'train', 'resume', 'segment', 'test'})
        path, sha = self.fx.write_config()
        code, payload = run(path, sha, sub=None)
        self.assertEqual(code, train_entry.EXIT_CONFIG)
        self.assertIn('--test-submode', payload['refused'])

    def test_config_sha_mismatch_refused(self):
        path, _ = self.fx.write_config()
        code, payload = run(path, '0' * 64)
        self.assertEqual(code, train_entry.EXIT_CONFIG)
        self.assertIn('differs', payload['refused'])

    def test_formal_phase_refused(self):
        path, sha = self.fx.write_formal_config(overrides=SEGMENT)
        for mode in ('train', 'segment'):
            code, payload = run(path, sha, mode=mode)
            self.assertEqual(code, train_entry.EXIT_FORMAL, payload)
            self.assertIn('run_phase formal is refused', payload['refused'][0])
        self.assertFalse(os.path.exists(os.path.join(self.fx.base, 'out_formal')))

    def test_flow_no_val_dataset_no_val_loader(self):
        import unitraj_probe
        payload = self.train()
        calls = unitraj_probe.build_calls()
        self.assertTrue(calls)
        self.assertTrue(all(c['val'] is False for c in calls))
        self.assertIsNone(self.pl().LAST['val_dataloaders'])
        self.assertIsNone(self.pl().LAST['datamodule'])
        self.assertTrue(self.pl().LAST['fit_called'])
        self.assertEqual(payload['completed_epochs'], 2)

    def test_trainer_kwargs_sanity_zero(self):
        self.train()
        kwargs = self.pl().LAST['kwargs']
        self.assertEqual(kwargs['num_sanity_val_steps'], 0)
        self.assertEqual(kwargs['max_epochs'], 100)
        self.assertEqual(kwargs['strategy'], 'auto')
        self.assertEqual(kwargs['gradient_clip_val'], 5)
        self.assertIs(kwargs['logger'], False)
        for name in ('val_check_interval', 'check_val_every_n_epoch', 'limit_train_batches', 'limit_val_batches', 'max_steps'):
            self.assertNotIn(name, kwargs)

    def test_trainer_deterministic_true(self):
        import torch
        self.train()
        kwargs = self.pl().LAST['kwargs']
        self.assertIs(kwargs['deterministic'], True)
        self.assertIs(kwargs['benchmark'], False)
        self.assertTrue(torch.are_deterministic_algorithms_enabled())
        self.assertFalse(torch.is_deterministic_algorithms_warn_only_enabled())

    def test_train_mode_ckpt_path_none(self):
        self.train()
        self.assertIsNone(self.pl().LAST['ckpt_path'])

    def test_callback_monitor_none_saves_every_epoch(self):
        payload = self.train(epochs=3)
        publisher = [c for c in self.pl().LAST['kwargs']['callbacks'] if isinstance(c, self.pl().callbacks.Checkpoint)][0]
        self.assertIsNone(publisher.monitor)
        self.assertEqual(publisher.save_top_k, -1)
        self.assertEqual(publisher.every_n_epochs, 1)
        rows = lc.checkpoints(lc.load_lines(payload['lineage']))
        self.assertEqual([r['epoch'] for r in rows], [1, 2, 3])
        for row in rows:
            self.assertEqual(lc.sha256_file(row['checkpoint_path']), row['checkpoint_sha256'])

    def test_callback_never_deletes(self):
        import torch
        self.train(epochs=1)
        plugin = self.pl().LAST['kwargs']['plugins'][0]
        with self.assertRaises(train_entry.entry_budget.BudgetStop):
            plugin.remove_checkpoint('x')
        for name in ('entry_checkpoint.py', 'train_entry.py'):
            source = open(os.path.join(ff.ROOT, name), encoding='utf-8').read()
            for word in ('os.remove', 'os.unlink', 'rmtree'):
                self.assertNotIn(word, source, name)
        self.assertTrue(torch)

    def test_checkpoint_contains_required_state(self):
        import torch
        payload = self.train(epochs=1)
        row = lc.checkpoints(lc.load_lines(payload['lineage']))[0]
        state = torch.load(row['checkpoint_path'], map_location='cpu', weights_only=False)
        for key in ('state_dict', 'optimizer_states', 'lr_schedulers', 'epoch', 'global_step', 'cl89_rng', 'cl89_meta'):
            self.assertIn(key, state)
        self.assertEqual(set(state['cl89_rng']), {'python', 'numpy', 'torch', 'loader_generator'})
        self.assertIs(state['cl89_meta']['at_epoch_boundary'], True)
        self.assertEqual(state['cl89_meta']['epoch_completed'], 1)

    def test_lineage_written_only_after_publish(self):
        payload = self.train(epochs=2)
        rows = lc.load_lines(payload['lineage'])
        self.assertEqual([r['kind'] for r in rows], ['run_start', 'checkpoint_complete', 'checkpoint_complete'])
        self.assertEqual(lc.check_structure(rows), [])
        self.assertIsNone(rows[1]['prev_same_branch'])
        self.assertEqual(rows[2]['prev_same_branch']['checkpoint_sha256'], rows[1]['checkpoint_sha256'])
        checkpoint_dir = os.path.dirname(rows[1]['checkpoint_path'])
        self.assertFalse([n for n in os.listdir(checkpoint_dir) if n.endswith('.part')])

    def test_failed_publish_no_lineage_line(self):
        path, sha = self.fx.write_config(overrides={'budget_save_hard_limit_bytes': 200})
        code, payload = run(path, sha, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '1'})
        self.assertEqual(code, train_entry.EXIT_BUDGET, payload)
        output = self.fx.synthetic_values()['output_dir']
        rows = lc.load_lines(os.path.join(output, 'RUN_LINEAGE.jsonl'))
        self.assertEqual([r['kind'] for r in rows], ['run_start'])
        left = os.listdir(os.path.join(output, 'checkpoints'))
        self.assertTrue(left and all(n.endswith('.part') for n in left), left)
        self.assertEqual(lc.unregistered_files(rows, os.path.join(output, 'checkpoints')), left)

    def test_budget_stop_before_first_save(self):
        """Room for the logs, none for a two-copy save peak: the run stops with no checkpoint file at all."""
        path, sha = self.fx.write_config(overrides={'fixture_budget': {'free_bytes': 4_000_000_000_000 + 50_000_000}})
        code, payload = run(path, sha, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '1'})
        self.assertEqual(code, train_entry.EXIT_BUDGET, payload)
        output = self.fx.synthetic_values()['output_dir']
        self.assertEqual(os.listdir(os.path.join(output, 'checkpoints')), [])

    def test_no_byte_before_the_first_authorization(self):
        """Global space too low for even the first log chunk: the root is never created."""
        path, sha = self.fx.write_config(overrides={'fixture_budget': {'free_bytes': 4_000_000_000_001}})
        code, payload = run(path, sha)
        self.assertEqual(code, train_entry.EXIT_BINDING, payload)
        self.assertFalse(os.path.exists(self.fx.synthetic_values()['output_dir']))
        self.assertIn('left open', payload['settlement'], 'the binding could not be saved, so nothing is settled on its own')

    def test_nondeterministic_op_stops_run(self):
        path, sha = self.fx.write_config()
        with self.assertRaises(RuntimeError):
            run(path, sha, env={'CL89_STANDIN_NONDET_AT_BATCH': '1'})
        output = self.fx.synthetic_values()['output_dir']
        rows = lc.load_lines(os.path.join(output, 'RUN_LINEAGE.jsonl'))
        self.assertEqual(lc.checkpoints(rows), [], 'no epoch may complete after the stop')
        run_dir = os.path.join(output, 'runs', rows[0]['run_id'])
        self.assertEqual(events(run_dir, 'exception')[0]['type'], 'RuntimeError')

    def test_bound_source_mismatch_refused(self):
        path, sha = self.fx.write_config(overrides={'bound_source_sha256': {'unitraj/models/__init__.py': '0' * 64}})
        code, payload = run(path, sha)
        self.assertEqual(code, train_entry.EXIT_CONFIG)
        self.assertIn('bound source', payload['refused'])

    def test_read_layout_mismatch_refused(self):
        bad = [dict(r, train_data_path='synthetic/other/h5') for r in self.fx.roots]
        path, sha = self.fx.write_config(overrides={'train_roots': bad})
        code, payload = run(path, sha)
        self.assertEqual(code, train_entry.EXIT_CONFIG)
        self.assertIn('base_dataset would read', payload['refused'])
        self.assertFalse(os.path.exists(os.path.join(self.fx.cache, 'h5', 'other')), 'no layout may be created')

    def test_resolved_max_epochs_checked(self):
        fx = ff.Fixture(os.path.join(self.tmp.name, 'fx2'), method_overrides={'max_epochs': 150})
        path, sha = fx.write_config()
        code, payload = run(path, sha)
        self.assertEqual(code, train_entry.EXIT_CONFIG)
        self.assertIn('resolved max_epochs', payload['refused'])

    def test_validation_key_removed_from_model_config(self):
        import unitraj_probe
        self.train(epochs=1)
        self.assertNotIn('val_data_path', unitraj_probe.last_config())
        self.assertIs(unitraj_probe.last_config()['remove_outliers'], False)


class RecordTests(FlowBase):
    def test_run_record_contents(self):
        payload = self.train(epochs=1)
        with open(os.path.join(payload['run_dir'], 'run_record.json'), encoding='utf-8') as handle:
            record = json.load(handle)
        for key in ('interpreter', 'python_version', 'packages', 'source_sha256', 'env_whitelist', 'config_file_sha256', 'binding_config_sha256'):
            self.assertIn(key, record)
        self.assertEqual(set(record['env_whitelist']), set(ed.ENV_WHITELIST))
        self.assertEqual(record['source_sha256']['base_dataset.py'], train_entry.BASE_DATASET_SHA256)
        self.assertIn('torch', record['packages'])
        self.assertIn('pytorch-lightning', record['packages'])
        self.assertEqual(record['values']['precision'], '32-true')
        optimizer = events(payload['run_dir'], 'optimizer_resolved')[0]
        self.assertEqual(optimizer['optimizer_class'], ['Adam'])
        self.assertIn('betas', optimizer['defaults'][0])
        self.assertTrue(events(payload['run_dir'], 'trainer_kwargs'))

    def test_seed_set_before_dataset_build(self):
        payload = self.train(epochs=1)
        kinds = [e['kind'] for e in events(payload['run_dir'])]
        self.assertLess(kinds.index('seeded'), kinds.index('shuffle_trace'))
        seeded = events(payload['run_dir'], 'seeded')[0]
        trace = events(payload['run_dir'], 'shuffle_trace')[0]
        self.assertEqual(seeded['numpy_state_sha256'], trace['numpy_state_before_build'])
        self.assertEqual(trace['calls'][0]['state_before'], seeded['numpy_state_sha256'])

    def test_shuffle_trace_real_base_dataset_line_528(self):
        payload = self.train(epochs=1)
        trace = events(payload['run_dir'], 'shuffle_trace')[0]
        self.assertEqual(trace['problems'], [])
        self.assertEqual(len(trace['calls']), 2)
        for call in trace['calls']:
            self.assertEqual((call['file'], call['line'], call['function'], call['length']), ('base_dataset.py', 528, 'get_data_list', 6))

    def test_shuffle_trace_extra_call_rejected(self):
        calls = [{'file': 'base_dataset.py', 'line': 528, 'function': 'get_data_list', 'length': 6, 'state_before': 'a', 'state_after': 'b'},
                 {'file': 'other.py', 'line': 1, 'function': 'f', 'length': 6, 'state_before': 'b', 'state_after': 'c'},
                 {'file': 'base_dataset.py', 'line': 528, 'function': 'get_data_list', 'length': 6, 'state_before': 'x', 'state_after': 'y'}]
        problems = ed.verify_shuffle_trace(calls, [6, 6])
        self.assertTrue(any('expected 2 shuffle calls' in p for p in problems))
        self.assertTrue(any('came from' in p for p in problems))
        self.assertTrue(any('was consumed between' in p for p in problems))

    def test_max_data_num_cuts_real_get_data_list(self):
        """Real base_dataset line 532 keeps the first max_data_num samples: the manifest check, not the count of keys, catches it."""
        fx = ff.Fixture(os.path.join(self.tmp.name, 'fx3'), extra_root_keys=2, max_data_num=6)
        path, sha = fx.write_config()
        code, payload = run(path, sha)
        self.assertEqual(code, train_entry.EXIT_MEMBERSHIP, payload)
        self.assertIn('shuffle order not bound', payload['refused'], 'the trace must be checked by the entry, before membership')

    def test_shuffle_trace_problem_stops_the_entry(self):
        path, sha = self.fx.write_config()
        with mock.patch.object(ed, 'verify_shuffle_trace', return_value=['injected trace problem']):
            code, payload = run(path, sha)
        self.assertEqual(code, train_entry.EXIT_MEMBERSHIP)
        self.assertIn('injected trace problem', payload['refused'])

    def test_membership_refusal_from_real_read(self):
        fx = ff.Fixture(os.path.join(self.tmp.name, 'fx4'))
        fx.frozen[0]['record_key'] = 'not-a-key'
        with open(fx.frozen_path, 'wb') as handle:
            handle.write(train_entry.entry_samples.manifest_bytes(fx.frozen))
        path, sha = fx.write_config()
        code, payload = run(path, sha)
        self.assertEqual(code, train_entry.EXIT_MEMBERSHIP)
        self.assertIn('membership', payload['refused'])

    def test_sampler_record_written(self):
        payload = self.train(epochs=1)
        record = events(payload['run_dir'], 'sampler_record')[0]
        self.assertEqual(record['sampler_class'], 'torch.utils.data.sampler.RandomSampler')
        self.assertIs(record['loader_drop_last'], False)
        self.assertIs(record['has_generator'], True)
        self.assertIs(record['persistent_workers'], False)
        self.assertEqual(record['strategy'], 'auto')

    def test_set_epoch_calls_recorded(self):
        payload = self.train(epochs=2, overrides={'strategy': 'ddp'})
        record = events(payload['run_dir'], 'sampler_record')[0]
        self.assertEqual(record['sampler_class'], 'torch.utils.data.distributed.DistributedSampler')
        self.assertEqual([e['epoch'] for e in events(payload['run_dir'], 'set_epoch')], [0, 1])

    def test_exposure_excludes_prefetched(self):
        path, sha = self.fx.write_config()
        code, payload = run(path, sha, env={'CL89_STANDIN_STOP_AFTER_STEPS': '2', 'CL89_STANDIN_PREFETCH': '2'})
        self.assertEqual(code, 0, payload)
        rows = lines(payload['run_dir'], 'exposure_rank0.jsonl')
        self.assertEqual(len(rows), 2)
        self.assertGreater(self.pl().LAST['fetched_batches'], 2, 'the stand-in must really have fetched ahead')

    def test_tail_batch_recorded_when_it_exists(self):
        fx = ff.Fixture(os.path.join(self.tmp.name, 'fx5'), samples=5)
        path, sha = fx.write_config()
        code, payload = run(path, sha, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '1'})
        self.assertEqual(code, 0, payload)
        with open(os.path.join(payload['run_dir'], 'coverage.json'), encoding='utf-8') as handle:
            self.assertEqual(json.load(handle)['tail_batch'], {'sizes': [2]})

    def test_exposure_reconciles_with_rule_one_epoch(self):
        path, sha = self.fx.write_config(overrides={'train_shuffle': False})
        code, payload = run(path, sha, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '1'})
        self.assertEqual(code, 0, payload)
        rows = train_entry.entry_samples.read_exposure([os.path.join(payload['run_dir'], 'exposure_rank0.jsonl')])
        table = train_entry.entry_samples.aggregate_exposure(rows)
        rule = {'sampler': 'sequential', 'batch_size': 4, 'loader_drop_last': False}
        result = train_entry.entry_samples.reconcile_exposure(table['sequences'][0][1] and {0: table['sequences'][0][1]}, rule, 12)
        self.assertEqual(result['problems'], [])


class ResumeTests(FlowBase):
    def resume_args(self, row):
        return ['--resume-checkpoint', row['checkpoint_path'], '--resume-sha256', row['checkpoint_sha256'], '--resume-run-id', row['run_id'],
                '--resume-root-id', row['root_id']]

    def resume_config(self, parents, output_name='out_r', name='resume.json', records=(), **overrides):
        values = self.fx.resume_values(parents, records)
        values.update(overrides)
        return self.fx.write_config(name=name, output_name=output_name, overrides=values)

    def first_run(self, epochs=2, **config):
        path, sha = self.fx.write_config(**config)
        code, payload = run(path, sha, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': str(epochs)})
        self.assertEqual(code, 0, payload)
        rows = lc.checkpoints(lc.load_lines(payload['lineage']))
        self.parents = [(payload['root_id'], os.path.dirname(payload['lineage']))]
        path, sha = self.resume_config(self.parents)
        return path, sha, payload, rows

    def test_resume_requires_path_sha_identity(self):
        path, sha, _payload, rows = self.first_run(1)
        args = self.resume_args(rows[0])
        for drop in (0, 2, 4, 6):
            partial = args[:drop] + args[drop + 2:]
            code, payload = run(path, sha, *partial, sub='resume')
            self.assertEqual(code, train_entry.EXIT_RESUME, payload)
        wrong_id = args[:5] + ['someone-else'] + args[6:]
        code, payload = run(path, sha, *wrong_id, sub='resume')
        self.assertEqual(code, train_entry.EXIT_RESUME)
        self.assertIn('run identity', payload['refused'])

    def test_resume_sha_mismatch_refused(self):
        path, sha, _payload, rows = self.first_run(1)
        args = self.resume_args(rows[0])
        args[3] = '0' * 64
        code, payload = run(path, sha, *args, sub='resume')
        self.assertEqual(code, train_entry.EXIT_RESUME)
        self.assertIn('not registered', payload['refused'])
        path, sha = self.resume_config(self.parents, output_name='out_r2', name='r2.json')
        with open(rows[0]['checkpoint_path'], 'ab') as handle:
            handle.write(b'tampered')
        code, payload = run(path, sha, *self.resume_args(rows[0]), sub='resume')
        self.assertEqual(code, train_entry.EXIT_RESUME)
        self.assertIn('file SHA differs', payload['refused'])

    def test_mtime_newest_unregistered_refused(self):
        path, sha, _payload, rows = self.first_run(1)
        stray = os.path.join(os.path.dirname(rows[0]['checkpoint_path']), 'newest.ckpt')
        with open(stray, 'wb') as handle:
            handle.write(b'not registered')
        os.utime(stray, (4102444800, 4102444800))
        digest = lc.sha256_file(stray)
        extra = ['--resume-root-id', rows[0]['root_id']]
        code, payload = run(path, sha, '--resume-checkpoint', stray, '--resume-sha256', digest, '--resume-run-id', rows[0]['run_id'], *extra, sub='resume')
        self.assertEqual(code, train_entry.EXIT_RESUME)
        self.assertIn('not registered', payload['refused'])
        code, payload = run(path, sha, '--resume-checkpoint', 'last', '--resume-sha256', digest, '--resume-run-id', rows[0]['run_id'], *extra, sub='resume')
        self.assertEqual(code, train_entry.EXIT_RESUME)
        with self.assertRaises(ck.ResumeRefused):
            ck.resolve_resume({'roots': {}, 'rows': [], 'problems': []}, None, None, None, None)

    def test_train_mode_refuses_resume_arguments(self):
        path, sha, _payload, rows = self.first_run(1)
        code, payload = run(path, sha, *self.resume_args(rows[0]))
        self.assertEqual(code, train_entry.EXIT_CONFIG)
        self.assertFalse(os.path.exists(self.fx.synthetic_values('out_r')['output_dir']))

    def test_resume_rejects_manifest_mismatch(self):
        good = {'binding_config_sha256': 'a', 'manifest_sha256': 'm', 'source_sha256': 's', 'seed': 1}
        meta = dict(good, at_epoch_boundary=True)
        ck.verify_resume_binding(meta, good)
        for key, value in (('manifest_sha256', 'other'), ('binding_config_sha256', 'other'), ('source_sha256', 'other'), ('seed', 2), ('at_epoch_boundary', False)):
            with self.assertRaises(ck.ResumeRefused):
                ck.verify_resume_binding(dict(meta, **{key: value}), good)
        with self.assertRaises(ck.ResumeRefused):
            ck.verify_resume_binding(None, good)

    def test_load_hook_checks_binding_on_its_own(self):
        """The earlier qualification normally stops this first; the hook is the last line before state is restored."""
        class Base:
            pass

        binding = {'binding_config_sha256': 'a', 'manifest_sha256': 'm', 'source_sha256': 's', 'seed': 1}
        ctx = ck.PublishContext(None, None, None, 'l', 'c', 'r', 'b', None, binding, {'epoch': 1, 'run_id': 'old'}, None, None, 'root')
        publisher = ck.build_publisher(Base, ctx)
        meta = dict(binding, at_epoch_boundary=True, epoch_completed=1, run_id='old')
        with self.assertRaises(ck.ResumeRefused):
            publisher.on_load_checkpoint(None, None, {'cl89_meta': dict(meta, manifest_sha256='other'), 'cl89_rng': {'loader_generator': None}})

    def test_resume_refused_on_different_config(self):
        path, sha, _payload, rows = self.first_run(1)
        changed, changed_sha = self.resume_config(self.parents, name='changed.json', train_batch_size=3)
        code, payload = run(changed, changed_sha, *self.resume_args(rows[0]), sub='resume')
        self.assertEqual(code, train_entry.EXIT_RESUME, payload)
        self.assertIn('binding_config_sha256', payload['refused'])

    def test_rng_roundtrip_all_sources(self):
        import torch
        generator = torch.Generator()
        generator.manual_seed(3)
        random.seed(1)
        np.random.seed(2)
        torch.manual_seed(3)
        state = ck.capture_rng_state(torch, np, generator, False)
        self.assertNotIn('cuda', state)
        expected = (random.random(), np.random.rand(), torch.rand(1).item(), torch.rand(1, generator=generator).item())
        ck.restore_global_rng(state, torch, np, False)
        generator.set_state(state['loader_generator'])
        self.assertEqual(expected, (random.random(), np.random.rand(), torch.rand(1).item(), torch.rand(1, generator=generator).item()))
        with self.assertRaises(ck.ResumeRefused):
            ck.restore_global_rng(dict(state, cuda=[]), torch, np, False)

    def test_resume_scheduler_misalignment_stops(self):
        """If a restart loses the scheduler step that follows the epoch-end save, the entry stops rather than shift milestones."""
        path, sha, _payload, rows = self.first_run(2)
        with self.assertRaises(ck.SchedulerMisaligned):
            run(path, sha, *self.resume_args(rows[1]), sub='resume', env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '3', 'CL89_STANDIN_DROP_SCHEDULER_STEP': '1'})

    def test_resume_matches_uninterrupted_on_standin(self):
        import torch
        path_a, sha_a = self.fx.write_config(name='a.json', output_name='out_a')
        code, whole = run(path_a, sha_a, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '4'})
        self.assertEqual(code, 0, whole)
        path_b, sha_b = self.fx.write_config(name='b.json', output_name='out_b')
        code, part = run(path_b, sha_b, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '2'})
        self.assertEqual(code, 0, part)
        origin = lc.checkpoints(lc.load_lines(part['lineage']))[1]
        parents = [(part['root_id'], os.path.dirname(part['lineage']))]
        path_c, sha_c = self.resume_config(parents, output_name='out_c', name='c.json')
        code, rest = run(path_c, sha_c, *self.resume_args(origin), sub='resume', env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '4'})
        self.assertEqual(code, 0, rest)
        self.assertEqual(rest['completed_epochs'], 4)
        bound = [{'root_id': r, 'path': p, 'lineage_sha256': lc.sha256_file(os.path.join(p, lc.LINEAGE_FILE))} for r, p in parents + [(rest['root_id'], os.path.dirname(rest['lineage']))]]
        rows = lc.load_bound_roots(bound)['rows']
        self.assertEqual(lc.check_structure(rows), [])
        chain = lc.main_chain(rows, lc.checkpoints(rows)[-1]['checkpoint_sha256'])
        self.assertEqual([r['epoch'] for r in chain], [1, 2, 3, 4])
        self.assertEqual(lc.check_running_prefix(chain), [])
        whole_steps = [r for r in lines(whole['run_dir'], 'step_log_rank0.jsonl') if r['epoch'] > 2]
        resumed_steps = lines(rest['run_dir'], 'step_log_rank0.jsonl')
        self.assertEqual(whole_steps, resumed_steps)
        whole_rows = lines(whole['run_dir'], 'exposure_rank0.jsonl')
        self.assertEqual([r for r in whole_rows if r['epoch'] > 2], lines(rest['run_dir'], 'exposure_rank0.jsonl'))
        final_a = torch.load(lc.checkpoints(lc.load_lines(whole['lineage']))[-1]['checkpoint_path'], map_location='cpu', weights_only=False)
        final_b = torch.load(lc.checkpoints(rows)[-1]['checkpoint_path'], map_location='cpu', weights_only=False)
        self.assertEqual(cr.deep_compare(final_a, final_b), [])
        self.assertEqual(cr.compare_lr_scheduler_by_step(lines(whole['run_dir'], 'step_log_rank0.jsonl'), resumed_steps, from_epoch=3), [])


class DoubleRunTests(FlowBase):
    def test_two_independent_standin_runs_match(self):
        """Two separate interpreter processes, compared by the real comparison tool.  Stand-ins only; the scope is this fixture."""
        out = {}
        for name in ('a', 'b'):
            path, sha = self.fx.write_config(name=name + '.json', output_name='out_' + name, overrides=SEGMENT)
            env = dict(os.environ, CUDA_VISIBLE_DEVICES='', PYTHONDONTWRITEBYTECODE='1')
            done = subprocess.run([sys.executable, '-B', os.path.join(ff.ROOT, 'train_entry.py'), '--mode', 'test', '--test-submode', 'segment',
                                   '--config', path, '--config-sha256', sha], capture_output=True, text=True, env=env, timeout=300)
            self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
            out[name] = json.loads([x for x in done.stdout.splitlines() if x.startswith('{')][-1])
        self.assertNotEqual(out['a']['run_id'], out['b']['run_id'])
        declared = self.fx.synthetic_values()['coverage_declared']
        result = cr.compare_runs(out['a']['run_dir'], out['b']['run_dir'], out['a']['lineage'], out['b']['lineage'], [1, 2], declared)
        self.assertTrue(result['identical'], result['differences'])
        self.assertEqual(result['conclusion'], '在本绑定环境与本测试范围内复现')
        self.assertEqual(result['checkpoint_epochs_compared'], [1, 2])
        self.assertIn('input_shapes', result['coverage']['covered_observed'])
        self.assertIn('tail_batch', {u['item'] for u in result['coverage']['uncovered']}, 'batch 1 has no tail batch')

    def test_strict_mode_real_torch_cpu(self):
        import torch
        ed.enable_strict_determinism(torch)
        ed.assert_strict(torch)
        self.assertTrue(torch.are_deterministic_algorithms_enabled())
        self.assertFalse(torch.is_deterministic_algorithms_warn_only_enabled())

    def test_warn_only_rejected(self):
        import torch
        try:
            torch.use_deterministic_algorithms(True, warn_only=True)
            with self.assertRaises(ed.DeterminismRefused):
                ed.assert_strict(torch)
        finally:
            torch.use_deterministic_algorithms(True, warn_only=False)


if __name__ == '__main__':
    unittest.main()

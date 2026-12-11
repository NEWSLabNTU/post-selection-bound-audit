"""Pure logic: run configuration, environment record, identity manifest, exposure rules and the budget guard."""
import json
import os
import tempfile
import unittest

import numpy as np

import fixture_factory as ff
import entry_budget as eb
import entry_config as ec
import entry_determinism as ed
import entry_samples as es


def row(root, key, artifact='a' * 64):
    return {'root_id': root, 'artifact_sha256': artifact, 'h5_name': '0.h5', 'record_key': key}


ROOTS = [{'root_id': 'r0', 'h_count': 2}, {'root_id': 'r1', 'h_count': 1}]
FROZEN = [row('r0', 'k0'), row('r0', 'k1'), row('r1', 'k2')]


class ConfigTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl89')
        self.fx = ff.Fixture(os.path.join(self.tmp.name, 'fx'))

    def tearDown(self):
        self.tmp.cleanup()

    def doc(self, overrides=None):
        path, _ = self.fx.write_config(overrides=overrides)
        return json.load(open(path, encoding='utf-8'))

    def formal(self, overrides=None):
        path, _ = self.fx.write_formal_config(overrides=overrides)
        return json.load(open(path, encoding='utf-8'))

    def refused(self, doc, mode):
        with self.assertRaises(ec.ConfigRefused) as caught:
            ec.resolve(doc, mode)
        return ' | '.join(caught.exception.problems)

    def test_pending_marker_refused_formal(self):
        text = self.refused(ec.template(), 'train')
        self.assertIn('still pending', text)
        self.assertIn('train_batch_size', text)

    def test_test_mode_allows_pending_with_synthetic(self):
        values = ec.resolve(self.doc(), 'test')
        self.assertEqual(values['train_batch_size'], self.fx.batch_size)

    def test_no_silent_default_for_pending(self):
        doc = self.doc()
        for name in ('train_batch_size', 'strategy', 'precision', 'load_num_workers', 'logger', 'train_roots'):
            trimmed = json.loads(json.dumps(doc))
            del trimmed['synthetic_test_values'][name]
            self.assertIn(name, self.refused(trimmed, 'test'))
        spec = ec.template()['fields']
        for row_ in self.fx.synthetic_values()['train_roots']:
            bad = dict(row_)
            del bad['starting_frame']
            self.assertIn('each root needs', ec._check_roots([bad]))
        self.assertEqual(spec['precision']['value'], ec.PENDING)

    def test_pending_budget_rejected(self):
        text = self.refused(ec.template(), 'train')
        for name in ('budget_reservation_bytes', 'budget_save_hard_limit_bytes', 'budget_log_reserve_bytes',
                     'budget_recovery_copy_reserve_bytes', 'budget_failure_retention_reserve_bytes', 'budget_verification_reserve_bytes'):
            self.assertIn(name, text)

    def test_validation_path_in_config_rejected(self):
        doc = self.doc()
        doc['fields']['val_data_path'] = {'value': ['x']}
        self.assertIn('validation input key refused', self.refused(doc, 'test'))
        bad = [dict(self.fx.roots[0], train_data_path='x/dev-v1/h5')] + self.fx.roots[1:]
        self.assertIn('validation-like path', self.refused(self.doc({'train_roots': bad}), 'test'))

    def test_seed_outside_locked_set_rejected(self):
        self.assertIn('seed must be one of', self.refused(self.doc({'seed': 42}), 'test'))

    def test_followup_seed_needs_first_seed_evidence(self):
        self.assertIn('20261006 goes first', self.refused(self.doc({'seed': 20261007}), 'test'))
        ok = ec.resolve(self.doc({'seed': 20261008, 'first_seed_lineage_sha256': 'b' * 64}), 'test')
        self.assertEqual(ok['seed'], 20261008)
        self.assertIn('must be null', self.refused(self.doc({'first_seed_lineage_sha256': 'b' * 64}), 'test'))

    def test_max_data_num_below_H_rejected(self):
        bad = [dict(r, max_data_num=r['h_count'] - 1) for r in self.fx.roots]
        self.assertIn('max_data_num', self.refused(self.doc({'train_roots': bad}), 'test'))

    def test_max_data_num_null_allowed(self):
        values = ec.resolve(self.doc(), 'test')
        self.assertIsNone(values['train_roots'][0]['max_data_num'])
        equal = [dict(r, max_data_num=r['h_count']) for r in self.fx.roots]
        ec.resolve(self.doc({'train_roots': equal}), 'test')

    def test_max_epochs_must_be_100(self):
        doc = self.doc()
        doc['fields']['max_epochs']['value'] = 150
        self.assertIn('max_epochs', self.refused(doc, 'test'))

    def test_synthetic_values_refused_in_formal(self):
        doc = self.formal()
        doc['synthetic_fixture'] = True
        self.assertIn('synthetic values are refused', self.refused(doc, 'train'))
        doc = self.formal()
        doc['synthetic_test_values'] = {'fixture_root': 'x'}
        self.assertIn('synthetic values are refused', self.refused(doc, 'train'))

    def test_template_has_no_synthetic_values(self):
        doc = json.load(open(os.path.join(ff.DELIVERY, 'RUN_CONFIG_TEMPLATE_v2.json'), encoding='utf-8'))
        self.assertNotIn('synthetic_test_values', doc)
        self.assertNotIn('synthetic_fixture', doc)
        text = json.dumps(doc, ensure_ascii=False)
        self.assertNotIn('syn-root', text)
        self.assertNotIn('synthetic', text)
        ruled = set(ec.RULED_FIELDS)
        for name, entry in doc['fields'].items():
            self.assertEqual(entry['value'] == ec.PENDING, name not in ruled, name)

    def test_template_in_sync_with_code(self):
        doc = json.load(open(os.path.join(ff.DELIVERY, 'RUN_CONFIG_TEMPLATE_v2.json'), encoding='utf-8'))
        self.assertEqual(doc, json.loads(json.dumps(ec.template(), ensure_ascii=False)))

    def test_template_marks_runtime_unverified(self):
        doc = ec.template()
        for key in ('lightning_version', 'interpreter_path', 'save_restore_interface'):
            self.assertIn('待验证', doc['runtime_unverified'][key])
        self.assertIn('服务器 Landlock ABI 4', doc['runtime_unverified']['landlock_abi'])
        self.assertIn('须重测', doc['runtime_unverified']['landlock_abi'])

    def test_output_outside_write_domain_rejected(self):
        other = os.path.join(self.fx.base, 'elsewhere')
        self.assertIn('outside write_domain', self.refused(self.doc({'write_domain': other}), 'test'))

    def test_multistep_adapter_other_than_none_rejected(self):
        self.assertIn('multistep_lr_adapter', self.refused(self.doc({'multistep_lr_adapter': 'subclass'}), 'test'))

    def test_test_mode_stays_under_fixture_root(self):
        outside = os.path.abspath(os.path.join(self.fx.base, '..', 'outside'))
        text = self.refused(self.doc({'output_dir': outside, 'write_domain': outside}), 'test')
        self.assertIn('fixture root', text)


class EnvTests(unittest.TestCase):
    def test_env_whitelist_records_unset(self):
        snap = ed.snapshot_env({'CUBLAS_WORKSPACE_CONFIG': ':4096:8'})
        self.assertEqual(snap['CUBLAS_WORKSPACE_CONFIG'], {'state': 'set', 'value': ':4096:8'})
        self.assertEqual(snap['PYTHONHASHSEED'], {'state': 'unset'})
        self.assertEqual(set(snap), set(ed.ENV_WHITELIST))

    def test_env_snapshot_excludes_secrets(self):
        env = {'WANDB_API_KEY': 'sekret-1', 'AWS_SECRET_ACCESS_KEY': 'sekret-2', 'MY_TOKEN': 'sekret-3', 'PASSWORD': 'sekret-4', 'SSH_AUTH_SOCK': 'sekret-5'}
        text = json.dumps(ed.snapshot_env(env))
        self.assertNotIn('sekret', text)
        self.assertFalse(set(env) & set(ed.snapshot_env(env)))
        for name in ed.ENV_WHITELIST:
            self.assertNotRegex(name, r'(?i)token|secret|password|credential|api_?key')

    def test_required_env_mismatch_refused(self):
        with self.assertRaises(ed.DeterminismRefused):
            ed.check_required_env({'CUBLAS_WORKSPACE_CONFIG': ':4096:8'}, {})
        with self.assertRaises(ed.DeterminismRefused):
            ed.check_required_env({'SOME_OTHER_VAR': 'x'}, {'SOME_OTHER_VAR': 'x'})
        ed.check_required_env({'CUBLAS_WORKSPACE_CONFIG': ':4096:8'}, {'CUBLAS_WORKSPACE_CONFIG': ':4096:8'})


class ManifestTests(unittest.TestCase):
    def test_manifest_serialization_fixed(self):
        data = es.manifest_bytes([row('r0', 'k0')])
        expected = ('{"artifact_sha256":"%s","h5_name":"0.h5","record_key":"k0","root_id":"r0"}\n' % ('a' * 64)).encode()
        self.assertEqual(data, expected)
        self.assertEqual(es.parse_manifest(data), [row('r0', 'k0')])

    def test_manifest_order_sensitive(self):
        self.assertNotEqual(es.manifest_sha256(FROZEN), es.manifest_sha256(list(reversed(FROZEN))))

    def test_membership_clean(self):
        self.assertEqual(es.check_membership(list(reversed(FROZEN)), FROZEN, ROOTS), [])

    def test_membership_missing(self):
        self.assertTrue(any('missing' in p for p in es.check_membership(FROZEN[:-1], FROZEN, ROOTS)))

    def test_membership_extra(self):
        self.assertTrue(any('extra' in p for p in es.check_membership(FROZEN + [row('r1', 'k9')], FROZEN, ROOTS)))

    def test_membership_duplicate(self):
        rows = [FROZEN[0], FROZEN[0], FROZEN[2]]
        problems = es.check_membership(rows, FROZEN, ROOTS)
        self.assertTrue(any('repeated' in p for p in problems))
        self.assertTrue(any('missing' in p for p in problems), 'a total that still matches must not hide the swap')

    def test_membership_count_mismatch(self):
        roots = [{'root_id': 'r0', 'h_count': 3}, {'root_id': 'r1', 'h_count': 1}]
        problems = es.check_membership(FROZEN, FROZEN, roots)
        self.assertTrue(any('count 2 != |H| 3' in p for p in problems))
        self.assertTrue(any('global count' in p for p in problems))

    def test_membership_swap_between_roots(self):
        rows = [row('r0', 'k0'), row('r1', 'k1'), row('r1', 'k2')]
        self.assertTrue(es.check_membership(rows, FROZEN, ROOTS))

    def test_truncation_detected_by_manifest(self):
        """max_data_num passing does not prove membership: a shorter list is still caught."""
        problems = es.check_membership(FROZEN[1:], FROZEN, ROOTS)
        self.assertTrue(problems)

    def test_tracking_dataset_record_unchanged(self):
        class Data:
            def __len__(self):
                return 1

            def __getitem__(self, idx):
                return {'x': np.arange(3)}

            def collate_fn(self, items):
                return {'input_dict': {'x': [i['x'] for i in items]}, 'batch_size': len(items)}

        tracking = es.IdentityTrackingDataset(Data())
        idx, record = tracking[0]
        self.assertEqual(idx, 0)
        self.assertEqual(set(record), {'x'})
        batch = tracking.collate([tracking[0]])
        self.assertEqual(batch['cl89_sample_indices'], [0])
        self.assertEqual(set(batch['input_dict']), {'x'}, 'the identity index stays out of the model input')


class ExposureTests(unittest.TestCase):
    def test_exposure_rank_and_global_tables(self):
        rows = [{'epoch': 1, 'batch_idx': 0, 'global_step': 0, 'rank': 0, 'indices': [0, 1]},
                {'epoch': 1, 'batch_idx': 0, 'global_step': 0, 'rank': 1, 'indices': [2, 0]}]
        table = es.aggregate_exposure(rows)
        self.assertEqual(table['per_rank'][0][1], {0: 1, 1: 1})
        self.assertEqual(table['per_rank'][1][1], {2: 1, 0: 1})
        self.assertEqual(table['global'][1], {0: 2, 1: 1, 2: 1})
        self.assertEqual(table['sequences'][1][1], [2, 0])

    def test_reconcile_sequential_ok(self):
        rule = {'sampler': 'sequential', 'batch_size': 2, 'loader_drop_last': False}
        self.assertEqual(es.reconcile_exposure({0: [0, 1, 2, 3, 4]}, rule, 5)['problems'], [])

    def test_reconcile_drop_last(self):
        rule = {'sampler': 'sequential', 'batch_size': 2, 'loader_drop_last': True}
        self.assertEqual(es.reconcile_exposure({0: [0, 1, 2, 3]}, rule, 5)['problems'], [])
        self.assertTrue(es.reconcile_exposure({0: [0, 1, 2, 3, 4]}, rule, 5)['problems'])
        free = {'sampler': 'random', 'batch_size': 2, 'loader_drop_last': True}
        result = es.reconcile_exposure({0: [3, 1, 0, 4]}, free, 5)
        self.assertEqual((result['level'], result['problems']), ('count_only', []))

    def test_reconcile_distributed_padding(self):
        rule = {'sampler': 'distributed', 'batch_size': 1, 'loader_drop_last': False, 'num_replicas': 2,
                'sampler_drop_last': False, 'order': [4, 2, 0, 1, 3]}
        ok = {0: [4, 0, 3], 1: [2, 1, 4]}
        self.assertEqual(es.reconcile_exposure(ok, rule, 5)['problems'], [])
        table = es.aggregate_exposure([{'epoch': 1, 'batch_idx': i, 'global_step': i, 'rank': r, 'indices': [v]}
                                       for r, seq in ok.items() for i, v in enumerate(seq)])
        self.assertEqual(table['global'][1][4], 2, 'the padded sample is used twice')

    def test_distributed_order_matches_real_sampler(self):
        import torch
        from torch.utils.data import DistributedSampler
        for epoch in (0, 3):
            sampler = DistributedSampler(list(range(11)), num_replicas=3, rank=1, shuffle=True, seed=5, drop_last=False)
            sampler.set_epoch(epoch)
            order = es.distributed_order(11, 5, epoch, True, torch)
            self.assertEqual(list(sampler), es.expected_rank_sequences(order, 3, False, 1, False)[1])

    def test_reconcile_mismatch_named(self):
        rule = {'sampler': 'sequential', 'batch_size': 2, 'loader_drop_last': False}
        problems = es.reconcile_exposure({0: [0, 2, 1, 3, 4]}, rule, 5)['problems']
        self.assertTrue(any('position 1' in p for p in problems))


class BudgetTests(unittest.TestCase):
    def guard(self, directory, reservation=1000, limit=100, free=eb.FOUR_TB_FLOOR + 10_000, margins=(0, 0, 0), **kw):
        backend = eb.FixtureBudgetBackend(directory, free, **kw)
        return eb.BudgetGuard(eb.BudgetLimits(reservation, limit, *margins), backend)

    def test_budget_reservation_short(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(eb.BudgetStop) as caught:
                self.guard(d, reservation=150, limit=100).before_save(1)
            self.assertIn('reservation', str(caught.exception))
            self.guard(d, reservation=200, limit=100).before_save(1)
            with self.assertRaises(eb.BudgetStop):
                self.guard(d, reservation=250, limit=100, margins=(30, 30, 30)).before_save(1)

    def test_budget_global_below_floor(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(eb.BudgetStop) as caught:
                self.guard(d, free=eb.FOUR_TB_FLOOR + 199).before_save(1)
            self.assertIn('global', str(caught.exception))
            with self.assertRaises(eb.BudgetStop):
                self.guard(d, free=eb.FOUR_TB_FLOOR + 200, inflight_unwritten_bytes=1).before_save(1)
            self.guard(d, free=eb.FOUR_TB_FLOOR + 200).before_save(1)

    def test_budget_two_copy_peak_exceeds(self):
        """One file would fit, the two copies that coexist during a publish would not."""
        with tempfile.TemporaryDirectory() as d:
            guard = self.guard(d, reservation=199, limit=100)
            self.assertEqual(guard.peak_bytes(), 200)
            with self.assertRaises(eb.BudgetStop):
                guard.before_save(1)

    def test_bounded_writer_stops_mid_write(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, 'x.part')
            with eb.BoundedWriter(path, 10) as writer:
                writer.write(b'12345')
                with self.assertRaises(eb.SaveLimitExceeded):
                    writer.write(b'123456')
            self.assertEqual(os.path.getsize(path), 5)

    def test_budget_mid_write_recheck_stops(self):
        """Space other writers consume during a save: post-save accounting alone would only see it afterwards."""
        with tempfile.TemporaryDirectory() as d:
            guard = self.guard(d, limit=100, free=eb.FOUR_TB_FLOOR + 1000)
            guard.before_save(1)
            guard.backend.free_bytes = eb.FOUR_TB_FLOOR - 1
            with eb.BoundedWriter(os.path.join(d, 'x.part'), 100, guard.recheck_during_write, recheck_every_bytes=4) as writer:
                with self.assertRaises(eb.BudgetStop):
                    writer.write(b'12345')
            self.assertIsNotNone(writer.stop_error)
            self.assertEqual(guard.history[-1]['event'], 'mid_write_stop')

    def test_post_save_logical_and_allocated_separate(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, 'c.ckpt')
            with open(path, 'wb') as handle:
                handle.write(b'x' * 50)
            row = self.guard(d, allocated_factor=1.5).after_save(path, 1)
            self.assertEqual((row['logical_bytes'], row['allocated_bytes']), (50, 75))
            with self.assertRaises(eb.BudgetStop):
                self.guard(d, reservation=60, allocated_factor=1.5).after_save(path, 1)

    def test_failure_leftover_counted(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, 'epoch=003.ckpt.part'), 'wb') as handle:
                handle.write(b'x' * 900)
            with self.assertRaises(eb.BudgetStop):
                self.guard(d, reservation=1000, limit=100).before_save(4)

    def test_guard_never_deletes_or_extends(self):
        with tempfile.TemporaryDirectory() as d:
            kept = os.path.join(d, 'epoch=001.ckpt')
            with open(kept, 'wb') as handle:
                handle.write(b'x' * 900)
            guard = self.guard(d, reservation=1000, limit=100)
            with self.assertRaises(eb.BudgetStop):
                guard.before_save(2)
            self.assertTrue(os.path.exists(kept))
            self.assertEqual(guard.limits.reservation_bytes, 1000)
        source = open(os.path.join(ff.ROOT, 'entry_budget.py'), encoding='utf-8').read()
        for word in ('os.remove', 'os.unlink', 'rmtree', '.extend('):
            self.assertNotIn(word, source)

    def test_guard_has_no_measured_size_input(self):
        """The bound comes from the configured hard limit; no parameter takes a measured checkpoint size."""
        import inspect
        self.assertEqual(list(inspect.signature(eb.BudgetGuard.before_save).parameters), ['self', 'epoch', 'needed'])
        self.assertIn("needed=limits.save_hard_limit_bytes", open(os.path.join(ff.ROOT, 'train_entry.py'), encoding='utf-8').read())
        self.assertEqual(list(inspect.signature(eb.BudgetGuard.peak_bytes).parameters), ['self'])
        with tempfile.TemporaryDirectory() as d:
            guard = self.guard(d, reservation=10_000, limit=100)
            before = guard.peak_bytes()
            path = os.path.join(d, 'small.ckpt')
            with open(path, 'wb') as handle:
                handle.write(b'x')
            guard.after_save(path, 1)
            self.assertEqual(guard.peak_bytes(), before)

    def test_fixture_backend_only_in_test_mode(self):
        with self.assertRaises(eb.LedgerNotClosed):
            eb.backend_for('test', {}, 'x')
        with self.assertRaises(KeyError):  # a non-test mode goes to the ledger interface and never takes the fixture
            eb.backend_for('segment', {}, 'x', fixture={'free_bytes': 1})


if __name__ == '__main__':
    unittest.main()

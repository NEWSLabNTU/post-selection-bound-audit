"""CL94 section 4.1 counterexamples on stand-ins: every write path under the budget, and what a failed check leaves behind."""
import json
import os
import tempfile
import unittest
from unittest import mock

import fixture_factory as ff
import entry_budget as eb
import entry_checkpoint as ck
import lineage_check as lc
import train_entry
from test_flow_standin import SEGMENT, events, lines, run


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl94')
        self.fx = ff.Fixture(os.path.join(self.tmp.name, 'fx'))

    def tearDown(self):
        self.tmp.cleanup()

    def output(self, name='out'):
        return self.fx.synthetic_values(name)['output_dir']


class WriteOrderTests(Base):
    def test_refused_run_writes_nothing(self):
        """Membership refusal happens after the run record used to be written: now the root is never created."""
        self.fx.frozen[0]['record_key'] = 'not-a-key'
        with open(self.fx.frozen_path, 'wb') as handle:
            handle.write(train_entry.entry_samples.manifest_bytes(self.fx.frozen))
        path, sha = self.fx.write_config()
        code, payload = run(path, sha)
        self.assertEqual(code, train_entry.EXIT_MEMBERSHIP, payload)
        self.assertFalse(os.path.exists(self.output()))

    def test_run_record_and_manifest_after_the_reservation(self):
        """The first ledger call precedes the first file; run record and manifest sit behind an authorization."""
        order = []
        real_open, real_write = eb.FixtureBudgetBackend.open_run, eb.ControlledFiles.write_new

        def open_run(backend):
            order.append(('reserve', os.path.exists(self.output())))
            return real_open(backend)

        def write_new(files, path, data, budget='log'):
            order.append((os.path.basename(path), len(files.guard.history) > 0))
            return real_write(files, path, data, budget)

        path, sha = self.fx.write_config()
        with mock.patch.object(eb.FixtureBudgetBackend, 'open_run', open_run), mock.patch.object(eb.ControlledFiles, 'write_new', write_new):
            code, payload = run(path, sha, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '1'})
        self.assertEqual(code, 0, payload)
        self.assertEqual(order[0], ('reserve', False))
        names = [n for n, _ in order]
        self.assertLess(names.index('reserve'), names.index('run_record.json'))
        self.assertLess(names.index('reserve'), names.index('sample_manifest.jsonl'))
        self.assertTrue(all(ok for n, ok in order[1:]))

    def test_all_small_files_measured_inside_log_reserve(self):
        """Run record, manifest, events, exposure, step log, lineage, budget log: their real bytes never exceed what was charged."""
        path, sha = self.fx.write_config()
        code, payload = run(path, sha, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '2'})
        self.assertEqual(code, 0, payload)
        names = sorted(os.listdir(payload['run_dir']))
        for name in ('budget_log.jsonl', 'coverage.json', 'exposure_rank0.jsonl', 'run_events.jsonl', 'run_record.json', 'sample_manifest.jsonl', 'step_log_rank0.jsonl'):
            self.assertIn(name, names)
        logical = sum(os.path.getsize(os.path.join(payload['run_dir'], n)) for n in names)
        logical += os.path.getsize(payload['lineage'])
        self.assertLessEqual(logical, 5_000_000)
        log = lines(payload['run_dir'], 'budget_log.jsonl')
        self.assertIn('before_save', {r['event'] for r in log})

    def test_log_reserve_exhausted_stops_before_writing_past_it(self):
        """A log reserve too small for the run is a stop, not a silent overrun."""
        path, sha = self.fx.write_config(overrides={'budget_log_reserve_bytes': 20_000})
        code, payload = run(path, sha, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '2'})
        self.assertEqual(code, train_entry.EXIT_BUDGET, payload)
        self.assertIn('log reserve', payload['stopped'])
        written = 0
        for base, _dirs, names in os.walk(self.output()):
            written += sum(os.path.getsize(os.path.join(base, n)) for n in names if not n.endswith(('.ckpt', '.part', '.pt')))
        self.assertLessEqual(written, 20_000 + 5_000_000, 'log reserve plus the failure reserve')

    def test_budget_rows_are_charged_too(self):
        with tempfile.TemporaryDirectory() as d:
            root = os.path.join(d, 'r')
            limits = eb.BudgetLimits(50_000_000, 100, 1 << 21, 0, 1 << 21, 0)
            guard = eb.BudgetGuard(limits, eb.FixtureBudgetBackend(root, eb.FOUR_TB_FLOOR + (1 << 30)), os.path.join(root, 'budget_log.jsonl'))
            files = eb.ControlledFiles(root, guard)
            guard.open(files)
            files.make_root()
            before = guard.spent['log'] + 0
            ready = files._ready['log']
            guard.before_save(1)
            self.assertLess(files._ready['log'], ready, 'the row in budget_log.jsonl was paid for')
            self.assertEqual(guard.spent['log'], before)

    def test_granted_space_stays_held_back_from_checkpoints(self):
        """Authorized for logs but not written yet: a save may not count those bytes as free."""
        with tempfile.TemporaryDirectory() as d:
            root = os.path.join(d, 'r')
            guard = eb.BudgetGuard(eb.BudgetLimits(4 << 20, 1 << 20, 1 << 21, 0, 0, 0), eb.FixtureBudgetBackend(root, eb.FOUR_TB_FLOOR + (1 << 30)), os.path.join(root, 'b.jsonl'))
            files = eb.ControlledFiles(root, guard)
            guard.open(files)
            self.assertEqual(guard.unspent_margins(), 1 << 21)
            files.make_root()
            self.assertGreater(files._ready['log'], 0)
            self.assertEqual(guard.unspent_margins(), (1 << 21) - eb.ALLOCATION_QUANTUM_BYTES)

    def test_write_outside_root_refused(self):
        with tempfile.TemporaryDirectory() as d:
            guard = eb.BudgetGuard(eb.BudgetLimits(1 << 30, 100, 1 << 21, 0, 0, 0), eb.FixtureBudgetBackend(d, eb.FOUR_TB_FLOOR + (1 << 30)))
            files = eb.ControlledFiles(os.path.join(d, 'r'), guard)
            with self.assertRaises(eb.BudgetStop):
                files.write_new(os.path.join(d, 'elsewhere.json'), b'{}')
            self.assertFalse(os.path.exists(os.path.join(d, 'elsewhere.json')))

    def test_existing_output_root_refused(self):
        """Never reopen a root, whatever its state."""
        path, sha = self.fx.write_config()
        os.makedirs(self.output())
        code, payload = run(path, sha)
        self.assertEqual(code, train_entry.EXIT_BUDGET, payload)
        self.assertIn('already exists', payload['refused'])
        self.assertEqual(os.listdir(self.output()), [])

    def test_initial_model_state_gates(self):
        """Segment's initial state: pre-save gate, hard limit, mid-write recheck, post-save row."""
        path, sha = self.fx.write_config(overrides=SEGMENT)
        code, payload = run(path, sha, sub='segment')
        self.assertEqual(code, 0, payload)
        log = lines(payload['run_dir'], 'budget_log.jsonl')
        self.assertEqual([r['event'] for r in log if r.get('epoch') == 'initial_state'], ['before_save', 'after_save'])
        self.assertTrue(os.path.exists(os.path.join(payload['run_dir'], 'initial_model_state.pt')))

    def test_initial_model_state_over_limit_stops(self):
        path, sha = self.fx.write_config(overrides=dict(SEGMENT, budget_save_hard_limit_bytes=100))
        code, payload = run(path, sha, sub='segment')
        self.assertEqual(code, train_entry.EXIT_BUDGET, payload)
        self.assertEqual(lc.checkpoints(lc.load_lines(os.path.join(self.output(), 'RUN_LINEAGE.jsonl'))), [])

    def test_initial_model_state_mid_write_recheck_stops(self):
        """Space other writers take during the initial save: the recheck stops it inside the write."""
        path, sha = self.fx.write_config(overrides=SEGMENT)
        real = eb.BoundedWriter.__init__

        def tight(writer, target, limit, recheck=None, every=1 << 26):
            real(writer, target, limit, recheck, 16)

        def drop_space(guard, written):
            guard.backend.free_bytes = eb.FOUR_TB_FLOOR - 1
            return real_recheck(guard, written)

        real_recheck = eb.BudgetGuard.recheck_during_write
        with mock.patch.object(eb.BoundedWriter, '__init__', tight), mock.patch.object(eb.BudgetGuard, 'recheck_during_write', drop_space):
            code, payload = run(path, sha, sub='segment')
        self.assertEqual(code, train_entry.EXIT_BUDGET, payload)
        self.assertIn('below the floor', payload['stopped'])


class CompletionOrderTests(Base):
    def test_after_save_failure_leaves_no_completion_line(self):
        """23:14 point 2: the completion line comes only after publication, SHA readback and the post-save check."""
        path, sha = self.fx.write_config()
        with mock.patch.object(eb.BudgetGuard, 'after_save', side_effect=eb.BudgetStop('injected post-save failure')):
            code, payload = run(path, sha, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '1'})
        self.assertEqual(code, train_entry.EXIT_BUDGET, payload)
        rows = lc.load_lines(os.path.join(self.output(), 'RUN_LINEAGE.jsonl'))
        self.assertEqual(lc.checkpoints(rows), [])
        left = os.listdir(os.path.join(self.output(), 'checkpoints'))
        self.assertEqual(len(left), 1, 'the published file stays, unregistered, and billed')
        self.assertEqual(lc.unregistered_files(rows, os.path.join(self.output(), 'checkpoints')), left)

    def test_sha_readback_failure_leaves_no_completion_line(self):
        path, sha = self.fx.write_config()
        real = lc.sha256_file
        seen = {'n': 0}

        def lying(target):
            digest = real(target)
            if str(target).endswith('.ckpt'):
                seen['n'] += 1
                return '0' * 64
            return digest

        with mock.patch.object(lc, 'sha256_file', lying):
            code, payload = run(path, sha, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '1'})
        self.assertEqual(code, train_entry.EXIT_BUDGET, payload)
        self.assertGreater(seen['n'], 0)
        self.assertEqual(lc.checkpoints(lc.load_lines(os.path.join(self.output(), 'RUN_LINEAGE.jsonl'))), [])

    def test_post_complete_failure_leaves_line_that_is_not_a_candidate(self):
        """The line and its log rows take space too.  If that check fails the line remains, and it counts for nothing."""
        path, sha = self.fx.write_config()
        real = eb.BudgetGuard.post_complete

        def failing(guard, epoch, digest):
            guard.backend.free_bytes = eb.FOUR_TB_FLOOR - 1
            return real(guard, epoch, digest)

        with mock.patch.object(eb.BudgetGuard, 'post_complete', failing):
            code, payload = run(path, sha, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '1'})
        self.assertEqual(code, train_entry.EXIT_BUDGET, payload)
        root = self.output()
        bound = [{'root_id': 'syn-out', 'path': root, 'lineage_sha256': lc.sha256_file(os.path.join(root, lc.LINEAGE_FILE))}]
        view = lc.load_bound_roots(bound)
        complete = lc.checkpoints(view['rows'])
        self.assertEqual(len(complete), 1, 'the completion line is there')
        problems = lc.publication_problems(complete[0], view['budget_rows'])
        self.assertTrue(any('post_complete' in p for p in problems), problems)
        self.assertTrue(lc.candidate_problems(complete, view['budget_rows']))

    def test_forged_completion_line_is_not_a_candidate(self):
        """A completion line with no matching budget evidence: from the old write order, or written by hand."""
        path, sha = self.fx.write_config()
        code, payload = run(path, sha, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '1'})
        self.assertEqual(code, 0, payload)
        rows = lc.load_lines(payload['lineage'])
        line = lc.checkpoints(rows)[0]
        self.assertEqual(lc.publication_problems(line, {}), ['epoch 1 of %s: budget log has no single passing after_save for this SHA' % line['branch_id'],
                                                             'epoch 1 of %s: budget log has no single passing post_complete for this SHA' % line['branch_id']])
        no_evidence = {k: v for k, v in line.items() if k != 'publication'}
        self.assertTrue(lc.publication_problems(no_evidence, {line['run_id']: []}))
        failed = {line['run_id']: [{'event': 'after_save', 'checkpoint_sha256': line['checkpoint_sha256'], 'passed': False},
                                   {'event': 'post_complete', 'checkpoint_sha256': line['checkpoint_sha256'], 'passed': True}]}
        self.assertTrue(lc.publication_problems(line, failed))

    def test_final_report_refuses_chain_without_evidence(self):
        """Mechanism end to end: a whole 1-100 chain with one bad row does not claim all 100."""
        import test_lineage as tl
        rows = tl.numbered([tl.START] + tl.branch('A', 1, 100) + [dict(kind='leaf_decision', leaf_checkpoint_sha256=tl.sha('A', 100), basis='initial', reason_code='first', reason_text='')])
        good = tl.passing_budget(rows)
        self.assertTrue(lc.report(rows, 'final', budget_rows=good)['claims_all_100'])
        bad = json.loads(json.dumps(good))
        [r for r in bad['run-A'] if r['checkpoint_sha256'] == tl.sha('A', 50) and r['event'] == 'after_save'][0]['passed'] = False
        result = lc.report(rows, 'final', budget_rows=bad)
        self.assertFalse(result['claims_all_100'])
        self.assertIsNone(result['candidates'])
        self.assertTrue(any('epoch 50' in p for p in result['problems']))

    def test_resume_from_ineligible_checkpoint_refused(self):
        """The resume path asks the same question as the final check."""
        path, sha = self.fx.write_config()
        code, payload = run(path, sha, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '1'})
        self.assertEqual(code, 0, payload)
        root = self.output()
        log = os.path.join(payload['run_dir'], 'budget_log.jsonl')
        rows = [json.loads(x) for x in open(log, encoding='utf-8')]
        with open(log, 'wb') as handle:
            for row in rows:
                handle.write((json.dumps(dict(row, passed=False) if row.get('event') == 'post_complete' else row) + '\n').encode())
        line = lc.checkpoints(lc.load_lines(payload['lineage']))[0]
        values = self.fx.resume_values([(payload['root_id'], root)])
        path_r, sha_r = self.fx.write_config(name='r.json', output_name='out_r', overrides=values)
        code, out = run(path_r, sha_r, '--resume-checkpoint', line['checkpoint_path'], '--resume-sha256', line['checkpoint_sha256'],
                        '--resume-run-id', line['run_id'], '--resume-root-id', line['root_id'], sub='resume')
        self.assertEqual(code, train_entry.EXIT_RESUME, out)
        self.assertIn('post_complete', out['refused'])

    def test_settled_on_success_and_on_failure(self):
        path, sha = self.fx.write_config()
        code, payload = run(path, sha, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '1'})
        self.assertEqual(payload['settlement']['state'], 'FIXTURE_COMMITTED')
        path, sha = self.fx.write_config(name='f.json', output_name='out_f', overrides={'budget_save_hard_limit_bytes': 200})
        code, payload = run(path, sha, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '1'})
        self.assertEqual(code, train_entry.EXIT_BUDGET)
        self.assertEqual(payload['settlement']['state'], 'FIXTURE_HELD')
        self.assertTrue(ck)
        self.assertTrue(events)


if __name__ == '__main__':
    unittest.main()

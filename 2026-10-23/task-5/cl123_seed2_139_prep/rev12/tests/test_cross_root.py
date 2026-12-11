"""CL94 sections 4.2 and 4.3: cross-root resume and verification records, one counterexample per ruled rule (23:20, 23:24, 23:36)."""
import json
import os
import random
import tempfile
import unittest

import fixture_factory as ff
import entry_budget as eb
import entry_checkpoint as ck
import entry_verification as ev
import lineage_check as lc
import test_lineage as tl
import train_entry
from test_flow_standin import lines, run

RULE = ev.CURRENT_RULE_VERSION
ROOT, CKPT = 'root-old', 'c' * 64


def stamped(record):
    return dict(record, content_sha256=ev.content_sha256(record))


def first(rid='v1', result='pass', rule=RULE, root=ROOT, ckpt=CKPT):
    return stamped(ev.make_record(rid, 'verification', root, ckpt, rule, result, {'source': 'synthetic'}))


def correction(rid, target, result='pass', rule=RULE, kind='correction'):
    record = ev.make_record(rid, kind, target['old_root_id'], target['checkpoint_sha256'], rule, None if kind == 'revocation' else result,
                            {'source': 'synthetic'}, ev.reference_to(target))
    return stamped(record)


class CurrentResultTests(unittest.TestCase):
    def result(self, records, rule=RULE):
        return ev.current_result(records, ROOT, CKPT, rule)

    def test_single_pass_usable(self):
        self.assertTrue(self.result([first()])['usable'])

    def test_no_record_no_pass(self):
        out = self.result([])
        self.assertEqual((out['usable'], out['state']), (False, 'none'))

    def test_historic_pass_then_revocation_unusable(self):
        a = first()
        out = self.result([a, correction('v2', a, kind='revocation')])
        self.assertEqual((out['usable'], out['state']), (False, 'revoked'))

    def test_pass_corrected_to_fail_unusable(self):
        a = first()
        out = self.result([a, correction('v2', a, 'fail')])
        self.assertEqual((out['usable'], out['state']), (False, 'fail'))

    def test_fail_corrected_to_pass_usable(self):
        a = first(result='fail')
        self.assertTrue(self.result([a, correction('v2', a, 'pass')])['usable'])

    def test_revoked_then_corrected_uses_the_unique_end(self):
        a = first()
        b = correction('v2', a, kind='revocation')
        self.assertTrue(self.result([a, b, correction('v3', b, 'pass')])['usable'])

    def test_fork_blocks(self):
        a = first()
        out = self.result([a, correction('v2', a, 'pass'), correction('v3', a, 'fail')])
        self.assertEqual((out['usable'], out['state']), (False, 'blocked'))
        self.assertTrue(any('fork' in p for p in out['problems']))

    def test_fork_blocks_even_when_both_ends_pass(self):
        a = first()
        out = self.result([a, correction('v2', a, 'pass'), correction('v3', a, 'pass')])
        self.assertEqual(out['state'], 'blocked')

    def test_two_unreplaced_ends_block(self):
        out = self.result([first('v1'), first('v2')])
        self.assertEqual(out['state'], 'blocked')
        self.assertIn('unreplaced ends', out['problems'][0])

    def test_conflicting_independent_results_block(self):
        self.assertEqual(self.result([first('v1'), first('v2', 'fail')])['state'], 'blocked')

    def test_order_and_time_never_pick(self):
        """Same records in any order give the same answer; there is no time field to pick by."""
        a = first()
        b = correction('v2', a, 'fail')
        records = [a, b, correction('v3', b, 'pass')]
        answers = set()
        for seed in range(6):
            random.Random(seed).shuffle(records)
            answers.add((self.result(records)['state'], self.result(records)['record']['record_id']))
        self.assertEqual(answers, {('pass', 'v3')})
        self.assertFalse({'time', 'created', 'timestamp'} & set(a))

    def test_last_line_does_not_win_a_fork(self):
        a = first()
        self.assertEqual(self.result([a, correction('v2', a, 'fail'), correction('v3', a, 'pass')])['state'], 'blocked')

    def test_cross_object_reference_rejected(self):
        other = first('o1', ckpt='d' * 64)
        forged = stamped(ev.make_record('v2', 'correction', ROOT, CKPT, RULE, 'pass', {'source': 's'}, ev.reference_to(other)))
        out = self.result([first(), other, forged])
        self.assertEqual(out['state'], 'blocked')
        self.assertTrue(any('cross-object' in p for p in out['problems']))

    def test_cross_root_reference_rejected(self):
        other = first('o1', root='root-other')
        forged = stamped(ev.make_record('v2', 'correction', ROOT, CKPT, RULE, 'pass', {'source': 's'}, ev.reference_to(other)))
        self.assertEqual(self.result([other, forged])['state'], 'blocked')

    def test_missing_reference_rejected(self):
        a = first()
        out = self.result([correction('v2', a, 'pass')])
        self.assertEqual(out['state'], 'blocked')
        self.assertTrue(any('missing' in p for p in out['problems']))

    def test_reference_with_wrong_content_sha_rejected(self):
        a = first()
        ref = dict(ev.reference_to(a), content_sha256='0' * 64)
        forged = stamped(ev.make_record('v2', 'correction', ROOT, CKPT, RULE, 'pass', {'source': 's'}, ref))
        out = self.result([a, forged])
        self.assertTrue(any('content SHA' in p for p in out['problems']))

    def test_reference_by_id_only_rejected(self):
        a = first()
        forged = stamped(ev.make_record('v2', 'correction', ROOT, CKPT, RULE, 'pass', {'source': 's'}, {'record_id': 'v1'}))
        self.assertEqual(self.result([a, forged])['state'], 'blocked')

    def test_cycle_rejected(self):
        ref_a = {'record_id': 'v2', 'content_sha256': 'x', 'old_root_id': ROOT, 'checkpoint_sha256': CKPT}
        ref_b = {'record_id': 'v1', 'content_sha256': 'y', 'old_root_id': ROOT, 'checkpoint_sha256': CKPT}
        a = stamped(ev.make_record('v1', 'correction', ROOT, CKPT, RULE, 'pass', {'source': 's'}, ref_a))
        b = stamped(ev.make_record('v2', 'correction', ROOT, CKPT, RULE, 'pass', {'source': 's'}, ref_b))
        out = self.result([a, b])
        self.assertEqual(out['state'], 'blocked')
        self.assertTrue(any('circular' in p for p in out['problems']))

    def test_edited_record_rejected(self):
        a = dict(first(result='fail'), result='pass')
        self.assertTrue(any('content SHA' in p for p in self.result([a])['problems']))

    def test_old_rule_version_pass_not_carried(self):
        out = self.result([first(rule='cl94-crossroot-v0')])
        self.assertEqual((out['usable'], out['state']), (False, 'rule_version_differs'))
        self.assertTrue(self.result([first(rule='cl94-crossroot-v0')], 'cl94-crossroot-v0')['usable'])

    def test_record_needs_evidence_source(self):
        record = ev.make_record('v1', 'verification', ROOT, CKPT, RULE, 'pass', {})
        self.assertEqual(self.result([stamped(record)])['state'], 'blocked')

    def test_revocation_must_name_target(self):
        record = ev.make_record('v1', 'revocation', ROOT, CKPT, RULE, None, {'source': 's'})
        self.assertEqual(self.result([stamped(record)])['state'], 'blocked')


class StoreTests(unittest.TestCase):
    def files(self, d, reserve=1 << 21):
        root = os.path.join(d, 'new')
        guard = eb.BudgetGuard(eb.BudgetLimits(1 << 30, 100, 1 << 21, 0, 0, reserve), eb.FixtureBudgetBackend(root, eb.FOUR_TB_FLOOR + (1 << 30)))
        guard.open(None)
        files = eb.ControlledFiles(root, guard)
        files.make_root()
        return files, root

    def test_store_refuses_old_root(self):
        with tempfile.TemporaryDirectory() as d:
            files, _ = self.files(d)
            with self.assertRaises(ev.VerificationRefused):
                ev.VerificationStore(os.path.join(d, 'old', 'x.jsonl'), files, [os.path.join(d, 'old')])

    def test_store_refuses_without_budget(self):
        """Written first and billed later is what 23:24 forbids: no controlled files, no record."""
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ev.VerificationRefused):
                ev.VerificationStore(os.path.join(d, 'x.jsonl'), None)

    def test_verification_reserve_charged(self):
        with tempfile.TemporaryDirectory() as d:
            files, root = self.files(d)
            before = files.guard.spent['verification']
            store = ev.VerificationStore(os.path.join(root, 'v.jsonl'), files)
            store.append(ev.make_record('v1', 'verification', ROOT, CKPT, RULE, 'pass', {'source': 's'}))
            self.assertGreater(files.guard.spent['verification'], before)

    def test_verification_reserve_exhausted_stops(self):
        with tempfile.TemporaryDirectory() as d:
            files, root = self.files(d, reserve=100)
            store = ev.VerificationStore(os.path.join(root, 'v.jsonl'), files)
            with self.assertRaises(eb.BudgetStop):
                store.append(ev.make_record('v1', 'verification', ROOT, CKPT, RULE, 'pass', {'source': 's'}))
            self.assertFalse(os.path.exists(os.path.join(root, 'v.jsonl')))

    def test_store_only_appends(self):
        with tempfile.TemporaryDirectory() as d:
            files, root = self.files(d)
            store = ev.VerificationStore(os.path.join(root, 'v.jsonl'), files)
            a = store.append(ev.make_record('v1', 'verification', ROOT, CKPT, RULE, 'pass', {'source': 's'}))
            with open(store.path, 'rb') as handle:
                before = handle.read()
            store.append(ev.make_record('v2', 'revocation', ROOT, CKPT, RULE, None, {'source': 's'}, ev.reference_to(a)))
            with open(store.path, 'rb') as handle:
                self.assertTrue(handle.read().startswith(before))

    def test_read_root_explicitly_bound(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, 'v.jsonl')
            with open(path, 'w', encoding='utf-8', newline='\n') as handle:
                handle.write(json.dumps(first()) + '\n')
            self.assertEqual(len(ev.load_records([ff.binding(path)])), 1)
            with self.assertRaises(ev.VerificationRefused):
                ev.load_records([{'path': path, 'sha256': '0' * 64}])


class ChainTests(unittest.TestCase):
    """Pure logic over a merged view: 1-30 from a settled root, 31-100 from a new one."""

    def rows(self):
        return tl.numbered([tl.START] + tl.branch('A', 1, 40) + tl.branch('B', 31, 100, origin=tl.oref('A', 30))
                           + [dict(kind='leaf_decision', leaf_checkpoint_sha256=tl.sha('B', 100), basis='initial', reason_code='first', reason_text='')])

    def test_old_1_30_new_31_100_is_the_main_chain(self):
        rows = self.rows()
        result = lc.report(rows, 'final', budget_rows=tl.passing_budget(rows), verification=tl.passing_verification(rows))
        self.assertEqual(result['problems'], [])
        self.assertEqual({c['root_id'] for c in result['candidates'] if c['epoch'] <= 30}, {'root-A'})
        self.assertEqual({c['root_id'] for c in result['candidates'] if c['epoch'] > 30}, {'root-B'})
        self.assertEqual(result['abandoned_checkpoints'][0], {'branch_id': 'A', 'epoch': 31, 'root_id': 'root-A'})
        self.assertEqual(len(result['abandoned_checkpoints']), 10, 'abandoned files stay outside the chain')

    def test_no_verification_blocks_cross_root_chain(self):
        rows = self.rows()
        result = lc.report(rows, 'final', budget_rows=tl.passing_budget(rows))
        self.assertTrue(any('no verification records' in p for p in result['problems']))
        self.assertFalse(result['claims_all_100'])

    def test_one_revoked_row_blocks_chain(self):
        rows = self.rows()
        verification = tl.passing_verification(rows)
        target = [r for r in verification['records'] if r['checkpoint_sha256'] == tl.sha('A', 15)][0]
        verification['records'].append(correction('rev', target, kind='revocation'))
        result = lc.report(rows, 'final', budget_rows=tl.passing_budget(rows), verification=verification)
        self.assertTrue(any('epoch 15' in p and 'revoked' in p for p in result['problems']))
        self.assertFalse(result['claims_all_100'])

    def test_origin_without_root_identity_rejected(self):
        origin = {k: v for k, v in tl.oref('A', 30).items() if k != 'root_id'}
        rows = tl.numbered([tl.START] + tl.branch('A', 1, 30) + [tl.ck('B', 31, origin=origin, prev=None)])
        self.assertTrue(any('must carry' in p for p in lc.check_structure(rows)))

    def test_origin_naming_another_root_rejected(self):
        origin = dict(tl.oref('A', 30), root_id='root-X')
        rows = tl.numbered([tl.START] + tl.branch('A', 1, 30) + [tl.ck('B', 31, origin=origin, prev=None)])
        self.assertTrue(any('another run or root' in p for p in lc.check_structure(rows)))

    def test_origin_naming_another_run_rejected(self):
        origin = dict(tl.oref('A', 30), run_id='run-X')
        rows = tl.numbered([tl.START] + tl.branch('A', 1, 30) + [tl.ck('B', 31, origin=origin, prev=None)])
        self.assertTrue(any('another run or root' in p for p in lc.check_structure(rows)))


class FlowTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='cl94')
        self.fx = ff.Fixture(os.path.join(self.tmp.name, 'fx'))
        path, sha = self.fx.write_config(output_name='old')
        code, self.old = run(path, sha, env={'CL89_STANDIN_STOP_AFTER_EPOCHS': '3'})
        self.assertEqual(code, 0, self.old)
        self.old_root = os.path.dirname(self.old['lineage'])
        self.rows = lc.checkpoints(lc.load_lines(self.old['lineage']))

    def tearDown(self):
        self.tmp.cleanup()

    def args(self, row):
        return ['--resume-checkpoint', row['checkpoint_path'], '--resume-sha256', row['checkpoint_sha256'], '--resume-run-id', row['run_id'],
                '--resume-root-id', row['root_id']]

    def resume(self, row, output='new', name='new.json', records=(), overrides=None, epochs='5', parents=None):
        values = self.fx.resume_values(parents or [(self.old['root_id'], self.old_root)], records)
        values.update(overrides or {})
        path, sha = self.fx.write_config(name=name, output_name=output, overrides=values)
        return run(path, sha, *self.args(row), sub='resume', env={'CL89_STANDIN_STOP_AFTER_EPOCHS': epochs})

    def snapshot(self, root):
        out = {}
        for base, _dirs, names in os.walk(root):
            for name in names:
                full = os.path.join(base, name)
                out[full] = lc.sha256_file(full)
        return out

    def test_resume_new_root_cross_root_chain(self):
        """Resume from epoch 2 of a settled root with 3 epochs; the old file 3 stays out of the chain and on disk."""
        before = self.snapshot(self.old_root)
        code, out = self.resume(self.rows[1], epochs='4')
        self.assertEqual(code, 0, out)
        self.assertEqual(self.snapshot(self.old_root), before, 'the old root is read only')
        new_root = os.path.dirname(out['lineage'])
        self.assertNotEqual(os.path.normcase(new_root), os.path.normcase(self.old_root))
        bound = [{'root_id': self.old['root_id'], 'path': self.old_root, 'lineage_sha256': lc.sha256_file(self.old['lineage'])},
                 {'root_id': out['root_id'], 'path': new_root, 'lineage_sha256': lc.sha256_file(out['lineage'])}]
        view = lc.load_bound_roots(bound)
        self.assertEqual(view['problems'] + lc.check_structure(view['rows']), [])
        tip = lc.checkpoints(view['rows'])[-1]['checkpoint_sha256']
        chain = lc.main_chain(view['rows'], tip)
        self.assertEqual([(r['epoch'], r['root_id']) for r in chain],
                         [(1, self.old['root_id']), (2, self.old['root_id']), (3, out['root_id']), (4, out['root_id'])])
        self.assertEqual([r['epoch'] for r in lc.abandoned(view['rows'], chain)], [3])
        self.assertTrue(os.path.exists(self.rows[2]['checkpoint_path']), 'the abandoned file stays and is billed')
        records = [json.loads(x) for x in open(os.path.join(new_root, 'verification_records.jsonl'), encoding='utf-8')]
        self.assertEqual([r['result'] for r in records], ['pass', 'pass'])
        self.assertEqual({r['old_root_id'] for r in records}, {self.old['root_id']})
        for key in ('checkpoint_sha256', 'rule_version', 'evidence'):
            self.assertTrue(all(r[key] for r in records))
        verification = {'records': records, 'approved_rule_version': RULE, 'final_root_id': out['root_id']}
        self.assertEqual(lc.candidate_problems(chain, view['budget_rows'], verification), [])
        self.assertEqual(lines(out['run_dir'], 'run_events.jsonl')[-1]['kind'], 'run_end')

    def test_settled_state_alone_is_no_pass(self):
        """Root settled, but the file was changed afterwards: refused, with a fail record, and nothing trained."""
        with open(self.rows[0]['checkpoint_path'], 'ab') as handle:
            handle.write(b'x')
        code, out = self.resume(self.rows[1])
        self.assertEqual(code, train_entry.EXIT_RESUME, out)
        self.assertIn('file SHA differs', out['refused'])
        new_root = self.fx.synthetic_values('new')['output_dir']
        records = [json.loads(x) for x in open(os.path.join(new_root, 'verification_records.jsonl'), encoding='utf-8')]
        self.assertEqual(records[-1]['result'], 'fail')

    def test_part_or_unregistered_file_refused(self):
        stray = self.rows[1]['checkpoint_path'] + '.part'
        with open(stray, 'wb') as handle:
            handle.write(b'partial')
        code, out = self.resume(dict(self.rows[1], checkpoint_path=stray, checkpoint_sha256=lc.sha256_file(stray)))
        self.assertEqual(code, train_entry.EXIT_RESUME, out)
        self.assertIn('not registered', out['refused'])

    def test_unbound_root_refused(self):
        code, out = self.resume(dict(self.rows[1], root_id='other-root'))
        self.assertEqual(code, train_entry.EXIT_RESUME, out)
        self.assertIn('not bound', out['refused'])

    def test_lineage_sha_binding_refused(self):
        values = self.fx.resume_values([(self.old['root_id'], self.old_root)])
        values['parent_roots'][0]['lineage_sha256'] = '0' * 64
        path, sha = self.fx.write_config(name='n.json', output_name='new', overrides=values)
        code, out = run(path, sha, *self.args(self.rows[1]), sub='resume')
        self.assertEqual(code, train_entry.EXIT_RESUME, out)
        self.assertIn('bound SHA', out['refused'])

    def test_output_overlapping_parent_refused(self):
        values = self.fx.resume_values([(self.old['root_id'], self.old_root)])
        path, sha = self.fx.write_config(name='n.json', output_name=os.path.join('old', 'nested'), overrides=values)
        code, out = run(path, sha, *self.args(self.rows[1]), sub='resume')
        self.assertEqual(code, train_entry.EXIT_RESUME, out)
        self.assertIn('overlaps parent', out['refused'])

    def test_same_root_resume_refused(self):
        values = self.fx.resume_values([(self.old['root_id'], self.old_root)])
        path, sha = self.fx.write_config(name='n.json', output_name='old', overrides=values)
        code, out = run(path, sha, *self.args(self.rows[1]), sub='resume')
        self.assertEqual(code, train_entry.EXIT_BUDGET, out)
        self.assertIn('already exists', out['refused'])

    def write_records(self, name, records):
        path = os.path.join(self.fx.base, name)
        with open(path, 'w', encoding='utf-8', newline='\n') as handle:
            for record in records:
                handle.write(json.dumps(record) + '\n')
        return path

    def test_revoked_parent_refuses_resume(self):
        """A historic pass plus a revocation: the resume does not find the pass good, and writes no new one past it."""
        row = self.rows[0]
        a = first('v1', root=row['root_id'], ckpt=row['checkpoint_sha256'])
        path = self.write_records('revoked.jsonl', [a, correction('v2', a, kind='revocation')])
        code, out = self.resume(self.rows[1], records=[path])
        self.assertEqual(code, train_entry.EXIT_RESUME, out)
        self.assertIn('revoked', out['refused'])

    def test_conflicting_parent_records_refuse_resume(self):
        row = self.rows[0]
        path = self.write_records('conflict.jsonl', [first('v1', root=row['root_id'], ckpt=row['checkpoint_sha256']),
                                                     first('v2', 'fail', root=row['root_id'], ckpt=row['checkpoint_sha256'])])
        code, out = self.resume(self.rows[1], records=[path])
        self.assertEqual(code, train_entry.EXIT_RESUME, out)
        self.assertIn('blocked', out['refused'])

    def test_verification_rule_version_exact(self):
        code, out = self.resume(self.rows[1], overrides={'approved_verification_rule_version': 'cl94-crossroot-v0'})
        self.assertEqual(code, train_entry.EXIT_RESUME, out)
        self.assertIn('not the rule this code implements', out['refused'])

    def test_old_version_pass_refuses_resume(self):
        row = self.rows[0]
        path = self.write_records('old.jsonl', [first('v1', rule='cl94-crossroot-v0', root=row['root_id'], ckpt=row['checkpoint_sha256'])])
        code, out = self.resume(self.rows[1], records=[path])
        self.assertEqual(code, train_entry.EXIT_RESUME, out)
        self.assertIn('rule_version_differs', out['refused'])

    def test_missing_recovery_state_refused(self):
        import torch
        state = torch.load(self.rows[1]['checkpoint_path'], map_location='cpu', weights_only=False)
        del state['cl89_rng']
        problems = ck.recovery_state_problems(lambda p: state)(self.rows[1]['checkpoint_path'], self.rows[1], {})
        self.assertIn('recovery state has no cl89_rng', problems)

    def test_chain_of_three_roots(self):
        """A second resume binds both earlier roots; the first root's records come in through the bound read root."""
        code, second = self.resume(self.rows[1], output='second', name='second.json', epochs='3')
        self.assertEqual(code, 0, second)
        second_root = os.path.dirname(second['lineage'])
        tip = lc.checkpoints(lc.load_lines(second['lineage']))[-1]
        code, third = self.resume(tip, output='third', name='third.json', epochs='5',
                                  parents=[(self.old['root_id'], self.old_root), (second['root_id'], second_root)],
                                  records=[os.path.join(second_root, 'verification_records.jsonl')])
        self.assertEqual(code, 0, third)
        new = [json.loads(x) for x in open(os.path.join(os.path.dirname(third['lineage']), 'verification_records.jsonl'), encoding='utf-8')]
        self.assertEqual([r['old_root_id'] for r in new], [second['root_id']], 'only rows with no record yet get one')

    def test_unbound_parent_of_parent_refused(self):
        code, second = self.resume(self.rows[1], output='second', name='second.json', epochs='3')
        self.assertEqual(code, 0, second)
        tip = lc.checkpoints(lc.load_lines(second['lineage']))[-1]
        code, third = self.resume(tip, output='third', name='third.json', parents=[(second['root_id'], os.path.dirname(second['lineage']))])
        self.assertEqual(code, train_entry.EXIT_RESUME, third)
        self.assertIn('lineage has problems', third['refused'])


if __name__ == '__main__':
    unittest.main()

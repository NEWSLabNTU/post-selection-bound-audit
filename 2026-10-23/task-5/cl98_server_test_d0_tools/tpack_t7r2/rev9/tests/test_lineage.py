"""Pure logic: RUN_LINEAGE checker, main chain and leaf decisions."""
import hashlib
import json
import os
import tempfile
import unittest

import fixture_factory  # noqa: F401  (sets sys.path)
import entry_verification as ev
import lineage_check as lc


def sha(branch, epoch):
    return hashlib.sha256(('%s:%d' % (branch, epoch)).encode()).hexdigest()


def ref(branch, epoch):
    return {'checkpoint_sha256': sha(branch, epoch), 'epoch': epoch, 'branch_id': branch}


def oref(branch, epoch):
    return dict(ref(branch, epoch), run_id='run-' + branch, root_id='root-' + branch)


def passing_budget(rows):
    """Publication evidence for every completion line in `rows`: what a clean run's budget logs hold."""
    out = {}
    for row in rows:
        if row['kind'] == 'checkpoint_complete':
            for event in ('after_save', 'post_complete'):
                out.setdefault(row['run_id'], []).append({'event': event, 'checkpoint_sha256': row['checkpoint_sha256'], 'passed': True})
    return out


def passing_verification(rows, root='root-A'):
    records = []
    for row in rows:
        if row['kind'] == 'checkpoint_complete' and row['root_id'] == root:
            record = ev.make_record('v-' + row['checkpoint_sha256'][:12], 'verification', root, row['checkpoint_sha256'], ev.CURRENT_RULE_VERSION,
                                    'pass', {'synthetic': True})
            records.append(dict(record, content_sha256=ev.content_sha256(record)))
    return {'records': records, 'approved_rule_version': ev.CURRENT_RULE_VERSION, 'final_root_id': 'root-B'}


def ck(branch, epoch, step=None, prev='auto', origin=None, **extra):
    if prev == 'auto':
        first = epoch == (origin['epoch'] + 1 if origin else 1)
        prev = None if first else ref(branch, epoch - 1)
    row = {'kind': 'checkpoint_complete', 'run_id': 'run-' + branch, 'root_id': 'root-' + branch, 'publication': {'sha_readback': True}, 'branch_id': branch, 'epoch': epoch,
           'global_step': step if step is not None else epoch * 10, 'checkpoint_path': '/ck/%s-%d.ckpt' % (branch, epoch),
           'checkpoint_sha256': sha(branch, epoch), 'prev_same_branch': prev, 'resume_origin': origin}
    row.update(extra)
    return row


START = {'kind': 'run_start', 'run_id': 'run-A', 'branch_id': 'A', 'resume_origin': None, 'recovery_reasons': ['node_failure']}


def numbered(rows):
    return [dict(r, _line=i + 1) for i, r in enumerate(rows)]


def branch(name, first, last, origin=None):
    return [ck(name, e, origin=origin) for e in range(first, last + 1)]


def scenario_40_30_100():
    """Original branch completes to 40; rollback to 30; a new branch completes to 100."""
    return numbered([START] + branch('A', 1, 40) + branch('B', 31, 100, origin=oref('A', 30)))


class ChainTests(unittest.TestCase):
    def test_chain_40_resume_30_to_100(self):
        rows = scenario_40_30_100()
        self.assertEqual(lc.check_structure(rows), [])
        chain = lc.main_chain(rows, sha('B', 100))
        self.assertEqual([r['epoch'] for r in chain], list(range(1, 101)))
        self.assertEqual({r['branch_id'] for r in chain if r['epoch'] <= 30}, {'A'})
        self.assertEqual({r['branch_id'] for r in chain if r['epoch'] > 30}, {'B'})
        self.assertEqual(lc.check_final(chain), [])
        left = lc.abandoned(rows, chain)
        self.assertEqual([(r['branch_id'], r['epoch']) for r in left], [('A', e) for e in range(31, 41)])

    def test_abandoned_branch_not_in_candidates(self):
        rows = scenario_40_30_100()
        candidates = lc.candidate_list(lc.main_chain(rows, sha('B', 100)))
        abandoned = {sha('A', e) for e in range(31, 41)}
        self.assertFalse(abandoned & {c['checkpoint_sha256'] for c in candidates})
        self.assertEqual(len(candidates), 100)

    def test_junction_epoch_gap_rejected(self):
        rows = numbered([START] + branch('A', 1, 30) + [ck('B', 32, origin=oref('A', 30), prev=None)])
        self.assertTrue(any('junction skips' in p for p in lc.check_structure(rows)))

    def test_junction_origin_sha_mismatch_rejected(self):
        bad = dict(oref('A', 30), checkpoint_sha256='0' * 64)
        rows = numbered([START] + branch('A', 1, 30) + [ck('B', 31, origin=bad, prev=None)])
        self.assertTrue(any('not a registered checkpoint' in p for p in lc.check_structure(rows)))

    def test_running_prefix_epoch_1_ok(self):
        rows = numbered([START, ck('A', 1)])
        self.assertEqual(lc.check_structure(rows), [])
        self.assertEqual(lc.check_running_prefix(lc.main_chain(rows, sha('A', 1))), [])

    def test_running_prefix_gap_rejected(self):
        self.assertTrue(lc.check_running_prefix([{'epoch': 1}, {'epoch': 3}]))

    def test_final_requires_all_100(self):
        rows = numbered([START] + branch('A', 1, 99))
        problems = lc.check_final(lc.main_chain(rows, sha('A', 99)))
        self.assertTrue(any('not all 100' in p for p in problems))

    def test_incomplete_chain_does_not_claim_all_100(self):
        rows = numbered([START] + branch('A', 1, 40) + [dict(kind='leaf_decision', leaf_checkpoint_sha256=sha('A', 40),
                                                             basis='initial', reason_code='first', reason_text='')])
        result = lc.report(rows, 'final')
        self.assertFalse(result['claims_all_100'])
        self.assertIsNone(result['candidates'])
        self.assertTrue(result['problems'])

    def test_main_checkpoint_is_last_epoch(self):
        rows = scenario_40_30_100()
        rows = rows + numbered([dict(kind='leaf_decision', leaf_checkpoint_sha256=sha('B', 100), basis='initial', reason_code='first', reason_text='')])
        rows[-1]['_line'] = len(rows)
        result = lc.report(rows, 'final', budget_rows=passing_budget(rows), verification=passing_verification(rows))
        self.assertEqual(result['problems'], [])
        self.assertTrue(result['claims_all_100'])
        self.assertEqual(result['main_checkpoint_sha256'], sha('B', 100))
        self.assertEqual(result['candidates'][-1]['epoch'], 100)

    def test_unregistered_file_not_candidate(self):
        rows = numbered([START, ck('A', 1)])
        with tempfile.TemporaryDirectory() as d:
            open(os.path.join(d, 'A-1.ckpt'), 'w').close()
            open(os.path.join(d, 'stray.ckpt'), 'w').close()
            open(os.path.join(d, 'epoch=002.ckpt.part'), 'w').close()
            self.assertEqual(lc.unregistered_files(rows, d), ['epoch=002.ckpt.part', 'stray.ckpt'])
        self.assertEqual([c['epoch'] for c in lc.candidate_list(lc.main_chain(rows, sha('A', 1)))], [1])


class StructureTests(unittest.TestCase):
    def test_cycle_rejected(self):
        a = ck('A', 1, prev=ref('A', 2))
        b = ck('A', 2, prev=ref('A', 1))
        problems = lc.check_structure(numbered([START, a, b]))
        self.assertTrue(any('cycle' in p for p in problems))

    def test_parent_sha_missing_rejected(self):
        rows = numbered([START, ck('A', 1), ck('A', 2, prev=dict(ref('A', 1), checkpoint_sha256='f' * 64))])
        self.assertTrue(any('not a registered checkpoint' in p for p in lc.check_structure(rows)))

    def test_parent_sha_mismatch_rejected(self):
        rows = numbered([START, ck('A', 1), ck('A', 2), ck('A', 3, prev=ref('A', 1))])
        self.assertTrue(any('not the previous line' in p for p in lc.check_structure(rows)))

    def test_epoch_duplicate_rejected(self):
        dup = ck('A', 1)
        dup['checkpoint_sha256'] = 'a' * 64
        problems = lc.check_structure(numbered([START, ck('A', 1), dup]))
        self.assertTrue(any('repeated' in p for p in problems))

    def test_epoch_skip_rejected(self):
        rows = numbered([START, ck('A', 1), ck('A', 3, prev=ref('A', 1))])
        self.assertTrue(any('does not follow' in p for p in lc.check_structure(rows)))

    def test_global_step_not_increasing_rejected(self):
        rows = numbered([START, ck('A', 1, step=10), ck('A', 2, step=10)])
        self.assertTrue(any('does not advance' in p for p in lc.check_structure(rows)))

    def test_main_flag_field_rejected(self):
        rows = numbered([START, ck('A', 1, is_main=True)])
        self.assertTrue(any('flag refused' in p for p in lc.check_structure(rows)))


def leaf(target, basis='initial', code='first', text=''):
    return {'kind': 'leaf_decision', 'leaf_checkpoint_sha256': target, 'basis': basis, 'reason_code': code, 'reason_text': text}


class LeafTests(unittest.TestCase):
    def base(self):
        return [START] + branch('A', 1, 40) + branch('B', 31, 100, origin=oref('A', 30))

    def test_leaf_change_without_reason_rejected(self):
        rows = numbered(self.base() + [leaf(sha('A', 40)), leaf(sha('B', 100), 'recovery', 'because')])
        self.assertTrue(any('preregistered recovery reason' in p for p in lc.check_structure(rows)))

    def test_leaf_change_with_dev_basis_rejected(self):
        rows = numbered(self.base() + [leaf(sha('A', 40)), leaf(sha('B', 100), 'recovery', 'node_failure', 'dev score was better')])
        self.assertTrue(any('dev scores' in p for p in lc.check_structure(rows)))

    def test_leaf_change_with_registered_reason_ok(self):
        rows = numbered(self.base() + [leaf(sha('A', 40)), leaf(sha('B', 100), 'recovery', 'node_failure', 'node lost at epoch 40')])
        self.assertEqual(lc.check_structure(rows), [])
        self.assertEqual(lc.selected_leaf(rows), sha('B', 100))

    def test_leaf_change_after_freeze_rejected(self):
        freeze = {'kind': 'candidate_freeze', 'leaf_checkpoint_sha256': sha('B', 100), 'candidate_list_sha256': 'c' * 64, 'main_checkpoint_sha256': sha('B', 100)}
        rows = numbered(self.base() + [leaf(sha('B', 100)), freeze, leaf(sha('A', 40), 'recovery', 'node_failure')])
        self.assertTrue(any('after the candidate freeze' in p for p in lc.check_structure(rows)))

    def test_cli_decide_and_freeze_write_only_appends(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, 'RUN_LINEAGE.jsonl')
            for row in self.base():
                lc.append_line(path, row)
            before = open(path, 'rb').read()
            lc.decide_leaf(path, sha('B', 100), 'initial', 'first')
            rows = lc.load_lines(path)
            row, candidates = lc.freeze(path, verify=False, budget_rows=passing_budget(rows), verification=passing_verification(rows))
            self.assertTrue(open(path, 'rb').read().startswith(before))
            self.assertEqual(row['candidate_list_sha256'], lc.candidate_sha256(candidates))
            with self.assertRaises(lc.LineageError):
                lc.decide_leaf(path, sha('A', 40), 'recovery', 'node_failure')

    def test_incomplete_last_line_is_an_error(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, 'x.jsonl')
            with open(path, 'wb') as handle:
                handle.write(json.dumps(START).encode() + b'\n{"kind"')
            with self.assertRaises(lc.LineageError):
                lc.load_lines(path)


if __name__ == '__main__':
    unittest.main()

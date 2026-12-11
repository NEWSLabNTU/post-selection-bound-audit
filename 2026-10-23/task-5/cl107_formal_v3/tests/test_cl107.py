# -*- coding: utf-8 -*-
"""CL107 test list items 1-4 (item 5 reruns the CL104/CL106 suites).  Item 2's allowed fields follow the B.2 ruling.
Run: python3 -B -m unittest -v tests/test_cl107.py"""
import hashlib
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.dont_write_bytecode = True
import make_addendum as M  # noqa: E402

P = '/mnt/disk1/thsxw/unitraj_av2_v1'
ROOTS = [('train-s02-batch-0001-autobot-full', 3), ('train-s02-batch-0002-autobot-full', 2)]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def old_sha(rid):
    return sha(('old-h5-' + rid).encode())


ORDER_ONLY_BYTES = (json.dumps({'expected_rows': M.ORDER_ONLY_ROWS, 'first_mismatches': [], 'kind': 'order_replay', 'manifest_rows': M.ORDER_ONLY_ROWS,
                                'mismatched_rows': 0, 'passed': True, 'replay_rows': M.ORDER_ONLY_ROWS, 'seed': 20261006}) + '\n'
                    + json.dumps({'kind': 'verdict', 'mode': 'order-only', 'root': None, 'passed': True}) + '\n').encode()


class Fixture:
    def __init__(self, base, with_evidence=('train-s02-batch-0001-autobot-full', 'train-s02-batch-0002-autobot-full'), app_override=None,
                 verify_fail=None, order_only_sha=None):
        self.base = base
        self.oo_sha = order_only_sha or sha(ORDER_ONLY_BYTES)
        lines = ['# fixture application', '', '| 子字段 | 最终值 |', '|---|---|']
        for i, (rid, n) in enumerate(ROOTS):
            a = (app_override or {}).get(rid, old_sha(rid))
            lines += ['| `[%d].artifact_sha256` | `"%s"` |' % (i, a), '| `[%d].h_count` | `%d` |' % (i, n), '| `[%d].root_id` | `"%s"` |' % (i, rid)]
        self.app = os.path.join(base, 'app.md')
        with open(self.app, 'wb') as fh:
            fh.write(('\n'.join(lines) + '\n').encode('utf-8'))
        self.app_sha = M.sha_file(self.app)
        table = {'roots': [{'root_id': rid, 'ledger_state': 'CLOSED_RESIDUAL' if i == 0 else 'COMMITTED', 'acceptance_state': 'ACCEPTED' if i == 0 else 'COMMITTED',
                            'basis_kind': 'fixture', 'basis': {'path': '/fixture/%s/BASIS.json' % rid, 'sha256': sha(rid.encode())}} for i, (rid, _n) in enumerate(ROOTS)]}
        self.roots_table = os.path.join(base, 'roots.json')
        with open(self.roots_table, 'wb') as fh:
            fh.write(json.dumps(table).encode())
        self.roots_sha = M.sha_file(self.roots_table)
        self.files = os.path.join(base, 'read_01', 'attempt_01', 'files')
        os.makedirs(self.files)
        fmap, rows = {}, []
        for k, (rid, n) in enumerate(ROOTS):
            if rid not in with_evidence:
                continue
            token, new = 'tok%d' % k, sha(('new-h5-' + rid).encode())
            verify = [{'root_id': rid, 'old_h5_sha256': old_sha(rid), 'new_h5_sha256': new, 'old_file_list_sha256': sha(b'ofl' + rid.encode()),
                       'new_file_list_sha256': sha(b'nfl' + rid.encode()), 'passed': rid != verify_fail, 'problem_count': 0 if rid != verify_fail else 1,
                       'problems': [], 'samples': n, 'hdf5_version': '2.0.0', 'small_data_drift': {'count': 10, 'max_mib': 2.5, 'p99_mib': 1.25, 'median_mib': 0.0}},
                      {'kind': 'verdict', 'mode': 'root', 'root': rid, 'passed': rid != verify_fail}]
            vb = ''.join(json.dumps(r) + '\n' for r in verify).encode()
            done = {'root_id': rid, 'token': token, 'actual_bytes': 1000 + k, 'ledger': 'COMMITTED (space only, not data acceptance)',
                    'roots_table_sha256': M.ROOTS_TABLE_SHA, 'manifest_sha256': M.OLD_MANIFEST_SHA, 'repack': {'new_h5_sha256': new},
                    'occupancy_close': {'u_before_close': 900, 'u_after_close': 900}, 'verify': {'output_sha256': sha(vb), 'passed': True},
                    'order_only_same_inputs': {'passed': True, 'returncode': 0, 'output_sha256': sha(ORDER_ONLY_BYTES)}}
            db = json.dumps(done).encode()
            self.put(fmap, P + '/runtime/task_CL106_repack/done/%s.json' % rid, 'd%d_%s.json' % (k, rid), db)
            self.put(fmap, P + '/runtime/task_CL106_repack/verify/%s.jsonl' % rid, 'v%d_%s.jsonl' % (k, rid), vb)
            rows.append({'kind': 'committed', 'root_id': rid, 'token': token,
                         'result': {'artifact_id': 'art%d' % k, 'committed_bytes': 1000 + k, 'path': P + '/data/h5_trainorder/' + rid, 'token': token}})
        self.put(fmap, P + '/code/job/rows.jsonl', 'rows.jsonl', ''.join(json.dumps(r) + '\n' for r in rows).encode())
        self.put(fmap, P + '/code/job/order_only.jsonl', 'order_only.jsonl', ORDER_ONLY_BYTES)
        with open(os.path.join(self.files, 'FILE_NAME_MAP.json'), 'wb') as fh:
            fh.write(json.dumps(fmap).encode())

    def put(self, fmap, remote, name, data):
        with open(os.path.join(self.files, name), 'wb') as fh:
            fh.write(data)
        fmap[remote] = {'saved_name': name, 'sha256': sha(data), 'size': len(data)}

    def run(self):
        out = io.StringIO()
        with redirect_stdout(out):
            rc = M.main(['--evidence', self.files, '--application', self.app, '--application-sha', self.app_sha,
                         '--roots-table', self.roots_table, '--roots-sha', self.roots_sha, '--order-only-sha', self.oo_sha, '--out', self.base])
        return rc, out.getvalue()

    def table(self):
        with open(os.path.join(self.base, 'EQUIVALENCE_TABLE.json'), 'rb') as fh:
            return json.loads(fh.read().decode('utf-8'))


class TestMakeAddendum(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def test_fixture_evidence_makes_table(self):
        f = Fixture(self.tmp.name)
        rc, out = f.run()
        self.assertEqual(rc, 0, out)
        doc = f.table()
        self.assertEqual(doc['counts'], {'roots': 2, 'filled': 2, 'pending': 0})
        self.assertTrue(doc['evidence_complete'])
        self.assertEqual(doc['shared_order_only']['sha256'], sha(ORDER_ONLY_BYTES))
        r = doc['roots'][1]
        self.assertEqual((r['root_id'], r['h_count'], r['old_h5_sha256'], r['ledger_artifact_id'], r['ledger_token']), (ROOTS[1][0], 2, old_sha(ROOTS[1][0]), 'art1', 'tok1'))
        self.assertEqual((r['verify_passed'], r['verify_problem_count'], r['order_only_same_inputs_passed']), (True, 0, True))
        self.assertEqual(r['small_data_drift_mib'], {'count': 10, 'max': 2.5, 'p99': 1.25, 'median': 0.0})
        self.assertEqual((r['u_before_close'], r['u_after_close'], r['committed_bytes']), (900, 900, 1001))
        self.assertEqual(r['new_h5_dir'], P + '/data/h5_trainorder/' + ROOTS[1][0])
        self.assertTrue(os.path.exists(os.path.join(self.tmp.name, 'EQUIVALENCE_TABLE.md')))
        o0, o1 = doc['roots'][0]['original_basis'], r['original_basis']
        self.assertEqual((o1['path'], o1['sha256']), ('/fixture/%s/BASIS.json' % ROOTS[1][0], sha(ROOTS[1][0].encode())))
        self.assertNotIn('note', o1)
        self.assertEqual(o0['note'], M.CLOSED_RESIDUAL_NOTE)

    def test_old_sha_differs_from_v2_stops(self):
        f = Fixture(self.tmp.name, app_override={ROOTS[0][0]: 'ee' * 32})
        rc, out = f.run()
        self.assertEqual(rc, 3, out)
        self.assertIn('differs from application v2', out)
        self.assertFalse(os.path.exists(os.path.join(self.tmp.name, 'EQUIVALENCE_TABLE.json')))

    def test_root_without_evidence_is_pending(self):
        f = Fixture(self.tmp.name, with_evidence=(ROOTS[0][0],))
        rc, out = f.run()
        self.assertEqual(rc, 0, out)
        doc = f.table()
        self.assertEqual(doc['counts'], {'roots': 2, 'filled': 1, 'pending': 1})
        self.assertFalse(doc['evidence_complete'])
        r = doc['roots'][1]
        self.assertEqual(r['status'], '待填')
        self.assertNotIn('new_h5_sha256', r)
        self.assertTrue(r['pending_reason'])
        self.assertEqual(r['original_basis']['path'], '/fixture/%s/BASIS.json' % ROOTS[1][0])  # 原依据 is written for a 待填 root too


class TestAddendumE3(unittest.TestCase):
    """r5 E3: complete evidence with one failed verify stops; the shared order-only SHA not the bound one stops."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def test_complete_evidence_with_failed_verify_stops(self):
        f = Fixture(self.tmp.name, verify_fail=ROOTS[1][0])
        rc, out = f.run()
        self.assertEqual(rc, 3, out)
        self.assertIn('evidence not valid', out)
        self.assertFalse(os.path.exists(os.path.join(self.tmp.name, 'EQUIVALENCE_TABLE.json')))

    def test_order_only_sha_mismatch_stops(self):
        f = Fixture(self.tmp.name, order_only_sha='cd' * 32)
        rc, out = f.run()
        self.assertEqual(rc, 3, out)
        self.assertIn('order_only.jsonl', out)
        self.assertFalse(os.path.exists(os.path.join(self.tmp.name, 'EQUIVALENCE_TABLE.json')))


import copy  # noqa: E402
import importlib.util  # noqa: E402

import job_prerun as J  # noqa: E402
import make_config_diff_v3 as D  # noqa: E402


class TestConfigV3Diff(unittest.TestCase):
    """Item 2: the v2 -> v3 diff holds only the fields the CL107 ruling allows; any other change fails."""

    @classmethod
    def setUpClass(cls):
        mcd, F, V = D.load_both()
        cls.v2, cls.v3 = D.version(F, mcd.run_config_of), D.version(V, mcd.run_config_of)

    def test_v3_diff_only_allowed_fields(self):
        rows, _same = D.diff(self.v2, self.v3)
        paths = {r['path'] for r in rows}
        self.assertEqual(D.outside_allowed(rows), [])
        self.assertTrue({'config.load_num_workers', 'config.exp_name', 'config.run_identity', 'config.train_roots[1].h5_dir'} <= paths)

    def test_other_config_field_fails(self):
        v3 = copy.deepcopy(self.v3)
        v3['doc']['fields']['learning_rate']['value'] = 0.001
        self.assertIn('config.learning_rate', D.outside_allowed(D.diff(self.v2, v3)[0]))

    def test_root_count_or_launch_field_fails(self):
        v3 = copy.deepcopy(self.v3)
        v3['doc']['fields']['train_roots']['value'][0]['h_count'] += 1
        v3['payload']['caps']['other'] += 1
        bad = D.outside_allowed(D.diff(self.v2, v3)[0])
        self.assertIn('config.train_roots[0].h_count', bad)
        self.assertIn('payload.caps.other', bad)


def load_cmi():
    path = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'cl104_repack', 'compare_manifest_identity.py')
    spec = importlib.util.spec_from_file_location('cmi_under_test', path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


class TestPrerunIdentity(unittest.TestCase):
    """Item 3: same sequence passes; two rows swapped or one row missing -> identity_mismatch."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.cmi = load_cmi()
        rows = [{'root_id': 'r%d' % (i // 3), 'artifact_sha256': 'old%d' % (i // 3), 'h5_name': '0.h5', 'record_key': 'k%d' % i} for i in range(6)]
        data = ''.join(json.dumps(r, sort_keys=True) + '\n' for r in rows).encode()
        self.old = os.path.join(self.tmp.name, 'old.jsonl')
        with open(self.old, 'wb') as fh:
            fh.write(data)
        self.old_sha = sha(data)
        self.new_rows = [dict(r, artifact_sha256='new' + r['artifact_sha256'][3:]) for r in rows]

    def new(self, rows):
        return ''.join(json.dumps(r, sort_keys=True) + '\n' for r in rows).encode()

    def test_same_sequence_passes(self):
        out = J.identity_compare(self.cmi, self.old, self.old_sha, self.new(self.new_rows))
        self.assertEqual(out['state'], 'identity_passed', out)
        self.assertEqual(out['result']['mapping'], {'r0': [['old0', 'new0']], 'r1': [['old1', 'new1']]})

    def test_swapped_rows_mismatch(self):
        rows = list(self.new_rows)
        rows[1], rows[2] = rows[2], rows[1]
        out = J.identity_compare(self.cmi, self.old, self.old_sha, self.new(rows))
        self.assertEqual(out['state'], 'identity_mismatch')
        self.assertEqual(out['result']['mismatched_rows'], 2)

    def test_missing_row_mismatch(self):
        out = J.identity_compare(self.cmi, self.old, self.old_sha, self.new(self.new_rows[:-1]))
        self.assertEqual(out['state'], 'identity_mismatch')
        self.assertEqual(out['result']['new_rows'], 5)


def one_pass(sps, peak_kib=1000, m_twice_kib=10000, resident=0.0, samples=20000, pss=None):
    return {'samples_per_s': sps, 'samples': samples, 'requested': 20000, 'in_request_order': True, 'resident_at_start': {'fraction': resident},
            'pss': pss if pss is not None else {'peak_pss_kib': peak_kib, 'valid': True}, 'meminfo': {'m_twice_kib': m_twice_kib}}


def sampled(proc_tree, proc_kib, run_s=0.4, wall_s=None, interval=0.02):
    """A real _PssSampler run: started, then the timed interval [t0, t1] (t1 = t0 + wall_s when given), then stopped."""
    import time as _t
    s = J._PssSampler(proc_tree, proc_kib, interval)
    s.start()
    t0 = _t.monotonic()
    _t.sleep(run_s)
    t1 = t0 + wall_s if wall_s is not None else _t.monotonic()
    s.stop()
    return s.record(t0, t1)


def timeline(spans, t0=0.0, t1=10.0, interval=1.0, start=-0.5, alive=True):
    """A deterministic PSS record: complete samples with the given (begin, end) times, judged for [t0, t1] (r6)."""
    s = J._PssSampler(GOOD_TREE_PLAIN, GOOD_KIB_PLAIN, interval)
    s.times = [(b, e, True) for b, e in spans]
    s.samples, s.peak, s.peak_tree, s.alive_at_stop, s.t_start_sampler = len(spans), 1000, 1, alive, start
    return s.record(t0, t1)


GOOD_TREE, GOOD_KIB = (lambda pid: [pid]), (lambda pid, path, name: 1000)
GOOD_TREE_PLAIN, GOOD_KIB_PLAIN = GOOD_TREE, GOOD_KIB
REGULAR = [(k, k + 0.05) for k in range(10)]  # one sample a second over [0, 10], each 50 ms


class TestPssValidity(unittest.TestCase):
    """r5 P3: a sampler exception, incomplete > 0, or too few samples -> inconclusive; both valid -> the old rule decides."""

    def test_sampler_exception_inconclusive(self):
        def broken(pid):
            raise RuntimeError('proc gone')
        bad = sampled(broken, GOOD_KIB)
        self.assertFalse(bad['valid'])
        self.assertIn('proc gone', bad['error'])
        v = J.workers_verdict(one_pass(150.0, pss=timeline(REGULAR)), one_pass(200.0, pss=bad), 0.10)
        self.assertEqual(v['state'], 'inconclusive')
        self.assertTrue(any('PSS sampling not valid' in r for r in v['reasons']))

    def test_incomplete_inconclusive(self):
        calls = []

        def flaky(pid, path, name):
            calls.append(1)
            return None if len(calls) % 3 == 0 else 1000
        bad = sampled(GOOD_TREE, flaky)
        self.assertGreater(bad['incomplete'], 0)
        self.assertEqual(J.workers_verdict(one_pass(150.0, pss=bad), one_pass(200.0, pss=timeline(REGULAR)), 0.10)['state'], 'inconclusive')

    def test_too_few_samples_inconclusive(self):
        bad = sampled(GOOD_TREE, GOOD_KIB, run_s=0.1, wall_s=10.0)
        # r7: the length-derived floor is gone; sampling that stops 9.9 s before t1 now fails the end-point coverage rule
        self.assertFalse(bad['valid'])
        self.assertTrue(any('last counted sample' in r for r in bad['invalid_reasons']), bad['invalid_reasons'])
        self.assertEqual(J.workers_verdict(one_pass(150.0, pss=timeline(REGULAR)), one_pass(200.0, pss=bad), 0.10)['state'], 'inconclusive')

    def test_both_valid_rule_met_confirmed(self):
        p2, p4 = timeline(REGULAR), timeline(REGULAR)
        self.assertTrue(p2['valid'] and p4['valid'], (p2, p4))
        self.assertEqual(J.workers_verdict(one_pass(150.0, pss=p2), one_pass(160.0, pss=p4), 0.10)['state'], 'workers4_confirmed')

    def test_both_valid_four_slower_not_confirmed(self):
        p2, p4 = timeline(REGULAR), timeline(REGULAR)
        self.assertTrue(p2['valid'] and p4['valid'], (p2, p4))
        self.assertEqual(J.workers_verdict(one_pass(150.0, pss=p2), one_pass(140.0, pss=p4), 0.10)['state'], 'workers4_not_confirmed')


class TestPssCoverage(unittest.TestCase):
    """r6 (review v7 R2): samples must cover the timed interval [t0, t1]."""

    def test_review_counterexample_ninth_completes_in_join(self):
        spans = [(k, k + 0.05) for k in range(8)] + [(8.0, 10.5)]  # 8 inside; the 9th stalls and finishes after t1, during join()
        rec = timeline(spans)
        self.assertEqual((rec['samples'], rec['in_interval'], rec['late'], rec['min_samples']), (9, 8, 1, 3))
        self.assertFalse(rec['valid'])  # r7: no longer the count floor; the last counted sample ends 2.95 s before t1
        self.assertTrue(any('last counted sample' in r for r in rec['invalid_reasons']), rec['invalid_reasons'])
        self.assertEqual(J.workers_verdict(one_pass(150.0, pss=timeline(REGULAR)), one_pass(200.0, pss=rec), 0.10)['state'], 'inconclusive')

    def test_gap_too_large_inconclusive(self):
        spans = [(b, b + 0.05) for b in (0, 0.5, 1, 1.5, 2, 2.5, 3, 7, 8, 9, 9.5)]  # enough samples, but nothing from 3 to 7
        rec = timeline(spans)
        self.assertGreaterEqual(rec['in_interval'], rec['min_samples'])
        self.assertFalse(rec['valid'])
        self.assertTrue(any('gap' in r for r in rec['invalid_reasons']), rec['invalid_reasons'])
        self.assertEqual(J.workers_verdict(one_pass(150.0, pss=timeline(REGULAR)), one_pass(200.0, pss=rec), 0.10)['state'], 'inconclusive')

    def test_first_sample_too_late_inconclusive(self):
        spans = [(2.5 + 0.5 * k, 2.55 + 0.5 * k) for k in range(15)]  # first sample 2.5 s after t0 (limit 2 s)
        rec = timeline(spans)
        self.assertGreaterEqual(rec['in_interval'], rec['min_samples'])
        self.assertFalse(rec['valid'])
        self.assertTrue(any('first counted sample' in r for r in rec['invalid_reasons']), rec['invalid_reasons'])
        self.assertEqual(J.workers_verdict(one_pass(150.0, pss=rec), one_pass(200.0, pss=timeline(REGULAR)), 0.10)['state'], 'inconclusive')

    def test_regular_coverage_follows_the_old_rule(self):
        rec = timeline(REGULAR)
        self.assertTrue(rec['valid'], rec['invalid_reasons'])
        self.assertEqual(J.workers_verdict(one_pass(150.0, pss=rec), one_pass(160.0, pss=timeline(REGULAR)), 0.10)['state'], 'workers4_confirmed')
        self.assertEqual(J.workers_verdict(one_pass(150.0, pss=rec), one_pass(140.0, pss=timeline(REGULAR)), 0.10)['state'], 'workers4_not_confirmed')


def s01_w2_spans(max_gap=1.0311396869947203, n=123):
    """The s01 workers-2 PSS record (read_01): 123 complete samples over [0, 125.19888703300967], interval 1 s, first begin
    20 us before t0, last end 0.33178535199840553 s before t1, largest begin-to-begin gap max_gap; each sample 20 ms."""
    t1, dur = 125.19888703300967, 0.02
    first, last_begin = -2.018798841163516e-05, t1 - 0.33178535199840553 - dur
    regular = (last_begin - first - max_gap) / (n - 2)
    begins = [first]
    for k in range(n - 1):
        begins.append(begins[-1] + (max_gap if k == 60 else regular))
    return [(b, b + dur) for b in begins], t1


class TestPssR7(unittest.TestCase):
    """r7: the length-derived count floor is removed; in_interval >= 3 plus the coverage conditions decide."""

    def test_s01_workers2_record_is_valid(self):
        spans, t1 = s01_w2_spans()
        rec = timeline(spans, t0=0.0, t1=t1, interval=1.0, start=-0.0002)
        self.assertEqual((rec['in_interval'], rec['late'], rec['min_samples']), (123, 0, 3))
        self.assertAlmostEqual(rec['max_gap_s'], 1.0311396869947203, places=9)
        self.assertTrue(rec['valid'], rec['invalid_reasons'])

    def test_gap_three_and_a_half_invalid(self):
        spans, t1 = s01_w2_spans(max_gap=3.5)
        rec = timeline(spans, t0=0.0, t1=t1, interval=1.0, start=-0.0002)
        self.assertFalse(rec['valid'])
        self.assertTrue(any('gap' in r for r in rec['invalid_reasons']), rec['invalid_reasons'])

    def test_only_two_samples_invalid(self):
        rec = timeline([(0.0, 0.05), (1.0, 1.05)], t0=0.0, t1=2.0, interval=1.0)
        self.assertEqual(rec['in_interval'], 2)
        self.assertFalse(rec['valid'])
        self.assertEqual(rec['invalid_reasons'], ['2 complete samples inside the timed interval, at least 3 needed (0 late)'])


GOOD_LOADER = {'train_shuffle': False, 'sampler': 'torch.utils.data.sampler.SequentialSampler', 'batch_sampler': 'torch.utils.data.sampler.BatchSampler',
               'in_order': True, 'torch_version': '2.11.0+cu128', 'worker_init_fn': None}


class TestLoaderOrderGate(unittest.TestCase):
    """r6 (review v7 R3): a passed sequence compare is identity_passed only when the loader order settings hold."""

    def test_in_order_false_not_passed(self):
        state, problems = J.final_identity_state('identity_passed', dict(GOOD_LOADER, in_order=False))
        self.assertNotEqual(state, 'identity_passed')
        self.assertEqual(state, 'loader_order_unverified')
        self.assertTrue(problems)
        self.assertEqual(J.final_identity_state('identity_passed', GOOD_LOADER), ('identity_passed', []))

    def test_sampler_class_mismatch_not_passed(self):
        state, problems = J.final_identity_state('identity_passed', dict(GOOD_LOADER, sampler='torch.utils.data.sampler.RandomSampler'))
        self.assertNotEqual(state, 'identity_passed')
        self.assertTrue(any('sampler' in p for p in problems), problems)


class TestWorkersVerdict(unittest.TestCase):
    """Item 4: 4 equal to 2 -> confirmed; 4 faster but over M -> not_confirmed; 4 slower -> not_confirmed; resident >= 10% -> inconclusive."""

    def test_equal_is_confirmed(self):
        self.assertEqual(J.workers_verdict(one_pass(150.0), one_pass(150.0), 0.10)['state'], 'workers4_confirmed')

    def test_faster_but_over_m_not_confirmed(self):
        v = J.workers_verdict(one_pass(150.0), one_pass(200.0, peak_kib=5001, m_twice_kib=10000), 0.10)
        self.assertEqual(v['state'], 'workers4_not_confirmed')
        self.assertFalse(v['peak_within_m'])

    def test_slower_not_confirmed(self):
        v = J.workers_verdict(one_pass(150.0), one_pass(149.9), 0.10)
        self.assertEqual(v['state'], 'workers4_not_confirmed')
        self.assertFalse(v['faster'])

    def test_resident_at_limit_inconclusive(self):
        self.assertEqual(J.workers_verdict(one_pass(150.0), one_pass(200.0, resident=0.10), 0.10)['state'], 'inconclusive')


import check_launch_vs_prerun as L  # noqa: E402


class TestLaunchVsPrerun(unittest.TestCase):
    """r5 P4 and r6 (review v7 R4): only the allowed differences -> pass; an artifact SHA, workers, an inconclusive verdict, a verdict of another prerun, or a launch frozen field that is not the mark -> fail."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        roots = [{'root_id': rid, 'artifact_sha256': sha(b'new' + rid.encode()), 'file_list_sha256': sha(b'fl' + rid.encode()), 'h_count': n,
                  'basis': {'path': '/frozen/ADDENDUM_SIGNED.md', 'sha256': '__CL107_PENDING_USER_SIGNATURE__'}} for rid, n in ROOTS]
        self.code_sha = sha(b'job_prerun.py as the prerun stdin bound it')
        self.job = {'roots': roots, 'files': {'job_prerun.py': self.code_sha}}
        self.launch_roots = {'roots': [dict(r, basis={'path': '/frozen/ADDENDUM_SIGNED.md', 'sha256': 'ab' * 32}) for r in copy.deepcopy(roots)]}
        fields = {'load_num_workers': 4, 'train_shuffle': False, 'seed': 20261006,
                  'train_roots': [{'root_id': r['root_id'], 'artifact_sha256': r['artifact_sha256']} for r in roots],
                  'frozen_h_manifest': {'path': '/f/m.jsonl', 'sha256': '11' * 32}, 'frozen_root_record': {'path': '/f/r.json', 'sha256': '22' * 32}}
        self.prerun_config = {'schema': 'x', 'fields': {k: {'value': v} for k, v in fields.items()}}
        self.launch_config = copy.deepcopy(self.prerun_config)
        for name in ('frozen_h_manifest', 'frozen_root_record'):
            self.launch_config['fields'][name]['value']['sha256'] = L.FROZEN_MARK
        self.config_sha, self.job_sha, self.identity_sha = '33' * 32, '44' * 32, '55' * 32
        common = {'job_sha256': self.job_sha, 'config_sha256': self.config_sha, 'prerun_code_sha256': self.code_sha, 'run_id': 'run-a'}
        self.identity = dict(common, state='identity_passed')
        self.verdict = dict(common, state='workers4_confirmed', identity_sha256=self.identity_sha)

    def run_check(self):
        shas = {'identity': self.identity_sha, 'prerun-config': self.config_sha, 'prerun-job': self.job_sha}
        return L.check(self.identity, self.verdict, self.prerun_config, self.config_sha, self.job, self.launch_roots, self.launch_config, shas, self.code_sha)

    def test_only_allowed_differences_pass(self):
        problems, allowed = self.run_check()
        self.assertEqual(problems, [])
        self.assertEqual(len(allowed), len(ROOTS) + 2)
        files = {}  # the same through main(): every input by path and SHA, each file naming the ones before it

        def put(name, doc):
            p = os.path.join(self.tmp.name, name + '.json')
            data = json.dumps(doc).encode()
            with open(p, 'wb') as fh:
                fh.write(data)
            files[name] = (p, sha(data))
        put('prerun-config', self.prerun_config)
        put('prerun-job', self.job)
        common = {'job_sha256': files['prerun-job'][1], 'config_sha256': files['prerun-config'][1], 'prerun_code_sha256': self.code_sha, 'run_id': 'run-a'}
        put('identity', dict(common, state='identity_passed'))
        put('verdict', dict(common, state='workers4_confirmed', identity_sha256=files['identity'][1]))
        put('launch-roots', self.launch_roots)
        put('launch-config', self.launch_config)
        argv = sum((['--' + k, p, s] for k, (p, s) in files.items()), []) + ['--prerun-code-sha', self.code_sha]
        out = io.StringIO()
        with redirect_stdout(out):
            rc = L.main(argv)
        self.assertEqual(rc, 0, out.getvalue())

    def test_artifact_sha_differs_fails(self):
        self.launch_roots['roots'][1]['artifact_sha256'] = 'ee' * 32
        problems, _ = self.run_check()
        self.assertTrue(any('artifact_sha256' in p for p in problems), problems)

    def test_workers_differ_fails(self):
        self.launch_config['fields']['load_num_workers']['value'] = 2
        problems, _ = self.run_check()
        self.assertTrue(any('load_num_workers' in p for p in problems), problems)

    def test_prerun_inconclusive_fails(self):
        self.verdict = dict(self.verdict, state='inconclusive')
        problems, _ = self.run_check()
        self.assertTrue(any('workers4_confirmed' in p for p in problems), problems)

    def test_verdict_from_another_prerun_fails(self):
        self.verdict = dict(self.verdict, job_sha256='66' * 32, run_id='run-b')  # r6: a confirmed verdict of another prerun
        problems, _ = self.run_check()
        self.assertTrue(any('verdict job_sha256' in p for p in problems), problems)

    def test_launch_frozen_field_not_mark_fails(self):
        self.launch_config = copy.deepcopy(self.prerun_config)  # r6: equal to the prerun's concrete SHAs, so not in the diff, still refused
        problems, _ = self.run_check()
        self.assertTrue(any('not the start-made mark' in p for p in problems), problems)


class TestWorkersRuling(unittest.TestCase):
    """r8: a non-confirmed workers verdict passes the launch check only through the bound user ruling (WORKERS4_RULING_BINDING)."""

    def setUp(self):
        TestLaunchVsPrerun.setUp(self)  # the same prerun / launch fixture
        self.verdict = dict(self.verdict, state='inconclusive')
        self.verdict_sha = '77' * 32
        self.ruling_file = os.path.join(self.tmp.name, 'RULINGS_workers4.md')
        with open(self.ruling_file, 'wb') as fh:
            fh.write('采用worker4吧，继续推进\n'.encode('utf-8'))
        self.binding = {'ruling': {'path': self.ruling_file, 'sha256': M.sha_file(self.ruling_file)}, 'launch_check_prerun': 's02',
                        'covered_preruns': [{'phase': 's01', 'run_id': 'run-0', 'verdict': {'sha256': '88' * 32}, 'identity': {'sha256': '99' * 32},
                                             'verdict_state': 'inconclusive'},
                                            {'phase': 's02', 'run_id': 'run-a', 'verdict': {'sha256': self.verdict_sha},
                                             'identity': {'sha256': self.identity_sha}, 'verdict_state': 'inconclusive'}]}

    def run_check(self, binding):
        shas = {'identity': self.identity_sha, 'prerun-config': self.config_sha, 'prerun-job': self.job_sha, 'verdict': self.verdict_sha}
        ruling_sha = M.sha_file(self.ruling_file) if binding is not None else None
        return L.check(self.identity, self.verdict, self.prerun_config, self.config_sha, self.job, self.launch_roots, self.launch_config, shas,
                       self.code_sha, binding, ruling_sha)

    def test_bound_ruling_passes(self):
        problems, allowed = self.run_check(self.binding)
        self.assertEqual(problems, [])
        self.assertTrue(any('bound user ruling' in a for a in allowed))

    def test_ruling_names_another_prerun_fails(self):
        self.binding['launch_check_prerun'] = 's01'  # the s01 entry: other run_id, verdict and identity
        problems, _ = self.run_check(self.binding)
        self.assertTrue(any('workers ruling names verdict' in p for p in problems), problems)
        self.assertTrue(any('run_id' in p for p in problems), problems)

    def test_ruling_file_changed_fails(self):
        with open(self.ruling_file, 'ab') as fh:
            fh.write(b'edited\n')
        problems, _ = self.run_check(self.binding)
        self.assertTrue(any('workers ruling file' in p for p in problems), problems)

    def test_no_ruling_inconclusive_fails(self):
        problems, _ = self.run_check(None)
        self.assertTrue(any('needed workers4_confirmed or a bound workers ruling' in p for p in problems), problems)


if __name__ == '__main__':
    unittest.main()

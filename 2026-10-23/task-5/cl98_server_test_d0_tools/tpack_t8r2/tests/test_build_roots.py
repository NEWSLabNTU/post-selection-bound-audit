# -*- coding: utf-8 -*-
"""CL v0.98 T8 local tests: the table of the twenty roots out of the bound records, what stays pending, and how the final table is refused.  The values put in here are made up to test the refusals: nothing here is a final material, and no file named T8_ROOTS_FINAL.json is left beside the tool.  Run: python -B tests/test_build_roots.py"""
import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

REAL = Path(__file__).resolve().parent.parent
HERE = Path(os.environ.get('CL98_T8_UNDER_TEST') or REAL)
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(REAL.parent))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import build_t8_roots as B  # noqa: E402
import run_t8 as R  # noqa: E402

AUDIT = (C.T5 / B.CS.AUDIT_REL).read_bytes()


def csha_material():
    targets, _, _sources = B.CS.read_set(C.T5)
    known = {'/train-s02-batch-%s-autobot-full/file_list.pkl' % b: s for b, s in B.KNOWN_FILE_LIST.items()}
    results = [{'index': i, 'path': t['path'], 'bytes_read': t['size'], 'conclusion': 'read', 'sha256': next((s for k, s in known.items() if t['path'].endswith(k)), '%064x' % (i + 1)), 'label': '本次当前读取的登记值'} for i, t in enumerate(targets)]
    return {'summary': {'group_passed': True, 'terminal_state': 'completed'}}, results


class Known(unittest.TestCase):
    def setUp(self):
        self.rows = B.known_roots()

    def test_twenty_roots_and_n(self):
        self.assertEqual([r['batch'] for r in self.rows], ['%04d' % i for i in range(1, 21)])
        self.assertEqual(sum(r['h_count'] for r in self.rows), 705832)
        self.assertEqual((705832 // 128 + 1, 705832 % 128), (5515, 40))

    def test_adopted_roots(self):
        by = {r['batch']: r for r in self.rows}
        self.assertTrue(by['0003']['root_id'].endswith('-0003-autobot-full-r2'))
        self.assertTrue(by['0006']['root_id'].endswith('-0006-autobot-full-r2'))
        self.assertEqual(by['0007']['h5_dir'], R.P + '/data/h5/train-s02-batch-0007-autobot-full')
        self.assertEqual(by['0007']['train_data_path'], 'data/train-s02-batch-0007-autobot-full/h5')

    def test_the_four_registered_and_the_sixteen_not(self):
        by = {r['batch']: r for r in self.rows}
        self.assertEqual(by['0007']['artifact_sha256'], '5d446292ce0b3f89aeb071783a497c9bae90d4e205fe5d4a69f78838947716fd')
        self.assertEqual(sorted(b for b, r in by.items() if r['artifact_sha256']), ['0001', '0006', '0007', '0008'])
        self.assertEqual(sorted(b for b, r in by.items() if r['file_list_sha256']), ['0007', '0008'])

    def test_nothing_is_filled_in(self):
        pending = B.pending_of(self.rows)
        self.assertEqual(len(pending), 18)
        self.assertEqual(pending['0009'], ['artifact_sha256', 'file_list_sha256'])
        self.assertEqual(pending['0001'], ['file_list_sha256'])
        self.assertNotIn('0007', pending)
        self.assertNotIn('0008', pending)

    def test_the_basis_of_each_kind(self):
        by = {r['batch']: r for r in self.rows}
        self.assertEqual((by['0001']['ledger_state'], by['0001']['acceptance_state']), ('CLOSED_RESIDUAL', 'ACCEPTED'))
        self.assertTrue(by['0008']['basis']['path'].endswith('ACCEPTANCE_b7e7505aaaf54087aa1aa77c625496bf.json'))
        self.assertEqual(by['0008']['basis']['sha256'], 'e85e1ae175bd13d5e2876556f6be3e5ae2c8d5ce79a23d923f615a14a857d40d')
        self.assertEqual(by['0002']['basis']['sha256'], 'c00634d7fbbc63f2f3a421389f4fc10ae40bcb1ab4ad060b985be9d8faa96de2')
        self.assertEqual(by['0007']['basis']['sha256'], '2cf74cfa5c1817c03f1a778eb3205f3d60ec285cba1d7779bed1a75b7674b899')
        self.assertTrue(by['0006']['basis']['sha256'].startswith('a4e760c5'))
        self.assertEqual({r['ledger_state'] for b, r in by.items() if b not in ('0001', '0008')}, {'COMMITTED'})

    def test_every_key_pattern_is_of_its_batch(self):
        import re
        for r in self.rows:
            self.assertTrue(re.match(r['key_pattern'], 'train-s02-batch-%s_sample-0-1-2' % r['batch']))
            self.assertFalse(re.match(r['key_pattern'], 'train-s02-batch-9999_sample-0-1-2'))


def by_batch(rows):
    return {r['batch']: r for r in rows}


class MergeDigests(unittest.TestCase):
    def setUp(self):
        self.rows = B.known_roots()

    def test_a_group_that_passed(self):
        judgement, results = csha_material()
        B.merge_csha(self.rows, judgement, results)
        self.assertEqual(sum(1 for r in self.rows if r['artifact_sha256']), 20)
        self.assertEqual(sum(1 for r in self.rows if r['file_list_sha256']), 20)
        self.assertEqual(by_batch(self.rows)['0009']['file_list_sha_label'], '本次当前读取的登记值')
        self.assertEqual(by_batch(self.rows)['0007']['file_list_sha256'], B.KNOWN_FILE_LIST['0007'])
        by = {r['batch']: r for r in self.rows}
        self.assertEqual(by['0002']['artifact_sha256'], '%064x' % 1)
        self.assertEqual(by['0002']['provenance_sha256'], '%064x' % 2)
        self.assertEqual(by['0002']['content_sha_label'], '本次当前读取的登记值')
        self.assertEqual(by['0007']['artifact_sha256'], '5d446292ce0b3f89aeb071783a497c9bae90d4e205fe5d4a69f78838947716fd', 'a registered value stays')

    def refused(self, judgement, results):
        with self.assertRaises(SystemExit):
            B.merge_csha(self.rows, judgement, results)

    def test_a_file_list_against_an_earlier_read_gives_nothing(self):
        judgement, results = csha_material()
        at = next(i for i, r in enumerate(results) if r['path'].endswith('-0008-autobot-full/file_list.pkl'))
        results[at] = dict(results[at], sha256='0' * 64)
        self.refused(judgement, results)

    def test_the_32_alone_give_nothing(self):
        judgement, results = csha_material()
        self.refused(judgement, results[:32])

    def test_a_group_that_did_not_pass_gives_nothing(self):
        judgement, results = csha_material()
        for summary in ({'group_passed': False, 'terminal_state': 'stopped_anomaly'}, {'group_passed': True, 'terminal_state': 'stopped_anomaly'}, {'group_passed': False, 'terminal_state': 'completed'}, {}):
            self.refused({'summary': summary}, results)

    def test_rows_that_do_not_fit(self):
        judgement, results = csha_material()
        self.refused(judgement, results[:-1])
        self.refused(judgement, list(reversed(results)))
        self.refused(judgement, [dict(results[0], bytes_read=1)] + results[1:])
        self.refused(judgement, [dict(results[0], conclusion='size_mismatch')] + results[1:])
        self.refused(judgement, [dict(results[0], sha256=None)] + results[1:])
        self.refused(judgement, [dict(results[0], path=results[0]['path'].replace('-0002-', '-0099-'))] + results[1:])


class Main(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.here = B.HERE
        B.HERE = Path(self.tmp.name)
        judgement, results = csha_material()
        self.j = os.path.join(self.tmp.name, 'j.json')
        self.r = os.path.join(self.tmp.name, 'r.jsonl')
        self.f = os.path.join(self.tmp.name, 'freeze.json')
        Path(self.j).write_text(json.dumps(judgement))
        Path(self.r).write_text(''.join(json.dumps(x) + '\n' for x in results))
        Path(self.f).write_text('{}')
        self.b = str(C.T5 / 'cl98_server_test_d0_tools/tpack_t8r1/T8_ROOTS_PENDING.json')
        R.FREEZE_CHECK_OFF = True

    def tearDown(self):
        R.FREEZE_CHECK_OFF = False
        B.HERE = self.here
        self.tmp.cleanup()

    def final(self):
        return Path(self.tmp.name) / R.ROOTS_FINAL

    def test_pending_writes_no_final_table(self):
        self.assertEqual(B.main([]), 0)
        self.assertFalse(self.final().exists())
        doc = json.loads((Path(self.tmp.name) / 'T8_ROOTS_PENDING.json').read_text(encoding='utf-8'))
        self.assertIn('PENDING', doc['status'])
        self.assertTrue(R.roots_problems(doc), 'a pending table never passes')

    def test_all_the_materials_make_a_table_that_passes(self):
        self.assertEqual(B.main(['--csha', self.j, '--csha-results', self.r, '--freeze', self.f, '--basis-table', self.b]), 0)
        doc = json.loads(self.final().read_text(encoding='utf-8'))
        self.assertEqual(R.roots_problems(doc), [])
        self.assertEqual(doc['status'], 'FINAL')
        self.assertEqual(doc['freeze_record']['sha256'], C.sha(b'{}'))

    def test_a_table_with_a_problem_writes_nothing(self):
        kept = R.roots_problems
        R.roots_problems = lambda doc: ['a problem']
        try:
            with self.assertRaises(SystemExit):
                B.main(['--csha', self.j, '--csha-results', self.r, '--freeze', self.f, '--basis-table', self.b])
        finally:
            R.roots_problems = kept
        self.assertFalse(self.final().exists())

    def test_a_basis_table_that_differs_writes_nothing(self):
        table = json.loads(Path(self.b).read_text(encoding='utf-8'))
        table['roots'][7]['basis']['sha256'] = '0' * 64
        other = os.path.join(self.tmp.name, 'basis.json')
        Path(other).write_text(json.dumps(table))
        with self.assertRaises(SystemExit):
            B.main(['--csha', self.j, '--csha-results', self.r, '--freeze', self.f, '--basis-table', other])
        self.assertFalse(self.final().exists())

    def test_the_pending_state_is_not_carried(self):
        B.main(['--csha', self.j, '--csha-results', self.r, '--freeze', self.f, '--basis-table', self.b])
        doc = json.loads(self.final().read_text(encoding='utf-8'))
        self.assertEqual(doc['status'], 'FINAL')
        self.assertNotIn('pending_per_batch', doc)
        self.assertTrue(all(r['artifact_sha256'] and r['file_list_sha256'] for r in doc['roots']))

    def test_any_material_missing_writes_nothing(self):
        for args in (['--csha', self.j], ['--csha', self.j, '--csha-results', self.r], ['--csha-results', self.r, '--freeze', self.f], ['--freeze', self.f], ['--csha', self.j, '--csha-results', self.r, '--freeze', self.f]):
            with self.assertRaises(SystemExit):
                B.main(args)
            self.assertFalse(self.final().exists(), args)


class TheFinalShape(unittest.TestCase):
    """The stdin the real table would give, with made-up SHAs: its size and scans.  It is never saved, and its SHA means nothing."""

    def test_the_stdin_is_small_and_scans_clean(self):
        rows = B.known_roots()
        judgement, results = csha_material()
        B.merge_csha(rows, judgement, results)
        doc = {'schema': 'cl98-t8-roots-v1', 'roots': rows, 'freeze_record': {'path': R.FREEZE_REL, 'sha256': R.FREEZE_SHA}}
        problems, extra = R.binding_checks(C.T5, doc)
        self.assertEqual(problems, [])
        template = json.loads((C.T5 / R.TEMPLATE_REL).read_bytes().decode('utf-8'))
        t1 = json.loads((C.T5 / R.T1R2 / 'files' / 't1_config.json').read_bytes().decode('utf-8'))
        entries = json.loads((C.T5 / R.ENTRIES_REL).read_bytes().decode('utf-8'))
        script = (HERE / 'remote_t8_start.py').read_bytes()
        payload = R.make_payload(R.PATHS, template, t1, entries, C.T5 / R.SRC_REL, C.sha(script), (HERE / 'job_t8.py').read_bytes(), (HERE / 't8_readback.py').read_bytes(), rows)
        stdin = C.stdin_bytes(payload, script)
        self.assertLess(len(stdin), 1 << 20, 'the index list and the manifest do not travel on stdin')
        self.assertEqual(payload['segment_indices']['n'], 705832)
        self.assertEqual(sorted(payload['deploy']['files']), sorted(R.import_closure(C.T5 / R.SRC_REL) + list(R.JOB_ONLY)))
        scan = C.token_scan(script.decode('utf-8'), R.ALLOWED, R.COUNTS, sql_statements=0, socket_send=True)
        self.assertEqual(scan['problems'], [])
        self.assertEqual(C.identity_scan(script.decode('utf-8')), [])

    def test_the_final_table_here_gives_the_bound_stdin(self):
        self.assertTrue((REAL / R.ROOTS_FINAL).exists())
        problems, step2, stdin, sha, payload = C.prepare(R.GATE, C.T5)
        self.assertEqual(problems, [])
        self.assertEqual(sha, R.GATE.expected_stdin_sha)


if __name__ == '__main__':
    unittest.main()

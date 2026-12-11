"""Two tests on a synthetic SQLite ledger (real sqlite3, synthetic rows and paths; nothing from the server)."""
import os
import pathlib
import sqlite3
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import ledger_copy_read as lcr  # noqa: E402


class LedgerCopyReadTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = os.path.join(self.tmp.name, 'cross_stage_ledger.sqlite3')
        self.out = os.path.join(self.tmp.name, 'copy_read')
        self.writer = sqlite3.connect(self.db, isolation_level=None)  # stays open, so its WAL is not checkpointed away
        w = self.writer.execute
        w('PRAGMA journal_mode=WAL')
        w('PRAGMA wal_autocheckpoint=0')
        w('CREATE TABLE budgets(stage TEXT PRIMARY KEY, cap_bytes INTEGER, fixed_overhead_bytes INTEGER)')
        w('CREATE TABLE artifacts(artifact_id TEXT PRIMARY KEY, stage TEXT, actual_allocated_bytes INTEGER)')
        w('CREATE TABLE reservations(token TEXT PRIMARY KEY, task_id TEXT, stage TEXT, reserved_bytes INTEGER, actual_written_bytes INTEGER, state TEXT)')
        w("INSERT INTO budgets VALUES('autobot_training', 17179869184, 0)")
        w("INSERT INTO reservations VALUES('t-held', 'syn-held', 'autobot_h5', 1073741824, 0, 'HELD')")
        w('PRAGMA wal_checkpoint(TRUNCATE)')  # everything so far is in the main file
        w("INSERT INTO reservations VALUES('t-formal', 'autobot_training:formal-s20261006-main', 'autobot_training', 4294967296, 169660416, 'COMMITTED')")
        w("INSERT INTO artifacts VALUES('a-formal', 'autobot_training', 169660416)")  # these two commits live only in the WAL

    def tearDown(self):
        self.writer.close()
        self.tmp.cleanup()

    def test_reads_the_commits_in_a_nonempty_wal(self):
        self.assertGreater(os.path.getsize(self.db + '-wal'), 0)
        main_only = sqlite3.connect(pathlib.Path(self.db).as_uri() + '?immutable=1', uri=True)
        self.assertEqual(main_only.execute("SELECT COUNT(*) FROM reservations WHERE token='t-formal'").fetchone()[0], 0)
        main_only.close()
        with mock.patch.object(lcr, 'emit'):
            got = lcr.copy_and_read(self.db, self.out)
        self.assertEqual([(r['state'], r['reserved_bytes'], r['actual_written_bytes']) for r in got['formal_reservation']],
                         [('COMMITTED', 4294967296, 169660416)])
        self.assertEqual((got['stage'][0]['cap_bytes'], got['stage_committed_bytes'], got['stage_reserved_bytes']), (17179869184, 169660416, 0))
        self.assertEqual([r['token'] for r in got['held_rows']], ['t-held'])
        self.assertEqual((got['integrity_check'], got['counts']), ('ok', {'artifacts': 1, 'budgets': 1, 'reservations': 2}))
        self.assertEqual(len(got['business_records_sha256']), 64)

    def test_stops_when_a_copy_does_not_match_its_original(self):
        real = lcr.sha_file
        bad = lambda path: '0' * 64 if os.path.dirname(os.path.abspath(path)) == os.path.abspath(self.out) else real(path)
        with mock.patch.object(lcr, 'emit'), mock.patch.object(lcr, 'sha_file', side_effect=bad), mock.patch.object(lcr, 'read_copy') as reader:
            with self.assertRaisesRegex(lcr.Stop, 'copy read back 0{64}'):
                lcr.copy_and_read(self.db, self.out)
        reader.assert_not_called()


if __name__ == '__main__':
    unittest.main()

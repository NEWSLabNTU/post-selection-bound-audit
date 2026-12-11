"""Three tests on synthetic fixtures (temporary files, a real unbound-after-close Unix socket file; nothing from the server).
Linux only (AF_UNIX socket file): run under WSL python3.  Process scan and `ss` are replaced; Popen is a mock that must never be called."""
import hashlib
import os
import socket
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import ledger_restart as lr  # noqa: E402


class LedgerRestartStops(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        d = self.tmp.name
        self.db, self.sock = os.path.join(d, 'cross_stage_ledger.sqlite3'), os.path.join(d, 'scheduler.sock')
        files = {}
        for suffix, data in (('', b'synthetic main'), ('-wal', b'synthetic wal'), ('-shm', b'synthetic shm')):
            with open(self.db + suffix, 'wb') as fh:
                fh.write(data)
            files[suffix] = (len(data), hashlib.sha256(data).hexdigest())
        s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        s.bind(self.sock)
        s.close()  # the file stays, nothing listens: a stale socket
        self.cfg = dict(lr.CFG, db=self.db, sock=self.sock, out=os.path.join(d, 'cl105_restart'), files=files, wait_s=1)
        self.state = {'renamed': False}
        self.patches = [mock.patch.object(lr, 'emit'), mock.patch.object(lr, 'serve_processes', return_value=[]),
                        mock.patch.object(lr, 'listeners', return_value=[])]
        for p in self.patches:
            p.start()
        self.popen = mock.patch.object(lr.subprocess, 'Popen').start()
        self.patches.append(self.popen)

    def tearDown(self):
        mock.patch.stopall()
        self.tmp.cleanup()

    def assert_untouched(self, stale=()):
        self.assertFalse(self.state['renamed'])
        self.popen.assert_not_called()
        self.assertEqual(lr.lstat_of(self.sock)['type'], 's')
        self.assertEqual(sorted(n for n in os.listdir(self.tmp.name) if '.stale-' in n), sorted(stale))
        self.assertFalse(os.path.lexists(self.cfg['out']))

    def test_1_precondition_not_met_stops_without_rename_or_start(self):
        cases = {'serve process': ('serve_processes', [{'pid': 4242, 'argv': ['python3', 'production_entry.py', 'serve']}], 'serve process'),
                 'listener': ('listeners', ['u_str LISTEN 0 128 %s 999 * 0' % self.sock], 'listener')}
        for label, (name, value, message) in cases.items():
            with self.subTest(label), mock.patch.object(lr, name, return_value=value):
                with self.assertRaisesRegex(lr.Stop, message):
                    lr.run(self.cfg, self.state)
                self.assert_untouched()

    def test_2_original_sha_differs_from_copy_read_stops(self):
        with open(self.db + '-wal', 'r+b') as fh:
            fh.write(b'S')  # same size, other bytes
        with self.assertRaisesRegex(lr.Stop, 'differs from the copy read'):
            lr.run(self.cfg, self.state)
        self.assert_untouched()

    def test_3_rename_target_exists_stops(self):
        target = self.sock + '.stale-20261106T000000Z'
        with open(target, 'wb') as fh:
            fh.write(b'already here')
        with mock.patch.object(lr.time, 'strftime', return_value='20261106T000000Z'):
            with self.assertRaisesRegex(lr.Stop, 'rename target .* already exists'):
                lr.run(self.cfg, self.state)
        with open(target, 'rb') as fh:
            self.assertEqual(fh.read(), b'already here')  # the existing target is not overwritten
        self.assert_untouched(stale=[os.path.basename(target)])


if __name__ == '__main__':
    unittest.main()

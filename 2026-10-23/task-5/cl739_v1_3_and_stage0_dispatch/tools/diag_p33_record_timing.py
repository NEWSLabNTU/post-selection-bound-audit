"""CL739 supplement 09 diagnostic (not a check; prints raw values only): start the r5 identity entry with the
sigblock injection (limit 2 s) the way P33 does (new session, SIGINT ignored, stderr to a file), and print when the
group process exited and when supp07_readings.json appeared, polling every 10 ms for 5 s after the exit.
usage (from a code tree): python -B DIAG.py"""
import os
import sys
import time
import unittest

sys.path.insert(0, os.getcwd())
from tests.test_cl739_supp09_r3 import S8Base, chain_like, NAME     # noqa: E402


class D(S8Base):
    def runTest(self):
        o = self.out('diag33')
        cmd = [sys.executable, '-B', '-m', 'cl162.run_planted'] + self.ident_args(
            o, extra=['--test-inject', 's07:sigblock', '--s07-timeout-s', '2.0'])
        p = chain_like(cmd, os.getcwd(), o + '.stderr')
        t_start = None
        while p.poll() is None:
            if t_start is None and 'section 3 start' in open(o + '.stderr', encoding='utf-8', errors='replace').read():
                t_start = time.time()
            time.sleep(0.01)
        t_exit = time.time()
        f = os.path.join(o, NAME)
        at_exit = os.path.isfile(f)
        t_seen = None
        while time.time() - t_exit < 5.0:
            if os.path.isfile(f):
                t_seen = time.time()
                break
            time.sleep(0.01)
        print('rc', p.returncode, 'exit_after_section3_s', t_start and round(t_exit - t_start, 3),
              'record_present_at_exit', at_exit, 'record_appeared_after_exit_s', t_seen and round(t_seen - t_exit, 3))
        print('stderr tail:', open(o + '.stderr', encoding='utf-8', errors='replace').read()[-400:])


unittest.TextTestRunner(verbosity=0).run(unittest.TestSuite([D()]))

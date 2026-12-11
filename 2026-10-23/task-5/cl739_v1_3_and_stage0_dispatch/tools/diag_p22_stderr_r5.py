"""CL739 supplement 09 diagnostic (not a check; prints raw values only): the stderr lines of a G_direct identity run
on the CL162 fixture (same arguments as P22) that do not start with '[cl739] '.
usage (from v1_3_r5/code): python -B ../../tools/diag_p22_stderr_r5.py"""
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.getcwd())
from tests.test_cl739_supp07 import S7Base     # noqa: E402


class D(S7Base):
    def runTest(self):
        out = self.out('diag22')
        a = self.args(out, policy='G_direct', form='main', level=0, draw=0)
        r = subprocess.run([sys.executable, '-B', '-m', 'cl162.run_planted'] + a, cwd=os.getcwd(),
                           env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        print('rc', r.returncode, 'stdout_bytes', len(r.stdout))
        for ln in r.stderr.decode(errors='backslashreplace').splitlines():
            if ln.strip() and not ln.startswith('[cl739] '):
                print('NON-PREFIXED:', repr(ln))
        print('cl739-prefixed lines:', sum(1 for ln in r.stderr.decode(errors='replace').splitlines() if ln.startswith('[cl739] ')))


unittest.TextTestRunner(verbosity=0).run(unittest.TestSuite([D()]))   # a suite runs setUpClass

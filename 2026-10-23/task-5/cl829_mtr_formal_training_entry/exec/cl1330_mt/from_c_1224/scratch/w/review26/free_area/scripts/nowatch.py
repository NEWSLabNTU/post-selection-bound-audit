"""The other records with score_ext called with and without its port. nowatch.py <new folder>"""
import runpy, sys
from contextlib import contextmanager
from pathlib import Path
here = Path(__file__).resolve().parent
sys.argv = ['faults.py', sys.argv[1], '20261006', 'plain']
g = runpy.run_path(str(here / 'faults.py'))
import decision42
from fit29 import cl298_core
right = cl298_core.score_ext
@contextmanager
def off():
    yield {}
def p_off(hit, s): decision42.watch = off
seen = []
def spy(*a, **k):
    seen.append('_debug' in k); return right(*a, **k)
cl298_core.score_ext = spy
g['case']('port_off', p_off, 0); g['case']('port_on', g['none'], 0)
print('called with the port:', seen)

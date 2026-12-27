import runpy, sys
from pathlib import Path
here = Path(__file__).resolve().parent
sys.argv = ['faults.py', sys.argv[1], '20261008', 'plain']
g = runpy.run_path(str(here / 'faults.py'))
src, y, K = g['src'], g['y'], g['K']
a = g['Right']['files'].copy()
src.cv = [None if c is None else t + .001 for c, t in zip(src.cv, y)]          # a perfect constant velocity: the gate fails
g['Right'].clear()
out, files = g['case']('gate_failed', g['none'], 0)
h, v = K.record((g['OUT'] / 'gate_failed/F_decision').read_bytes()); print({k: h[k] for k in h if k != 'gate'}, list(v))
r = K.verdict(g['OUT'] / 'gate_failed'); print(r)

"""Synthetic test of x118_modes.py (own tooling). Usage: python -B test_x118_modes.py <scratch dir from test_x118_tools.py>
Copies run_same, then in main_0 row (w0, S0) swaps two non-top modes (trajectories and scores) and in row (w1, D:1)
moves one non-top mode by 0.5 m. Expected for main_0: over_1e3 2, top_over_1e3 0, other_over_1e3 2,
score_order_differs 1, set_match_rows 1; N2_0 all zero.
"""
import json, shutil, sqlite3, subprocess, sys
from pathlib import Path
import numpy as np

S = Path(sys.argv[1]); d = S / 'run_swap'
shutil.rmtree(d, ignore_errors=True); shutil.copytree(S / 'run_same', d)
db = sqlite3.connect(d / 'main_0.sqlite')
for w, k, op in (('w0', 'S0', 'swap'), ('w1', 'D:1', 'move')):
    t, xy, sc = db.execute('SELECT top_index, xy30, scores FROM rows WHERE window_id=? AND key=?', (w, k)).fetchone()
    a = np.frombuffer(xy, '<f8').reshape(6, 30, 2).copy(); s = np.frombuffer(sc, '<f8').copy()
    i, j = [m for m in range(6) if m != t][:2]
    if op == 'swap':
        a[[i, j]] = a[[j, i]]; s[[i, j]] = s[[j, i]]
    else:
        a[i] += 0.5
    db.execute('UPDATE rows SET xy30=?, scores=? WHERE window_id=? AND key=?', (a.tobytes(), s.tobytes(), w, k))
db.commit(); db.close()
code = Path(__file__).resolve().parents[1] / 'code/x118_modes.py'
r = subprocess.run([sys.executable, '-B', str(code), '--run', str(d), '--ref', str(S / 'ref.sqlite'), '--windows', str(S / 'windows.txt'),
                    '--out', str(S / 'modes_swap.json')], capture_output=True, text=True)
assert r.returncode == 0, r.stderr
m = json.loads((S / 'modes_swap.json').read_text())['arms']
a, n2 = m['main_0'], m['N2_0']
ok = (a['over_1e3'], a['top_over_1e3'], a['other_over_1e3'], a['score_order_differs'], a['set_match_rows']) == (2, 0, 2, 1, 1) \
    and n2['over_1e3'] == 0
print(json.dumps({k: a[k] for k in ('over_1e3', 'top_over_1e3', 'other_over_1e3', 'score_order_differs', 'set_match_rows')}))
print('TEST_X118_MODES', 'PASS' if ok else 'FAIL')

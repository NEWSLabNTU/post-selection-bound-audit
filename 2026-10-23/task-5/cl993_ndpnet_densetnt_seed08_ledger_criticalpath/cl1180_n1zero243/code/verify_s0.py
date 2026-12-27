"""CL1180 plan A, S-2: the small file of one seed gives the same reading against a pass of the repeat as the released comparison with the ledger itself. CPU, no labels.
Usage: python -B verify_s0.py <formal_s0.npz> <run folder of the pass> <formal_<seed>_pN.json>   exit 0 equal and the moved copy differs; 3 not"""
import json, sqlite3, sys
import numpy as np
z = np.load(sys.argv[1]); want = json.load(open(sys.argv[3]))['reading']; db = sqlite3.connect(f'file:{sys.argv[2]}/S0_0.sqlite?mode=ro', uri=True); R = {w: (t, np.frombuffer(x, '<f8').reshape(6, 30, 2), np.frombuffer(s, '<f8')) for w, t, x, s in db.execute('SELECT window_id, top_index, xy30, scores FROM rows')}
def reading(X):
    d = np.array([np.abs(X[i, :, :30] - R[w][1]).max() for i, w in enumerate(z['windows'].tolist())]); e = max(float(np.abs(z['scores'][i] - R[w][2]).max()) for i, w in enumerate(z['windows'].tolist())); t = sum(int(z['top'][i]) != R[w][0] for i, w in enumerate(z['windows'].tolist()))
    return dict(rows=len(d), top_differs_windows=t, over_1e5_windows=int((d > 1e-5).sum()), over_1e3_windows=int((d > 1e-3).sum()), max_abs_xy_m=float(d.max()), max_abs_score=e)
X = z['xy']; got = reading(X); Y = X.copy(); Y[7, 2, 11, 0] += 2e-3; far = reading(Y); same = got == {k: want[k] for k in got}
print('VERIFY_S0', sys.argv[1].split('/')[-1], 'same reading' if same else 'OTHER READING', json.dumps(got), 'moved copy:', 'fails as required' if far != got and far['over_1e3_windows'] == got['over_1e3_windows'] + 1 else 'DID NOT FAIL'); sys.exit(0 if same and far != got else 3)

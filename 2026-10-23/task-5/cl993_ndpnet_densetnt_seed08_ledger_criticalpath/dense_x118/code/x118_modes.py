"""CL1017-06 extra reading: where the 118-vs-133 differences of the zero-amplitude arms sit among the six modes.

Usage: python -B x118_modes.py --run RUN --ref REF.sqlite --windows FILE --out FILE.json
For main_0 and N2_0 (against the ledger row with the same key) and N1_0 (against the ledger S0 row of its window):
  top_mode_max_abs_m      max |xy30 difference| over the arm's top mode (row top_index), per row; rows over 1e-6 / 1e-3 m
  other_modes_max_abs_m   the same over the other five modes
  score_order_differs     rows whose six modes, ordered by score (stable, descending), are in another order
  set_match_rows          rows over 1e-3 m whose six trajectories, matched as a set (each run mode to its nearest ledger
                          mode), all lie within 1e-3 m: a reordering of modes rather than new trajectories
  rows_over_1e-3_m by action kind (S0, D, R, O, N1) and by window (count of windows, top 10 windows)
Negative control on an in-memory copy: moving the top mode of one row by 2e-3 m must count that row over 1e-3 m in
the top mode. Reads no labels. Writes only --out.
"""
import argparse, collections, hashlib, json, sqlite3
from pathlib import Path
import numpy as np

ap = argparse.ArgumentParser()
for a in ('--run', '--ref', '--windows', '--out'):
    ap.add_argument(a, type=Path, required=True)
args = ap.parse_args()
wins = [w.strip() for w in args.windows.read_text().splitlines() if w.strip()]
ref = sqlite3.connect(f'file:{args.ref}?mode=ro', uri=True)
arms = {n: sqlite3.connect(f'file:{args.run / (n + ".sqlite")}?mode=ro', uri=True) for n in ('main_0', 'N2_0', 'N1_0')}


def kind(k):
    return k.split(':')[0]


def row_stats(top, xy, sc, rtop, rxy, rsc):
    a = np.frombuffer(xy, '<f8').reshape(6, 30, 2)
    r = np.frombuffer(rxy, '<f8').reshape(6, 60, 2)[:, :30, :]
    d = np.abs(a - r).reshape(6, -1).max(axis=1)
    other = float(np.delete(d, top).max())
    s, rs = np.frombuffer(sc, '<f8'), np.frombuffer(rsc, '<f8')
    order_differs = list(np.argsort(-s, kind='stable')) != list(np.argsort(-rs, kind='stable'))
    pair = np.abs(a[:, None] - r[None]).reshape(6, 6, -1).max(axis=2)
    set_match = bool((pair.min(axis=1) <= 1e-3).all() and (pair.min(axis=0) <= 1e-3).all())
    return float(d[top]), other, order_differs, set_match


out = {}
neg = None
for n, db in arms.items():
    acc = dict(rows=0, top_over_1e6=0, top_over_1e3=0, other_over_1e3=0, score_order_differs=0, over_1e3=0, set_match_rows=0)
    top_max = other_max = 0.0
    by_kind, by_win = collections.Counter(), collections.Counter()
    for w in wins:
        led = {k: (t, xy, sc) for k, t, xy, sc in ref.execute('SELECT action, top_index, xy60, scores FROM predictions WHERE window_id=?', (w,))}
        for k, t, xy, sc in db.execute('SELECT key, top_index, xy30, scores FROM rows WHERE window_id=?', (w,)):
            rt, rxy, rsc = led['S0'] if n == 'N1_0' else led[k]
            dt, do, od, sm = row_stats(t, xy, sc, rt, rxy, rsc)
            if neg is None and n == 'main_0':
                a = np.frombuffer(xy, '<f8').reshape(6, 30, 2).copy(); a[t] += 2e-3
                neg = 'fails as required' if row_stats(t, a.tobytes(), sc, rt, rxy, rsc)[0] > 1e-3 else 'DID NOT FAIL'
            acc['rows'] += 1
            acc['top_over_1e6'] += dt > 1e-6; acc['top_over_1e3'] += dt > 1e-3; acc['other_over_1e3'] += do > 1e-3
            acc['score_order_differs'] += od
            top_max, other_max = max(top_max, dt), max(other_max, do)
            if max(dt, do) > 1e-3:
                acc['over_1e3'] += 1; acc['set_match_rows'] += sm
                by_kind[kind(k)] += 1; by_win[w] += 1
    acc.update(top_mode_max_abs_m=top_max, other_modes_max_abs_m=other_max, over_1e3_by_kind=dict(by_kind),
               over_1e3_windows=len(by_win), over_1e3_top_windows=by_win.most_common(10))
    out[n] = acc
res = dict(arms=out, negative_top_move=neg, script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
args.out.write_text(json.dumps(res, indent=1))
print('X118_MODES', json.dumps({n: (v['rows'], v['top_over_1e3'], v['other_over_1e3'], v['score_order_differs'], v['set_match_rows'])
                                for n, v in out.items()}), 'negative', neg, flush=True)

"""CL1017-06 extra readings of the DenseTNT run on 118 GPU1 against the 06 main ledger rows (taken from 133).

Usage: python -B x118_flips.py --run RUN --ref REF.sqlite --inputs NATIVE --windows FILE --ref-timing FILE --out FILE.json
Only windows whose window_setup line is in RUN/timing.jsonl are read (all three arms committed).
Per arm, against the ledger (main_0 and N2_0: the ledger row with the same key; N1_0: the ledger S0 row of the window):
  rows, top_flips (top_index differs = the arm's first-choice mode differs from the 06 ledger's),
  bitwise_equal (xy30, scores and top_index), and quantiles of the per-row max |xy30 difference| in metres and of the
  per-row max |scores difference|.
Input identity: each window_setup digest of RUN equals the one the 133 first hour recorded for the same window
(--ref-timing, the 133 first-hour timing.jsonl).
Negative control on an in-memory copy: one main_0 row whose top_index equals the ledger's, changed to another
mode, must add exactly one flip.
Reads no labels. Writes only --out.
"""
import argparse, hashlib, json, sqlite3
from pathlib import Path
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument('--run', type=Path, required=True)
ap.add_argument('--ref', type=Path, required=True)
ap.add_argument('--inputs', type=Path, required=True)
ap.add_argument('--windows', type=Path, required=True)
ap.add_argument('--ref-timing', type=Path, required=True)
ap.add_argument('--out', type=Path, required=True)
args = ap.parse_args()
sample = [w.strip() for w in args.windows.read_text().splitlines() if w.strip()]
timing = [json.loads(x) for x in (args.run / 'timing.jsonl').read_text().splitlines() if x.strip()]
setup = {t['window_id']: t['digest'] for t in timing if t['arm'] == 'window_setup'}
done = [t['window_id'] for t in timing if t['arm'] == 'window_setup']
assert done == sample[:len(done)], 'committed windows are not a prefix of the sample order'
ref_setup = {t['window_id']: t['digest'] for t in (json.loads(x) for x in args.ref_timing.read_text().splitlines() if x.strip())
             if t['arm'] == 'window_setup'}
ref = sqlite3.connect(f'file:{args.ref}?mode=ro', uri=True)
arms = {n: sqlite3.connect(f'file:{args.run / (n + ".sqlite")}?mode=ro', uri=True) for n in ('main_0', 'N1_0', 'N2_0')}


def xy30(blob60):
    return np.ascontiguousarray(np.frombuffer(blob60, '<f8').reshape(6, 60, 2)[:, :30, :])


def score_arr(b):
    return np.frombuffer(b, '<f8')  # scores are stored as float64 (check_zero_arms.py reads them so)


def compare(stored, refrow_for):
    flips, equal, dxy, dsc = 0, 0, [], []
    for k, (top, xy, sc) in stored.items():
        rtop, rxy, rsc = refrow_for(k)
        a = np.frombuffer(xy, '<f8').reshape(6, 30, 2)
        r = xy30(rxy)
        flips += top != rtop
        equal += a.tobytes() == r.tobytes() and sc == rsc and top == rtop
        dxy.append(float(np.abs(a - r).max()))
        dsc.append(float(np.abs(score_arr(sc).astype(np.float64) - score_arr(rsc).astype(np.float64)).max()) if len(sc) == len(rsc) else float('nan'))
    return flips, equal, dxy, dsc


acc = {n: dict(rows=0, top_flips=0, bitwise_equal=0, dxy=[], dsc=[]) for n in arms}
digest_mismatch, neg = [], None
for w in done:
    if ref_setup.get(w) != setup[w]:
        digest_mismatch.append([w, setup[w], ref_setup.get(w)])
    led = {k: (t, xy, sc) for k, t, xy, sc in ref.execute('SELECT action, top_index, xy60, scores FROM predictions WHERE window_id=?', (w,))}
    for n, db in arms.items():
        stored = {k: (t, xy, sc) for k, t, xy, sc in db.execute('SELECT key, top_index, xy30, scores FROM rows WHERE window_id=?', (w,))}
        f = (lambda k: led['S0']) if n == 'N1_0' else (lambda k: led[k])
        flips, equal, dxy, dsc = compare(stored, f)
        a = acc[n]
        a['rows'] += len(stored); a['top_flips'] += flips; a['bitwise_equal'] += equal; a['dxy'] += dxy; a['dsc'] += dsc
        if n == 'main_0' and neg is None:
            k0 = next((k for k, v in stored.items() if v[0] == f(k)[0]), None)
            if k0 is not None:
                t0, xy0, sc0 = stored[k0]
                changed = dict(stored); changed[k0] = ((f(k0)[0] + 1) % 6, xy0, sc0)
                neg = 'fails as required' if compare(changed, f)[0] == flips + 1 else 'DID NOT FAIL'
qs = [0.5, 0.9, 0.99, 0.999, 1.0]
out = dict(windows_sampled=len(sample), windows_read=len(done), input_digest_mismatch=digest_mismatch,
           ref_checkpoints=sorted({r[0] for r in ref.execute('SELECT DISTINCT checkpoint_sha256 FROM predictions')}),
           arms={}, negative_top_flip=neg, quantiles=qs)
for n, a in acc.items():
    d, s = np.array(a['dxy']), np.array(a['dsc'])
    out['arms'][n] = {'rows': a['rows'], 'top_flips': a['top_flips'], 'bitwise_equal': a['bitwise_equal'],
                      'max_abs_xy_m_quantiles': [float(np.quantile(d, q)) for q in qs] if len(d) else None,
                      'rows_over_1e-3_m': int((d > 1e-3).sum()), 'rows_over_1e-6_m': int((d > 1e-6).sum()),
                      'max_abs_scores_quantiles': [float(np.nanquantile(s, q)) for q in qs] if len(s) else None}
out['script_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
args.out.write_text(json.dumps(out, indent=1))
print('X118_FLIPS', json.dumps({n: (v['rows'], v['top_flips'], v['bitwise_equal']) for n, v in out['arms'].items()}),
      'input_digest_mismatch', len(digest_mismatch), 'negative', neg, flush=True)

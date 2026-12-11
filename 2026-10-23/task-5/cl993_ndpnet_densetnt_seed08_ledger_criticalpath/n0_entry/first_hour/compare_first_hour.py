"""Early R/V comparison of the N0 first hour against the DenseTNT 06 main ledger (noise addendum 01 item 1: R and V).

Usage: python -B compare_first_hour.py --run RUN --ledger LEDGER.sqlite --inputs NATIVE --windows FILE --out FILE.json
Reads the main ledger read-only (mode=ro, immutable). Only windows whose window_setup line is in RUN/timing.jsonl
(all three arms committed) are compared; the count is reported against the sample.
  M  (main_0)  every action row equals the ledger row bitwise: xy30 = xy60[:, :30], scores, top_index
  V0 (N2_0)    the same, bitwise (gate V)
  R0 (N1_0)    every draw N1:o:q against the ledger S0 row of its window: max |xy30 difference| <= 1e-3 m and the same
               top_index (gate R); bitwise equality is counted as well
Key sets are enumerated here from the window table. Negative controls on in-memory copies: one R0 row moved by 2e-3 m
must fail R; one byte changed in one V0 row must fail V.
"""
import argparse, hashlib, json, sqlite3
from pathlib import Path
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument('--run', type=Path, required=True)
ap.add_argument('--ledger', type=Path, required=True)
ap.add_argument('--inputs', type=Path, required=True)
ap.add_argument('--windows', type=Path, required=True)
ap.add_argument('--out', type=Path, required=True)
args = ap.parse_args()
TOL = 1e-3
rows = {json.loads(x)['window_id']: json.loads(x) for x in (args.inputs / 'windows.jsonl').read_text().splitlines()}
sample = [w.strip() for w in args.windows.read_text().splitlines() if w.strip()]
timing = [json.loads(x) for x in (args.run / 'timing.jsonl').read_text().splitlines() if x.strip()]
done = [t['window_id'] for t in timing if t['arm'] == 'window_setup']
assert done == sample[:len(done)], 'committed windows are not a prefix of the sample order'


def action_keys(row):
    n, L = len(row['roster']) - 1, len(row['outside'])
    return (['S0'] + [f'D:{i}' for i in range(1, n + 1)] + [f'R:{i}:{j}' for i in range(1, n + 1) for j in range(L)]
            + [f'O:{i}' for i in range(1, n + 1)])


def n1_keys(row):
    n, L = len(row['roster']) - 1, len(row['outside'])
    return [f'N1:{o}:{q}' for o in range(1, n + 1) for q in range(L)]


ledger = sqlite3.connect(f'file:{args.ledger}?mode=ro&immutable=1', uri=True)
ledger_ckpt = {r[0] for r in ledger.execute('SELECT DISTINCT checkpoint_sha256 FROM predictions WHERE window_id=?', (sample[0],))}
arms = {}
for name in ('main_0', 'N1_0', 'N2_0'):
    db = sqlite3.connect(f'file:{args.run / (name + ".sqlite")}?mode=ro', uri=True)
    meta = {k: json.loads(v) for k, v in db.execute('SELECT key, value FROM metadata')}
    arms[name] = (db, meta)
result = dict(windows_sampled=len(sample), windows_compared=len(done), tolerance_m=TOL,
              checkpoint_match=all(m['checkpoint_sha256'] in ledger_ckpt for _, m in arms.values()) and len(ledger_ckpt) == 1,
              failures=[], negatives={})


def fetch(db, w):
    return {k: (top, xy, sc) for k, top, xy, sc in db.execute('SELECT key, top_index, xy30, scores FROM rows WHERE window_id=?', (w,))}


def bitwise(stored, ref):
    """stored: N0 rows; ref: ledger rows (xy60). Returns (equal count, max abs xy difference, list of unequal keys)."""
    equal, worst, bad = 0, 0.0, []
    for k, (top, xy, sc) in stored.items():
        rtop, rxy, rsc = ref[k]
        rxy30 = np.frombuffer(rxy, '<f8').reshape(6, 60, 2)[:, :30, :]
        a = np.frombuffer(xy, '<f8').reshape(6, 30, 2)
        same = a.tobytes() == np.ascontiguousarray(rxy30).tobytes() and sc == rsc and top == rtop
        equal += same
        worst = max(worst, float(np.abs(a - rxy30).max()))
        if not same:
            bad.append(k)
    return equal, worst, bad


def r_gate(stored, s0):
    rtop, rxy, _ = s0
    rxy30 = np.frombuffer(rxy, '<f8').reshape(6, 60, 2)[:, :30, :]
    equal, worst, bad = 0, 0.0, []
    for k, (top, xy, sc) in stored.items():
        a = np.frombuffer(xy, '<f8').reshape(6, 30, 2)
        d = float(np.abs(a - rxy30).max())
        worst = max(worst, d)
        equal += a.tobytes() == np.ascontiguousarray(rxy30).tobytes() and top == rtop
        if d > TOL or top != rtop:
            bad.append(k)
    return equal, worst, bad


tot = {a: dict(rows=0, bitwise_equal=0, max_abs_m=0.0, failing=0) for a in arms}
neg_r = neg_v = None
for w in done:
    row = rows[w]
    ref = {k: (top, xy, sc) for k, top, xy, sc in ledger.execute('SELECT action, top_index, xy60, scores FROM predictions WHERE window_id=?', (w,))}
    if set(ref) != set(action_keys(row)):
        result['failures'].append(['ledger-keys', w])
        continue
    for name, (db, _) in arms.items():
        stored = fetch(db, w)
        expected = set(n1_keys(row)) if name == 'N1_0' else set(action_keys(row))
        if set(stored) != expected:
            result['failures'].append(['keys', name, w, len(stored), len(expected)])
            continue
        if name == 'N1_0':
            eq, worst, bad = r_gate(stored, ref['S0'])
            if neg_r is None and stored:
                k0 = next(iter(stored)); top, xy, sc = stored[k0]
                moved = dict(stored); moved[k0] = (top, (np.frombuffer(xy, '<f8') + 2e-3).tobytes(), sc)
                neg_r = 'fails as required' if r_gate(moved, ref['S0'])[2] else 'DID NOT FAIL'
        else:
            eq, worst, bad = bitwise(stored, ref)
            if name == 'N2_0' and neg_v is None:
                k0 = next(iter(stored)); top, xy, sc = stored[k0]
                b = bytearray(xy); b[0] ^= 1
                changed = dict(stored); changed[k0] = (top, bytes(b), sc)
                neg_v = 'fails as required' if bitwise(changed, ref)[2] else 'DID NOT FAIL'
        t = tot[name]
        t['rows'] += len(stored); t['bitwise_equal'] += eq; t['max_abs_m'] = max(t['max_abs_m'], worst); t['failing'] += len(bad)
        if bad:
            result['failures'].append([name, w, len(bad), bad[:5]])
result['arms'] = tot
result['negatives'] = dict(R=neg_r, V=neg_v)
result['gate_R_partial'] = 'PASS' if tot['N1_0']['failing'] == 0 and tot['N1_0']['rows'] else 'FAIL'
result['gate_V_partial'] = 'PASS' if tot['N2_0']['failing'] == 0 and tot['N2_0']['rows'] else 'FAIL'
result['main_reproduces_ledger'] = 'YES' if tot['main_0']['failing'] == 0 and tot['main_0']['rows'] else 'NO'
result['result'] = ('PASS' if result['gate_R_partial'] == result['gate_V_partial'] == 'PASS' and result['checkpoint_match']
                    and not result['failures'] and neg_r == neg_v == 'fails as required' else 'FAIL')
result['script_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
args.out.write_text(json.dumps(result, indent=1))
print('N0_FIRST_HOUR_COMPARE', result['result'], json.dumps(tot), json.dumps(result['negatives']), flush=True)

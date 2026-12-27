"""S7 self-check of the three zero-amplitude arms of one N0 run (NDPNet has no main ledger to compare with).

Usage: python -B check_zero_arms.py --run RUN --inputs NATIVE --windows FILE --out FILE.json
Only windows whose window_setup line is in RUN/timing.jsonl are checked (all three arms committed).
  keys   main_0 and N2_0 hold exactly the action keys of the window; N1_0 exactly its N1:o:q keys
  V0     every N2_0 row against the main_0 row with the same key: bitwise (xy30, scores, top_index) counted;
         max |xy30 difference| and max |scores difference| reported
  R0     every N1_0 row against the main_0 S0 row of its window: max |xy30 difference| <= 1e-3 m and the same
         top_index; bitwise equality counted
Negative controls on in-memory copies: one R0 row moved by 2e-3 m must fail R0; one byte changed in one V0 row must
make that row unequal. This is a record, not a gate: the exit code is 0 unless the script itself fails.
"""
import argparse, hashlib, json, sqlite3
from pathlib import Path
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument('--run', type=Path, required=True)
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


dbs, metas = {}, {}
for name in ('main_0', 'N1_0', 'N2_0'):
    dbs[name] = sqlite3.connect(f'file:{args.run / (name + ".sqlite")}?mode=ro', uri=True)
    metas[name] = {k: json.loads(v) for k, v in dbs[name].execute('SELECT key, value FROM metadata')}
ckpts = {m['checkpoint_sha256'] for m in metas.values()}
result = dict(windows_sampled=len(sample), windows_checked=len(done), tolerance_m=TOL, checkpoint_sha256=sorted(ckpts),
              models=sorted({m['model'] for m in metas.values()}), failures=[], negatives={})


def fetch(db, w):
    return {k: (top, xy, sc) for k, top, xy, sc in db.execute('SELECT key, top_index, xy30, scores FROM rows WHERE window_id=?', (w,))}


def v_compare(stored, ref):
    equal, worst_xy, worst_sc, top_diff, bad = 0, 0.0, 0.0, 0, []
    for k, (top, xy, sc) in stored.items():
        rtop, rxy, rsc = ref[k]
        same = xy == rxy and sc == rsc and top == rtop
        equal += same
        worst_xy = max(worst_xy, float(np.abs(np.frombuffer(xy, '<f8') - np.frombuffer(rxy, '<f8')).max()))
        worst_sc = max(worst_sc, float(np.abs(np.frombuffer(sc, '<f8') - np.frombuffer(rsc, '<f8')).max()))
        top_diff += top != rtop
        if not same:
            bad.append(k)
    return equal, worst_xy, worst_sc, top_diff, bad


def r_compare(stored, s0):
    rtop, rxy, _ = s0
    ref = np.frombuffer(rxy, '<f8')
    equal, worst, bad = 0, 0.0, []
    for k, (top, xy, sc) in stored.items():
        a = np.frombuffer(xy, '<f8')
        d = float(np.abs(a - ref).max())
        worst = max(worst, d)
        equal += xy == rxy and top == rtop
        if d > TOL or top != rtop:
            bad.append(k)
    return equal, worst, bad


tot = dict(V0=dict(rows=0, bitwise_equal=0, max_abs_xy_m=0.0, max_abs_scores=0.0, top_differs=0),
           R0=dict(rows=0, bitwise_equal=0, max_abs_xy_m=0.0, outside_tolerance=0), M=dict(rows=0))
neg_r = neg_v = None
for w in done:
    row = rows[w]
    m, v, r = fetch(dbs['main_0'], w), fetch(dbs['N2_0'], w), fetch(dbs['N1_0'], w)
    ak = set(action_keys(row))
    if set(m) != ak or set(v) != ak or set(r) != set(n1_keys(row)):
        result['failures'].append(['keys', w, len(m), len(v), len(r), len(ak), len(n1_keys(row))])
        continue
    tot['M']['rows'] += len(m)
    eq, wxy, wsc, td, bad = v_compare(v, m)
    t = tot['V0']
    t['rows'] += len(v); t['bitwise_equal'] += eq; t['top_differs'] += td
    t['max_abs_xy_m'] = max(t['max_abs_xy_m'], wxy); t['max_abs_scores'] = max(t['max_abs_scores'], wsc)
    if bad:
        result['failures'].append(['V0', w, len(bad), bad[:5]])
    if neg_v is None:
        k0 = next(iter(v)); top, xy, sc = v[k0]
        b = bytearray(xy); b[0] ^= 1
        changed = dict(v); changed[k0] = (top, bytes(b), sc)
        neg_v = 'fails as required' if k0 in v_compare(changed, m)[4] else 'DID NOT FAIL'
    if r:
        eq, worst, bad = r_compare(r, m['S0'])
        t = tot['R0']
        t['rows'] += len(r); t['bitwise_equal'] += eq; t['max_abs_xy_m'] = max(t['max_abs_xy_m'], worst); t['outside_tolerance'] += len(bad)
        if bad:
            result['failures'].append(['R0', w, len(bad), bad[:5]])
        if neg_r is None:
            k0 = next(iter(r)); top, xy, sc = r[k0]
            moved = dict(r); moved[k0] = (top, (np.frombuffer(xy, '<f8') + 2e-3).tobytes(), sc)
            neg_r = 'fails as required' if k0 in r_compare(moved, m['S0'])[2] else 'DID NOT FAIL'
result['arms'] = tot
result['negatives'] = dict(R0=neg_r, V0=neg_v)
result['V0_bitwise_all'] = tot['V0']['rows'] > 0 and tot['V0']['bitwise_equal'] == tot['V0']['rows']
result['R0_within_tolerance_all'] = tot['R0']['rows'] > 0 and tot['R0']['outside_tolerance'] == 0
result['keys_ok'] = not any(f[0] == 'keys' for f in result['failures'])
result['script_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
result['failures'] = result['failures'][:50]
args.out.write_text(json.dumps(result, indent=1))
print('S7_ZERO_ARM_CHECK', json.dumps(dict(V0_bitwise_all=result['V0_bitwise_all'], R0_within_tolerance_all=result['R0_within_tolerance_all'],
                                           keys_ok=result['keys_ok'], windows=len(done))), json.dumps(tot), json.dumps(result['negatives']), flush=True)

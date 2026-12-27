"""CL1147 item A: two passes of the NDPNet S0 forward of one seed, row by row. CPU, read-only on the runs, no labels.

Usage: python -B compare_repeat.py <seed> <run p1> <run p2> <windows.jsonl> <expected.json> <out.json, new>
  KEYS      each pass holds one row with key S0 for each of the 5,858 windows of the table and no other row
  IDENTITY  both passes: model ndpnet, this seed, this seed's weight digest, entry r4, window table, product S0, real predictor;
            the second pass started after the first ended (timing.jsonl)
  READING   rows bitwise equal (first choice, xy30 and scores, every byte); largest coordinate difference; largest score
            difference; windows with another first choice; windows over 1e-5 m and over 1e-3 m. Never changes the exit code.
Negative controls on in-memory copies of the rows: one bit of one coordinate, one bit of one score, 2e-5 m, 2e-3 m, another
first choice, one row missing, the rows of another seed.
Exit 0 keys, identity and negative controls good; 2 keys or identity; 4 a negative control did not fail.
"""
import hashlib, json, sqlite3, sys
from pathlib import Path
import numpy as np

seed, p1, p2, table, exp, out = int(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4]), json.loads(Path(sys.argv[5]).read_text()), Path(sys.argv[6])
windows = {json.loads(x)['window_id'] for x in table.read_text().splitlines()}


def load(run):
    db = sqlite3.connect(f'file:{(run / "S0_0.sqlite").as_posix()}?mode=ro', uri=True)
    meta = {k: json.loads(v) for k, v in db.execute('SELECT key, value FROM metadata')}
    rows = {(w, k): (t, x, s) for w, k, t, x, s in db.execute('SELECT window_id, key, top_index, xy30, scores FROM rows')}
    db.close()
    times = [json.loads(x)['time'] for x in (run / 'timing.jsonl').read_text().splitlines() if '"window_setup"' in x]
    return rows, meta, min(times), max(times)


def keys_bad(rows):
    return set(rows) != {(w, 'S0') for w in windows} or len(windows) != exp['windows']


def identity_bad(meta, s):
    want = dict(model='ndpnet', seed=s, checkpoint_sha256=exp['ndpnet'][str(s)]['sha256'], n0_sha256=exp['entry_r4'],
                action_table_sha256=exp['table_sha256'], product='S0', amplitude=0.0, predictor='model')
    return [f'{k} {meta.get(k)!r} expected {v!r}' for k, v in want.items() if meta.get(k) != v]


def read(A, B):
    n = dict(rows=0, bitwise_equal=0, top_differs_windows=0, over_1e5_windows=0, over_1e3_windows=0)
    xy, sc, worst = [], [], []
    for k in sorted(A):
        a, b = A[k], B[k]; n['rows'] += 1; n['bitwise_equal'] += a == b
        d = float(np.abs(np.frombuffer(a[1], '<f8') - np.frombuffer(b[1], '<f8')).max()); e = float(np.abs(np.frombuffer(a[2], '<f8') - np.frombuffer(b[2], '<f8')).max())
        n['top_differs_windows'] += a[0] != b[0]; n['over_1e5_windows'] += d > 1e-5; n['over_1e3_windows'] += d > 1e-3
        xy.append(d); sc.append(e)
        if d > 1e-3 or a[0] != b[0]:
            worst.append([k[0], d, e, a[0], b[0]])
    n.update(max_abs_xy_m=max(xy), max_abs_score=max(sc), xy_quantiles_m={q: float(np.quantile(xy, float(q))) for q in ('0.5', '0.9', '0.99', '0.999')},
             score_quantiles={q: float(np.quantile(sc, float(q))) for q in ('0.5', '0.9', '0.99', '0.999')})
    return n, worst


def reading_case(n):
    """The reading fixed in DELIVERY_CL1144 section 5 item 2, before any result; the two gaps of its wording are named, not filled."""
    if n['over_1e3_windows']:
        return '3 a window over 1e-3 m'
    if n['bitwise_equal'] == n['rows']:
        return '1 all rows bitwise equal'
    if n['top_differs_windows']:
        return 'GAP a first choice differs while no window is over 1e-3 m'
    if n['over_1e5_windows']:
        return 'GAP largest difference between 1e-5 m and 1e-3 m'
    return '2 not bitwise equal, all within 1e-5 m'


A, ma, a0, a1 = load(p1); B, mb, b0, b1 = load(p2)
res = dict(seed=seed, runs=[str(p1), str(p2)], keys_failed=[q for q, r in (('p1', A), ('p2', B)) if keys_bad(r)],
           identity_failed=identity_bad(ma, seed) + identity_bad(mb, seed) + ([] if b0 > a1 else ['the second pass did not start after the first ended']))
if not res['keys_failed']:
    n, worst = read(A, B); res['reading'] = n; res['case'] = reading_case(n); res['windows_over_1e3_or_top'] = worst
    k = sorted(A)[0]; t, x, s = A[k]; base = dict(B); base[k] = A[k]; m0, _ = read(A, base); neg = {}

    def changed(row):
        C = dict(base); C[k] = row; return read(A, C)[0]
    one = bytearray(x); one[0] ^= 1; two = bytearray(s); two[0] ^= 1; v = np.frombuffer(x, '<f8')
    m = changed((t, bytes(one), s)); neg['one_bit_xy'] = m['bitwise_equal'] == m0['bitwise_equal'] - 1
    m = changed((t, x, bytes(two))); neg['one_bit_score'] = m['bitwise_equal'] == m0['bitwise_equal'] - 1
    w = v.copy(); w[3] += 2e-5; m = changed((t, w.tobytes(), s)); neg['moved_2e-5_m'] = m['over_1e5_windows'] == m0['over_1e5_windows'] + 1
    w = v.copy(); w[3] += 2e-3; m = changed((t, w.tobytes(), s)); neg['moved_2e-3_m'] = m['over_1e3_windows'] == m0['over_1e3_windows'] + 1 and reading_case(m)[0] == '3'
    m = changed(((t + 1) % 6, x, s)); neg['other_first_choice'] = m['top_differs_windows'] == m0['top_differs_windows'] + 1
    C = dict(A); del C[k]; neg['row_missing'] = keys_bad(C)
    neg['other_seed'] = bool(identity_bad(ma, 20261006 if seed != 20261006 else 20261007))
    res['negatives'] = {a: 'fails as required' if b else 'DID NOT FAIL' for a, b in neg.items()}
code = 2 if res['keys_failed'] or res['identity_failed'] else 4 if 'DID NOT FAIL' in res['negatives'].values() else 0
res.update(exit=code, script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
with out.open('x') as f:
    f.write(json.dumps(res, indent=1))
print('REPEAT', json.dumps({k: v for k, v in res.items() if k != 'windows_over_1e3_or_top'}), flush=True)
sys.exit(code)

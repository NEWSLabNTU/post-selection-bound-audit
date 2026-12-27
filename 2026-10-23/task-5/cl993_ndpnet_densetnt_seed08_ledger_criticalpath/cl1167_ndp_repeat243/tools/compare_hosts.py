"""CL1167 section 2, listed apart: the S0 rows of 118 against those of 243, same seed, each of the two passes with each of the two. CPU, read only, no labels. Counting as in compare_repeat.py.
Usage: python -B compare_hosts.py <folder with a_<seed>_p1|p2 of 118> <the same of 243> <expected.json> <windows.jsonl> <out.json, new>. Exit 0 keys, identity and negative controls good; 2 keys or identity; 4 a negative control did not fail."""
import hashlib, json, sqlite3, sys
from pathlib import Path
import numpy as np
A, B, exp, table, out = Path(sys.argv[1]), Path(sys.argv[2]), json.loads(Path(sys.argv[3]).read_text()), Path(sys.argv[4]), Path(sys.argv[5]); windows = {json.loads(x)['window_id'] for x in table.read_text().splitlines()}
def load(d, seed):
    db = sqlite3.connect(f'file:{(d / "S0_0.sqlite").resolve().as_posix()}?mode=ro', uri=True); m = {k: json.loads(v) for k, v in db.execute('SELECT key, value FROM metadata')}; r = {(w, k): (t, x, s) for w, k, t, x, s in db.execute('SELECT window_id, key, top_index, xy30, scores FROM rows')}; db.close()
    want = dict(model='ndpnet', seed=seed, checkpoint_sha256=exp['ndpnet'][str(seed)]['sha256'], n0_sha256=exp['entry_r4'], action_table_sha256=exp['table_sha256'], product='S0', amplitude=0.0, predictor='model')
    return r, [f'{d} {k} {m.get(k)!r}' for k, v in want.items() if m.get(k) != v] + ([] if keys_ok(r) else [f'{d} keys'])
def keys_ok(r): return set(r) == {(w, 'S0') for w in windows} and len(windows) == exp['windows']
def read(a, b):
    xy = np.array([np.abs(np.frombuffer(a[k][1], '<f8') - np.frombuffer(b[k][1], '<f8')).max() for k in sorted(a)]); sc = np.array([np.abs(np.frombuffer(a[k][2], '<f8') - np.frombuffer(b[k][2], '<f8')).max() for k in sorted(a)])
    return dict(rows=len(a), bitwise_equal=sum(a[k] == b[k] for k in a), top_differs_windows=sum(a[k][0] != b[k][0] for k in a), over_1e5_windows=int((xy > 1e-5).sum()), over_1e3_windows=int((xy > 1e-3).sum()), max_abs_xy_m=float(xy.max()), max_abs_score=float(sc.max()), median_xy_m=float(np.median(xy)), p99_xy_m=float(np.quantile(xy, 0.99)))
res, bad, neg = {}, [], {}
for seed in (20261006, 20261007, 20261008):
    r = {}
    for h, d in (('118', A), ('243', B)):
        for p in (1, 2): r[h, p], e = load(d / f'a_{seed}_p{p}', seed); bad += e
    if bad: break
    res[seed] = {f'118_p{p}_vs_243_p{q}': read(r['118', p], r['243', q]) for p in (1, 2) for q in (1, 2)}
    if not neg:
        a = r['118', 1]; k = sorted(a)[0]; t, x, s = a[k]; one = bytearray(x); one[0] ^= 1; v = np.frombuffer(x, '<f8').copy(); v[3] += 2e-5; w = np.frombuffer(x, '<f8').copy(); w[3] += 2e-3; less = dict(a); del less[k]
        f = lambda row: read(a, {**a, k: row}); neg = dict(one_bit=f((t, bytes(one), s))['bitwise_equal'] == len(a) - 1, moved_2e5=f((t, v.tobytes(), s))['over_1e5_windows'] == 1, moved_2e3=f((t, w.tobytes(), s))['over_1e3_windows'] == 1, other_choice=f(((t + 1) % 6, x, s))['top_differs_windows'] == 1, row_missing=not keys_ok(less), same_is_same=read(a, a)['bitwise_equal'] == len(a))
code = 2 if bad else 4 if not all(neg.values()) else 0; out.open('x').write(json.dumps(dict(bad=bad, readings=res, negatives=neg, exit=code, script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()), indent=1))
print('HOSTS exit', code, bad, neg); [print(s, k, v) for s, d in res.items() for k, v in d.items()]; sys.exit(code)

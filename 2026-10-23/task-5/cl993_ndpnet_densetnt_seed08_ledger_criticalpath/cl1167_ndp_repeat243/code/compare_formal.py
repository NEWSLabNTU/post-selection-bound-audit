"""CL1167 section 2 on 243: the S0 rows of one pass against the S0 rows of 243's formal ledger of the same seed. CPU, read-only, no labels. The reading is the one of compare_repeat.py.
Usage: python -B compare_formal.py <seed> <formal ledger folder> <run folder> <windows.jsonl> <expected.json> <out.json, new>
Formal rows hold 60 steps; the first 30 are compared, as stored by the entry. Only rows with action S0 are read.
Exit 0 keys, identity and negative controls good; 2 keys or identity; 4 a negative control did not fail. Readings never change it."""
import hashlib, json, sqlite3, sys
from pathlib import Path
import numpy as np

seed, formal, run, table, exp, out = int(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4]), json.loads(Path(sys.argv[5]).read_text()), Path(sys.argv[6])
windows = {json.loads(x)['window_id'] for x in table.read_text().splitlines()}
ro = lambda p: sqlite3.connect(f'file:{p.as_posix()}?mode=ro', uri=True)
meta_of = lambda db: {k: json.loads(v) for k, v in db.execute('SELECT key, value FROM metadata')}


def read(A, B):  # same counting as compare_repeat.py
    n = dict(rows=0, bitwise_equal=0, top_differs_windows=0, over_1e5_windows=0, over_1e3_windows=0); xy, sc, worst = [], [], []
    for k in sorted(A):
        a, b = A[k], B[k]; n['rows'] += 1; n['bitwise_equal'] += a == b
        d = float(np.abs(np.frombuffer(a[1], '<f8') - np.frombuffer(b[1], '<f8')).max()); e = float(np.abs(np.frombuffer(a[2], '<f8') - np.frombuffer(b[2], '<f8')).max())
        n['top_differs_windows'] += a[0] != b[0]; n['over_1e5_windows'] += d > 1e-5; n['over_1e3_windows'] += d > 1e-3; xy.append(d); sc.append(e)
        if d > 1e-3 or a[0] != b[0]: worst.append([k, d, e, a[0], b[0]])
    n.update(max_abs_xy_m=max(xy), max_abs_score=max(sc), xy_quantiles_m={q: float(np.quantile(xy, float(q))) for q in ('0.5', '0.9', '0.99', '0.999')})
    return n, worst


db = ro(formal / 'predictions.sqlite'); mf = meta_of(db); F = {}
for w in sorted(windows):
    r = db.execute("SELECT top_index, xy60, scores FROM predictions WHERE window_id=? AND action='S0'", (w,)).fetchone()
    if r: F[w] = (r[0], np.frombuffer(r[1], '<f8').reshape(6, 60, 2)[:, :30].tobytes(), bytes(r[2]))
db.close(); db = ro(run / 'S0_0.sqlite'); mr = meta_of(db); R = {w: (t, x, s) for w, k, t, x, s in db.execute('SELECT window_id, key, top_index, xy30, scores FROM rows') if k == 'S0'}; db.close()
want = exp['ndpnet'][str(seed)]['sha256']
bad_id = [f'{n} {k} {m.get(k)!r}' for n, m, w in (('formal', mf, dict(model='ndpnet', seed=seed, checkpoint_sha256=want, action_table_sha256=exp['table_sha256'], rehearsal=False)),
          ('run', mr, dict(model='ndpnet', seed=seed, checkpoint_sha256=want, action_table_sha256=exp['table_sha256'], n0_sha256=exp['entry_r4'], product='S0'))) for k, v in w.items() if m.get(k) != v]
keys_bad = lambda x: set(x) != windows or len(windows) != exp['windows']
res = dict(seed=seed, formal=str(formal), run=str(run), formal_adapter=mf.get('adapter_sha256'), keys_failed=[n for n, x in (('formal', F), ('run', R)) if keys_bad(x)], identity_failed=bad_id)
if not res['keys_failed']:
    n, worst = read(F, R); res['reading'] = n; res['windows_over_1e3_or_top'] = worst; k = sorted(F)[0]; t, x, s = F[k]; base = dict(R); base[k] = F[k]; m0 = read(F, base)[0]; neg = {}
    def changed(row): C = dict(base); C[k] = row; return read(F, C)[0]
    one, two = bytearray(x), bytearray(s); one[0] ^= 1; two[0] ^= 1; v = np.frombuffer(x, '<f8')
    neg['one_bit_xy'] = changed((t, bytes(one), s))['bitwise_equal'] == m0['bitwise_equal'] - 1; neg['one_bit_score'] = changed((t, x, bytes(two)))['bitwise_equal'] == m0['bitwise_equal'] - 1
    w = v.copy(); w[3] += 2e-5; neg['moved_2e-5_m'] = changed((t, w.tobytes(), s))['over_1e5_windows'] == m0['over_1e5_windows'] + 1; w = v.copy(); w[3] += 2e-3; neg['moved_2e-3_m'] = changed((t, w.tobytes(), s))['over_1e3_windows'] == m0['over_1e3_windows'] + 1
    neg['other_first_choice'] = changed(((t + 1) % 6, x, s))['top_differs_windows'] == m0['top_differs_windows'] + 1; C = dict(F); del C[k]; neg['row_missing'] = keys_bad(C); res['negatives'] = {a: 'fails as required' if b else 'DID NOT FAIL' for a, b in neg.items()}
code = 2 if res['keys_failed'] or bad_id else 4 if 'DID NOT FAIL' in res['negatives'].values() else 0
res.update(exit=code, script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
with out.open('x') as f: f.write(json.dumps(res, indent=1))
print('FORMAL', json.dumps({k: v for k, v in res.items() if k != 'windows_over_1e3_or_top'}), flush=True); sys.exit(code)

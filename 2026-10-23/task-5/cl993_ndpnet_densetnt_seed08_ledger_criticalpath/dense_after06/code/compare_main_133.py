"""CL1175 section 3 item 1: every action of one seed of the DenseTNT main ledger rewritten on 118 (entry r4, arm main:0, 12 shards) against the 133 ledger of the same seed, read from the first-30-frames file of CL1153/CL1156. CPU, read-only, no labels.
Usage: python -B compare_main_133.py <seed> <main job folder> <shards folder> <windows.jsonl> <folder of shared_actions.py> <densetnt_<seed>_first30.bin> <its sha256> <its windows index .jsonl> <out folder, new>
The .bin is read once from start to end (2,933 bytes a row: u4 running number, u1 first choice, 6 x 30 x 2 f8, 6 f8); its digest is computed in the same pass and every window's bytes are checked against the index before use.
Per action type S0, D, R, O and together: rows, windows, rows and windows over 1e-3 m (largest absolute difference over 6 modes, 30 frames, x and y; limit and reading of gate R), largest difference, rows with another first choice, largest score difference, bitwise equal rows;
first-choice path of each side: mean over the 30 frames of the distance between the two paths, quantiles and counts. Rows over 1e-3 m or with another first choice go to over.csv. Exit 0; 2 source, keys or counts; 4 a negative control did not fail."""
import hashlib, json, sqlite3, struct, sys
from pathlib import Path
import numpy as np

seed, J, shards, table, acts, bin_, want_sha, index, out = int(sys.argv[1]), *(Path(x) for x in sys.argv[2:7]), sys.argv[7], Path(sys.argv[8]), Path(sys.argv[9])
sys.path.insert(0, str(acts)); from shared_actions import actions  # noqa: E402
rows = [json.loads(x) for x in table.read_text().splitlines()]; idx = [json.loads(x) for x in index.read_text().splitlines()]; assert [r['window_id'] for r in rows] == [x['window_id'] for x in idx]; out.mkdir()
DT = np.dtype([('n', '<u4'), ('top', 'u1'), ('xy', '<f8', (6, 30, 2)), ('s', '<f8', (6,))]); assert DT.itemsize == 2933
files = {}; names = sorted(p.name.split('_')[1] for p in (J / 'done').glob(f'{seed}_s*'))
for n in names:
    run = Path((J / f'done/{seed}_{n}').read_text().split()[1]); db = sqlite3.connect(f'file:{(run / "main_0.sqlite").as_posix()}?mode=ro', uri=True); m = {k: json.loads(v) for k, v in db.execute('SELECT key, value FROM metadata')}; assert (m['model'], m['seed'], m['product'], m['amplitude']) == ('densetnt', seed, 'main', 0.0)
    for w in (shards / f'{n}.txt').read_text().split(): assert w not in files; files[w] = db
assert set(files) == {r['window_id'] for r in rows}, 'shards done do not cover the table'


def compare(a, b):  # a, b: (top, xy, s); per row: largest difference, largest score difference, same first choice, first-choice path mean distance, bitwise
    d = np.abs(a[1] - b[1]).reshape(len(a[0]), -1).max(1); e = np.abs(a[2] - b[2]).max(1); k = np.arange(len(d)); p = np.hypot(*np.moveaxis(a[1][k, a[0]] - b[1][k, b[0]], -1, 0)).mean(1)
    return d, e, a[0] == b[0], p, (a[1] == b[1]).reshape(len(d), -1).all(1) & (a[2] == b[2]).all(1) & (a[0] == b[0])


T = {t: dict(d=[], e=[], same=[], p=[], bit=[], w=[]) for t in ('S0', 'D', 'R', 'O')}; h = hashlib.sha256(); seq = 0; bad = []; over = []; neg = None
with bin_.open('rb') as f:
    for wi, (r, ix) in enumerate(zip(rows, idx)):
        w = r['window_id']; keys = [x[0] for x in actions(r)]; raw = f.read(2933 * len(keys)); h.update(raw)
        if len(raw) != 2933 * len(keys) or ix['rows'] != len(keys) or ix['start'] != seq or hashlib.sha256(raw).hexdigest() != ix['bytes_sha256']: bad.append([w, 'bytes or index']); break
        B = np.frombuffer(raw, DT); assert (B['n'] == np.arange(seq, seq + len(keys))).all(); seq += len(keys); got = {k: (t, x, s) for k, t, x, s in files[w].execute('SELECT key, top_index, xy30, scores FROM rows WHERE window_id=?', (w,))}
        if set(got) != set(keys) or len(got) != len(keys): bad.append([w, 'keys', len(got), len(keys)]); continue
        A = (np.array([got[k][0] for k in keys]), np.frombuffer(b''.join(got[k][1] for k in keys), '<f8').reshape(-1, 6, 30, 2), np.frombuffer(b''.join(got[k][2] for k in keys), '<f8').reshape(-1, 6)); b = (B['top'].astype(int), B['xy'], B['s']); d, e, same, p, bit = compare(A, b)
        ty = np.array([k.split(':')[0] for k in keys])
        for t in T:
            q = ty == t; v = T[t]; v['d'].append(d[q]); v['e'].append(e[q]); v['same'].append(same[q]); v['p'].append(p[q]); v['bit'].append(bit[q]); v['w'].append(np.full(q.sum(), wi))
        for i in np.flatnonzero((d > 1e-3) | ~same): over.append(f'{w},{keys[i]},{d[i]:.6g},{e[i]:.6g},{A[0][i]},{b[0][i]},{p[i]:.6g}')
        if neg is None and len(keys) > 1:  # controls on copies; a shifted pairing must show as well
            same_ = (b[0].copy(), b[1].copy(), b[2].copy()); x = b[1].copy(); x[0, 3, 12, 1] += 2e-3; t = b[0].copy(); t[0] = (t[0] + 1) % 6; y = bytearray(raw); y[5] ^= 1; roll = tuple(np.roll(z, 1, 0) for z in b); i0 = np.arange(len(keys)); path = b[1].copy(); path[0, b[0][0], :, 0] += 0.5
            neg = dict(equal_copy_is_equal=compare(same_, b)[4].all() and not compare(same_, b)[0].any(), moved_2e3=(compare((b[0], x, b[2]), b)[0] > 1e-3).sum() == 1, other_first_choice=(~compare((t, b[1], b[2]), b)[2]).sum() == 1, byte_changed=hashlib.sha256(bytes(y)).hexdigest() != ix['bytes_sha256'],
                       rows_shifted=not compare(roll, b)[4].all(), key_missing=set(keys[1:]) != set(got), path_moved_half_a_metre=abs(compare((b[0], path, b[2]), b)[3][0] - 0.5) < 1e-9)
    if not bad and f.read(1): bad.append('the file is longer than the table')
if h.hexdigest() != want_sha: bad.append('digest of the .bin ' + h.hexdigest())
res = dict(seed=seed, rows=seq, bin_sha256=h.hexdigest(), shards=names, bad=bad, types={}, negatives={k: 'fails as required' if v else 'DID NOT FAIL' for k, v in (neg or {}).items()}); Q = ('0.5', '0.9', '0.99', '0.999', '0.9999', '1')
for t in ('S0', 'D', 'R', 'O', 'all'):
    v = {k: np.concatenate([x for u in (T if t == 'all' else [t]) for x in T[u][k]]) for k in ('d', 'e', 'same', 'p', 'bit', 'w')}; n = len(v['d']); q = v['d'] > 1e-3
    res['types'][t] = dict(rows=n, windows=len(set(v['w'].tolist())), bitwise_equal=int(v['bit'].sum()), over_1e3_rows=int(q.sum()), over_1e3_windows=len(set(v['w'][q].tolist())), other_first_choice_rows=int((~v['same']).sum()), max_m=float(v['d'].max()) if n else None, max_score=float(v['e'].max()) if n else None,
                           first_choice_mean30_quantiles_m={a: float(np.quantile(v['p'], float(a))) for a in Q} if n else {}, first_choice_mean30_over={a: int((v['p'] > float(a)).sum()) for a in ('1e-3', '1e-2', '1e-1', '1')}) if n else dict(rows=0)
(out / 'over.csv').open('x').write('window,action,max_m,max_score,top_118,top_133,first_choice_mean30_m\n' + ''.join(x + '\n' for x in over))
code = 2 if bad else 4 if not neg or 'DID NOT FAIL' in res['negatives'].values() else 0; res.update(over_rows=len(over), over_csv_sha256=hashlib.sha256((out / 'over.csv').read_bytes()).hexdigest(), exit=code, script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
(out / 'result.json').open('x').write(json.dumps(res, indent=1)); print('COMPARE_MAIN_133', json.dumps(res), flush=True); sys.exit(code)

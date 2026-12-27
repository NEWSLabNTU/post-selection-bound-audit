"""CL1180: checks one shard of a zero-amplitude arm written by entry r5 with --keep-tail (NDPNet on 243). CPU, read-only on every input, no labels.
Usage: python -B check_zero.py <config.json> <seed> <windows file> <run folder> <out.json, new> <out.npz, new>
  KEYS      each listed window holds exactly the keys enumerated here from the window table (N1: slot x outside object; N2: S0, D, R, without O), in table rows and in table tail; no other window; timing.jsonl lists the windows in order
  IDENTITY  model, seed, weight, entry, window table, product, amplitude 0, real predictor; the reference is of the same seed and weight
  VALUES    60 frames x 6 x 2 and 6 scores, all finite, top_index the first largest score
  GATE R    a reading, never a stop: each row against the formal ledger of 243 (N1: its S0 row of the window; N2: its row of the same action): largest difference over all 60 frames and over the first 30,
            largest score difference, first choice the same. Limit 1e-3 m and the same first choice; rows over 1e-4 m are counted as well. One line per row goes to the npz.
Exit 0; 2 keys or identity; 4 a negative control did not fail; 5 values."""
import hashlib, json, sqlite3, sys
from pathlib import Path
import numpy as np

cfg, seed, wins, run, out, npz = json.loads(Path(sys.argv[1]).read_text()), int(sys.argv[2]), Path(sys.argv[3]).read_text().split(), Path(sys.argv[4]), Path(sys.argv[5]), Path(sys.argv[6])
product, weight = cfg['product'], cfg['seeds'][str(seed)]['weight_sha256']; raw = (Path(cfg['inputs']) / 'windows.jsonl').read_bytes(); table = {r['window_id']: r for r in map(json.loads, raw.decode().splitlines())}
ro = lambda p: sqlite3.connect(f'file:{Path(p).as_posix()}?mode=ro', uri=True)
meta = lambda db: {k: json.loads(v) for k, v in db.execute('SELECT key, value FROM metadata')}


def keys(r):
    n, L = len(r['roster']) - 1, len(r['outside'])
    if product == 'N1': return {f'N1:{o}:{q}' for o in range(1, n + 1) for q in range(L)}
    return {'S0'} | {f'D:{i}' for i in range(1, n + 1)} | {f'R:{i}:{j}' for i in range(1, n + 1) for j in range(L)}


def values_ok(top, xy, sc):
    return bool(np.isfinite(xy).all() and np.isfinite(sc).all() and (sc.argmax(1) == top).all())


def gate(top, xy, sc, rt, rx, rs):  # per row: largest difference over 60 frames, over the first 30, of the scores; first choice the same
    d = np.abs(xy - rx); return d.reshape(len(d), -1).max(1), d[:, :, :30].reshape(len(d), -1).max(1), np.abs(sc - rs).max(1), top == rt


def identity(m, seed, weight):
    want = dict(model=cfg['model'], seed=seed, checkpoint_sha256=weight, n0_sha256=cfg['entry_sha256'], action_table_sha256=hashlib.sha256(raw).hexdigest(), product=product, amplitude=0.0, predictor='model')
    return [f'{k} {m.get(k)!r}' for k, v in want.items() if m.get(k) != v]


db = ro(run / f'{product}_0.sqlite'); m = meta(db)
res = dict(seed=seed, product=product, run=str(run), windows=len(wins), rows=0, bitwise_equal=0, keys_failed=[], identity_failed=identity(m, seed, weight), values_failed=[], gate=dict(over_1e3_rows=0, over_1e4_rows=0, over_1e3_rows_first30=0, top_differs_rows=0, failing_windows=0, max_m=0.0, max_m_first30=0.0, max_score=0.0), windows_over_1e4_or_top=[], negatives={})
if product == 'N1':
    s = cfg['seeds'][str(seed)]; z = np.load(s['s0_file']); ref = {w: i for i, w in enumerate(z['windows'].tolist())}; RT, RX, RS = z['top'], z['xy'], z['scores']; ds = json.loads(Path(s['s0_file']).with_suffix('.json').read_text())
    if hashlib.sha256(Path(s['s0_file']).read_bytes()).hexdigest() != ds['npz_sha256'] or (ds['seed'], ds['weight'], len(ref)) != (seed, weight, 5858): res['identity_failed'].append('the formal S0 file is not the extracted one of this seed')
else:
    f = ro(Path(cfg['seeds'][str(seed)]['formal']) / 'predictions.sqlite'); mf = meta(f)
    if (mf['model'], mf['seed'], mf['checkpoint_sha256']) != (cfg['model'], seed, weight): res['identity_failed'].append('the formal ledger is of another model, seed or weight')
if [t['window_id'] for t in map(json.loads, (run / 'timing.jsonl').read_text().splitlines()) if t['arm'] == 'window_setup'] != wins: res['keys_failed'].append('windows done are not the list')
for t in ('rows', 'tail'):
    if {w for (w,) in db.execute(f'SELECT DISTINCT window_id FROM {t}')} - set(wins): res['keys_failed'].append(f'{t} of windows outside the list')
h = hashlib.sha256(); W, K, D60, D30, DS, T = [], [], [], [], [], []; neg = None
for w in wins:
    a = db.execute('SELECT key, top_index, xy30, scores FROM rows WHERE window_id=? ORDER BY key', (w,)).fetchall(); b = dict(db.execute('SELECT key, xy FROM tail WHERE window_id=?', (w,))); want = keys(table[w])
    if {x[0] for x in a} != want or set(b) != want: res['keys_failed'].append([w, len(a), len(b), len(want)]); continue
    if not a: continue
    if any(len(x[2]) != 2880 or len(x[3]) != 48 or len(b[x[0]]) != 2880 for x in a): res['values_failed'].append([w, 'length']); continue
    for k, t, x, s in a: h.update(f'{w}|{k}|{t}|'.encode()); h.update(x); h.update(b[k]); h.update(s)
    k = [x[0] for x in a]; top = np.array([x[1] for x in a]); sc = np.stack([np.frombuffer(x[3], '<f8') for x in a]); xy = np.concatenate([np.stack([np.frombuffer(x[2], '<f8').reshape(6, 30, 2) for x in a]), np.stack([np.frombuffer(b[q], '<f8').reshape(6, 30, 2) for q in k])], axis=2)
    if not values_ok(top, xy, sc): res['values_failed'].append([w, 'not finite or first choice']); continue
    if product == 'N1': i = ref[w]; rt, rx, rs = RT[i:i + 1], RX[i:i + 1], RS[i:i + 1]
    else:
        fr = {q[0]: q[1:] for q in f.execute('SELECT action, top_index, xy60, scores FROM predictions WHERE window_id=?', (w,)) if not q[0].startswith('O:')}
        if set(fr) != want: res['keys_failed'].append([w, 'formal ledger', len(fr)]); continue
        rt = np.array([fr[q][0] for q in k]); rx = np.stack([np.frombuffer(fr[q][1], '<f8').reshape(6, 60, 2) for q in k]); rs = np.stack([np.frombuffer(fr[q][2], '<f8') for q in k])
    d60, d30, ds_, same = gate(top, xy, sc, rt, rx, rs); g = res['gate']; res['rows'] += len(k); res['bitwise_equal'] += int(((d60 == 0) & (ds_ == 0) & same).sum())
    g['over_1e3_rows'] += int((d60 > 1e-3).sum()); g['over_1e4_rows'] += int((d60 > 1e-4).sum()); g['over_1e3_rows_first30'] += int((d30 > 1e-3).sum()); g['top_differs_rows'] += int((~same).sum()); g['failing_windows'] += int(((d60 > 1e-3) | ~same).any())
    g['max_m'] = max(g['max_m'], float(d60.max())); g['max_m_first30'] = max(g['max_m_first30'], float(d30.max())); g['max_score'] = max(g['max_score'], float(ds_.max()))
    if (d60 > 1e-4).any() or not same.all(): res['windows_over_1e4_or_top'].append([w, len(k), float(d60.max()), float(d30.max()), int((~same).sum())])
    W += [w] * len(k); K += k; D60.append(d60); D30.append(d30); DS.append(ds_); T.append(same)
    if neg is None:
        far = np.broadcast_to(rx, xy.shape).copy(); near = far.copy(); far[0, 0, 44, 0] += 2e-3; flip = np.broadcast_to(rt, top.shape).copy(); flip[0] = (flip[0] + 1) % 6; nan = xy.copy(); nan[0, 0, 50, 1] = np.nan
        neg = dict(row_missing=set(k[1:]) != want, frame_45_moved_2e3=int((gate(top, far, sc, rt, rx, rs)[0] > 1e-3).sum()) == 1 and not (gate(top, near, sc, rt, rx, rs)[0] > 1e-3).any() and not (gate(top, far, sc, rt, rx, rs)[1] > 1e-3).any(),
                   other_first_choice=int((~gate(flip, xy, sc, rt, rx, rs)[3]).sum()) == 1, not_finite=not values_ok(top, nan, sc), other_seed=any(x.startswith('seed') for x in identity(m, seed + 1, weight)), other_weight=any(x.startswith('checkpoint') for x in identity(m, seed, '0' * 64)), amplitude=any(x.startswith('amplitude') for x in identity(dict(m, amplitude=0.1), seed, weight)))
expected = sum(len(keys(table[w])) for w in wins)
if res['rows'] != expected and not res['values_failed']: res['keys_failed'].append(f'rows {res["rows"]} expected {expected}')
res['negatives'] = {k: 'fails as required' if v else 'DID NOT FAIL' for k, v in (neg or {}).items()}
code = 2 if res['keys_failed'] or res['identity_failed'] else 5 if res['values_failed'] else 4 if (expected and not neg) or 'DID NOT FAIL' in res['negatives'].values() else 0
with npz.open('xb') as g: np.savez_compressed(g, window=np.array(W), key=np.array(K), max_m=np.concatenate(D60 or [np.empty(0)]), max_m_first30=np.concatenate(D30 or [np.empty(0)]), max_score=np.concatenate(DS or [np.empty(0)]), same_first_choice=np.concatenate(T or [np.empty(0, bool)]))
fh = hashlib.sha256()
with (run / f'{product}_0.sqlite').open('rb') as g:
    for x in iter(lambda: g.read(8 << 20), b''): fh.update(x)
res.update(expected_rows=expected, rows_sha256=h.hexdigest(), file_sha256=fh.hexdigest(), file_bytes=(run / f'{product}_0.sqlite').stat().st_size, npz_sha256=hashlib.sha256(npz.read_bytes()).hexdigest(), exit=code, script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
with out.open('x') as g: g.write(json.dumps(res, indent=1))
print('CHECK_ZERO', json.dumps({k: (v if k not in ('keys_failed', 'windows_over_1e4_or_top') else len(v)) for k, v in res.items()}), flush=True); sys.exit(code)

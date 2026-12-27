"""CL1187 section 3, host 118: checks one shard of the NDPNet zero-amplitude arm N1 (entry r5, --keep-tail) while its database is still in memory. CPU, no labels. The checks are those of cl1180_n1zero243/code/check_zero.py (243), with the database handed over as a connection and a second reading.
  KEYS      each listed window holds exactly the keys N1:<outside object>:<slot> of the window table, in table rows and in table tail; no other window; the windows were done in the order of the list
  IDENTITY  model, seed, weight, entry, window table, product, amplitude 0, real predictor; both references are of the same seed and weight
  VALUES    60 frames x 6 x 2 and 6 scores, all finite, top_index the first largest score
  GATE R    a reading, never a stop: each row against the S0 row of its window in the formal ledger written on 243, over all 60 frames and over the first 30 (the registered criterion reads frames 1-30: 1e-3 m and the same first choice)
  OWN       a second reading over the first 30 frames: the same row against the S0 row that 118 itself computed (CL1147 A, first pass), so that the effect of the host can be told apart
check(con, seed, wins, done, table, raw_sha, weight, entry_sha, formal, own) -> (result, arrays); result['exit']: 0; 2 keys or identity; 4 a negative control did not fail; 5 values."""
import hashlib, json, sqlite3
import numpy as np

meta = lambda db: {k: json.loads(v) for k, v in db.execute('SELECT key, value FROM metadata')}
keys = lambda r: {f'N1:{o}:{q}' for o in range(1, len(r['roster'])) for q in range(len(r['outside']))}
values_ok = lambda top, xy, sc: bool(np.isfinite(xy).all() and np.isfinite(sc).all() and (sc.argmax(1) == top).all())


def gate(top, xy, sc, rt, rx, rs):  # per row: largest difference over all frames given, over the first 30, of the scores; first choice the same
    d = np.abs(xy - rx); return d.reshape(len(d), -1).max(1), d[:, :, :30].reshape(len(d), -1).max(1), np.abs(sc - rs).max(1), top == rt


def identity(m, seed, weight, entry, raw):
    want = dict(model='ndpnet', seed=seed, checkpoint_sha256=weight, n0_sha256=entry, action_table_sha256=raw, product='N1', amplitude=0.0, predictor='model'); return [f'{k} {m.get(k)!r}' for k, v in want.items() if m.get(k) != v]


def load_formal(path, seed, weight):  # {window: (top, xy 60 frames, scores)} and what is wrong with it
    z = np.load(path); d = json.loads(path.with_suffix('.json').read_text()); ok = hashlib.sha256(path.read_bytes()).hexdigest() == d['npz_sha256'] and (d['seed'], d['weight'], len(z['windows'])) == (seed, weight, 5858); T, X, S = z['top'], z['xy'], z['scores']
    return {w: (T[i:i + 1], X[i:i + 1], S[i:i + 1]) for i, w in enumerate(z['windows'].tolist())}, [] if ok else ['the formal S0 file is not the one of this seed and weight']


def load_own(path, seed, weight, raw):
    db = sqlite3.connect(f'file:{path}?mode=ro', uri=True); m = meta(db); f = lambda b, *s: np.frombuffer(b, '<f8').reshape(1, *s); r = {w: (np.array([t]), f(x, 6, 30, 2), f(s, 6)) for w, t, x, s in db.execute("SELECT window_id, top_index, xy30, scores FROM rows WHERE key='S0'")}
    ok = (m['model'], m['seed'], m['checkpoint_sha256'], m['action_table_sha256'], m['product'], m['amplitude'], m['predictor'], len(r)) == ('ndpnet', seed, weight, raw, 'S0', 0.0, 'model', 5858); return r, [] if ok else ["118's own S0 rows are not those of this seed and weight"]


def check(db, seed, wins, done, table, raw, weight, entry, formal, own):
    (F, bad1), (O, bad2) = formal, own; m = meta(db); zero = lambda: dict(over_1e3_rows=0, over_1e4_rows=0, over_1e3_rows_first30=0, top_differs_rows=0, failing_windows=0, max_m=0.0, max_m_first30=0.0, max_score=0.0)
    res = dict(seed=seed, product='N1', windows=len(wins), rows=0, bitwise_equal=0, keys_failed=[], identity_failed=identity(m, seed, weight, entry, raw) + bad1 + bad2, values_failed=[], gate=zero(), own=dict(rows=0, bitwise_equal=0, over_1e3_rows=0, over_1e4_rows=0, over_1e5_rows=0, top_differs_rows=0, max_m=0.0, max_score=0.0), windows_over_1e4_or_top=[], negatives={}); g, p = res['gate'], res['own']
    if done != wins: res['keys_failed'].append('windows done are not the list')
    for t in ('rows', 'tail'):
        if {w for (w,) in db.execute(f'SELECT DISTINCT window_id FROM {t}')} - set(wins): res['keys_failed'].append(f'{t} of windows outside the list')
    h = hashlib.sha256(); A = dict(window=[], key=[], max_m=[], max_m_first30=[], max_score=[], same_first_choice=[], own_max_m=[]); neg = None
    for w in wins:
        a = db.execute('SELECT key, top_index, xy30, scores FROM rows WHERE window_id=? ORDER BY key', (w,)).fetchall(); b = dict(db.execute('SELECT key, xy FROM tail WHERE window_id=?', (w,))); want = keys(table[w])
        if {x[0] for x in a} != want or set(b) != want: res['keys_failed'].append([w, len(a), len(b), len(want)]); continue
        if not a: continue
        if any(len(x[2]) != 2880 or len(x[3]) != 48 or len(b[x[0]]) != 2880 for x in a): res['values_failed'].append([w, 'length']); continue
        for k, t, x, s in a: h.update(f'{w}|{k}|{t}|'.encode()); h.update(x); h.update(b[k]); h.update(s)
        k = [x[0] for x in a]; top = np.array([x[1] for x in a]); sc = np.stack([np.frombuffer(x[3], '<f8') for x in a]); xy = np.concatenate([np.stack([np.frombuffer(x[2], '<f8').reshape(6, 30, 2) for x in a]), np.stack([np.frombuffer(b[q], '<f8').reshape(6, 30, 2) for q in k])], axis=2)
        if not values_ok(top, xy, sc): res['values_failed'].append([w, 'not finite or first choice']); continue
        d60, d30, ds, same = gate(top, xy, sc, *F[w]); res['rows'] += len(k); res['bitwise_equal'] += int(((d60 == 0) & (ds == 0) & same).sum())
        g['over_1e3_rows'] += int((d60 > 1e-3).sum()); g['over_1e4_rows'] += int((d60 > 1e-4).sum()); g['over_1e3_rows_first30'] += int((d30 > 1e-3).sum()); g['top_differs_rows'] += int((~same).sum()); g['failing_windows'] += int(((d60 > 1e-3) | ~same).any()); g['max_m'] = max(g['max_m'], float(d60.max())); g['max_m_first30'] = max(g['max_m_first30'], float(d30.max())); g['max_score'] = max(g['max_score'], float(ds.max()))
        o30, _, os_, osame = gate(top, xy[:, :, :30], sc, *O[w]); p['rows'] += len(k); p['bitwise_equal'] += int(((o30 == 0) & (os_ == 0) & osame).sum()); p['top_differs_rows'] += int((~osame).sum()); p['max_m'] = max(p['max_m'], float(o30.max())); p['max_score'] = max(p['max_score'], float(os_.max()))
        for n, v in (('over_1e3_rows', 1e-3), ('over_1e4_rows', 1e-4), ('over_1e5_rows', 1e-5)): p[n] += int((o30 > v).sum())
        if (d60 > 1e-4).any() or not same.all(): res['windows_over_1e4_or_top'].append([w, len(k), float(d60.max()), float(d30.max()), int((~same).sum())])
        for n, v in zip(A, ([w] * len(k), k, d60, d30, ds, same, o30)): A[n].append(np.asarray(v))
        if neg is None:
            rt, rx, rs = F[w]; far = np.broadcast_to(rx, xy.shape).copy(); near = far.copy(); far[0, 0, 44, 0] += 2e-3; flip = np.broadcast_to(rt, top.shape).copy(); flip[0] = (flip[0] + 1) % 6; nan = xy.copy(); nan[0, 0, 50, 1] = np.nan; oth = np.broadcast_to(O[w][1], xy[:, :, :30].shape).copy(); oth[0, 0, 12, 1] += 2e-3; ident = lambda **c: identity(m | {k: v for k, v in c.items() if k in m}, c.get('s', seed), c.get('w', weight), c.get('e', entry), raw)
            neg = dict(row_missing=set(k[1:]) != want, frame_45_moved_2e3=int((gate(top, far, sc, rt, rx, rs)[0] > 1e-3).sum()) == 1 and not (gate(top, near, sc, rt, rx, rs)[0] > 1e-3).any() and not (gate(top, far, sc, rt, rx, rs)[1] > 1e-3).any(), other_first_choice=int((~gate(flip, xy, sc, rt, rx, rs)[3]).sum()) == 1, not_finite=not values_ok(top, nan, sc), own_frame_13_moved_2e3=int((gate(top, oth, sc, *O[w])[0] > 1e-3).sum()) == 1,
                       other_seed=any(x.startswith('seed') for x in ident(s=seed + 1)), other_weight=any(x.startswith('checkpoint') for x in ident(w='0' * 64)), other_entry=any(x.startswith('n0_sha256') for x in ident(e='0' * 64)), amplitude=any(x.startswith('amplitude') for x in ident(amplitude=0.1)))
    expected = sum(len(keys(table[w])) for w in wins)
    if res['rows'] != expected and not res['values_failed']: res['keys_failed'].append(f'rows {res["rows"]} expected {expected}')
    res['negatives'] = {k: 'fails as required' if v else 'DID NOT FAIL' for k, v in (neg or {}).items()}
    res.update(expected_rows=expected, rows_sha256=h.hexdigest(), exit=2 if res['keys_failed'] or res['identity_failed'] else 5 if res['values_failed'] else 4 if (expected and not neg) or 'DID NOT FAIL' in res['negatives'].values() else 0)
    return res, {k: np.concatenate(v) if v else np.empty(0) for k, v in A.items()}

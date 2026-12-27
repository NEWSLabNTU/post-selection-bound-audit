"""Check K of the N0 entry (noise addendum 01 item 1): key round trip of a run of n0_ledger.py --predictor marker.

r2 supersedes n0_marker_readback.py: key lists of entry r4 (N2 without O; new arm S0 with the key S0); nothing else changed.
Usage: python -B n0_marker_readback_r2.py --run OUT --inputs NATIVE --windows FILE --out FILE.json
For every arm database in OUT: the stored (window_id, key) set equals a key list enumerated here from the window table
(written from the registered definitions, without the entry's code); every row holds the marker output of its own
(window_id, key); timing.jsonl and receipt.json agree with the rows. Negative control: two rows' xy30 swapped in
memory must fail, and a key list missing one key must fail.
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

rows = {json.loads(x)['window_id']: json.loads(x) for x in (args.inputs / 'windows.jsonl').read_text().splitlines()}
wanted = [w.strip() for w in args.windows.read_text().splitlines() if w.strip()]


def keys_for(row, product):
    n, L = len(row['roster']) - 1, len(row['outside'])
    if product == 'S0':
        return ['S0']
    if product in ('main', 'N2'):
        return (['S0'] + [f'D:{i}' for i in range(1, n + 1)] + [f'R:{i}:{j}' for i in range(1, n + 1) for j in range(L)]
                + [f'O:{i}' for i in range(1, n + 1) if product == 'main'])
    if product == 'N1':
        return [f'N1:{o}:{q}' for o in range(1, n + 1) for q in range(L)]
    if product == 'N1b':
        return [f'N1b:{q}' for q in range(n * L)]
    raise ValueError(product)


def marker(window_id, key):
    m = int(hashlib.sha256((window_id + '|' + key).encode('utf-8')).hexdigest()[:8], 16)
    xy = np.empty((6, 30, 2))
    for mode in range(6):
        for t in range(30):
            xy[mode, t, 0] = m + mode * 0.25 + t / 1024
            xy[mode, t, 1] = m + mode * 0.25 + t / 1024 + 0.5
    scores = np.array([(i + m) % 6 for i in range(6)], dtype=np.float64)
    return xy, scores, (5 - m) % 6


def check(stored, expected_keys):
    """stored: {(window_id, key): (top, xy30 bytes, scores bytes)}; returns list of failures."""
    bad = []
    if set(stored) != expected_keys:
        bad.append(('keyset', len(set(stored) - expected_keys), len(expected_keys - set(stored))))
    for (w, k), (top, xyb, sb) in stored.items():
        xy, sc, t = marker(w, k)
        if np.frombuffer(xyb, '<f8').reshape(6, 30, 2).tobytes() != xy.astype('<f8').tobytes():
            bad.append(('xy30', w, k))
        if np.frombuffer(sb, '<f8').tobytes() != sc.astype('<f8').tobytes() or top != t:
            bad.append(('scores/top', w, k))
    return bad


result = dict(run=str(args.run), windows=wanted, arms={}, negatives={}, failures=[])
timing = [json.loads(x) for x in (args.run / 'timing.jsonl').read_text().splitlines()]
receipt = json.loads((args.run / 'receipt.json').read_text())
for db_path in sorted(args.run.glob('*.sqlite')):
    arm = db_path.stem
    product = arm.split('_')[0]
    db = sqlite3.connect(f'file:{db_path}?mode=ro', uri=True)
    meta = {k: json.loads(v) for k, v in db.execute('SELECT key, value FROM metadata')}
    stored = {(w, k): (top, xy, sc) for w, k, top, xy, sc in db.execute('SELECT window_id, key, top_index, xy30, scores FROM rows')}
    db.close()
    expected = {(w, k) for w in wanted for k in keys_for(rows[w], product)}
    bad = check(stored, expected)
    per_window = {}
    for t in timing:
        if t['arm'] == arm:
            per_window[t['window_id']] = per_window.get(t['window_id'], 0) + t['forwards']
    if per_window != {w: len(keys_for(rows[w], product)) for w in wanted}:
        bad.append(('timing-forwards', arm))
    if receipt['arms'][arm]['rows'] != len(expected):
        bad.append(('receipt-rows', arm))
    if meta['predictor'] != 'marker' or meta['xy_shape'] != [6, 30, 2] or meta['product'] != product:
        bad.append(('metadata', arm))
    result['arms'][arm] = dict(rows=len(stored), expected=len(expected), failures=len(bad))
    result['failures'] += [list(map(str, b)) for b in bad[:20]]
    if 'swap' not in result['negatives'] and len(stored) >= 2:
        (a, va), (b, vb) = list(stored.items())[:2]
        swapped = dict(stored); swapped[a] = (va[0], vb[1], va[2]); swapped[b] = (vb[0], va[1], vb[2])
        result['negatives']['swap'] = 'fails as required' if check(swapped, expected) else 'DID NOT FAIL'
        result['negatives']['missing_key'] = 'fails as required' if check(stored, expected - {a}) else 'DID NOT FAIL'
ok = (not result['failures'] and result['arms'] and set(result['negatives']) == {'swap', 'missing_key'}
      and all(v == 'fails as required' for v in result['negatives'].values()))
result['result'] = 'PASS' if ok else 'FAIL'
args.out.write_text(json.dumps(result, indent=1))
print('N0_K', result['result'], json.dumps(result['arms']), json.dumps(result['negatives']), flush=True)

"""On 118, before the one real pass: compare_main_133.py on real rows of the 118 main ledger. A small .bin and index are written from the rows of 40 windows of seed 06 shard s00, with one value moved by 2e-3 m and one first choice changed; the 133 file is not opened, only its index (names, counts) is looked at.
Usage: python -B real_rows_test.py <folder of compare_main_133.py> <main job folder> <shards folder> <windows.jsonl> <entry folder> <relay index .jsonl> <work folder, new>"""
import hashlib, json, sqlite3, subprocess, sys, time
from pathlib import Path
import numpy as np
C, J, S, N, E, R, W = (Path(x) for x in sys.argv[1:8]); W.mkdir(); (W / 'job/done').mkdir(parents=True); (W / 'shards').mkdir(); sys.path.insert(0, str(E)); from shared_actions import actions  # noqa: E402
table = {r['window_id']: r for r in map(json.loads, N.read_text().splitlines())}; idx = [json.loads(x) for x in R.read_text().splitlines()]
print('REAL_INDEX', 'same windows and order', [x['window_id'] for x in idx] == list(table), 'fields', sorted(idx[0]), 'rows', sum(x['rows'] for x in idx), 'rows as planned', all(x['rows'] == len(list(actions(table[x['window_id']]))) for x in idx), 'starts in line', all(x['start'] == s for x, s in zip(idx, np.cumsum([0] + [x['rows'] for x in idx[:-1]]).tolist())), flush=True)
ws = (S / 's00.txt').read_text().split()[:40]; order = [w for w in table if w in set(ws)]; run = Path((J / 'done/20261006_s00').read_text().split()[1]); db = sqlite3.connect(f'file:{(run / "main_0.sqlite").as_posix()}?mode=ro', uri=True)
(W / 'shards/s00.txt').write_text('\n'.join(ws) + '\n'); (W / 'job/done/20261006_s00').write_text(f'x {run}\n'); (W / 'windows.jsonl').write_text(''.join(json.dumps(table[w]) + '\n' for w in order))
DT = np.dtype([('n', '<u4'), ('top', 'u1'), ('xy', '<f8', (6, 30, 2)), ('s', '<f8', (6,))]); seq = 0; index = []; blob = b''
for i, w in enumerate(order):
    got = {k: (t, x, s) for k, t, x, s in db.execute('SELECT key, top_index, xy30, scores FROM rows WHERE window_id=?', (w,))}; keys = [x[0] for x in actions(table[w])]; a = np.zeros(len(keys), DT); a['n'] = np.arange(seq, seq + len(keys))
    for q, k in enumerate(keys): a['top'][q] = got[k][0]; a['xy'][q] = np.frombuffer(got[k][1], '<f8').reshape(6, 30, 2); a['s'][q] = np.frombuffer(got[k][2], '<f8')
    if i == 3: a['xy'][1, 2, 7, 0] += 2e-3
    if i == 5: a['top'][2] = (a['top'][2] + 1) % 6
    b = a.tobytes(); index.append(dict(window_id=w, rows=len(keys), start=seq, bytes_sha256=hashlib.sha256(b).hexdigest())); seq += len(keys); blob += b
(W / 'small.bin').write_bytes(blob); (W / 'small.jsonl').write_text(''.join(json.dumps(x) + '\n' for x in index)); d = hashlib.sha256(blob).hexdigest()
def go(name, sha):
    t = time.time(); p = subprocess.run([sys.executable, '-B', str(C / 'compare_main_133.py'), '20261006', str(W / 'job'), str(W / 'shards'), str(W / 'windows.jsonl'), str(E), str(W / 'small.bin'), sha, str(W / 'small.jsonl'), str(W / name)], capture_output=True, text=True); return p, time.time() - t
p, t = go('out', d); r = json.loads((W / 'out/result.json').read_text()); a = r['types']['all']; want = dict(rows=seq, bitwise_equal=seq - 2, over_1e3_rows=1, over_1e3_windows=1, other_first_choice_rows=1); got = {k: a[k] for k in want}
print('REAL_ROWS', 'PASS' if p.returncode == 0 and got == want and not r['bad'] and set(r['negatives'].values()) == {'fails as required'} else 'FAIL', 'exit', p.returncode, got, 'wanted', want, 'per type', {k: v['rows'] for k, v in r['types'].items()}, f'seconds {t:.1f} rows per s {seq / t:.0f}', p.stderr[-300:], flush=True); print((W / 'out/over.csv').read_text())
p, t = go('out_wrong_digest', '0' * 64); print('WRONG_DIGEST exit', p.returncode, '(want 2)')

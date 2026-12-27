"""Known-answer test of compare_main_133.py on the PC with made-up values for 24 real window rows (no prediction, no label). Usage: test_compare_main.py <new folder>   exit 0 when every case gives the known answer"""
import hashlib, json, sqlite3, struct, subprocess, sys
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parents[1]; CP = H.parent; T = Path(sys.argv[1]); T.mkdir(parents=True); ENT = CP / 'cl1147_118_abd/ref_s7/entry'; sys.path.insert(0, str(ENT)); from shared_actions import actions  # noqa: E402
src = (CP.parent / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/final_evidence_r4/native/windows.jsonl').read_text().splitlines(); rows = [r for r in map(json.loads, src) if r['actions'] < 400][:24]; rng = np.random.default_rng(7); ok = []
(T / 'windows.jsonl').write_text('\n'.join(json.dumps(r) for r in rows) + '\n'); (T / 'shards').mkdir(); J = T / 'job'; (J / 'done').mkdir(parents=True)
base = {}
for r in rows:
    for a in actions(r): s = rng.normal(size=6); base[r['window_id'], a[0]] = (int(s.argmax()), rng.normal(size=(6, 30, 2)) * 100, s)
for i in range(2):
    part = rows[12 * i:12 * i + 12]; run = J / f'runs/s0{i}'; run.mkdir(parents=True); (T / f'shards/s0{i}.txt').write_text('\n'.join(r['window_id'] for r in part) + '\n'); db = sqlite3.connect(run / 'main_0.sqlite'); db.execute('CREATE TABLE metadata (key TEXT, value TEXT)'); db.execute('CREATE TABLE rows (window_id TEXT,key TEXT,top_index INTEGER,xy30 BLOB,scores BLOB,PRIMARY KEY(window_id,key)) WITHOUT ROWID')
    db.executemany('INSERT INTO metadata VALUES (?,?)', [(k, json.dumps(v)) for k, v in dict(model='densetnt', seed=6, product='main', amplitude=0.0).items()])
    for r in part:
        for a in actions(r): t, x, s = base[r['window_id'], a[0]]; db.execute('INSERT INTO rows VALUES (?,?,?,?,?)', (r['window_id'], a[0], t, x.astype('<f8').tobytes(), s.astype('<f8').tobytes()))
    db.commit(); db.close(); (J / f'done/6_s0{i}').write_text(f'2026 {run.as_posix()}')


def run(name, change=None, drop=None, sha=None):
    f, index, n = [], [], 0
    for r in rows:
        b = b''; k = [a[0] for a in actions(r)]
        for q, a in enumerate(k): t, x, s = base[r['window_id'], a]; t, x, s = (change or (lambda w, a, t, x, s: (t, x, s)))(r['window_id'], a, t, x.copy(), s.copy()); b += struct.pack('<IB', n + q, t) + x.astype('<f8').tobytes() + s.astype('<f8').tobytes()
        index.append(json.dumps(dict(window_id=r['window_id'], start=n, rows=len(k), bytes_sha256=hashlib.sha256(b).hexdigest()))); n += len(k); f.append(b)
    if drop: f[3] = f[3][:-2933]
    raw = b''.join(f); (T / f'{name}.bin').write_bytes(raw); (T / f'{name}.jsonl').write_text('\n'.join(index) + '\n')
    p = subprocess.run([sys.executable, '-B', str(H / 'code/compare_main_133.py'), '6', str(J), str(T / 'shards'), str(T / 'windows.jsonl'), str(ENT), str(T / f'{name}.bin'), sha or hashlib.sha256(raw).hexdigest(), str(T / f'{name}.jsonl'), str(T / f'out_{name}')], capture_output=True, text=True)
    return p.returncode, json.loads((T / f'out_{name}/result.json').read_text()) if (T / f'out_{name}/result.json').exists() else p.stderr[-300:]


def case(name, good, what): ok.append(bool(good)); print('PASS' if good else 'FAIL', name, what)
N = {t: sum(a[0].split(':')[0] == t for r in rows for a in actions(r)) for t in ('S0', 'D', 'R', 'O')}; total = sum(N.values())
rc, r = run('equal'); case('equal files', rc == 0 and r['types']['all']['bitwise_equal'] == r['rows'] == total and all(r['types'][t]['rows'] == N[t] for t in N) and set(r['negatives'].values()) == {'fails as required'}, f'{rc} {N}')
w = rows[5]['window_id']; key = next(a[0] for a in actions(rows[5]) if a[0].startswith('R:')); d1 = next(a[0] for a in actions(rows[9]) if a[0].startswith('D:'))
def ch(win, a, t, x, s):
    if (win, a) == (w, key): x[t, :, 0] += 0.3; x[t, :, 1] += 0.4          # the first-choice path moved by 0.5 m on every frame
    if (win, a) == (rows[9]['window_id'], d1): t = (t + 1) % 6              # another first choice
    if a == 'S0': x[0, 29, 1] += 5e-4                                        # under the limit
    return t, x, s
rc, r = run('changed', ch); a = r['types']; case('one R row moved 0.5 m, one D row another first choice, every S0 row 0.5 mm', rc == 0 and a['R']['over_1e3_rows'] == a['R']['over_1e3_windows'] == 1 and abs(a['R']['first_choice_mean30_quantiles_m']['1'] - 0.5) < 1e-9 and a['R']['first_choice_mean30_over'] == {'1e-3': 1, '1e-2': 1, '1e-1': 1, '1': 0} and a['D']['other_first_choice_rows'] == 1 and a['D']['over_1e3_rows'] == 0 and a['S0']['bitwise_equal'] == 0 and a['S0']['over_1e3_rows'] == 0 and abs(a['S0']['max_m'] - 5e-4) < 1e-9 and a['all']['over_1e3_rows'] == 1 and r['over_rows'] == 2, f"{rc} {a['R']['max_m']} {a['S0']['max_m']}")
rc, r = run('short', drop=True); case('one row missing in the file: 2', rc == 2 and r['bad'], f'{rc} {r["bad"] if isinstance(r, dict) else r}')
rc, r = run('digest', sha='0' * 64); case('another digest of the file: 2', rc == 2, f'{rc}')
(J / 'done/6_s01').rename(J / 'done/x'); rc, r = run('shard'); case('one shard not done: refused', rc not in (0, 4), f'{rc}')
print('cases', len(ok), 'failed', ok.count(False), 'RESULT', 'PASS' if all(ok) else 'FAIL', hashlib.sha256((H / 'code/compare_main_133.py').read_bytes()).hexdigest()); sys.exit(0 if all(ok) else 1)

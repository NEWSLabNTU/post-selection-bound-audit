"""PC test of code/compare_formal.py with made-up rows: equal files, then one window moved by 2e-3 m, another first choice, a missing row, another seed's weight. Usage: test_compare_formal.py <new folder>"""
import json, sqlite3, subprocess, sys
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parents[1]; W = Path(sys.argv[1]); W.mkdir(); exp = json.loads((H / 'code/expected.json').read_text()); rng = np.random.default_rng(1); wins = [f'{i:016x}' for i in range(5858)]
(W / 'windows.jsonl').write_text('\n'.join(json.dumps(dict(window_id=w)) for w in wins)); base = {w: (int(rng.integers(6)), rng.normal(size=(6, 60, 2)) * 100, rng.normal(size=6)) for w in wins}; fails = 0
def formal(d, ck, rows):
    d.mkdir(); db = sqlite3.connect(d / 'predictions.sqlite'); db.execute('CREATE TABLE metadata (key TEXT PRIMARY KEY,value TEXT)'); db.execute('CREATE TABLE predictions (window_id TEXT,action TEXT,top_index INTEGER,xy60 BLOB,scores BLOB,PRIMARY KEY(window_id,action)) WITHOUT ROWID')
    db.executemany('INSERT INTO metadata VALUES (?,?)', [(k, json.dumps(v)) for k, v in dict(model='ndpnet', seed=20261006, checkpoint_sha256=ck, rehearsal=False, action_table_sha256=exp['table_sha256'], adapter_sha256='x').items()])
    db.executemany('INSERT INTO predictions VALUES (?,?,?,?,?)', [(w, a, t, x.tobytes(), s.tobytes()) for w, (t, x, s) in rows.items() for a in ('S0', 'D:1')]); db.commit(); db.close()
def run(d, rows):
    d.mkdir(); db = sqlite3.connect(d / 'S0_0.sqlite'); db.execute('CREATE TABLE metadata (key TEXT PRIMARY KEY,value TEXT)'); db.execute('CREATE TABLE rows (window_id TEXT,key TEXT,top_index INTEGER,xy30 BLOB,scores BLOB)')
    db.executemany('INSERT INTO metadata VALUES (?,?)', [(k, json.dumps(v)) for k, v in dict(model='ndpnet', seed=20261006, checkpoint_sha256=exp['ndpnet']['20261006']['sha256'], action_table_sha256=exp['table_sha256'], n0_sha256=exp['entry_r4'], product='S0').items()])
    db.executemany('INSERT INTO rows VALUES (?,?,?,?,?)', [(w, 'S0', t, x[:, :30].tobytes(), s.tobytes()) for w, (t, x, s) in rows.items()]); db.commit(); db.close()
good = exp['ndpnet']['20261006']['sha256']; formal(W / 'F', good, base); formal(W / 'F07', exp['ndpnet']['20261007']['sha256'], base); run(W / 'same', base)
m = dict(base); t, x, s = m[wins[7]]; y = x.copy(); y[2, 5, 1] += 2e-3 + 1e-9; m[wins[7]] = (t, y, s); t, x, s = m[wins[9]]; m[wins[9]] = ((t + 1) % 6, x, s); late = x.copy(); t, x, s = m[wins[11]]; y = x.copy(); y[0, 45, 0] += 5; m[wins[11]] = (t, y, s); run(W / 'moved', m); less = dict(base); del less[wins[3]]; run(W / 'less', less)
for name, f, r, code, want in (('same', 'F', 'same', 0, (5858, 0, 0, 0)), ('moved_and_flipped_and_a_step_after_30', 'F', 'moved', 0, (5856, 1, 1, 1)), ('row_missing', 'F', 'less', 2, None), ('weight_of_07', 'F07', 'same', 2, None)):
    o = W / f'{name}.json'; p = subprocess.run([sys.executable, '-B', str(H / 'code/compare_formal.py'), '20261006', str(W / f), str(W / r), str(W / 'windows.jsonl'), str(H / 'code/expected.json'), str(o)], capture_output=True, text=True); d = json.loads(o.read_text()); g = d.get('reading'); got = g and (g['bitwise_equal'], g['top_differs_windows'], g['over_1e5_windows'], g['over_1e3_windows']); ok = p.returncode == code and (want is None or got == want); fails += not ok; print('PASS' if ok else 'FAIL', name, 'exit', p.returncode, got, p.stderr[-200:])
print('RESULT', 'PASS' if not fails else 'FAIL'); sys.exit(fails)

"""PC test of export, verifier and the required failures on a made-up ledger of 6 real windows of the table (made-up numbers).
Usage: python -B selftest_pc.py <work folder, new>"""
import hashlib, json, shutil, sqlite3, subprocess, sys
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parents[1]; CP = H.parent; W = Path(sys.argv[1]).resolve(); (W / 'ledger').mkdir(parents=True); (W / 'entry').mkdir(); sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
shutil.copy(CP / 'cl1147_118_abd/ref_s7/entry/shared_actions.py', W / 'entry/shared_actions.py'); sys.path.insert(0, str(W / 'entry')); from shared_actions import actions  # noqa: E402
rows = [json.loads(x) for x in (CP / 'cl1147_118_abd/data/windows.jsonl').read_text().splitlines()]; rows = [r for r in rows if 2 < len(r['roster']) < 8][:6]; (W / 'windows.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in rows))
db = W / 'ledger/predictions.sqlite'; c = sqlite3.connect(db); c.execute('CREATE TABLE metadata (key TEXT PRIMARY KEY,value TEXT)')
c.execute('CREATE TABLE predictions (model TEXT,seed INTEGER,checkpoint_sha256 TEXT,window_id TEXT,sdc_id INTEGER,anchor INTEGER,action TEXT,consumed_ids TEXT,outgoing INTEGER,incoming INTEGER,top_index INTEGER,xy60 BLOB,scores BLOB,PRIMARY KEY(window_id,action)) WITHOUT ROWID')
g = np.random.default_rng(7); n = 0
for r in rows:
    for k, ids, o, i in actions(r):
        s = np.log(g.random(6)); c.execute('INSERT INTO predictions VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)', ('densetnt', 20261006, 'w6', r['window_id'], r['sdc_id'], 20, k, json.dumps(ids), o, i, int(s.argmax()), g.normal(size=(6, 60, 2)).tobytes(), s.tobytes())); n += 1
cfg = dict(rows=n, windows=dict(path=str(W / 'windows.jsonl'), sha256=sha(W / 'windows.jsonl')), actions_code=dict(path=str(W / 'entry/shared_actions.py'), sha256=sha(W / 'entry/shared_actions.py')))
m = dict(model='densetnt', seed=20261006, checkpoint_sha256='w6', action_table_sha256=cfg['windows']['sha256'], action_code_sha256=cfg['actions_code']['sha256']); c.executemany('INSERT INTO metadata VALUES (?,?)', [(k, json.dumps(v)) for k, v in m.items()]); c.commit(); c.close()
(W / 'ledger/receipt.json').write_text(json.dumps(dict(prediction_sha256=sha(db)))); cfg['ledgers'] = {'20261006': dict(path=str(db), bytes=db.stat().st_size, sha256=sha(db), receipt_sha256=sha(W / 'ledger/receipt.json'), checkpoint_sha256='w6', acceptance='none')}
(W / 'config.json').write_text(json.dumps(cfg)); (W / 'out').mkdir(); bad = 0; run = lambda f, *a: subprocess.run([sys.executable, '-B', str(H / 'code' / f), *map(str, a)]).returncode
print('rows', n, 'actions per window', [r['actions'] for r in rows], flush=True)
for title, want, got in (('export', 0, run('export_first30.py', W / 'config.json', 20261006, W / 'out')), ('verify', 0, run('verify_first30.py', W / 'config.json', 20261006, W / 'out', W / 'result.json')),
                         ('export into a folder that holds it already', 3, run('export_first30.py', W / 'config.json', 20261006, W / 'out')), ('required failures', 0, run('must_fail.py', W / 'config.json', 20261006, W / 'out', W / 'mf'))):
    print('SELFTEST', 'PASS' if want == got else 'FAIL', title, got, 'expected', want, flush=True); bad += want != got
print('RESULT', 'PASS' if not bad else 'FAIL'); sys.exit(bool(bad))

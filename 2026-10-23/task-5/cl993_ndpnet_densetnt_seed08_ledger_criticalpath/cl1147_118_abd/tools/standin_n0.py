"""Stand-in for n0_ledger_r4.py in the PC tests: same arguments, same files and tables, made-up numbers, no model.
Environment: SI_NOISE (metres added to pass 2 of NDPNet runs), SI_FAIL (a run name that exits 7), SI_SLEEP seconds per run."""
import argparse, hashlib, json, os, sqlite3, sys, time
from pathlib import Path
import numpy as np
ap = argparse.ArgumentParser()
for a in ('--model', '--seed', '--checkpoint', '--inputs', '--output', '--arms', '--windows', '--device'):
    ap.add_argument(a)
ap.add_argument('--rotate', action='store_true'); a = ap.parse_args(); out = Path(a.output)
if os.environ.get('SI_FAIL') == out.name:
    print('stand-in failure'); sys.exit(7)
out.mkdir(); T = Path(os.environ['SI_TABLE']); exp = json.loads((Path(__file__).parent / 'expected.json').read_text())
rows = [json.loads(x) for x in T.read_text().splitlines()]; T0 = time.time()
if a.windows:
    by = {r['window_id']: r for r in rows}; rows = [by[w] for w in Path(a.windows).read_text().split()]
noise = float(os.environ.get('SI_NOISE', '0')) if out.name.endswith('_p2') and a.model == 'ndpnet' else 0.0
weight = exp['ndpnet'][a.seed]['sha256'] if a.model == 'ndpnet' else 'dense06'
dbs = {}; n_rows = {}
for arm in a.arms.split(','):
    p, _ = arm.split(':'); db = sqlite3.connect(str(out / f'{p}_0.sqlite')); dbs[p] = db; n_rows[p] = 0
    db.execute('CREATE TABLE metadata (key TEXT PRIMARY KEY,value TEXT)'); db.execute('CREATE TABLE rows (window_id TEXT,key TEXT,top_index INTEGER,xy30 BLOB,scores BLOB,PRIMARY KEY(window_id,key)) WITHOUT ROWID')
    m = dict(model=a.model, seed=int(a.seed), checkpoint_sha256=weight, n0_sha256=exp['entry_r4'], action_table_sha256=exp['table_sha256'], product=p, amplitude=0.0, predictor='model')
    db.executemany('INSERT INTO metadata VALUES (?,?)', [(k, json.dumps(v)) for k, v in m.items()])
f = (out / 'timing.jsonl').open('x')
for r in rows:
    n, L = len(r['roster']) - 1, len(r['outside']); g = np.random.default_rng(int(r['window_id'][:8], 16)); xy = g.normal(size=(6, 30, 2)); sc = g.random(6); t0 = time.time()
    main = ['S0'] + [f'D:{i}' for i in range(1, n + 1)] + [f'R:{i}:{j}' for i in range(1, n + 1) for j in range(L)]
    keys = dict(S0=['S0'], main=main + [f'O:{i}' for i in range(1, n + 1)], N2=main, N1=[f'N1:{o}:{q}' for o in range(1, n + 1) for q in range(L)])
    for p, db in dbs.items():
        x = (xy + noise).astype('<f8').tobytes(); db.executemany('INSERT INTO rows VALUES (?,?,?,?,?)', [(r['window_id'], k, int(sc.argmax()), x, sc.tobytes()) for k in keys[p]]); n_rows[p] += len(keys[p])
        f.write(json.dumps(dict(window_id=r['window_id'], arm=f'{p}_0', forwards=len(keys[p]), wall=time.time() - t0)) + '\n')
    f.write(json.dumps(dict(window_id=r['window_id'], arm='window_setup', setup=0.0001, time=time.time() if a.model == 'ndpnet' else T0 + 20 * rows.index(r) + 1)) + '\n')
f.close(); [d.commit() or d.close() for d in dbs.values()]
(out / 'receipt.json').write_text(json.dumps(dict(arms={f'{p}_0': dict(rows=n) for p, n in n_rows.items()}))); time.sleep(float(os.environ.get('SI_SLEEP', '0')))
print('N0_RESULT', json.dumps(n_rows))

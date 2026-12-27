"""CL1180: one seed of a zero-amplitude arm as a whole, from the shard checks. CPU, no labels. Usage: python -B total_zero.py <config.json> <job folder> <seed> <out.json, new>
Every window of the table in one shard and no other; every shard done with check exit 0 on the run folder named in done/; the row counts add up to the expected total; the reading of gate R over all rows. Exit 0; 2 a shard, window or row is missing."""
import hashlib, json, sys
from pathlib import Path
import numpy as np

cfg, J, seed, out = json.loads(Path(sys.argv[1]).read_text()), Path(sys.argv[2]), int(sys.argv[3]), Path(sys.argv[4]); bad = []; names = [s['name'] for s in json.loads((J / 'shards/SHARDS.json').read_text())['shards']]
table = [json.loads(x)['window_id'] for x in (Path(cfg['inputs']) / 'windows.jsonl').read_text().splitlines()]; lists = [(J / f'shards/{n}.txt').read_text().split() for n in names]; flat = [w for x in lists for w in x]
if sorted(flat) != sorted(table): bad.append('the shards are not the table')
rows = 0; digests = []; parts = dict(max_m=[], max_m_first30=[], max_score=[], same_first_choice=[]); failing = set(); win = set()
for n in names:
    d = J / f'done/{cfg["product"]}_{seed}_{n}'
    if not d.exists(): bad.append(f'{n} not done'); continue
    _, tag, cid = d.read_text().split(); r = json.loads((J / f'checks/{cid}.json').read_text()); z = np.load(J / f'checks/{cid}.npz')
    if r['exit'] != 0 or r['seed'] != seed or r['product'] != cfg['product'] or Path(r['run']).name != tag or hashlib.sha256((J / f'checks/{cid}.npz').read_bytes()).hexdigest() != r['npz_sha256'] or len(z['max_m']) != r['rows']: bad.append(f'{n} check'); continue
    rows += r['rows']; digests.append([n, tag, r['rows'], r['rows_sha256'], r['file_sha256'], r['file_bytes']]); win |= set(z['window'].tolist())
    for k in parts: parts[k].append(z[k])
    failing |= set(z['window'][(z['max_m'] > 1e-3) | ~z['same_first_choice']].tolist())
if rows != cfg['expected_rows']: bad.append(f'rows {rows} expected {cfg["expected_rows"]}')
v = {k: np.concatenate(x) if x else np.empty(0) for k, x in parts.items()}; q = lambda a: {p: float(np.quantile(a, float(p))) for p in ('0.5', '0.9', '0.99', '0.999', '0.9999')} if len(a) else {}
res = dict(seed=seed, product=cfg['product'], shards=len(digests), rows=rows, windows_with_rows=len(win), over_1e3_rows=int((v['max_m'] > 1e-3).sum()), over_1e4_rows=int((v['max_m'] > 1e-4).sum()), over_1e3_rows_first30=int((v['max_m_first30'] > 1e-3).sum()), top_differs_rows=int((~v['same_first_choice'].astype(bool)).sum()),
           failing_windows=sorted(failing), max_m=float(v['max_m'].max()) if rows else None, max_m_first30=float(v['max_m_first30'].max()) if rows else None, max_score=float(v['max_score'].max()) if rows else None, quantiles_m=q(v['max_m']), quantiles_m_first30=q(v['max_m_first30']), quantiles_score=q(v['max_score']), shard_digests=digests, bad=bad, exit=2 if bad else 0)
with out.open('x') as f: f.write(json.dumps(res, indent=1))
print('TOTAL_ZERO', json.dumps({k: x for k, x in res.items() if k != 'shard_digests'}), flush=True); sys.exit(res['exit'])

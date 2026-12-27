"""CL1187 section 3: one seed of the NDPNet zero-amplitude arm N1 as a whole, and the second reading of every file on the lab drive. CPU, no labels. Usage: total_ndp.py <job folder> <lists folder> <windows.jsonl> <seed> <out.json, new>
Every window of the table in one shard and no other; the records named by done/ all ended 0; rows add up to the sum over the window table; one weight, one code; each file is read again from the server and has the digest recorded when it was stored; the readings over all rows.
Exit 0 good, 2 totals, 6 a file differs or is missing. Must-fail: one shard left out; another digest for the first file."""
import hashlib, json, sys, time
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent)); from nas_store import file_sha  # noqa: E402
J, L, T, seed, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), int(sys.argv[4]), Path(sys.argv[5]); table = [json.loads(x) for x in T.read_text().splitlines()]; ids = sorted(r['window_id'] for r in table); want = sum((len(r['roster']) - 1) * len(r['outside']) for r in table); N = 48


def bad(recs, names):
    b = []
    if any(r['exit'] or not r['stored'] for r in recs): b.append('a shard did not end 0')
    if sorted(w for k in names for w in (L / f's{k:02d}.txt').read_text().split()) != ids or sum(r['windows'] for r in recs) != len(ids): b.append('windows')
    if any(hashlib.sha256((L / f's{k:02d}.txt').read_bytes()).hexdigest() != r['windows_sha256'] for k, r in zip(names, recs)): b.append('a record is of another list')
    if sum(r['rows'] for r in recs) != want: b.append(f'rows {sum(r["rows"] for r in recs)} expected {want}')
    if {r['seed'] for r in recs} != {seed}: b.append('seed')
    if len({r['spec']['weight'] for r in recs}) != 1 or len({json.dumps(r['code'], sort_keys=True) for r in recs}) != 1: b.append('more than one weight or code')
    return b


recs = [json.loads(Path((J / f'done/{seed}_s{k:02d}').read_text().split()[1]).read_text()) for k in range(N)]; res = dict(seed=seed, product='N1', expected_rows=want, bad=bad(recs, list(range(N))), one_shard_missing='fails as required' if bad(recs[1:], list(range(1, N))) else 'DID NOT FAIL'); differ, t0 = [], time.time()
for i, r in enumerate(recs):
    f = r['stored']
    for k in range(720):
        try: s = file_sha(f['path']); break
        except OSError as e: s = f'{type(e).__name__}'; time.sleep(60 if k else 1)
    if s != f['sha256'] or Path(f['path']).stat().st_size != f['bytes']: differ.append([f['path'], s])
    if i == 0: res['other_digest'] = 'fails as required' if s != hashlib.sha256(b'x').hexdigest() else 'DID NOT FAIL'
z = []
for r in recs:
    p = Path(r['spec']['record']).with_suffix('.npz')
    if hashlib.sha256(p.read_bytes()).hexdigest() != r['npz_sha256']: res['bad'].append(f'{p.name} digest')
    z.append(dict(np.load(p)))
v = {k: np.concatenate([a[k] for a in z]) for k in z[0]}; q = lambda a: {p: float(np.quantile(a, float(p))) for p in ('0.5', '0.9', '0.99', '0.999', '0.9999')}; same = v['same_first_choice'].astype(bool)
res.update(rows=len(v['max_m']), windows_with_rows=len(set(v['window'].tolist())), bitwise_equal=sum(r['bitwise_equal'] for r in recs), over_1e3_rows=int((v['max_m'] > 1e-3).sum()), over_1e4_rows=int((v['max_m'] > 1e-4).sum()), over_1e3_rows_first30=int((v['max_m_first30'] > 1e-3).sum()), top_differs_rows=int((~same).sum()), failing_windows=sorted(set(v['window'][(v['max_m'] > 1e-3) | ~same].tolist())), max_m=float(v['max_m'].max()), max_m_first30=float(v['max_m_first30'].max()), max_score=float(v['max_score'].max()), quantiles_m=q(v['max_m']), quantiles_m_first30=q(v['max_m_first30']),
           own_first30=dict(over_1e3_rows=int((v['own_max_m'] > 1e-3).sum()), over_1e5_rows=int((v['own_max_m'] > 1e-5).sum()), top_differs_rows=sum(r['own']['top_differs_rows'] for r in recs), max_m=float(v['own_max_m'].max()), quantiles_m=q(v['own_max_m'])), files=len(recs), bytes=sum(r['stored']['bytes'] for r in recs), files_that_differ=differ, read_seconds=round(time.time() - t0), shards=[dict(record=r['spec']['record'], rows=r['rows'], rows_sha256=r['rows_sha256'], stored=r['stored']) for r in recs])
if res['rows'] != want: res['bad'].append('rows in the npz files')
res['exit'] = 2 if res['bad'] or 'DID NOT FAIL' in (res['one_shard_missing'], res['other_digest']) else 6 if differ else 0
with out.open('x') as o: o.write(json.dumps(res, indent=1))
print('TOTAL_NDP', json.dumps({k: x for k, x in res.items() if k != 'shards'}), flush=True); sys.exit(res['exit'])

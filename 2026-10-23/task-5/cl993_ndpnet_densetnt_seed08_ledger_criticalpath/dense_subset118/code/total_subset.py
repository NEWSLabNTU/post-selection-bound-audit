"""CL1187 section 2 item 6: totals of one seed of the 0.1 m reading subset, and the second reading of every file on the lab drive. Usage: total_subset.py <job folder> <lists folder> <windows.jsonl> <seed> <out.json, new>
Records of the 96 shards named by done/: all ended 0, windows cover the 5,858 once, rows and landed displacements per arm are the sums over the window table, one baseline, one weight, one entry. Then each of the 384 files is read again from the server and its SHA-256 is the one recorded when it was stored.
Exit 0 good, 2 totals, 6 a file differs or is missing. Must-fail: one shard left out; another digest for the first file."""
import hashlib, json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); from nas_store import file_sha  # noqa: E402
J, L, T, seed, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), int(sys.argv[4]), Path(sys.argv[5]); table = [json.loads(x) for x in T.read_text().splitlines()]; nl = [(len(r['roster']) - 1, len(r['outside'])) for r in table]; ids = sorted(r['window_id'] for r in table)
d = sum(n * k for n, k in nl); a = sum(1 + n + n * k for n, k in nl); want = {'N1_0.1': (d, d), 'N1b_0.1': (d, d), 'N2_0.01': (a, len(nl)), 'N2_0.1': (a, len(nl))}
def bad(recs, names):
    b = []
    if any(r['exit'] for r in recs): b.append('a shard did not end 0')
    if sorted(w for k in names for w in (L / f't{k:02d}.txt').read_text().split()) != ids or sum(r['windows'] for r in recs) != len(ids): b.append('windows')
    b += [f'{m} rows or landed' for m, v in want.items() if (sum(r['arms'][m]['rows'] for r in recs), sum(r['arms'][m]['landed'] for r in recs)) != v]
    if {r['seed'] for r in recs} != {seed}: b.append('seed')
    if any(set(r['stored']) != set(want) for r in recs): b.append('a database not stored')
    for k in ('weight', 'baseline'): b += [f'more than one {k}'] if len({r['spec'][k] for r in recs}) != 1 else []
    return b + (['more than one code'] if len({json.dumps(r['code'], sort_keys=True) for r in recs}) != 1 else [])
recs = [json.loads(Path((J / f'done/{seed}_t{k:02d}').read_text().split()[1]).read_text()) for k in range(96)]; res = dict(seed=seed, expected=want, bad=bad(recs, range(96)), one_shard_missing='fails as required' if bad(recs[1:], range(1, 96)) else 'DID NOT FAIL')
files, differ, t0 = [f for r in recs for f in r['stored'].values()], [], time.time()
for f in files:
    for i in range(720):
        try: s = file_sha(f['path']); break
        except OSError as e: s = f'{type(e).__name__}'; time.sleep(60 if i else 1)
    if s != f['sha256'] or Path(f['path']).stat().st_size != f['bytes']: differ.append([f['path'], s])
    if f is files[0]: res['other_digest'] = 'fails as required' if s != hashlib.sha256(b'x').hexdigest() else 'DID NOT FAIL'
res.update(arms={m: {k: sum(r['arms'][m][k] for r in recs) for k in ('rows', 'landed', 'landed_values', 'distinct_rows')} for m in want}, files=len(files), bytes=sum(f['bytes'] for f in files), files_that_differ=differ, read_seconds=round(time.time() - t0), baseline=recs[0]['spec']['baseline'], list_sha256=hashlib.sha256(''.join(f"{f['sha256']}  {f['path']}\n" for f in files).encode()).hexdigest(), shards=[dict(record=r['spec']['record'], stored=r['stored']) for r in recs])
res['exit'] = 2 if res['bad'] or 'DID NOT FAIL' in (res['one_shard_missing'], res['other_digest']) else 6 if differ else 0
with out.open('x') as o: o.write(json.dumps(res, indent=1))
print('TOTAL_SUBSET', json.dumps({k: v for k, v in res.items() if k != 'shards'}), 'sha256', hashlib.sha256(out.read_bytes()).hexdigest(), flush=True); sys.exit(res['exit'])

"""CL1167 section 3: totals of the DenseTNT main-ledger rewrite on 118 from the shard checks. Usage: python -B total_main.py <job folder> <shards folder> <windows.jsonl> <out.json, new>
Per seed: the 12 shard checks named by done/ ended 0, windows cover the 5,858 once, rows per type equal the enumeration of the window table, one weight. Lists the row digest and file digest of every shard. Exit 0 all good, 2 not."""
import hashlib, json, sys
from pathlib import Path
J, SH, T, out = map(Path, sys.argv[1:5]); rows = [json.loads(x) for x in T.read_text().splitlines()]; d = sum(len(r['roster']) - 1 for r in rows)
want = dict(S0=len(rows), D=d, R=sum((len(r['roster']) - 1) * len(r['outside']) for r in rows), O=d); ids = sorted(r['window_id'] for r in rows); res, bad = dict(expected_per_seed=dict(**want, rows=sum(want.values()))), []
def total(checks): return {k: sum(c['by_type'][k] for c in checks) for k in want}
for seed in (20261006, 20261007, 20261008):
    c, w = [], []
    for k in range(12):
        run = Path((J / f'done/{seed}_s{k:02d}').read_text().split()[1]); c.append(json.loads((J / f'checks/{run.name}.json').read_text())); w += (SH / f's{k:02d}.txt').read_text().split()
    bad += [f'{seed} {n}' for n, ok in (('a shard check did not end 0', all(x['exit'] == 0 and x['seed'] == seed for x in c)), ('rows per type', total(c) == want), ('windows', sorted(w) == ids and sum(x['windows'] for x in c) == len(ids)), ('S0 bitwise', sum(x['s0_bitwise_equal'] for x in c) == len(ids))) if not ok]
    res[str(seed)] = dict(by_type=total(c), rows=sum(x['rows'] for x in c), bytes=sum(x['file_bytes'] for x in c), shards=[dict(run=Path(x['run']).name, rows_sha256=x['rows_sha256'], file_sha256=x['file_sha256']) for x in c])
neg = total(c[1:]) != want; res.update(bad=bad, one_shard_missing='fails as required' if neg else 'DID NOT FAIL', exit=0 if not bad and neg else 2)
with out.open('x') as f: f.write(json.dumps(res, indent=1))
print('TOTAL', json.dumps({k: {a: b for a, b in v.items() if a != 'shards'} if isinstance(v, dict) else v for k, v in res.items()}), 'sha256', hashlib.sha256(out.read_bytes()).hexdigest(), flush=True); sys.exit(res['exit'])

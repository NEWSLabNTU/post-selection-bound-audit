"""CL1175 section 3 item 4: totals of the zero N2 arm on 118 from the shard checks. Usage: python -B total_n2.py <job folder> <shards folder> <windows.jsonl> <out.json, new>
Per seed: the 12 shard checks named by done/ ended 0, windows cover the 5,858 once, rows = all actions without O, equal + stored = rows. Reading: rows and windows not bitwise equal (gate V), largest difference, changed first choices. Exit 0 all good, 2 not."""
import hashlib, json, sys
from pathlib import Path
J, SH, T, out = map(Path, sys.argv[1:5]); rows = [json.loads(x) for x in T.read_text().splitlines()]; want = sum(1 + (len(r['roster']) - 1) * (1 + len(r['outside'])) for r in rows); ids = sorted(r['window_id'] for r in rows); res, bad, neg = dict(expected_rows_per_seed=want), [], []
good = lambda c, w: (('a shard check did not end 0', all(x['exit'] == 0 for x in c)), ('rows', sum(x['rows'] for x in c) == want and sum(x['equal_rows'] + x['stored_rows'] for x in c) == want), ('windows', sorted(w) == ids))
for seed in (20261006, 20261007, 20261008):
    c, w = [], []
    for k in range(12): run = Path((J / f'done/{seed}_s{k:02d}').read_text().split()[1]); c.append(json.loads((J / f'checks/{run.name}.json').read_text())); w.append((SH / f's{k:02d}.txt').read_text().split())
    bad += [f'{seed} {n}' for n, ok in good(c, sum(w, [])) + (('seed', all(x['seed'] == seed for x in c)),) if not ok]; neg.append(not all(ok for _, ok in good(c[1:], sum(w[1:], []))))
    g = [x['gate_v'] for x in c]; res[str(seed)] = dict(rows=sum(x['rows'] for x in c), bitwise_equal=sum(x['equal_rows'] for x in c), gate_v=dict(rows_not_equal=sum(x['rows_not_equal'] for x in g), windows_not_equal=sum(len(x['windows_not_equal']) for x in g), first_choice_differs=sum(x['first_choice_differs'] for x in g), max_m=max(x['max_m'] for x in g)), bytes=sum(x['file_bytes'] for x in c), shards=[dict(run=Path(x['run']).name, main_run=Path(x['main_run']).name, equal_list_sha256=x['equal_list_sha256'], file_sha256=x['file_sha256']) for x in c])
res.update(bad=bad, one_shard_missing='fails as required' if all(neg) else 'DID NOT FAIL', exit=0 if not bad and all(neg) else 2)
with out.open('x') as f: f.write(json.dumps(res, indent=1))
print('TOTAL_N2', json.dumps({k: {a: b for a, b in v.items() if a != 'shards'} if isinstance(v, dict) else v for k, v in res.items()}), 'sha256', hashlib.sha256(out.read_bytes()).hexdigest(), flush=True); sys.exit(res['exit'])

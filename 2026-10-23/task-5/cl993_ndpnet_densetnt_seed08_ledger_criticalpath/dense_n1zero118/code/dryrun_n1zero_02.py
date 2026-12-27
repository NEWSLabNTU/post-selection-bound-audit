"""CL1077 dry run on 118, CPU only, before any card is used. Reads no labels. Usage: python -B dryrun_n1zero.py <job dir>
Each item prints the observed and the expected value; digests come from code/expected.json (built on the PC)."""
import hashlib, importlib.util, json, os, shutil, sqlite3, subprocess, sys
from pathlib import Path

J = Path(sys.argv[1]); exp = json.loads((J / 'code/expected_02.json').read_text()); bad = []


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def check(name, observed, expected, ok=None):
    ok = observed == expected if ok is None else ok
    print(f'{"PASS" if ok else "FAIL"} {name}: observed {observed} expected {expected}', flush=True)
    if not ok:
        bad.append(name)


for rel, want in exp['files'].items():
    check('digest ' + rel, sha(J / rel), want)
for path, want in exp['absolute'].items():
    check('digest ' + path, sha(path), want)
check('environment', [os.environ.get('N0_MAIN_ENTRY'), os.environ.get('N0_SOURCES'), os.environ.get('CUDA_VISIBLE_DEVICES')], [str(J / 'entry'), str(J / 'sources'), ''])
spec = importlib.util.spec_from_file_location('r4', J / 'code/n0_ledger_r4.py')
n0 = importlib.util.module_from_spec(spec); spec.loader.exec_module(n0)
check('arm parser N1:0', n0.parse_arms('N1:0'), [('N1', 0.0)])
rows = [json.loads(x) for x in (Path(exp['inputs']) / 'windows.jsonl').read_text().splitlines()]
idx = n0.window_indices(rows); draws, wrong = {}, 0
for r in rows:
    keys = [x[0] for x in n0.plan(r, 'N1', 0.0, idx[r['scenario_id']])[1]]
    draws[r['window_id']] = len(keys)
    wrong += set(keys) != {f'N1:{o}:{q}' for o in range(1, len(r['roster'])) for q in range(len(r['outside']))} or len(keys) != len(set(keys))
check('N1 keys planned by the entry equal the keys the shard check enumerates, windows that differ', wrong, 0)
check('N1 draws over the table', sum(draws.values()), 2996460)
doc = json.loads((J / 'shards/SHARDS.json').read_text())
lists = {s['name']: (J / f'shards/{s["name"]}.txt').read_text().split() for s in doc['shards']}
flat = [w for x in lists.values() for w in x]
check('shards: windows, distinct, equal to the table', [len(flat), len(set(flat)), set(flat) == set(draws)], [5858, 5858, True])
check('shards: draws as listed', [sum(draws[w] for w in lists[s['name']]) for s in doc['shards']], [s['draws'] for s in doc['shards']])
pc = [w for s in doc['positive_control'] for w in (J / f'shards/{s["name"]}.txt').read_text().split()]
old = sqlite3.connect(f'file:{exp["old_rows"]}?mode=ro', uri=True)
om = {k: json.loads(v) for k, v in old.execute('SELECT key, value FROM metadata')}
held = {w for (w,) in old.execute('SELECT DISTINCT window_id FROM rows')}
check('positive-control list: windows, with draws, without draws', [len(pc), sum(draws[w] > 0 for w in pc), sum(draws[w] == 0 for w in pc)], [95, 53, 42])
check('12-11 N1 zero rows: windows equal to the listed windows with draws', held == {w for w in pc if draws[w] > 0}, True)
check('12-11 N1 zero rows: rows, seed, weight', [old.execute('SELECT COUNT(*) FROM rows').fetchone()[0], om['seed'], om['checkpoint_sha256']], [53723, 20261006, exp['weights']['20261006']['sha256']])
print('OLD_ENTRY', om['n0_sha256'], 'OLD_ROWS_SHA256', sha(exp['old_rows']))
check('run folders that already exist', sorted(p.name for p in (J / 'runs').iterdir()) if (J / 'runs').exists() else [], [])
free = shutil.disk_usage('/').free
check('/ free bytes', free, '>= 30000000000', free >= 30_000_000_000)
print('GPU_APPS', repr(subprocess.run(['nvidia-smi', '--query-compute-apps=gpu_uuid,pid,process_name,used_memory', '--format=csv,noheader'], capture_output=True, text=True).stdout))
print('DRYRUN', 'PASS' if not bad else f'FAIL {bad}', flush=True)
sys.exit(0 if not bad else 1)

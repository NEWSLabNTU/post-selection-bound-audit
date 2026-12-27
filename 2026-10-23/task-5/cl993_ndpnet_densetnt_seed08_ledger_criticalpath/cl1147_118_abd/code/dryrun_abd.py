"""CL1147 dry run on 118, CPU only, before any card is used. Reads no labels and writes nothing (prints only).
Usage: python -B dryrun_abd.py         (CUDA hidden; also run now, before approval, through run_audited.py - as the read-only trial)
Expected values come from code/expected.json, built on the PC. Each item prints observed and expected; exit 1 if one differs."""
import argparse, gzip, hashlib, importlib.util, io, json, os, shutil, sqlite3, subprocess, sys
from pathlib import Path

J = Path('/home/thsxw/cl1147_118_abd'); exp = json.loads((J / 'code/expected.json').read_text()); bad = []
H = Path('/home/thsxw/ndp_hours118_20261211'); N = Path('/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1')
os.environ['N0_MAIN_ENTRY'], os.environ['N0_SOURCES'] = str(H / 'entry'), str(H / 'sources')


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


wrong = [k for k, v in exp['files'].items() if sha(J / k) != v]
check(f'job files that differ from the approved digests, of {len(exp["files"])}', wrong, [])
check('files in code and lists not on the list', sorted(set(str(p.relative_to(J)) for d in ('code', 'lists') for p in (J / d).iterdir()) - set(exp['files']) - {'code/expected.json'}), [])
wrong = [k for k, v in exp['absolute'].items() if sha(k) != v]
check(f'read-only inputs that differ, of {len(exp["absolute"])} (weights, configs, entry, sources, 12-11 rows)', wrong, [])
names = sorted(str(p.relative_to(H / 'sources/deps')) for p in (H / 'sources/deps').rglob('*') if p.is_file() and not p.is_symlink())
text = ''.join(f'{sha(H / "sources/deps" / n)}  ./{n}\n' for n in sorted(names, key=lambda n: ('./' + n).encode()))
check('NDPNet dependency folder: files, digest of the byte-sorted listing', [len(names), hashlib.sha256(text.encode()).hexdigest()], [exp['deps_files'], exp['deps_listing_c_locale']])
check('CUDA hidden', os.environ.get('CUDA_VISIBLE_DEVICES'), '')
spec = importlib.util.spec_from_file_location('r4', J / 'code/n0_ledger_r4.py'); n0 = importlib.util.module_from_spec(spec); spec.loader.exec_module(n0)
import numpy as np, torch  # noqa: E401,E402
torch.set_num_threads(1)
print('VERSIONS python', sys.version.split()[0], 'numpy', np.__version__, 'torch', torch.__version__, 'cuda', torch.version.cuda, 'cudnn', torch.backends.cudnn.version())
check('arms', [n0.parse_arms('S0:0,main:0,N1:0,N2:0'), n0.parse_arms('main:0,N1:0,N2:0')], [[('S0', 0.0), ('main', 0.0), ('N1', 0.0), ('N2', 0.0)], [('main', 0.0), ('N1', 0.0), ('N2', 0.0)]])
check('window table', sha(N / 'windows.jsonl'), n0.WINDOWS_SHA)
rows = [json.loads(x) for x in (N / 'windows.jsonl').read_text().splitlines()]; by = {r['window_id']: r for r in rows}; idx = n0.window_indices(rows)
count = lambda wins, arm: sum(len(n0.plan(by[w], arm, 0.0, idx[by[w]['scenario_id']])[1]) for w in wins)
lists = {k: (J / f'lists/{k}.txt').read_text().split() for k in ('first_hour_windows', 'smoke_windows', 'b_0', 'b_1', 'b_2', 'b_3', 'b_4')}
check('B parts together are the 95 windows, each once', sorted(w for i in range(5) for w in lists[f'b_{i}']) == sorted(lists['first_hour_windows']) and len(lists['first_hour_windows']), 95)
check('forwards: A one pass; B main, N1, N2; D one process', [count(by, 'S0'), *(count(lists['first_hour_windows'], a) for a in ('main', 'N1', 'N2')), count(lists['first_hour_windows'], 'N1')], exp['forwards'])
check('payload files missing', sum(not (N / r['payload']).is_file() for r in rows), 0)
ndp = n0.Ndp(argparse.Namespace(), H / 'smoke')   # its empty feature folder of 12-11 exists, so nothing is created


def load(seed, as_seed):
    p = Path(exp['ndpnet'][str(seed)]['path']); state = torch.load(io.BytesIO(p.read_bytes()), map_location='cpu', weights_only=False)
    return ndp.load(state, argparse.Namespace(checkpoint=p, seed=as_seed, allow_any_checkpoint=False)).eval()


row = by[(H / 'code/cpu_windows.txt').read_text().split()[0]]; raw = gzip.decompress((N / row['payload']).read_bytes())
check('payload digest of the trial window', hashlib.sha256(raw).hexdigest(), row['payload_sha256'])
old = sqlite3.connect(f'file:{H}/cpu_dryrun/main_0.sqlite?mode=ro&immutable=1', uri=True).execute("SELECT top_index, xy30, scores FROM rows WHERE window_id=? AND key='S0'", (row['window_id'],)).fetchone()
with torch.inference_mode():
    ctx = ndp.window(raw, row)
    for seed in (20261006, 20261007, 20261008):
        model = load(seed, seed); got = []
        for _ in range(2):
            xy, sc, consumed = ndp.predict(model, ndp.make_input(ctx, row['roster'], {}), 'cpu', row)
            assert list(consumed) == list(row['roster']) and xy.shape == (6, 60, 2) and np.isfinite(xy).all() and np.isfinite(sc).all()
            got.append((int(sc.argmax()), np.ascontiguousarray(np.asarray(xy, dtype='<f8')[:, :30]).tobytes(), np.asarray(sc, dtype='<f8').tobytes()))
        check(f'{seed} loads under its identity check and runs one window on the CPU; two forwards equal there', got[0] == got[1], True)
        if seed == 20261006:
            check('the same window, seed 06: entry r4 now equals the 12-11 CPU row of entry r1', got[0] == tuple(old), True)
try:
    load(20261007, 20261006); r = 'accepted'
except AssertionError:
    r = 'AssertionError'
check('negative: weight 07 offered as seed 06', r, 'AssertionError')
check('output folders that already exist', [d for d in ('runs', 'checks', 'results', 'STARTED') if (J / d).exists()], [])
check('job folder is on', os.stat(J).st_dev == os.stat('/').st_dev, True)
free = shutil.disk_usage('/').free
check('/ free bytes', free, f'>= {exp["line"]}', free >= exp['line'])
check('processors this process may use', len(os.sched_getaffinity(0)), '>= 6', len(os.sched_getaffinity(0)) >= 6)
smi = lambda *a: subprocess.run(['nvidia-smi', *a, '--format=csv,noheader'], capture_output=True, text=True).stdout.strip().replace('\n', ' ; ')
print('GPU', smi('--query-gpu=index,uuid,memory.used,utilization.gpu')); print('APPS', smi('--query-compute-apps=gpu_uuid,pid,process_name,used_memory'))
print('DRYRUN', 'PASS' if not bad else f'FAIL {bad}', flush=True)
sys.exit(0 if not bad else 1)

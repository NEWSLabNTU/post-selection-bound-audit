"""CL1076 step 2, CPU only on 118: everything the S0 pre-check needs, before any card is used. Reads no labels.

Usage: python -B dryrun118.py <job dir>       (env N0_MAIN_ENTRY, N0_SOURCES set; CUDA hidden)
Each item prints the observed and the expected value; expected digests come from code/expected.json, built on the PC from
the files themselves (code, entry, sources) and from the completion receipts of the three trainings (weights, order).
Negative control: the seed 08 weight offered as seed 07 must be refused by the entry's identity assertion.
"""
import argparse, hashlib, importlib.util, json, os, shutil, subprocess, sys
from pathlib import Path

J = Path(sys.argv[1]); exp = json.loads((J / 'code/expected.json').read_text()); bad = []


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
have = sorted(str(p.relative_to(J)) for d in ('entry', 'sources') for p in (J / d).rglob('*') if p.is_file())
check('files in entry and sources', len(have), len([k for k in exp['files'] if not k.startswith('code/')]), have == sorted(k for k in exp['files'] if not k.startswith('code/')))
check('environment', [os.environ.get('N0_MAIN_ENTRY'), os.environ.get('N0_SOURCES'), os.environ.get('CUDA_VISIBLE_DEVICES')], [str(J / 'entry'), str(J / 'sources'), ''])
import numpy, torch, google.protobuf  # noqa: E401,E402
print('VERSIONS python', sys.version.split()[0], sys.executable, 'numpy', numpy.__version__, 'torch', torch.__version__, 'cuda', torch.version.cuda,
      'cudnn', torch.backends.cudnn.version(), 'protobuf', google.protobuf.__version__, 'driver',
      subprocess.run(['nvidia-smi', '--query-gpu=driver_version', '--format=csv,noheader'], capture_output=True, text=True).stdout.split())
spec = importlib.util.spec_from_file_location('r4', J / 'code/n0_ledger_r4.py')
n0 = importlib.util.module_from_spec(spec); spec.loader.exec_module(n0)
check('arm parser S0:0', n0.parse_arms('S0:0'), [('S0', 0.0)])
N = Path(exp['inputs'])
check('window table digest', sha(N / 'windows.jsonl'), n0.WINDOWS_SHA)
rows = [json.loads(x) for x in (N / 'windows.jsonl').read_text().splitlines()]
idx = n0.window_indices(rows)
items = [n0.plan(r, 'S0', 0.0, idx[r['scenario_id']])[1] for r in rows]
check('S0 plan forwards over the table', sum(len(x) for x in items), 5858, all(len(x) == 1 and x[0][0] == 'S0' and x[0][1] == r['roster'] for x, r in zip(items, rows)))
missing = [r['payload'] for r in rows if not (N / r['payload']).is_file()]
check('payload files missing', len(missing), 0)
tmp = J / 'dryrun_model'; tmp.mkdir()
dense = n0.Dense(argparse.Namespace(), tmp)


def load(seed, as_seed):
    p = Path(exp['weights'][str(seed)]['path'])
    state = torch.load(p, map_location='cpu', weights_only=False)
    return dense.load(state, argparse.Namespace(checkpoint=p, seed=as_seed, allow_any_checkpoint=False)), state


for seed in (20261006, 20261007, 20261008):
    w = exp['weights'][str(seed)]
    check(f'weight {seed} digest', sha(w['path']), w['sha256'])
    try:
        model, state = load(seed, seed); got = ['loaded', state['epoch'], state['run']['order_sha256']]
    except Exception as e:
        got = [type(e).__name__, str(e)[:80]]
    check(f'weight {seed} identity and load', got, ['loaded', 30, w['order_sha256']])
try:
    load(20261008, 20261007); got = 'accepted'
except AssertionError:
    got = 'AssertionError'
check('negative: weight 08 as seed 07', got, 'AssertionError')
check('output folders that already exist', [r for r in exp['runs'] if (J / 'runs' / r).exists()], [])
free = shutil.disk_usage('/').free
check('/ free bytes', free, f'>= {exp["min_free_bytes"]}', free >= exp['min_free_bytes'])
print('GPU_TABLE', subprocess.run(['nvidia-smi', '--query-gpu=index,uuid,memory.used,utilization.gpu', '--format=csv,noheader'], capture_output=True, text=True).stdout.strip().replace('\n', ' ; '))
print('GPU_APPS', repr(subprocess.run(['nvidia-smi', '--query-compute-apps=gpu_uuid,pid,process_name,used_memory', '--format=csv,noheader'], capture_output=True, text=True).stdout))
print('DRYRUN', 'PASS' if not bad else f'FAIL {bad}', flush=True)
sys.exit(0 if not bad else 1)

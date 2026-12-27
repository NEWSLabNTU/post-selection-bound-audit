"""Development whole chain: the real development inputs and the real formal ledgers of seeds 06 and 07, constructed labels, then fit -> apply -> join.
No label file is opened.  Stand-ins, each named in standins.json: the ledger of seed 08 (the shards of 06 under another identity), every label, the first-round policies (finals of the December rehearsal).
usage: python -B make_world_dev.py APPLY_CODE BLINDFIT_CODE POLICY_RUN POLICY_MANIFEST_SHA256 SCORING_CODE LEDGERS_DIR ROOT      (ROOT must not exist, same file system as LEDGERS_DIR)"""
import copy
import csv
import hashlib
import json
import os
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

APPLY, BF, POLICY, POLICY_SHA, SCORING, LEDGERS, ROOT = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4], Path(sys.argv[5]), Path(sys.argv[6]), Path(sys.argv[7])
sys.path[:0] = [str(APPLY)]
import h5py  # noqa: E402
import numpy as np  # noqa: E402
import torch  # noqa: E402
import make_identity_index  # noqa: E402
import make_reference_record  # noqa: E402
from wfledger.storage import canonical, file_sha, json_new  # noqa: E402

PY = sys.executable
SYSTEMS = (20261006, 20261007, 20261008)
INPUTS, WSHA = Path('/home/thsxw/cl829_mtr_dev_input_20261212/all_01'), '9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931'
BIND = Path('/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211')
FSHA, FOLDS = '47ec83ae4e6a2d404ac578602cd0dce7d8091ed8341fc0dc32e1dec6c4633267', '7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf'
CACHE, CSHA = Path('/home/thsxw/cl788/full01_20261130_s05/full/cache'), '7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'
COUNTS = [[10, 47, 940, 466], [9, 34, 680, 454], [9, 27, 540, 378], [7, 23, 455, 385], [5, 15, 300, 232]]           # cl449/realbind.py EXPECTED_FOLD_COUNTS
PRODUCTION = {20261006: ('prod_formal_s06', 'dc8f42aef9b4eb46cfc095d33b6706b11ba13af14817d8f4b7c3414e67bff0ed', 'ed2d0e906540879b453f2f38730cbbe1483909988a154afd9efa12f5cdc57d10'),
              20261007: ('prod_formal_s07', 'cad2dc6887e1e2f21f118d5df34d9c89cc001659f3adadf144769fccbb3cffe0', '3041d2afab8b45cd68b08a0a21fe61919736062f63debda9fdc9aed239b28c15')}
t0 = time.time()
ROOT.mkdir(mode=0o700)
for d in ('inputs', 'inputs/windows', 'fit', 'configs', 'runs', 'oracle', 'log', 'cache', 'cache/w', 'outside', 'ledgers'):
    (ROOT / d).mkdir()
(ROOT / 'outside/probe.txt').write_text('a file no config declares\n')
sha = lambda b: hashlib.sha256(b).hexdigest()


def say(*x):
    print('%6.0f' % (time.time() - t0), *x, flush=True)


# ---------------------------------------------------------------- inputs: the same files under a rehearsal receipt (hard links, no copy, nothing written into the originals)
raw = (INPUTS / 'WINDOWS.jsonl').read_bytes()
assert sha(raw) == WSHA
order = [json.loads(x)['window_id'] for x in raw.decode().splitlines()]
os.link(INPUTS / 'WINDOWS.jsonl', ROOT / 'inputs/WINDOWS.jsonl')
for w in order:
    (ROOT / 'inputs/windows' / w).mkdir()
    for f in ('INPUT.json', 'history.npz'):
        os.link(INPUTS / 'windows' / w / f, ROOT / 'inputs/windows' / w / f)


def receipt(name, split):
    body = dict(status='PASS', split=split, labels_read=False, future_written=False, windows_jsonl_sha256=WSHA, windows=len(order), note='rehearsal receipt written by make_world_dev.py; the development build itself left RESULT.json')
    p = ROOT / name / 'RECEIPT.json'
    p.write_bytes(canonical(body) + b'\n')
    return dict(dir=str(ROOT / name), windows_sha256=WSHA, receipt_sha256=file_sha(p))


inputs = receipt('inputs', 'dev')
(ROOT / 'inputs_heldout_name').mkdir()
os.link(INPUTS / 'WINDOWS.jsonl', ROOT / 'inputs_heldout_name/WINDOWS.jsonl')
other_split = receipt('inputs_heldout_name', 'heldout')
man = json.loads((BIND / 'features/MANIFEST.json').read_bytes())
assert file_sha(BIND / 'features/MANIFEST.json') == FSHA and file_sha(BIND / 'folds.csv') == FOLDS and file_sha(BIND / 'features/eval_windows.csv') == man['eval_windows.csv']['sha256']
ev = {r['window_id']: r for r in csv.DictReader((BIND / 'features/eval_windows.csv').open(encoding='utf-8', newline=''))}
metas = {w: json.loads((ROOT / 'inputs/windows' / w / 'INPUT.json').read_bytes())['windows'][0]['meta'] for w in order}
label_key = {w: '%s|%d|ego' % (m['window_key']['recording_id'], m['window_key']['anchor_us']) for w, m in metas.items()}
table = 'model,window_id,recording_id,vehicle_day,city\n' + ''.join('autobot,%s,%s,%s,%s\n' % x for x in sorted((label_key[w], ev[w]['recording_id'], ev[w]['vehicle_day'], ev[w]['city_stratum']) for w in order))
(ROOT / 'attributes.csv').write_text(table, encoding='utf-8')
attributes = dict(path=str(ROOT / 'attributes.csv'), sha256=file_sha(ROOT / 'attributes.csv'))
index_sha, n = make_identity_index.build(inputs['dir'], WSHA, attributes['path'], attributes['sha256'], str(ROOT / 'identity'))
identity = dict(dir=str(ROOT / 'identity'), sha256=index_sha)
say('IDENTITY', index_sha, 'windows', n)


# ---------------------------------------------------------------- ledgers: hard links of the production shards, a header that says rehearsal, and the held-out way of indexing (identities from the MTR inputs)
def links(name, source):
    d = ROOT / 'ledgers' / name
    (d / 'w').mkdir(parents=True)
    for p in sorted((source / 'w').iterdir()):
        os.link(p, d / 'w' / p.name)
    return d


def ready(s):
    name, isha, lsha = PRODUCTION[s]
    for _ in range(720):
        p = LEDGERS / name / 'index/INDEX.json'
        if p.exists() and 'INDEX_SAME %s %s' % (name[5:], isha) in (LEDGERS.parent / 'site_20261225/index_all.log').read_text():
            assert file_sha(p) == isha
            return LEDGERS / name, lsha
        time.sleep(10)
    raise SystemExit('ledger not ready: %d' % s)


def relabel(source_index, target, **model):
    """The same index under a changed header: rehearsal flag, and for the stand-in seed another model identity."""
    index, head = json.loads((source_index / 'INDEX.json').read_bytes()), json.loads((source_index / 'HEADER.json').read_bytes())
    head['scientific_ledger'] = False
    head['model'] = dict(head['model'], **model)
    target.mkdir()
    json_new(target / 'HEADER.json', head)
    json_new(target / 'INDEX.json', dict(index, header_sha256=file_sha(target / 'HEADER.json')))
    return dict(index_dir=str(target), index_sha256=file_sha(target / 'INDEX.json')), head['model']


sys.path.append(str(SCORING))
import index_mtr_ledger as IX  # noqa: E402

INDEXED = threading.Event()
STANDIN = dict(seed=SYSTEMS[2], run_id='standin-08-shards-of-06', checkpoint_sha256=sha(b'standin-08-shards-of-06'))


def ledger(s):
    base = SYSTEMS[0] if s == SYSTEMS[2] else s
    source, lsha = ready(base)
    d = links('apply_%d' % s, source)
    if s != base:
        if not INDEXED.wait(14400):
            raise SystemExit('the index of 06 never came')
        apply_ref, model = relabel(ROOT / ('ledgers/apply_%d/index' % base), d / 'index', **STANDIN)
    else:
        os.link(source / 'LEDGER.jsonl', d / 'LEDGER.jsonl')
        json_new(d / 'HEADER.json', dict(json.loads((source / 'HEADER.json').read_bytes()), scientific_ledger=False))
        _, isha, nw, na = IX.build(d, lsha, 'formal', identity['dir'], identity['sha256'])
        apply_ref, model = dict(index_dir=str(d / 'index'), index_sha256=isha), json.loads((d / 'index/HEADER.json').read_bytes())['model']
        a, b = json.loads((d / 'index/INDEX.json').read_bytes())['windows'], json.loads((source / 'index/INDEX.json').read_bytes())['windows']
        assert a == b, 'the identity route gives another index'
        del a, b
        if s == SYSTEMS[0]:
            INDEXED.set()
        say('INDEX_ROUTES_SAME', s, 'windows', nw, 'actions', na)
    f = links('fit_%d' % s, source)
    fit_ref, fit_model = relabel(source / 'index', f / 'index', **(STANDIN if s != base else {}))
    assert fit_model == model
    say('LEDGER', s, apply_ref['index_sha256'], fit_ref['index_sha256'])
    return s, apply_ref, fit_ref, model


# ---------------------------------------------------------------- the three blind fits on constructed labels, through the real entry, on the processor
runtime = dict(threads=2, device='cpu', device_name='cpu', cuda_visible_devices='', cublas_workspace_config=':4096:8', torch=torch.__version__, cuda=str(torch.version.cuda), numpy=np.__version__)
sums = (BF / 'SHA256SUMS.txt').read_bytes() if (BF / 'SHA256SUMS.txt').exists() else (BF.parent / 'SHA256SUMS.txt').read_bytes()
probe = subprocess.run([PY, '-I', '-B', '-c', 'import sys,json;sys.path.insert(0,%r);from cl449 import codefiles;print(json.dumps(codefiles.manifest(%r)))' % (str(BF), str(BF))], capture_output=True, check=True)
code_sha, code_table = json.loads(probe.stdout)
# chosen before the run, as in the December rehearsal: finite thresholds with a one-se arm; everything acts; finite without a one-se arm
LABELS = {SYSTEMS[0]: ('A', 3, None), SYSTEMS[1]: ('A', 1, None), SYSTEMS[2]: ('A', 3, 'force_1se_undefined')}


def fit(s, ref, model):
    family, seed, fixture = LABELS[s]
    files = {k: man[k]['sha256'] for k in ('eval_windows.csv', 'windows_index.csv', 'index_oi.npy', 'hcv_m_o.npy', 'hcv_m_i.npy', 'x_o.npy', 'columns_v1_0.csv')}
    b = dict(schema='cl449-blindfit-binding-v1', system=s, mode='standin', fixture=fixture, labels=dict(kind='standin', family=family, label_seed=seed), code=code_table, runtime=runtime,
             publish_delay_s=5, publish_period_s=5, max_runtime_s=14400, expected_fold_counts=COUNTS,
             inputs=dict(features_dir=str(BIND / 'features'), features_manifest_sha256=FSHA, features_files=files, folds_csv=str(BIND / 'folds.csv'), folds_csv_sha256=FOLDS, split='dev',
                         cache_dir=str(CACHE), cache_index_sha256=CSHA, input_list=str(INPUTS / 'WINDOWS.jsonl'), input_list_sha256=WSHA, ledger_dir=ref['index_dir'],
                         ledger_header_sha256=file_sha(Path(ref['index_dir']) / 'HEADER.json'), ledger_index_sha256=ref['index_sha256'], ledger_batch_size=128, run_id=model['run_id'], checkpoint_sha256=model['checkpoint_sha256']))
    path = ROOT / 'fit' / ('binding_%d.json' % s)
    path.write_text(json.dumps(b, indent=1, sort_keys=True), encoding='utf-8')
    run_root, lid, began = ROOT / 'fit' / ('run_%d' % s), 'dev-chain-%d' % s, time.time()
    p = subprocess.run(['bash', str(BF / 'launch/blindfit_launch.sh'), str(BF), str(path), str(run_root), lid, str(s)], capture_output=True)
    say('FIT', s, p.stdout.decode().strip())
    rec = run_root / 'public' / lid / 'RECEIPT.json'
    while not rec.exists():
        if time.time() - began > 15000:
            raise SystemExit('fit without a receipt: %d' % s)
        time.sleep(2)
    r = json.loads(rec.read_bytes())
    say('FIT_RECEIPT', s, r['status'], r['exit_status'], 'seconds %.0f' % (time.time() - began))
    assert r['status'] == 'SUCCESS', r
    sealed = run_root / 'sealed' / ('s%d' % s)
    while not os.path.lexists(sealed):
        time.sleep(1)
    src = sealed / 'HANDOFF.bin'
    os.chmod(sealed, 0o500)                                            # my own rehearsal seal: copied out, then closed again
    os.chmod(src, 0o400)
    data = src.read_bytes()
    os.chmod(src, 0)
    os.chmod(sealed, 0)
    assert sha(data) == r['handoff_sha256']
    (ROOT / 'fit' / ('HANDOFF_%d.bin' % s)).write_bytes(data)
    (ROOT / 'fit' / ('RECEIPT_%d.json' % s)).write_bytes(rec.read_bytes())
    return {k: dict(path=str(ROOT / 'fit' / q), sha256=file_sha(ROOT / 'fit' / q)) for k, q in (('binding', 'binding_%d.json' % s), ('handoff', 'HANDOFF_%d.bin' % s), ('receipt', 'RECEIPT_%d.json' % s))}


def one(s):
    s, apply_ref, fit_ref, model = ledger(s)
    return s, apply_ref, fit(s, fit_ref, model)


with ThreadPoolExecutor(3) as pool:
    got = list(pool.map(one, SYSTEMS))
formal, fits = {str(s): a for s, a, _ in got}, {str(s): f for s, _, f in got}

# ---------------------------------------------------------------- constructed labels for the join: the native winner of 06 plus an offset that grows with time
labels = np.empty((n, 30, 2))
rng = np.random.default_rng(20261225)
rows = {r['window_id']: r for r in json.loads((Path(formal[str(SYSTEMS[0])]['index_dir']) / 'INDEX.json').read_bytes())['windows']}
for e, w in enumerate(order):
    with np.load(Path(formal[str(SYSTEMS[0])]['index_dir']).parent / rows[w]['file']) as z:
        top = int(z['top1'][0])
        labels[e] = z['kept_traj'][0][list(z['kept_ids'][0]).index(top)].astype(np.float64)
labels += rng.normal(0, 0.5, (n, 1, 2)) * (np.arange(1, 31) / 30.0)[None, :, None] + rng.normal(0, 0.02, (n, 30, 2))
lines = []
for e, w in enumerate(order):
    data = json.dumps({'window_id': label_key[w], 'status': 'cached', 'h5_group': 'g_%05d' % e}).encode()
    (ROOT / 'cache/w' / ('%05d.json' % e)).write_bytes(data)
    lines.append(json.dumps({'window_id': label_key[w], 'status': 'cached', 'meta_file': 'w/%05d.json' % e, 'meta_sha256': sha(data)}) + '\n')
(ROOT / 'cache/HEADER.json').write_text(json.dumps({'synthetic': True}))
(ROOT / 'cache/WINDOWS.jsonl').write_text(''.join(lines))
with h5py.File(ROOT / 'labels.h5', 'w') as f:
    for e in range(n):
        g, y = f.create_group('g_%05d' % e), np.zeros((60, 4), np.float32)
        y[:30, :2], y[30:, :2] = labels[e], labels[e, 29]
        g['center_gt_trajs'], g['center_gt_trajs_mask'] = y, np.ones(60, bool)
np.savez(ROOT / 'oracle/truth.npz', y=labels.astype(np.float32), window_id=np.array(order))
(ROOT / 'approval.md').write_text('synthetic approval\n')
means = [2900.123456789 + i * 7.1 for i in range(3)]
delta = 0.01 * (sum(means) / 3.0)
json_new(ROOT / 'delta.json', dict(seeds={str(s): dict(mean_mm=m) for s, m in zip(SYSTEMS, means)}, delta_mtr_mm=delta, delta_mtr_mm_repr=repr(delta)))

refs_sha = make_reference_record.build(str(POLICY), POLICY_SHA, str(ROOT / 'references.json'))
references = dict(path=str(ROOT / 'references.json'), sha256=refs_sha, assets_dir=str(POLICY / 'final'))
good = dict(schema='cl829-mtr-apply-config-v1', mode='rehearsal', code_sha256sums=file_sha(APPLY / 'SHA256SUMS'), workers=8, inputs=inputs, attributes=attributes, identity_index=identity,
            references=references, exposure_sha256=None, systems={s: dict(fits[s], ledger=formal[s]) for s in formal}, denied_probes=[str(ROOT / 'outside/probe.txt')])
cases = {}


def case(name, change=None):
    cfg = copy.deepcopy(good)
    if change:
        change(cfg)
    json_new(ROOT / 'configs' / (name + '.json'), cfg)
    cases[name] = dict(config=str(ROOT / 'configs' / (name + '.json')), sha256=file_sha(ROOT / 'configs' / (name + '.json')))


s6, s7, s8 = (str(s) for s in SYSTEMS)
case('good')
case('good_five_workers', lambda c: c.update(workers=5))
case('no_real', lambda c: (c.update(mode='real', approval=dict(path=str(ROOT / 'outside/probe.txt'), sha256=file_sha(ROOT / 'outside/probe.txt')))))
case('split_heldout', lambda c: c.update(inputs=other_split))
case('swapped_handoff', lambda c: c['systems'][s7].update(handoff=c['systems'][s6]['handoff']))
case('ledger_swapped', lambda c: c['systems'][s6].update(ledger=formal[s7]))
case('ledger_scientific', lambda c: c['systems'][s6].update(ledger=dict(index_dir=str(LEDGERS / PRODUCTION[SYSTEMS[0]][0] / 'index'), index_sha256=PRODUCTION[SYSTEMS[0]][1])))
json_new(ROOT / 'standins.json', dict(cases=cases, windows=n, formal=formal, certificate=None, references=references, inputs=inputs, identity=identity, fits=fits, pc_time='2026-12-25 19:00:00 +0800', blindfit_code=code_sha,
                                      standins=dict(seed_08_ledger='shards of the formal ledger of 06 under seed 20261008', labels='constructed, for the fits and for the join', first_round_policies='finals of the December policy rehearsal', real='development inputs, formal ledgers of 06 and 07, the feature table, the fold table')))
sys.path.insert(0, str(APPLY))
import handoff  # noqa: E402
tau = {}
for s in SYSTEMS:
    a, _, _ = handoff.load((ROOT / 'fit' / ('HANDOFF_%d.bin' % s)).read_bytes(), fits[str(s)]['handoff']['sha256'])
    tau[str(s)] = {k: float(a[k][0]) for k in ('n6.tau', 's.tau', 'n6_1se.defined', 'n6.kappa', 's.lam')}
say('HANDOFFS', json.dumps(tau))
say('WORLD windows', n, 'cases', len(cases))

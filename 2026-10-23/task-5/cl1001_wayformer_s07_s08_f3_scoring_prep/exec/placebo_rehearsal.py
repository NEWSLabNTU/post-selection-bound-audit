"""CL1001 supplement 01, P8: synthetic rehearsal of the Wayformer truth-placebo donor ratio for one seed, on 241, CPU.
EXPLORATORY. Synthetic targets are read as the P4 rehearsals read them (the run root's private synthetic.h5, the group
map, registered read_label: first 30 frames, all valid, x/y float64). Truth and e stay in memory; per-window rows
(no truth, no e) and a summary go to OUT_DIR inside /home/thsxw/cl1001_placebo_rehearsal_01.
Order: refusal guard (before opening anything) -> bindings -> truth read -> anchor (P9 item 2: J(S0) against the
registered S0 Top-1 ADE of the rehearsal's own scoring output, relative difference <= 1e-9, NA positions equal; a miss
stops before any placebo quantity) -> pools and placebo quantities (wf_placebo.run_seed) -> aggregates.
usage: python -Bu placebo_rehearsal.py CONFIG.json CONFIG_SHA256
CONFIG: seed, formal {path, sha256}, h5 {path, sha256}, groups {path, sha256}, cache {path, sha256},
        score {receipt {path, sha256}} (its ACTIONS.jsonl / WINDOWS.jsonl beside it, bound by the receipt),
        core_dir, aggregator {path, sha256}, out_dir."""
import hashlib
import importlib.util
import json
import math
import sys
from pathlib import Path

import numpy as np

NEW_ROOT = Path('/home/thsxw/cl1001_placebo_rehearsal_01')
REHEARSAL_ROOTS = [Path('/home/thsxw/cl812_s06_rehearsal_01'), Path('/home/thsxw/cl812_s07_rehearsal_01'),
                   Path('/home/thsxw/cl812_s08_rehearsal_01')]
REAL_H5_ROOT = Path('/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5')
REAL_SHA = 'b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560'
CORE_SHA = '00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40'
ANCHOR_TOL = 1e-9
MARK = 'EXPLORATORY: Wayformer truth-placebo donor ratio, synthetic rehearsal (CL1001 supplement 01); synthetic targets'


def fail(msg):
    print('STOP', msg, flush=True)
    raise SystemExit(2)


def fsha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(4 << 20), b''):
            h.update(b)
    return h.hexdigest()


cfg_path, cfg_sha = Path(sys.argv[1]), sys.argv[2]
raw = cfg_path.read_bytes()
if hashlib.sha256(raw).hexdigest() != cfg_sha:
    fail('config digest differs')
C = json.loads(raw)
seed = int(C['seed'])

# ---------------------------------------------------------------- refusal guard: nothing is opened before these pass
h5 = Path(C['h5']['path'])
if REAL_H5_ROOT == h5 or REAL_H5_ROOT in h5.parents or str(h5).startswith(str(REAL_H5_ROOT)):
    fail('REFUSED: the development H5 root is not a rehearsal target')     # string test: no filesystem call yet
resolved = h5.resolve()
if REAL_H5_ROOT == resolved or REAL_H5_ROOT in resolved.parents or str(resolved).startswith(str(REAL_H5_ROOT)):
    fail('REFUSED: the development H5 root is not a rehearsal target')
if resolved.name != 'synthetic.h5' or not any(r in resolved.parents for r in REHEARSAL_ROOTS) or resolved != h5:
    fail('REFUSED: the target must be a private synthetic.h5 inside a rehearsal root')
if C['h5']['sha256'] == REAL_SHA:
    fail('REFUSED: the real H5 digest is named')
out = Path(C['out_dir'])
if NEW_ROOT not in out.parents or out.exists():
    fail('REFUSED: output directory must be new and inside ' + str(NEW_ROOT))

# ---------------------------------------------------------------- bindings
core_dir = Path(C['core_dir'])
if fsha(core_dir / 'cl240_core.py') != CORE_SHA:
    fail('core digest differs')
sys.path.insert(0, str(core_dir))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cl240_core as core  # noqa: E402
import wf_placebo as wf  # noqa: E402
from wfledger.ledger import Ledger  # noqa: E402
from wfledger.history import load_cache_index, load_window  # noqa: E402
from wfledger.scoring import read_label  # noqa: E402

agg_ref = C['aggregator']
if fsha(agg_ref['path']) != agg_ref['sha256']:
    fail('aggregator digest differs')
sys.path.insert(0, str(Path(agg_ref['path']).parent))
spec = importlib.util.spec_from_file_location('registered_aggregate', agg_ref['path'])
ES = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ES)
formal = Ledger(C['formal']['path'], C['formal']['sha256'])
if formal.header['packing'] != 'formal':
    fail('not a formal ledger')
if fsha(C['groups']['path']) != C['groups']['sha256']:
    fail('group map digest differs')
groups = json.loads(Path(C['groups']['path']).read_bytes())
rec_path = Path(C['score']['receipt']['path'])
if fsha(rec_path) != C['score']['receipt']['sha256']:
    fail('score receipt digest differs')
receipt = json.loads(rec_path.read_bytes())
if (receipt['status'] != 'passed' or receipt['ledger_sha256'] != formal.sha256
        or fsha(rec_path.parent / 'ACTIONS.jsonl') != receipt['actions_sha256']
        or fsha(rec_path.parent / 'WINDOWS.jsonl') != receipt['windows_sha256']):
    fail('score outputs are not the passed formal scoring of this ledger')
index = load_cache_index(Path(C['cache']['path']), C['cache']['sha256'])
if fsha(h5) != C['h5']['sha256']:
    fail('synthetic H5 digest differs')
print('BINDINGS ok seed', seed, 'windows', len(formal.windows), flush=True)

# ---------------------------------------------------------------- speeds (cache, run_ports.py line 101)
speed = {}
for cached in index['windows']:
    win = load_window(Path(C['cache']['path']), cached)
    speed[win.identity] = (float(np.hypot(*win.s0['obj_trajs'][0, 20, 35:37].astype(np.float64)))
                           if win.s0['obj_trajs_mask'][0, 20] else float('nan'))

# ---------------------------------------------------------------- truth read (memory only)
import h5py  # noqa: E402
truth = {}
with h5py.File(h5, 'r') as f:
    for meta in formal.windows:
        wid = meta['window_id']
        g = f[groups[wid]]
        truth[wid] = read_label({wid: (g['center_gt_trajs'][()], g['center_gt_trajs_mask'][()])}, wid)

# ---------------------------------------------------------------- per-window inputs and the anchor
windows, top1_differs, na = [], 0, []
for number, meta in enumerate(formal.windows):
    wid = meta['window_id']
    if truth[wid] is None:
        na.append(wid)
        continue
    t, p, top = formal.read_predictions(meta)
    Y, d = wf.window_top1(t, p, top)
    top1_differs += d
    kind, L_w = wf.window_kinds(meta['actions'])
    windows.append(dict(window_no=number, window_id=wid, vehicle_day=meta['vehicle_day'],
                        recording_id=meta['key']['recording_id'], speed=speed[wid], Y=Y, kind=kind, L_w=L_w,
                        y=truth[wid]))
native_s0, scorable = {}, set()
with open(rec_path.parent / 'WINDOWS.jsonl', 'rb') as fh:
    for line in fh:
        w = json.loads(line)
        if w['scorable']:
            scorable.add(w['window_id'])
with open(rec_path.parent / 'ACTIONS.jsonl', 'rb') as fh:
    for line in fh:
        r = json.loads(line)
        if r['action']['kind'] == 'S0':
            native_s0[r['window_id']] = r['losses']['top1_ade_mm']
if scorable != {w['window_id'] for w in windows} or set(native_s0) != scorable:
    fail('ANCHOR: NA positions differ from the registered scoring')
worst = 0.0
for w in windows:
    j0 = wf.native(w['Y'], w['y'])[0]
    b = native_s0[w['window_id']]
    rel = abs(j0 - b) / abs(b) if b != 0 else abs(j0 - b)
    worst = max(worst, rel)
    if not rel <= ANCHOR_TOL:
        fail('ANCHOR: J(S0) differs from the registered S0 Top-1 ADE at %s (relative %r)' % (w['window_id'], rel))
print('ANCHOR passed: windows', len(windows), 'NA', len(na), 'largest relative difference', repr(worst), flush=True)

# ---------------------------------------------------------------- placebo quantities
rows = wf.run_seed(windows, seed)
del truth
for w in windows:
    w.pop('y')


def mean(v):
    return math.fsum(v) / len(v) if v else None


def day_equal(rs, field):
    if not rs:
        return None
    a = ES.aggregate([{'identity': r['window_id'], 'vehicle_id': r['vehicle_day'], 'date': r['vehicle_day'],
                       'recording_id': r['recording_id'], field: r[field]} for r in rs], field)
    return a['total']


ratio_set = [r for r in rows if r['Hp_donor'] is not None]
summary = dict(mark=MARK, seed=seed, formal_sha256=formal.sha256, config_sha256=cfg_sha, core_sha256=CORE_SHA,
               windows_total=len(formal.windows), windows_scorable=len(windows), windows_na=len(na),
               empty_pool=len(rows) - len(ratio_set), ratio_windows=len(ratio_set),
               pool_size_quantiles=core.quantiles([r['pool_size'] for r in rows]),
               tiers={str(t): sum(1 for r in rows if r['tier'] == t) for t in (0, 1, 2)},
               speed_nan=sum(1 for w in windows if math.isnan(w['speed'])),
               top1_stored_differs_from_argmax=top1_differs,
               donor_scale_max_rel_dev=max([r['donor_scale_max_rel_dev'] for r in ratio_set], default=None),
               identity_max_abs_D=max(r['id_maxabs_D'] for r in rows), anchor_largest_relative=worst)
for label, hf, pf in (('swap', 'H', 'Hp_donor'), ('deletion', 'Hdel', 'Hdelp_donor')):
    s = dict(Hbar_all_scorable_simple=mean([r[hf] for r in rows]),
             Hbar_simple=mean([r[hf] for r in ratio_set]), Hbar_prime_simple=mean([r[pf] for r in ratio_set]),
             Hbar_day_equal=day_equal(ratio_set, hf), Hbar_prime_day_equal=day_equal(ratio_set, pf))
    for a in ('simple', 'day_equal'):
        h, hp = s['Hbar_' + a], s['Hbar_prime_' + a]
        s['rho_' + a] = hp / h if h else None
        s['diff_' + a] = h - hp if h is not None and hp is not None else None
    summary[label] = s
out.mkdir()
with open(out / 'WINDOWS_PLACEBO.jsonl', 'x', encoding='utf-8') as fh:
    fh.write(json.dumps({'mark': MARK}) + '\n')
    for r in rows:
        fh.write(json.dumps({k: (v.item() if hasattr(v, 'item') else v) for k, v in r.items()}, sort_keys=True) + '\n')
summary['windows_file_sha256'] = fsha(out / 'WINDOWS_PLACEBO.jsonl')
with open(out / 'SUMMARY.json', 'x', encoding='utf-8') as fh:
    json.dump(summary, fh, indent=1, sort_keys=True)
print('SUMMARY', fsha(out / 'SUMMARY.json'), json.dumps(summary, sort_keys=True), flush=True)
print('PLACEBO_REHEARSAL_DONE', seed, flush=True)

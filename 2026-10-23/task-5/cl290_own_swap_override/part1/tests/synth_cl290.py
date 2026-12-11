"""CL290 part 1 synthetic harness (spec section 10, tests 1 and 3), derived from the CL259 local harness.
Original: Local crash-smoke harness for cl253_run.py (no truth, no 241): synthetic dev structure and ledger, the real v1.2
aggregation / band code, cl248_run.py run first on the same synthetic data to produce the regression reference."""
import csv
import json
import os
import shutil
import sys
import types

import numpy as np

CODE = sys.argv[1]
V12 = sys.argv[2]
WORK = sys.argv[3]
sys.path.insert(0, CODE)
sys.path.insert(0, V12)
from cl162 import core as PC  # noqa: E402
from cl162 import report as RP  # noqa: E402

rng = np.random.default_rng(7)
SYSTEMS = PC.SYSTEMS
ND, NREC_PER_DAY, NWIN = 40, 2, 3
CITIES = ['boston', 'las_vegas', 'pittsburgh', 'singapore', '未认证']
n = ND * NREC_PER_DAY * NWIN


class Dev:
    pass


dev = Dev()
dev.n = n
dev.window_id = ['w%05d' % k for k in range(n)]
dev.day_names = ['d%03d' % d for d in range(ND)]
dev.day = np.repeat(np.arange(ND), NREC_PER_DAY * NWIN)
dev.rec = np.repeat(np.arange(ND * NREC_PER_DAY), NWIN)
dev.rec_members = [list(range(r * NWIN, (r + 1) * NWIN)) for r in range(ND * NREC_PER_DAY)]
dev.day_recs = [list(range(d * NREC_PER_DAY, (d + 1) * NREC_PER_DAY)) for d in range(ND)]
dev.day_city = {d: CITIES[d % 5] for d in range(ND)}
dev.day_fold = {d: (d // 5) % 5 for d in range(ND)}
dev.fold = np.array([dev.day_fold[int(d)] for d in dev.day])
dev.L = rng.integers(0, 8, size=n)
dev.repl = dev.L > 0
dev.v0 = np.abs(rng.normal(4, 4, size=n))
dev.alpha = np.full(n, 1.0 / (ND * NREC_PER_DAY * NWIN))
ridx = np.flatnonzero(dev.repl)
dev.n_repl = len(ridx)
dev.widx = np.full(n, -1); dev.widx[ridx] = np.arange(len(ridx))
dev.n_rows = (14 * dev.L[ridx]).astype(np.int64)
dev.row_off = np.concatenate([[0], np.cumsum(dev.n_rows)[:-1]]).astype(np.int64)
dev.n_oi = int(dev.n_rows.sum())
dev.days_mask = lambda days: np.isin(dev.day, np.asarray(sorted(days), dtype=np.int64))
dev.fold_days = lambda a: {d for d, f in dev.day_fold.items() if f == a}

lab = {'D': np.zeros((3, 3, dev.n_oi)), 'Gdel': np.zeros((3, 3, 14 * dev.n_repl))}
SI = RP.load_stat_inference(os.path.join(V12, 'inputs', 'stat_inference.py'))
rep = RP.Reporter(dev, lab, 3.1852250056378315, SI, RP.Options(replicates=200))

# ---------------- synthetic ledger
LED = {}
for s in SYSTEMS:
    r2 = np.random.default_rng(s)
    for k, w in enumerate(dev.window_id):
        Lk = int(dev.L[k]); nact = 1 + 14 + 14 * Lk
        t = np.arange(1, 61)[:, None] / 10.0
        base = np.stack([t * np.array([1.0 + 0.6 * j + 0.05 * dev.v0[k], 0.2 * j - 0.4]) for j in range(6)])       # (6, 60, 2)
        traj = np.repeat(base[None], nact, axis=0) + 0.05 * r2.normal(size=(nact, 6, 60, 2))
        traj = np.concatenate([traj, np.zeros((nact, 6, 60, 3))], axis=-1).astype(np.float32)
        probs = r2.dirichlet(np.ones(6) * 2.0, size=nact).astype(np.float32)
        probs[:] = probs[0]                                                    # same Top-1 mode for every action ...
        flip = r2.random(nact) < 0.3
        flip[0] = False
        for a in np.flatnonzero(flip):                                        # ... except some that switch mode
            probs[a] = np.roll(probs[a], int(r2.integers(1, 6)))
        a_type = np.array([0] + [1] * 14 + [2] * (14 * Lk))
        o_slot = np.array([0] + list(range(1, 15)) + list(np.repeat(np.arange(1, 15), Lk)))
        i_index = np.array([0] + [0] * 14 + list(np.tile(np.arange(Lk), 14)))
        LED[(s, w)] = ({'a_type': a_type, 'traj': traj, 'probs': probs, 'o_slot': o_slot, 'i_index': i_index,
                        'top1': probs.argmax(axis=1)}, {'window_id': w, 'cand_ids': list(range(Lk))})

ledger = types.ModuleType('cl131.ledger')
ledger._ledger_rows = lambda path: {w: (int(path), w) for w in dev.window_id}
ledger.load_shard = lambda path, row: LED[row]
scoring = types.ModuleType('cl131.scoring')
scoring.load_ego_scorer = lambda d: None
cache_build = types.ModuleType('cl131.cache_build')
common = types.ModuleType('cl131.common')
common.tools_sha256 = lambda: 'x'
pkg = types.ModuleType('cl131')
pkg.ledger, pkg.scoring, pkg.cache_build, pkg.common = ledger, scoring, cache_build, common
sys.modules.update({'cl131': pkg, 'cl131.ledger': ledger, 'cl131.scoring': scoring, 'cl131.cache_build': cache_build, 'cl131.common': common})
fv = types.ModuleType('cl162.features_v1')
sys.modules['cl162.features_v1'] = fv
import cl162  # noqa: E402
cl162.features_v1 = fv

import cl240_run as R240  # noqa: E402
import cl244_run as R244  # noqa: E402
import cl245_run as R245  # noqa: E402

F0 = rng.normal(size=(n, 36))
R244.load_env = lambda cfg: (PC, RP, dev, lab, rep, {})
R245.features = lambda cfg, dev_, FV, CB, Nw, Lw, S0S: ({'rep': np.column_stack([F0[:, :21], S0S]), 'all': None}, 0.0)
R245.i0_of = lambda cfg, dev_: np.zeros(n, dtype=np.int64)
R240.load_module = lambda *a, **k: None
R240.read_wq = lambda p: {w: {'vehicle_day': dev.day_names[int(dev.day[k])], 'recording_id': 'r%d' % dev.rec[k],
                              'v0_mps': repr(float(dev.v0[k])), 'L_w': str(int(dev.L[k]))} for k, w in enumerate(dev.window_id)}


class Agg:
    def __init__(self, *a):
        pass

    def mean(self, wids, vals, band=False):
        v = [x for x in vals if x is not None]
        return {'value': float(np.mean(v)) if v else None}


R240.Agg = Agg

# ---------------- files
if os.path.exists(WORK):
    shutil.rmtree(WORK)
os.makedirs(os.path.join(WORK, 'features'))
with open(os.path.join(WORK, 'features', 'eval_windows.csv'), 'w', newline='', encoding='utf-8') as f:
    w_ = csv.writer(f); w_.writerow(['window_id', 'N_w'])
    for w in dev.window_id:
        w_.writerow([w, 20])
with open(os.path.join(WORK, 'city.csv'), 'w', newline='', encoding='utf-8') as f:
    w_ = csv.writer(f); w_.writerow(['vehicle_day', 'city'])
    for d in range(ND):
        w_.writerow([dev.day_names[d], dev.day_city[d]])
with open(os.path.join(WORK, 'g244.csv'), 'w', newline='', encoding='utf-8') as f:
    w_ = csv.writer(f); w_.writerow(['window_id', 'gain|C-med|P10'])
    for w in dev.window_id:
        w_.writerow([w, 0.0])
json.dump({'seeds': [{'system': s, 'no': i + 1} for i, s in enumerate(SYSTEMS)]}, open(os.path.join(WORK, 'cfg240.json'), 'w'))
arm = {'1_U_total': 0, '1_U_increment_over_Cmed': 0, '2_action_rate_count': 0}
fake245 = {'results': {'systems': {str(s): {'C-c|Rrep': arm, 'S-PI-c|full|Rrep': arm} for s in SYSTEMS},
                       'average': {'C-c|Rrep': arm, 'S-PI-c|full|Rrep': arm},
                       'per_fold': {str(s): {'C-c|Rrep': [{'lam': 0, 'alpha': 0}] * 5} for s in SYSTEMS},
                       'A_etilde0': {'per_seed': {str(s): {'Hp_donor': {'value': 0.0}} for s in SYSTEMS}, 'three_seed': {'Hp_donor': {'value': 0.0}}}}}
json.dump(fake245, open(os.path.join(WORK, 's245.json'), 'w'))
json.dump({'summary': {'three_seed': {'rho_H_donor_ratio_of_means': 0.776}, 'per_seed': {str(s): {'rho_H_donor': 0.7, 'rho_H_sign': 0.7, 'rho_H_rot': 0.2} for s in SYSTEMS}}},
          open(os.path.join(WORK, 's240.json'), 'w'))
json.dump({'results': {'section2': {}}}, open(os.path.join(WORK, 's247.json'), 'w'))
cfg = {'dryrun': {'x': 1}, 'tools_sha256': 'x', 'features': os.path.join(WORK, 'features'), 'scorer_dir': '', 'stat_inference_240': '',
       'stat_inference_sha256': '', 'city_csv': os.path.join(WORK, 'city.csv'), 'cache': '', 'spec_sha256': 'smoke',
       'seeds': [{'system': s, 'ledger': str(s), 'wq': '', 'unlock': ''} for s in SYSTEMS],
       'cl244_per_window': {str(s): os.path.join(WORK, 'g244.csv') for s in SYSTEMS},
       'cl245_summary_dry': os.path.join(WORK, 's245.json'), 'cl245_summary': os.path.join(WORK, 's245.json'),
       'cl240_config': os.path.join(WORK, 'cfg240.json'), 'cl240_summary': os.path.join(WORK, 's240.json'),
       'cl247_summary_dry': os.path.join(WORK, 's247.json'), 'cl247_summary': os.path.join(WORK, 's247.json'),
       'cl248_totals': {str(s): os.path.join(WORK, 'out248', 'PER_WINDOW_TOTALS_s%d.csv' % s) for s in SYSTEMS},
       'cl248_summary': os.path.join(WORK, 'out248', 'SUMMARY.json'), 'bound_code_sha256': {}}
log = lambda s: print(s, flush=True)  # noqa: E731
import cl248_run  # noqa: E402
rc = cl248_run.run(cfg, os.path.join(WORK, 'out248'), log)
print('cl248 rc', rc)
import cl253_run  # noqa: E402
json.dump(cfg, open(os.path.join(WORK, 'cfg.json'), 'w'))

rc = cl253_run.main(['run', '--config', os.path.join(WORK, 'cfg.json'), '--out', os.path.join(WORK, 'out253')])
print('cl253 rc', rc)
import cl259_run  # noqa: E402
cfg['cl253_per_window'] = {str(s): os.path.join(WORK, 'out253', 'PER_WINDOW_s%d.csv' % s) for s in SYSTEMS}
cfg['synthetic_test'] = True
json.dump(cfg, open(os.path.join(WORK, 'cfg259.json'), 'w'))
rc = cl259_run.main(['run', '--config', os.path.join(WORK, 'cfg259.json'), '--out', os.path.join(WORK, 'out259')])
print('cl259 rc', rc)
assert rc == 0
# ---------------- CL290 on the same synthetic input; the independent reference is cl259_run.py's output
CODE290 = sys.argv[5]
sys.path.insert(0, CODE290)
import cl290_run  # noqa: E402
cfg290 = dict(cfg)
cfg290['cl259_per_window'] = {str(s): os.path.join(WORK, 'out259', 'PER_WINDOW_s%d.csv' % s) for s in SYSTEMS}
cfg290['cl259_summary'] = os.path.join(WORK, 'out259', 'SUMMARY.json')
cfg290['reference_label'] = 'synthetic cl259_run.py output'
cfg290['pick_dhat_chunk'] = 16
json.dump(cfg290, open(os.path.join(WORK, 'cfg290.json'), 'w'))
import time
t0 = time.time()
rc = cl290_run.main(['run', '--config', os.path.join(WORK, 'cfg290.json'), '--out', os.path.join(WORK, 'out290')])
print('cl290 rc', rc, sorted(os.listdir(os.path.join(WORK, 'out290'))), 'seconds %.0f' % (time.time() - t0))

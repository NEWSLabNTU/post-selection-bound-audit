"""CL1001 owner FDE ruling (records/OWNER_RULING_FDE_20261207.txt): Top-1 FDE and minFDE6 at frame 30 (3.0 s) for one
seed of the Wayformer nuPlan development scoring, on 241, CPU. EXPLORATORY, UNREGISTERED (探索性、未登记).
Order: start condition (the real Delta_WF lock JSON with the digest recorded on the PC) -> bindings -> one development
label access (dev_access_cl1001: check_split dev, purpose "FDE exploratory, unregistered", log reservation, whole-H5
digest, hard-link reader) -> per action, with the registered code path wfledger.scoring.loss_row for ADE and the same
first 30 frames / same label mask (read_label) / same Top-1 (np.argmax, ties to the lowest index; the ledger reader
checks it equals the stored index) -> the ADE recomputation must equal the formal ACTIONS top1_ade_mm bit for bit on
every scorable action row and the window set must equal the formal one, else STOP before any FDE number -> means.
Only top1_ade_mm (with window_id and action for alignment) is used from the formal ACTIONS; WINDOWS is not opened.
Truth stays in memory; per-window rows (no truth) stay in the 241 output directory; SUMMARY comes to the PC.
usage: python -Bu fde_explore.py CONFIG.json CONFIG_SHA256
CONFIG: seed, formal {path, sha256}, groups {path, sha256}, score {receipt {path, sha256}}, aggregator {path, sha256},
        out_dir, lock {path, sha256}, log, purpose, log_extra {...}."""
import hashlib
import importlib.util
import json
import math
import sys
from pathlib import Path

import numpy as np

NEW_ROOT = Path('/home/thsxw/cl1001_fde_explore_01')
FDE_FRAME = 29          # the 30th output frame, 3.0 s at 10 Hz
MARK = 'EXPLORATORY, UNREGISTERED (探索性、未登记): Wayformer nuPlan dev Top-1 FDE / minFDE6 at frame 30 (CL1001, owner FDE ruling)'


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

# ---------------------------------------------------------------- start condition and output directory
lock = Path(C['lock']['path'])
if not lock.is_file() or fsha(lock) != C['lock']['sha256']:
    fail('REFUSED: the real Delta_WF lock JSON is missing or its digest differs')
out = Path(C['out_dir'])
if NEW_ROOT not in out.parents or out.exists():
    fail('REFUSED: output directory must be new and inside ' + str(NEW_ROOT))
out.mkdir()
print('LOCK_JSON ok', C['lock']['sha256'], flush=True)

# ---------------------------------------------------------------- bindings
sys.path.insert(0, str(Path(__file__).resolve().parent))
from wfledger.ledger import Ledger  # noqa: E402
from wfledger.scoring import FRAMES, loss_row, read_label, window_best  # noqa: E402
import wfledger.scoring as WS  # noqa: E402
import dev_access_cl1001 as DA  # noqa: E402

if FRAMES != 30 or FDE_FRAME != FRAMES - 1:
    fail('registered frame count differs from 30')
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
        or fsha(rec_path.parent / 'ACTIONS.jsonl') != receipt['actions_sha256']):
    fail('ACTIONS is not the passed formal scoring of this ledger')
scoring_sha = fsha(WS.__file__)
print('BINDINGS ok seed', seed, 'windows', len(formal.windows), 'scoring.py', scoring_sha, flush=True)

# ---------------------------------------------------------------- one development label access (memory only)
truth = {}
with DA.dev_access(C['purpose'], C['log'], groups, out, dict(C['log_extra'], formal_sha256=formal.sha256, seed=seed)) as reader:
    for meta in formal.windows:
        wid = meta['window_id']
        truth[wid] = read_label({wid: reader.get(wid)}, wid)
print('TRUTH_READ windows', len(truth), flush=True)

# ---------------------------------------------------------------- per action: ADE (registered path) and FDE
rows, na, argmax_differs = [], [], 0
recomputed = {}
for meta in formal.windows:
    wid = meta['window_id']
    gt = truth[wid]
    if gt is None:
        na.append(wid)
        continue
    trajectory, probability, top1 = formal.read_predictions(meta)
    acts = []
    for i, action in enumerate(meta['actions']):
        p = np.asarray(probability[i], dtype=np.float64)
        top = int(np.argmax(p))
        argmax_differs += int(top != int(top1[i]))
        loss = loss_row(trajectory[i], probability[i], gt, top)
        modes = np.asarray(trajectory[i][:, :FRAMES, :2], dtype=np.float64)
        per_mode_fde = [1000.0 * float(np.linalg.norm(m[FDE_FRAME] - gt[FDE_FRAME])) for m in modes]
        acts.append(dict(kind=action['kind'], action=action, top1=top, top1_ade_mm=loss['top1_ade_mm'],
                         top1_fde_mm=per_mode_fde[top], minfde6_mm=min(per_mode_fde)))
        recomputed.setdefault(wid, []).append((action, loss['top1_ade_mm']))
    base = acts[0]
    if base['kind'] != 'S0':
        fail('the first action is not S0 at %s' % wid)
    best = window_best(meta['actions'], [base['top1_ade_mm'] - a['top1_ade_mm'] for a in acts])
    chosen = base if best['action'] is None else acts[meta['actions'].index(best['action'])]
    rows.append(dict(window_id=wid, vehicle_day=meta['vehicle_day'], recording_id=meta['key']['recording_id'],
                     acts=acts, chosen=chosen, choice=best['choice']))
del truth

# ---------------------------------------------------------------- ADE consistency against the formal output, bit for bit
formal_rows = {}
with open(rec_path.parent / 'ACTIONS.jsonl', 'rb') as fh:
    for line in fh:
        r = json.loads(line)
        formal_rows.setdefault(r['window_id'], []).append((r['action'], r['losses']['top1_ade_mm']))
if set(formal_rows) != set(recomputed):
    fail('ADE: the scorable window set differs from the formal scoring (%d vs %d)' % (len(recomputed), len(formal_rows)))
n_cmp, max_abs = 0, 0.0
for wid, mine in recomputed.items():
    theirs = formal_rows[wid]
    if len(mine) != len(theirs):
        fail('ADE: action count differs at %s' % wid)
    for (a, v), (b, w) in zip(mine, theirs):
        if a != b:
            fail('ADE: action order differs at %s' % wid)
        n_cmp += 1
        max_abs = max(max_abs, abs(v - w))
        if v != w or repr(v) != repr(w):
            fail('ADE: recomputed top1_ade_mm %r differs from the formal %r at %s %s' % (v, w, wid, json.dumps(a)))
del formal_rows
consistency = dict(action_rows_compared=n_cmp, windows_compared=len(recomputed), all_bit_equal=True,
                   max_abs_difference_mm=max_abs, windows_na=len(na), stored_top1_differs_from_argmax=argmax_differs)
print('ADE_CONSISTENCY', json.dumps(consistency, sort_keys=True), flush=True)


# ---------------------------------------------------------------- means: simple and the registered day-equal aggregate
def mean(v):
    return math.fsum(v) / len(v) if v else None


def day_equal(rs, field):
    if not rs:
        return None
    a = ES.aggregate([{'identity': r['window_id'], 'vehicle_id': r['vehicle_day'], 'date': r['vehicle_day'],
                       'recording_id': r['recording_id'], field: r[field]} for r in rs], field)
    return a['total']


def window_values(sel):
    """Per window: S0 values and the mean over the selected actions, and their differences (action - S0)."""
    vals = []
    for r in rows:
        s0 = r['acts'][0]
        chosen = sel(r)
        if not chosen:
            continue
        v = dict(window_id=r['window_id'], vehicle_day=r['vehicle_day'], recording_id=r['recording_id'])
        for m in ('top1_fde_mm', 'minfde6_mm', 'top1_ade_mm'):
            v['s0_' + m] = s0[m]
            v['a_' + m] = math.fsum(a[m] for a in chosen) / len(chosen)
            v['d_' + m] = v['a_' + m] - v['s0_' + m]
        vals.append(v)
    return vals


groups_out = {
    'S0': lambda r: [r['acts'][0]],
    'D_all': lambda r: [a for a in r['acts'] if a['kind'] == 'D'],
    'R_all': lambda r: [a for a in r['acts'] if a['kind'] == 'R'],
    'registered_choice_best_R_or_abstain': lambda r: [r['chosen']],
}
summary = dict(mark=MARK, seed=seed, formal_sha256=formal.sha256, config_sha256=cfg_sha, scoring_py_sha256=scoring_sha,
               fde_frame_index=FDE_FRAME, fde_time_s=3.0, top1_rule='np.argmax (ties to the lowest index)',
               windows_total=len(formal.windows), windows_scorable=len(rows), windows_na=len(na),
               ade_consistency=consistency,
               choice_counts={c: sum(1 for r in rows if r['choice'] == c) for c in ('replace', 'abstain')},
               note='per window, the action group value is the mean over that group\'s actions in the window; '
                    'windows without the group are left out of that group; d_ = group - S0 on the same windows')
for name, sel in groups_out.items():
    vals = window_values(sel)
    g = dict(windows=len(vals))
    for f in ('s0_top1_fde_mm', 'a_top1_fde_mm', 'd_top1_fde_mm', 's0_minfde6_mm', 'a_minfde6_mm', 'd_minfde6_mm',
              's0_top1_ade_mm', 'a_top1_ade_mm', 'd_top1_ade_mm'):
        g[f + '_simple'] = mean([v[f] for v in vals])
        g[f + '_day_equal'] = day_equal(vals, f)
    summary[name] = g
with open(out / 'WINDOWS_FDE.jsonl', 'x', encoding='utf-8') as fh:
    fh.write(json.dumps({'mark': MARK}, ensure_ascii=False) + '\n')
    for r in rows:
        fh.write(json.dumps(dict(window_id=r['window_id'], vehicle_day=r['vehicle_day'], choice=r['choice'],
                                 acts=[{k: a[k] for k in ('kind', 'top1', 'top1_ade_mm', 'top1_fde_mm', 'minfde6_mm')}
                                       for a in r['acts']]), sort_keys=True) + '\n')
summary['windows_file_sha256'] = fsha(out / 'WINDOWS_FDE.jsonl')
with open(out / 'SUMMARY.json', 'x', encoding='utf-8') as fh:
    json.dump(summary, fh, indent=1, sort_keys=True, ensure_ascii=False)
print('SUMMARY', fsha(out / 'SUMMARY.json'), json.dumps(summary, sort_keys=True, ensure_ascii=False), flush=True)
print('FDE_DONE', seed, flush=True)

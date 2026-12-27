"""Supplement 01 (made by make_sup.py): nothing is applied or joined again, the packages and results of the chain are read.
Checks of the held-out chain on the development ledgers (world of make_world_dev.py): apply, a second computation of every arm window by window without actions.py, then the label join on the package.
usage: python -B check_dev_sup.py APPLY_CODE CHAIN_LOG RESULTS_PKL ROOT      prints PASS / FAIL / FACT lines
Three processes, one per seed, compare; nothing here imports the apply program."""
import copy
import hashlib
import json
import math
import pickle
import struct
import subprocess
import sys
import time
from functools import lru_cache
from multiprocessing import get_context
from pathlib import Path

APPLY, CHAIN_LOG, KEEP, ROOT = (Path(x) for x in sys.argv[1:5])
sys.path[:0] = [str(APPLY)]
import numpy as np  # noqa: E402
from cl162 import features_v1 as FV  # noqa: E402
from wfledger.storage import file_sha, json_new  # noqa: E402

SYSTEMS, K = (20261006, 20261007, 20261008), 31
world = json.loads((ROOT / 'standins.json').read_bytes())
failed, MEMO, t0 = [], {}, time.time()
references = json.loads((ROOT / 'references.json').read_bytes())['systems']


def check(name, ok, detail=''):
    print('%6.0f %s %s %s' % (time.time() - t0, 'PASS' if ok else 'FAIL', name, detail), flush=True)
    if not ok:
        failed.append(name)


def parse_handoff(path):
    data = Path(path).read_bytes()
    size = struct.unpack_from('<Q', data, 8)[0]
    meta, blob = json.loads(data[16:16 + size].decode('ascii')), data[16 + size:]
    return {a['key']: np.frombuffer(blob[a['offset']:a['offset'] + a['nbytes']], dtype=a['dtype']).reshape(a['shape']).copy() for a in meta['arrays']}


def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-x))


def forward(state, z):
    """LayerNorm, 64, SiLU, 32, SiLU, 1 in double precision."""
    z = np.asarray(z, dtype=np.float64)
    h = (z - z.mean(axis=1, keepdims=True)) / np.sqrt(z.var(axis=1, keepdims=True) + 1e-5) * state['net.0.weight'] + state['net.0.bias']
    for layer in (1, 3):
        h = h @ state['net.%d.weight' % layer].astype(np.float64).T + state['net.%d.bias' % layer]
        h = h * sigmoid(h)
    return (h @ state['net.5.weight'].astype(np.float64).T + state['net.5.bias'])[:, 0]


def standard(x, mean, sd, mask):
    z = np.clip((x - mean) / np.where(mask, 1.0, sd), -10, 10)
    z[:, mask] = 0.0
    return z.astype(np.float32)


@lru_cache(None)
def final_arrays(stem):
    meta = json.loads((Path(world['references']['assets_dir']) / (stem + '.json')).read_bytes())
    raw = (Path(world['references']['assets_dir']) / (stem + '.bin')).read_bytes()
    return {a['key']: np.frombuffer(raw, dtype=a['dtype'], count=int(np.prod(a['shape'])), offset=a['offset']).reshape(a['shape']) for a in meta['arrays']}


def count_le(cuts, v):
    return sum(1 for c in cuts if c <= v)


def reference(s, h, wrong_top1=False):
    """Every arm of one seed from the registered formulas, one window at a time."""
    led, out, fields = ledgers[s], {}, {}
    for w in ids:
        x, L = history[w], led[w]
        Y = L['wrong'] if wrong_top1 else L['Y']
        b10, b3 = count_le(h['cmed.p10_cuts'], x['v0']), count_le(h['cmed.p3_cuts'], x['v0'])
        corr = h['cmed.p10_median'][b10] if h['cmed.p10_occupied'][b10] else h['cmed.p3_median'][b3]
        o = out[w] = dict(S0=Y[0], C_med=Y[0] - corr, b10=b10, b3=b3)
        for k in ('N6', 'M1', 'M2', 'S', 'N6_1se'):
            o[k] = o['C_med']
        o.update(N6_step=np.zeros((30, 2)), N6_acted=False, S_acted=False, S_best=-1, N6_ready=False, S_ready=False, P_diff=math.nan, P_del=-1, G_direct=-1, x_H_cv=-1, x_H_cv_tau0=-1, x_G_direct_forced=-1, menu=[], donor=-1)
        if not x['L']:
            continue
        order = sorted(L['p0'], reverse=True)
        top = Y[0]
        s0s = [L['p0'][q] for q in L['kept']] + [order[0] - order[1]] + [top[f][c] for f in (9, 19, 29) for c in (0, 1)]
        ends = np.stack([L['t0'][q][29] for q in L['kept']])
        s0s += [math.sqrt(((ends[:, c] - ends[:, c].mean()) ** 2).mean()) for c in (0, 1)]
        f0 = np.concatenate([x['ctx'], [x['N'] / 100.0, x['L'] / 100.0, x['v0']], s0s])

        def ridge(arm):
            z = [(f0[j] - h[arm + '.mu'][j]) / h[arm + '.safe_sd'][j] if h[arm + '.keep'][j] else 0.0 for j in range(36)]
            return (h[arm + '.ybar'] + sum(z[j] * h[arm + '.beta'][j] for j in range(36))).reshape(30, 2)
        fields[w] = r = ridge('n6')
        V, size, kappa = h['n6.V'][b10], h['n6.b_mm'][b10], h['n6.kappa'][0]

        def step(field, V=V, size=size, b10=b10):                         # bound now: M2 calls it after the loop
            ip = math.fsum((field * V).ravel())
            ok = bool(h['n6.layer_occupied'][b10]) and ip != 0
            return (kappa * size / 1000.0 * math.copysign(1.0, ip) * V if ok else np.zeros((30, 2))), abs(ip), ok
        o['step_of'] = step
        o['N6_step'], score, o['N6_ready'] = step(r)
        o['N6_acted'] = o['N6_ready'] and score > h['n6.tau'][0]
        if o['N6_acted']:
            o['N6'] = o['C_med'] - o['N6_step']
            g = 1000.0 * np.hypot(r[:, 0], r[:, 1]).mean()
            o['M1'] = o['C_med'] - (kappa * size / g * r if g > 0 else o['N6_step'])
        if h['n6_1se.defined'][0] and o['N6_ready'] and score > h['n6_1se.tau'][0]:
            o['N6_1se'] = o['C_med'] - o['N6_step']
        ebar = h['s.lam'][0] * ridge('s')
        size_of = lambda v: 1000.0 * np.hypot(v[..., 0], v[..., 1]).mean(axis=-1)
        swaps = [i for i, a in enumerate(L['acts']) if a['kind'] == 'R']
        gain = size_of(ebar) - size_of(Y[swaps] - Y[0] + ebar)
        j = int(np.argmax(gain))
        o['S_best'], o['S_ready'], o['S_acted'] = swaps[j], True, gain[j] > h['s.tau'][0]
        if o['S_acted']:
            o['S'], o['menu'] = o['C_med'] + Y[swaps[j]] - Y[0], swaps
        mask = h['pdiff.const_mask'].astype(bool)
        z = standard(f0[None, :20], h['pdiff.mean'], h['pdiff.sd'], mask)
        o['P_diff'] = 100.0 * forward({k[12:]: v for k, v in h.items() if k.startswith('pdiff.state.')}, z)[0]
        for name, tau in (('x_H_cv', float(references[str(s)]['H_cv']['tau'])), ('x_H_cv_tau0', 0.0)):
            if x['hcv'][2] is not None and x['hcv'][2] > tau:
                o[name] = next(i for i, a in enumerate(L['acts']) if a['kind'] == 'R' and (a['slot'], a['candidate']) == x['hcv'][:2])
        for policy, table in (('P_del', 'x_o'), ('G_direct', 'x_oi')):
            rec, stem = references[str(s)][policy], '%s_s%d' % (policy, s)
            if (stem, w) not in MEMO:                                       # the same for every handoff of a seed
                sd, state = final_arrays(stem + '_standardizer'), final_arrays(stem + '_weights')
                MEMO[stem, w] = 100.0 * forward(state, standard(x[table].copy(), sd['mean'], sd['sd'], sd['mask'].astype(bool))).astype(np.float64)
            pred = MEMO[stem, w]
            best = int(np.argmax(pred))
            if policy == 'G_direct':
                o['x_G_direct_forced'] = next(i for i, a in enumerate(L['acts']) if a['kind'] == 'R' and (a['slot'], a['candidate']) == (best // x['L'] + 1, best % x['L']))
            o[policy + '_margin'] = float(np.sort(pred)[-1] - np.sort(pred)[-2]) if len(pred) > 1 else math.inf
            if pred[best] > float(rec['tau']):
                slot = best + 1 if policy == 'P_del' else best // x['L'] + 1
                o[policy] = next(i for i, a in enumerate(L['acts']) if a['slot'] == slot and (a['kind'] == 'D' if policy == 'P_del' else a['kind'] == 'R' and a['candidate'] == best % x['L']))
    for w in fields:                                                    # M2: the nearest replaceable window of the same speed third and another day
        me = out[w]
        members = [c for c in fields if out[c]['b3'] == me['b3'] and c != w and history[c]['day'] != history[w]['day']]
        seq = sorted(members + [w], key=lambda c: (1.0 + history[c]['v0'], c.encode()))
        if members:
            here = seq.index(w)
            me['donor'] = min(((abs(r - here), r, c) for r, c in enumerate(seq) if c != w))[2]
            st, score, ok = me['step_of'](fields[me['donor']])
            if ok and score > h['n6.tau'][0]:
                me['M2'] = me['C_med'] - st
    for control, ready, acted in (('WN6', 'N6_ready', 'N6_acted'), ('WS', 'S_ready', 'S_acted')):
        pool = sorted([w for w in ids if out[w][ready]], key=lambda w: (-out[w]['P_diff'], w.encode()))
        quota = {}
        for w in ids:
            quota[history[w]['rec']] = quota.get(history[w]['rec'], 0) + bool(out[w][acted])
        chosen = set(pool[:sum(quota.values())])
        by_rec = {r: [w for w in pool if history[w]['rec'] == r][:q] for r, q in quota.items()}
        short = any(len(by_rec[r]) < q for r, q in quota.items())
        for w in ids:
            out[w][control + '_system'] = w in chosen
            out[w][control + '_recording'] = not short and w in by_rec[history[w]['rec']]
        out[control] = short
    return out


DIFFER = {}


def compare(s, ref, pkg):
    """Names of the arrays that differ between the package and the reference."""
    with np.load(pkg / ('system_%d.npz' % s)) as z:
        a = {k: z[k] for k in z.files}
    order = [w['window_id'] for w in json.loads((pkg / 'common.json').read_bytes())['windows']]
    bad = {}
    DIFFER.clear()
    for e, w in enumerate(order):
        o = ref[w]
        for k in ('S0', 'C_med', 'N6', 'N6_step', 'S', 'M1', 'M2') + (('N6_1se',) if 'N6_1se' in a else ()):
            if not np.abs(a[k][e] - o[k]).max() <= 1e-11:
                bad[k] = bad.get(k, 0) + 1
        for k in ('N6_acted', 'S_acted', 'WN6_system', 'WN6_recording', 'WS_system', 'WS_recording', 'S_best', 'P_del', 'G_direct', 'x_H_cv', 'x_H_cv_tau0', 'x_G_direct_forced'):
            if a[k][e] != o[k]:
                DIFFER.setdefault(k, []).append(e)
                bad[k] = bad.get(k, 0) + 1
        if a['menu_rows'][a['menu_offsets'][e]:a['menu_offsets'][e + 1]].tolist() != o['menu']:
            bad['menu'] = bad.get('menu', 0) + 1
        d = int(a['x_M2_donor'][e])
        if (order[d] if d >= 0 else -1) != o['donor']:
            bad['donor'] = bad.get('donor', 0) + 1
        n_cand = history[w]['L']
        if a['x_L_band'][e] != (-1 if not n_cand else 0 if n_cand <= 19 else 1 if n_cand <= 44 else 2):
            bad['L_band'] = bad.get('L_band', 0) + 1
        if not (math.isnan(o['P_diff']) and math.isnan(a['x_P_diff'][e])) and not abs(a['x_P_diff'][e] - o['P_diff']) <= 0.01:
            bad['P_diff'] = bad.get('P_diff', 0) + 1
    p = a['x_P_diff']
    cut = [float(np.percentile(p[np.isfinite(p)], x)) for x in (20, 40, 60, 80)]
    if a['x_quintile'].tolist() != [1 + sum(c < x for c in cut) if math.isfinite(x) else -1 for x in p.tolist()]:
        bad['quintile'] = 1
    return bad, a, order


def patched(path, changes):
    """The stand-in handoff with a few numbers replaced: same layout, its own digests."""
    data = Path(path).read_bytes()
    size = struct.unpack_from('<Q', data, 8)[0]
    meta, blob = json.loads(data[16:16 + size].decode('ascii')), bytearray(data[16 + size:])
    for a in meta['arrays']:
        if a['key'] in changes:
            blob[a['offset']:a['offset'] + a['nbytes']] = np.full(a['shape'], changes.pop(a['key']), dtype=a['dtype']).tobytes()
    assert not changes
    meta['blob_sha256'] = hashlib.sha256(bytes(blob)).hexdigest()
    text = json.dumps(meta, sort_keys=True, separators=(',', ':')).encode('ascii')
    assert len(text) <= size
    return data[:16] + text.ljust(size) + bytes(blob)


def run(name):
    c = world['cases'][name]
    out, began = ROOT / 'runs' / name, time.time()
    rc = subprocess.run([sys.executable, '-I', '-B', str(APPLY / 'mtr_apply.py'), c['config'], c['sha256'], str(out)]).returncode
    reason = json.loads((out / 'failure.json').read_bytes())['reason'] if (out / 'failure.json').exists() else ''
    print('%6.0f COST apply %s rc %d seconds %.0f' % (time.time() - t0, name, rc, time.time() - began), flush=True)
    return rc, reason, (out / 'package/PACKAGE.json').exists(), out


def run_all(names):
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(2) as pool:
        return dict(zip(names, pool.map(run, names)))


def load_history():
    attributes = {}
    for line in (ROOT / 'attributes.csv').read_text(encoding='utf-8').splitlines()[1:]:
        _, key, rec, day, city = line.split(',')
        attributes[key] = (rec, day, city)
    names = [json.loads(line)['window_id'] for line in (ROOT / 'inputs/WINDOWS.jsonl').read_text().splitlines()]
    with get_context('fork').Pool(8) as pool:
        rows = pool.map(one_history, [(w, attributes) for w in names], chunksize=20)
    return names, dict(zip(names, rows))


def one_history(task):
    w, attributes = task
    ctx_pos = [FV.X_O_NAMES.index('ctx_' + x) for x in FV.CTX_NAMES]
    d = ROOT / 'inputs/windows' / w
    meta = json.loads((d / 'INPUT.json').read_bytes())['windows'][0]['meta']
    with np.load(d / 'history.npz') as z:
        arrays = {k: z[k] for k in ('s0_obj_trajs', 's0_obj_trajs_mask', 'cand_obj_trajs', 'cand_obj_trajs_mask')}
    key = meta['window_key']
    rec, day, city = attributes['%s|%d|ego' % (key['recording_id'], key['anchor_us'])]
    occupied = sum(x is not None for x in meta['slot_ids']) - 1
    row = dict(rec=rec, day=(city, day), L=len(meta['cand_ids']), N=occupied + len(meta['cand_ids']), v0=math.hypot(float(arrays['s0_obj_trajs'][0, 20, 35]), float(arrays['s0_obj_trajs'][0, 20, 36])))
    if row['L']:
        ft = FV.window_features(dict(arrays, slot_ids=meta['slot_ids'], cand_ids=meta['cand_ids'], N_w=row['N'], L_w=row['L']))
        hv = FV.hcv_window(arrays['s0_obj_trajs'], arrays['s0_obj_trajs_mask'], arrays['cand_obj_trajs'], arrays['cand_obj_trajs_mask'])
        row.update(hcv=(hv['o_star'], hv['i_star'], hv['s_w']), x_o=ft['x_o'], x_oi=ft['x_oi'], ctx=ft['x_o'][0][ctx_pos])
    return row


def ledger_rows(s):
    """Top-1 of every action from the raw shards: the most probable query, the lowest number on a tie."""
    index = json.loads(Path(world['formal'][str(s)]['index_dir'], 'INDEX.json').read_bytes())
    out, g = {}, np.random.default_rng(20261226)
    for r in index['windows']:
        with np.load(Path(world['formal'][str(s)]['index_dir']).parent / r['file']) as z:
            t, p, kept = z['traj'], z['probs'].astype(np.float64), z['kept_ids']
        a = np.arange(len(p))
        top = (p == p.max(1, keepdims=True)).argmax(1)
        out[r['window_id']] = dict(Y=t[a, top].astype(np.float64), p0=p[0], t0=t[0].astype(np.float64), kept=kept[0], acts=r['actions'], wrong=t[a, kept[:, 0]].astype(np.float64),
                                   same=int((kept[:, 0] == top).sum()), n=len(p))
        if s == SYSTEMS[0]:                                               # two faults that are faults on a ledger whose kept list is in the order of the probabilities
            out[r['window_id']].update(second=t[a, kept[:, 1]].astype(np.float64), shuffled=t[a, g.permuted(kept, axis=1)[:, 0]].astype(np.float64))
    return out


def seed_job(s):
    """Everything of one seed; returns lines to print and the arms' losses against the constructed labels."""
    lines, arms, began = [], {}, time.time()
    global ledgers
    ledgers = {s: ledger_rows(s)}
    lines.append(('FACT', 'seed %d raw shards read' % s, 'seconds %.0f' % (time.time() - began)))
    truth = np.load(ROOT / 'oracle/truth.npz')
    y = dict(zip(truth['window_id'].tolist(), truth['y'].astype(np.float64)))
    for state in ('good', 'partial', 'edge'):
        pkg = packages[state]
        h = parse_handoff(ROOT / 'fit' / (HANDOFF[state] % s))
        ref = reference(s, h)
        bad, a, order = compare(s, ref, pkg)
        if state == 'edge':
            gaps = [abs(a[score][e] - h[tau][0]) for gate, score, tau in (('N6_acted', 'x_N6_score', 'n6.tau'), ('S_acted', 'x_S_score', 's.tau')) for e in DIFFER.get(gate, [])]
            lines.append((all(g == 0.0 for g in gaps), 'A3 edge seed %d: gates differ only where the score is the threshold' % s, '%d such windows' % len(gaps)))
            continue
        lines.append((not bad, 'A3 A4 A5 %s seed %d equals the window-by-window reference' % (state, s), str(bad)))
        short = body[state]['unavailable'][str(s)]
        want = (['N6-1se'] if not h['n6_1se.defined'][0] else []) + (['W-N6-recording'] if ref['WN6'] else []) + (['W-S-recording'] if ref['WS'] else [])
        lines.append((sorted(short) == sorted(want), 'A3 %s seed %d unavailable arms' % (state, s), str(short)))
        counts = {k: int(np.sum(a[k])) if a[k].dtype == bool else int((a[k] >= 0).sum()) for k in ('N6_acted', 'S_acted', 'WN6_system', 'WS_system', 'WS_recording', 'P_del', 'G_direct', 'x_M2_acted', 'x_H_cv', 'x_H_cv_tau0')}
        lines.append(('FACT', 'arms %s %d' % (state, s), json.dumps(counts)))
        d = lambda v, w: np.hypot(*(v - y[w]).T)
        for name, key in (('S0', 'S0'), ('C-med', 'C_med'), ('N6', 'N6'), ('M1', 'M1'), ('M2', 'M2'), ('N6-1se', 'N6_1se'), ('S', 'S')):
            arms[state, name] = np.array([[1000.0 * math.fsum(d(ref[w][key], w).tolist()) / 30, 1000.0 * d(ref[w][key], w)[29]] for w in order])
        if state == 'partial' and s == SYSTEMS[0]:                                                  # the comparison must see each of these faults
            scores, sgain = (sorted(x for x in a[k] if math.isfinite(x)) for k in ('x_N6_score', 'x_S_score'))
            for name, key, value in (('n6.kappa', 'n6.kappa', h['n6.kappa'] * 1.5), ('n6.tau', 'n6.tau', np.array([scores[len(scores) // 3] if h['n6.tau'][0] > scores[len(scores) // 2] else scores[-len(scores) // 3]])),
                                     ('s.lam', 's.lam', h['s.lam'] * 0.5 + 0.1), ('s.tau', 's.tau', np.array([sgain[len(sgain) // 3] if h['s.tau'][0] > sgain[len(sgain) // 2] else sgain[-len(sgain) // 3]])),
                                     ('cmed', 'cmed.p10_median', h['cmed.p10_median'] + 1e-6)):
                found = compare(s, reference(s, dict(h, **{key: value})), pkg)[0]
                lines.append((bool(found), 'SELFTEST %s is seen' % name, str(found)))
            found = compare(s, reference(s, h, wrong_top1=True), pkg)[0]
            same, n = (sum(r[k] for r in ledgers[s].values()) for k in ('same', 'n'))
            lines.append((same == n and not found, 'S1 the fault as first written changes nothing on this ledger', 'kept position 0 is the top-1 in %d of %d actions; arrays that differ %s' % (same, n, found)))
            plain = ledgers[s]
            for tag, key, name in (('S2', 'second', 'top1 = kept position 1'), ('S3', 'shuffled', 'top1 = position 0 of a shuffled kept list')):
                ledgers[s] = {w: dict(r, wrong=r[key]) for w, r in plain.items()}
                want = sum(float(np.abs(r[key][0] - r['Y'][0]).max()) > 1e-11 for r in plain.values())
                found = compare(s, reference(s, h, wrong_top1=True), pkg)[0]
                lines.append((found.get('S0', 0) == want > 0, '%s SELFTEST %s is seen' % (tag, name), 'windows whose reference trajectory really changed %d; seen %s' % (want, found)))
            ledgers[s] = plain
    per_action = {w: np.stack([(1000.0 * np.hypot(*np.moveaxis(r['Y'] - y[w], -1, 0))).mean(axis=1), 1000.0 * np.hypot(*(r['Y'][:, 29] - y[w][29]).T)]) for w, r in ledgers[s].items()}
    lines.append(('FACT', 'seed %d done' % s, 'seconds %.0f' % (time.time() - began)))
    return s, lines, arms, per_action, order


HANDOFF = dict(good='HANDOFF_%d.bin', partial='partial_%d.bin', edge='edge_%d.bin')
packages, body = {}, {}
for name in ('good', 'partial', 'edge'):
    packages[name] = ROOT / 'runs' / name / 'package'
    body[name] = json.loads((packages[name] / 'PACKAGE.json').read_bytes())
natural, history = load_history()
ids = sorted(history, key=lambda s: s.encode())
print('%6.0f FACT histories %d windows, %d replaceable' % (time.time() - t0, len(ids), sum(bool(r['L']) for r in history.values())), flush=True)
ledgers = {}
if KEEP.exists():
    results = pickle.loads(KEEP.read_bytes())
else:
    with get_context('fork').Pool(3) as pool:
        results = {r[0]: r[1:] for r in pool.map(seed_job, SYSTEMS, chunksize=1)}
    with open(KEEP, 'xb') as f:
        pickle.dump(results, f)
for s in SYSTEMS:
    for ok, name, detail in results[s][0]:
        print('%6.0f FACT %s %s' % (time.time() - t0, name, detail), flush=True) if ok == 'FACT' else check(name, ok, detail)
order = results[SYSTEMS[0]][3]
check('A7 package order is the ledger order and not the window_id order', order == natural and order != ids)
print('%6.0f FACT waiting for the end of the chain' % (time.time() - t0), flush=True)
for _ in range(600):
    said = CHAIN_LOG.read_text(encoding='utf-8')
    if 'CHAIN_END' in said:
        break
    time.sleep(30)
check('A6 joins run to the end (the line of the chain itself)', ' PASS A6 joins run to the end' in said and 'CHAIN_END' in said)
out1, out2, out3 = (ROOT / 'runs' / x for x in ('join_r1_good', 'join_r2_good', 'join_r2_partial'))
if not failed:
    check('J1 the second revision leaves every registered result byte for byte', (out1 / 'RESULTS.json').read_bytes() == (out2 / 'RESULTS.json').read_bytes())
    worst, worst_end, worst_action, worst_action_end, equal, count = 0.0, 0.0, 0.0, 0.0, True, 0
    for state, out in (('good', out2), ('partial', out3)):
        for s in SYSTEMS:
            with np.load(out / 'scores' / ('formal_%d.npz' % s)) as z:
                new = {k: z[k] for k in z.files}
            if state == 'good':
                with np.load(out1 / 'scores' / ('formal_%d.npz' % s)) as z:
                    old = {k: z[k] for k in z.files}
                equal &= old['scalars'].tobytes() == new['scalars'][:5].tobytes() and old['arms'].tobytes() == new['arms'].tobytes() and old['offsets'].tobytes() == new['offsets'].tobytes() and new['scalar_names'].tolist() == old['scalar_names'].tolist() + ['top1_endpoint_3s_mm']
            mine = np.concatenate([results[s][2][w] for w in order], axis=1)
            worst_action = max(worst_action, float(np.abs(mine[0] - new['scalars'][0]).max()))
            worst_action_end = max(worst_action_end, float(np.abs(mine[1] - new['scalars'][5]).max()))
            count += mine.shape[1]
            names = new['arm_names'].tolist()
            for name in names:
                if (state, name) in results[s][1]:
                    v = results[s][1][state, name]
                    worst, worst_end = max(worst, float(np.abs(new['arms'][names.index(name)] - v[:, 0]).max())), max(worst_end, float(np.abs(new['arms_endpoint_3s_mm'][names.index(name)] - v[:, 1]).max()))
    check('J2 all five earlier scalars and the arms are the same bytes in both revisions', equal)
    check('J3 action losses equal the second computation', worst_action < 1e-8 and worst_action_end < 1e-8, '%d actions, largest difference %.3g mm, endpoint %.3g mm' % (count, worst_action, worst_action_end))
    check('J4 arm losses equal the second computation', worst < 1e-8 and worst_end < 1e-8, 'largest difference %.3g mm, endpoint %.3g mm' % (worst, worst_end))
    said = json.loads((out2 / 'SCORES.json').read_bytes())['descriptive_fields']
    check('J5 the endpoint numbers are marked descriptive and stay out of the statistics', all(v.startswith('描述用') for v in said.values()) and 'endpoint' not in (out2 / 'RESULTS.json').read_text(encoding='utf-8'))
print('RESULT: %s' % ('PASS' if not failed else 'FAIL ' + '; '.join(failed)))
raise SystemExit(bool(failed))

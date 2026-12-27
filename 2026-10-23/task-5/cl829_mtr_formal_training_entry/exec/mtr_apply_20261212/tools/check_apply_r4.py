"""Checks of the MTR apply step on the synthetic world.  Runs every config, recomputes every arm window by window without actions.py,
then runs join_mtr.py on the produced package.  usage: python -B check_apply.py APPLY_CODE JOIN_CODE ROOT      prints PASS / FAIL lines"""
import copy
import hashlib
import json
import math
import struct
import subprocess
import sys
from pathlib import Path

APPLY, JOIN, ROOT = (Path(x) for x in sys.argv[1:4])
sys.path[:0] = [str(APPLY)]
import numpy as np  # noqa: E402
from cl162 import features_v1 as FV  # noqa: E402
from wfledger.storage import canonical, file_sha, json_new  # noqa: E402

SYSTEMS, K = (20261006, 20261007, 20261008), 31
world = json.loads((ROOT / 'standins.json').read_bytes())
failed = []


def check(name, ok, detail=''):
    print('%s %s %s' % ('PASS' if ok else 'FAIL', name, detail), flush=True)
    if not ok:
        failed.append(name)


# ---------------------------------------------------------------- A8-A10: every config
def run(name):
    c = world['cases'][name]
    out = ROOT / 'runs' / name
    rc = subprocess.run([sys.executable, '-I', '-B', str(APPLY / 'mtr_apply.py'), c['config'], c['sha256'], str(out)]).returncode
    reason = json.loads((out / 'failure.json').read_bytes())['reason'] if (out / 'failure.json').exists() else ''
    return rc, reason, (out / 'package/PACKAGE.json').exists(), out


REASON = dict(no_real='real mode is not released', code_digest='code manifest digest', probe_declared='denied probe lies inside', probe_missing='no denied probe', digest_binding='digest differs: binding',
              digest_handoff='digest differs: HANDOFF', digest_receipt='digest differs: RECEIPT', swapped_binding='receipt names another', swapped_handoff='receipt names another', swapped_receipt='fit receipt',
              ledger_swapped='ledger header', ledger_certificate='ledger header', ledger_other_checkpoint='different checkpoints', ledger_scientific='ledger header', ledger_short='cover different windows',
              split_heldout='does not belong to this mode', inputs_other_bytes='ledger header', attributes_short='cover different windows', policy_other_seed='G_direct_s20261007_standardizer', identity_swapped='identity index differs')
packages = {}
for name in world['cases']:
    rc, reason, made, out = run(name)
    if name.startswith('good'):
        check('run ' + name, rc == 0 and made, 'rc %d %s' % (rc, reason))
        packages[name] = out / 'package'
    else:
        check('A9 refuses ' + name, rc == 2 and not made and REASON[name] in reason, 'rc %d: %s' % (rc, reason[:150]))
if failed:
    print('RESULT: FAIL ' + '; '.join(failed))
    raise SystemExit(1)
body = {k: json.loads((p / 'PACKAGE.json').read_bytes()) for k, p in packages.items()}
check('A10 same config, same bytes', file_sha(packages['good'] / 'PACKAGE.json') == file_sha(packages['good_again'] / 'PACKAGE.json'))
check('A10 worker count changes nothing', body['good']['files'] == body['good_two_workers']['files'])
check('A8 the probe is an ordinary readable file outside the boundary', (ROOT / 'outside/probe.txt').read_text() != '')
check('A8 boundary recorded', any(json.loads(x)['step'] == 'boundary' and json.loads(x)['landlock_abi'] >= 3 for x in (ROOT / 'runs/good/events.jsonl').read_text().splitlines()))


# ---------------------------------------------------------------- independent reference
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


def final_arrays(stem):
    meta = json.loads((Path(world['references']['assets_dir']) / (stem + '.json')).read_bytes())
    raw = (Path(world['references']['assets_dir']) / (stem + '.bin')).read_bytes()
    return {a['key']: np.frombuffer(raw, dtype=a['dtype'], count=int(np.prod(a['shape'])), offset=a['offset']).reshape(a['shape']) for a in meta['arrays']}


attributes = {}
for line in (ROOT / 'attributes.csv').read_text(encoding='utf-8').splitlines()[1:]:
    _, key, rec, day, city = line.split(',')
    attributes[key] = (rec, day, city)
history = {}
ctx_pos = [FV.X_O_NAMES.index('ctx_' + x) for x in FV.CTX_NAMES]
for line in (ROOT / 'inputs/WINDOWS.jsonl').read_text().splitlines():
    w = json.loads(line)['window_id']
    d = ROOT / 'inputs/windows' / w
    meta = json.loads((d / 'INPUT.json').read_bytes())['windows'][0]['meta']
    with np.load(d / 'history.npz') as z:
        arrays = {k: z[k] for k in z.files}
    key = meta['window_key']
    rec, day, city = attributes['%s|%d|ego' % (key['recording_id'], key['anchor_us'])]
    occupied = sum(x is not None for x in meta['slot_ids']) - 1
    row = dict(rec=rec, day=(city, day), L=len(meta['cand_ids']), N=occupied + len(meta['cand_ids']), v0=math.hypot(float(arrays['s0_obj_trajs'][0, 20, 35]), float(arrays['s0_obj_trajs'][0, 20, 36])))
    if row['L']:
        ft = FV.window_features(dict(arrays, slot_ids=meta['slot_ids'], cand_ids=meta['cand_ids'], N_w=row['N'], L_w=row['L']))
        hv = FV.hcv_window(arrays['s0_obj_trajs'], arrays['s0_obj_trajs_mask'], arrays['cand_obj_trajs'], arrays['cand_obj_trajs_mask'])
        row.update(hcv=(hv['o_star'], hv['i_star'], hv['s_w']), x_o=ft['x_o'], x_oi=ft['x_oi'], ctx=ft['x_o'][0][ctx_pos])
    history[w] = row
ids = sorted(history, key=lambda s: s.encode())
natural = [json.loads(line)['window_id'] for line in (ROOT / 'inputs/WINDOWS.jsonl').read_text().splitlines()]


def ledger_rows(s):
    index = json.loads(Path(world['formal'][str(s)]['index_dir'], 'INDEX.json').read_bytes())
    out = {}
    for r in index['windows']:
        with np.load(Path(world['formal'][str(s)]['index_dir']).parent / r['file']) as z:
            t, p, kept = z['traj'].astype(np.float64), z['probs'].astype(np.float64), z['kept_ids']
        top = [min(q for q in range(64) if p[a, q] == p[a].max()) for a in range(len(p))]
        out[r['window_id']] = dict(Y=np.stack([t[a, top[a]] for a in range(len(top))]), p0=p[0], t0=t[0], kept=kept[0], acts=r['actions'], wrong=np.stack([t[a, kept[a, 0]] for a in range(len(top))]))
    return out


ledgers = {s: ledger_rows(s) for s in SYSTEMS}
references = json.loads((ROOT / 'references.json').read_bytes())['systems']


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
        gain = [size_of(ebar) - size_of(Y[i] - Y[0] + ebar) for i in swaps]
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
            sd, state = final_arrays(stem + '_standardizer'), final_arrays(stem + '_weights')
            pred = 100.0 * forward(state, standard(x[table].copy(), sd['mean'], sd['sd'], sd['mask'].astype(bool))).astype(np.float64)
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


DIFFER = {}                       # windows behind each differing decision of the last comparison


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


# thresholds inside the score ranges of the good run: every gate acts on a part of the windows
for state, shift in (('partial', 1), ('edge', 0)):
    cfg = json.loads(Path(world['cases']['good']['config']).read_bytes())
    for s, (q6, qs, q1) in zip(SYSTEMS, ((0.5, 0.6, 0.75), (0.3, 0.5, 0.6), (0.8, 0.2, None))):
        with np.load(packages['good'] / ('system_%d.npz' % s)) as z:
            n6, sw = (np.sort(z[k][np.isfinite(z[k])]) for k in ('x_N6_score', 'x_S_score'))
        at = lambda v, q: (v[int(q * len(v))] + v[int(q * len(v)) + shift]) / 2
        assert not shift or min(np.diff(v)[int(q * len(v))] for v, q in ((n6, q6), (sw, qs))) > 1e-6
        changes = {'s.tau': at(sw, qs)}
        changes.update({k: at(n6, q6) for k in ('n6.tau', 'm1.ref_n6_tau', 'm2.ref_n6_tau')})
        if q1:
            changes['n6_1se.tau'] = at(n6, q1)
        data = patched(ROOT / 'fit' / ('HANDOFF_%d.bin' % s), changes)
        receipt = dict(json.loads((ROOT / 'fit' / ('RECEIPT_%d.json' % s)).read_bytes()), handoff_sha256=hashlib.sha256(data).hexdigest())
        (ROOT / 'fit' / ('%s_%d.bin' % (state, s))).write_bytes(data)
        json_new(ROOT / 'fit' / ('%s_receipt_%d.json' % (state, s)), receipt)
        cfg['systems'][str(s)].update({k: dict(path=str(ROOT / 'fit' / f), sha256=file_sha(ROOT / 'fit' / f)) for k, f in (('handoff', '%s_%d.bin' % (state, s)), ('receipt', '%s_receipt_%d.json' % (state, s)))})
    path = ROOT / 'configs' / (state + '.json')
    json_new(path, cfg)
    world['cases'][state] = dict(config=str(path), sha256=file_sha(path))
    rc, reason, made, out = run(state)
    check('run ' + state, rc == 0 and made, 'rc %d %s' % (rc, reason))
    packages[state] = out / 'package'
    body[state] = json.loads((packages[state] / 'PACKAGE.json').read_bytes())
HANDOFF = dict(good='HANDOFF_%d.bin', partial='partial_%d.bin', edge='edge_%d.bin')
order = None
acted_total = {}
REFERENCE = {}
for state, s in [(x, s) for x in ('good', 'partial') for s in SYSTEMS]:
    pkg = packages[state]
    h = parse_handoff(ROOT / 'fit' / (HANDOFF[state] % s))
    ref = REFERENCE[state, s] = reference(s, h)
    bad, a, order = compare(s, ref, pkg)
    check('A3 A4 A5 %s seed %d equals the window-by-window reference' % (state, s), not bad, str(bad))
    short = body[state]['unavailable'][str(s)]
    want = (['N6-1se'] if not h['n6_1se.defined'][0] else []) + (['W-N6-recording'] if ref['WN6'] else []) + (['W-S-recording'] if ref['WS'] else [])
    check('A3 %s seed %d unavailable arms' % (state, s), sorted(short) == sorted(want), str(short))
    counts = {k: int(np.sum(a[k])) if a[k].dtype == bool else int((a[k] >= 0).sum()) for k in ('N6_acted', 'S_acted', 'WN6_system', 'WS_system', 'WS_recording', 'P_del', 'G_direct', 'x_M2_acted', 'x_H_cv', 'x_H_cv_tau0')}
    print('FACT', state, s, json.dumps(counts), 'closest policy margin %.3g' % min(ref[w][k + '_margin'] for w in ids if history[w]['L'] for k in ('P_del', 'G_direct')))
    for k, v in counts.items():
        acted_total[k] = acted_total.get(k, 0) + (state == 'partial' and 0 < v < sum(history[w]['L'] > 0 for w in ids))
    if state == 'partial' and s == SYSTEMS[0]:                                                  # the comparison must see each of these faults
        faults = {}
        scores = sorted(x for x in a['x_N6_score'] if math.isfinite(x))
        sgain = sorted(x for x in a['x_S_score'] if math.isfinite(x))
        for name, key, value in (('n6.kappa', 'n6.kappa', h['n6.kappa'] * 1.5), ('n6.tau', 'n6.tau', np.array([scores[len(scores) // 3] if h['n6.tau'][0] > scores[len(scores) // 2] else scores[-len(scores) // 3]])),
                                 ('s.lam', 's.lam', h['s.lam'] * 0.5 + 0.1), ('s.tau', 's.tau', np.array([sgain[len(sgain) // 3] if h['s.tau'][0] > sgain[len(sgain) // 2] else sgain[-len(sgain) // 3]])),
                                 ('cmed', 'cmed.p10_median', h['cmed.p10_median'] + 1e-6)):
            faults[name] = compare(s, reference(s, dict(h, **{key: value})), pkg)[0]
        faults['top1 = kept position 0'] = compare(s, reference(s, h, wrong_top1=True), pkg)[0]
        for name, found in faults.items():
            check('SELFTEST %s is seen' % name, bool(found), str(found))
for s in SYSTEMS:
    h = parse_handoff(ROOT / 'fit' / (HANDOFF['edge'] % s))
    _, a, _ = compare(s, reference(s, h), packages['edge'])
    gaps = [abs(a[score][e] - h[tau][0]) for gate, score, tau in (('N6_acted', 'x_N6_score', 'n6.tau'), ('S_acted', 'x_S_score', 's.tau')) for e in DIFFER.get(gate, [])]
    check('A3 edge seed %d: gates differ only where the score is the threshold' % s, all(g == 0.0 for g in gaps), '%d such windows' % len(gaps))
check('A3 partial: some replaceable windows act and some abstain, all seeds', all(acted_total[k] == 3 for k in ('N6_acted', 'S_acted', 'WN6_system', 'WS_system', 'x_M2_acted')), str(acted_total))
check('A7 package order is the ledger order and not the window_id order', order == natural and order != ids)

# ---------------------------------------------------------------- A6: the join on this package
truth = np.load(ROOT / 'oracle/truth.npz')
y = dict(zip(truth['window_id'].tolist(), truth['y'].astype(np.float64)))


def join(name, root):
    manifest = file_sha(root / 'PACKAGE.json')
    b = dict(approval_sha256=file_sha(ROOT / 'approval.md'), a1_manifest_sha256=manifest, heldout_h5_sha256=file_sha(ROOT / 'labels.h5'), dev_h5_path=str(ROOT / 'none.h5'), dev_h5_sha256='0' * 64,
             dev_cache_windows_sha256='0' * 64, standin_root=str(ROOT))
    json_new(ROOT / 'configs' / (name + '_binding.json'), b)
    release = ROOT / 'configs' / (name + '_release.md')
    release.write_text('synthetic release\nseal_manifest_sha256: %s\nheldout_h5_sha256: %s\n' % (manifest, b['heldout_h5_sha256']))
    cfg = dict(mode='rehearsal', code_sha256sums=world['join_code_sha256sums'], package=str(root), package_manifest_sha256=manifest, delta_lock=dict(path=str(ROOT / 'delta.json'), sha256=file_sha(ROOT / 'delta.json')),
               formal=world['formal'], certificate=world['certificate'], workers=8, standin_binding=str(ROOT / 'configs' / (name + '_binding.json')),
               reader=dict(h5=str(ROOT / 'labels.h5'), cache_dir=str(ROOT / 'cache'), cache_windows_sha256=file_sha(ROOT / 'cache/WINDOWS.jsonl'), approval_path=str(ROOT / 'approval.md'),
                           approval_sha256=file_sha(ROOT / 'approval.md'), release_path=str(release), release_sha256=file_sha(release), access_log=str(ROOT / 'log' / (name + '.md')), pc_time=world['pc_time']))
    path = ROOT / 'configs' / (name + '.json')
    json_new(path, cfg)
    out = ROOT / 'runs' / name
    rc = subprocess.run([sys.executable, '-I', '-B', str(JOIN / 'join_mtr.py'), str(path), file_sha(path), str(out)]).returncode
    return rc, out, json.loads((out / 'failure.json').read_bytes())['reason'] if (out / 'failure.json').exists() else ''


def altered(name, edit):
    """Copy of the package with one change and a manifest that fits it."""
    root = ROOT / 'runs' / name
    root.mkdir()
    man = copy.deepcopy(body['good'])
    for f in man['files']:
        (root / f).write_bytes((pkg / f).read_bytes())
    edit(root)
    man['files'] = {f: file_sha(root / f) for f in man['files']}
    json_new(root / 'PACKAGE.json', man)
    return root


for state in ('good', 'partial'):
    rc, out, reason = join('join_' + state, packages[state])
    check('A6 %s: join runs to the end on the package' % state, rc == 0, 'rc %d %s' % (rc, reason))
    if rc:
        continue
    ade = lambda v, w: 1000.0 * math.fsum(np.hypot(*(v - y[w]).T).tolist()) / 30
    worst = 0.0
    for s in SYSTEMS:
        ref = REFERENCE[state, s]
        with np.load(out / 'scores' / ('formal_%d.npz' % s)) as z:
            names, arms = z['arm_names'].tolist(), z['arms']
        for name, key in (('S0', 'S0'), ('C-med', 'C_med'), ('N6', 'N6'), ('M1', 'M1'), ('M2', 'M2'), ('N6-1se', 'N6_1se')):
            if name in names:
                worst = max([worst] + [abs(arms[names.index(name)][e] - ade(ref[w][key], w)) for e, w in enumerate(order)])
    check('A6 %s: window losses of the joined arms equal the reference' % state, worst < 1e-8, 'largest difference %.3g mm' % worst)
    res = json.loads((out / 'RESULTS.json').read_bytes())
    print('FACT join result keys', sorted(res)[:12])


pkg = packages['good']


def sorted_windows(root):
    c = json.loads((root / 'common.json').read_bytes())
    c['windows'].sort(key=lambda w: w['window_id'])
    (root / 'common.json').write_bytes(canonical(c) + b'\n')


rc, _, reason = join('join_sorted', altered('pkg_sorted', sorted_windows))
check('A7 join refuses the window_id order', rc == 2 and bool(reason), reason[:120])


def one_byte(root):
    p = root / ('system_%d.npz' % SYSTEMS[1])
    raw = bytearray(p.read_bytes())
    raw[len(raw) // 2] ^= 1
    p.write_bytes(bytes(raw))


root = altered('pkg_byte', lambda r: None)
one_byte(root)
rc, _, reason = join('join_byte', root)
check('A6 join refuses one changed byte', rc == 2 and 'apply package file differs' in reason, reason[:120])
print('RESULT: %s' % ('PASS' if not failed else 'FAIL ' + '; '.join(failed)))
raise SystemExit(bool(failed))

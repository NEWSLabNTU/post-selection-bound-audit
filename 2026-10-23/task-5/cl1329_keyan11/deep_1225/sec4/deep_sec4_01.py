"""Section 4 of note f5477f2b ("做强第二批"), four cells (research 11, 2026-12-25; 241 only).
Post-hoc description, not a registered result.  Reads stored first-read records only; no truth, label or annotation
file; no stream (neither the CL1156 stream nor the B ledger: every per-action error and key used here is in the records).
Order: coordinator schedule T5\\cl1329_keyan11\\ORDER_TONGCHOU_SEC4_SCHEDULE_V5_20261225.md items 3-4; note lines 42-51.

Inputs (paths and digests from deep_02.py 72d391a8..., loaded by digest from <W>):
  NDPNet, DenseTNT  <root>/restricted/<seed>/actions.jsonl (F0-29 view, action list and action_ade, fold, S_action),
                    <root>/restricted/<seed>/seed.json (gate, bootstrap digest)
  AutoBot           seed/<seed>/ARM_GAINS.csv, window_quantities.csv, SEED_AGGREGATES.json, store_<seed>.npz
                    (top1_ade per action), ledger ACTION_IDENTITIES.jsonl (digest pinned in deep_02; keys only)
  Wayformer         WF-MAIN-CL1313-<ss>-a01/private/REDUCED.bin (arms, b7, rows = slots/outs/J, vars(z)['duals'])
Per window, seed means over the passing seeds; canonical order = NDPNet seed 06 record order.
Items (note section 4):
  1 S1   per cell and support (own replaceable windows; the common 3,247): H, B (calibration gain over native), the gain
         over native of S, N6 and the ten direct corrections (= increment over calibration + B), each / H; A95 bands on
         the registered draw table (ratio band: per draw ratio of means).  Property: per window, stored increment + B
         equals the stored over-native column, for S and N6 (tolerance 1e-3 mm, max printed); must fail: +1 mm on one
         window's stored increment is counted.
  2 S2   S's selected replacement: gain over native in the original menu (no calibration), 0 where S did not act, / H.
         Property: per window and seed, that gain <= H + 1e-9 mm; must fail: with B added the inequality is broken.
         Cells whose records hold S's choice: NDPNet, DenseTNT (F0-29 S_action), AutoBot (S_F0_action_row); Wayformer
         stores none (reduced.py pack keeps gate, W1-W4, duals, placebo only).
  3 S3   per registered outer fold (womd-fold-v1 of the window id, wf16 readers39/features.py scenario_fold; each
         cell's own record fold column is compared with it and reported, FOLD_CELL), the direct correction (of the ten) with the highest mean gain on the other folds;
         S minus it, A95 band (selection fixed, same draws), the arm per fold; check: in-fold choice gives a
         difference not larger.
  4 S4   common 3,247 windows, physical keys ('R', outgoing object id, incoming object id); per model seed-mean action
         errors; pairwise same-winner share, transfer retained (sum g_B(winner of A) / sum H_B), common optimum over
         keys in every model's menu against separate optima; key match counts.  Pairs and sets with DenseTNT go to the
         restricted file.
  5 S5   S and N6 acting counts / own replaceable windows; exact (flag), lower bound (increment != 0) and their gap.
DenseTNT: every line goes to one 0600 file in <O>/densetnt; stdout gets the file's size and digest.  NDPNet, AutoBot,
Wayformer and the three-model cross lines print.
usage: python -I -B deep_sec4_01.py selftest <W> | run <W> <O>"""
import csv
import hashlib
import importlib.util
import io
import json
import math
import os
import sys
import time

import numpy as np

DEEP_SHA = '72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2'
SEEDS = ('20261006', '20261007', '20261008')
MODELS = ('NDPNet', 'DenseTNT', 'AutoBot', 'Wayformer')
PUBLIC = ('NDPNet', 'AutoBot', 'Wayformer')
TEN = ('N1|F0', 'N2|F0', 'N3|F0', 'N4|F0', 'N5|F0', 'N6|F0', 'N6-1se', 'C|F0', 'CG|F0', 'M1')
ARMS = ('S|F0',) + TEN
PROP_TOL = 1e-3
ONE_MM = 1.0
TRUTH_WORDS = ('truth', 'converted', 'heldout', 'held_out', 'groundtruth', 'ground_truth', 'label', 'annotation')
D = None


class Stop(Exception):
    pass


def need(v, msg):
    if not v:
        raise Stop(msg)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def fmt(x):
    if x is None:
        return 'NA'
    if isinstance(x, (bool, np.bool_)):
        return 'yes' if x else 'no'
    if isinstance(x, (int, np.integer)):
        return str(int(x))
    x = float(x)
    return repr(x) if math.isfinite(x) else 'NA'


def load_deep(W):
    p = os.path.join(W, 'deep_02.py')
    with open(p, 'rb') as f:
        b = f.read()
    need(sha(b) == DEEP_SHA, 'deep_02 digest')
    spec = importlib.util.spec_from_file_location('deep02', p)
    mod = importlib.util.module_from_spec(spec)
    sys.modules['deep02'] = mod
    spec.loader.exec_module(mod)
    return mod


def fold_of(wid):
    """features.scenario_fold (wf16 readers39/features.py lines 23-25)."""
    return int(hashlib.sha256(('womd-fold-v1|' + wid).encode('utf-8')).hexdigest(), 16) % 5


class Seed:
    """One seed of one cell, arrays in the record's own window order."""

    def __init__(self):
        self.gate = None
        self.boot = None
        self.ids = []
        self.repl = self.fold = self.H = self.B = None
        self.gain = {}          # arm -> gain over native
        self.prop = {}          # 'S' / 'N6' -> |stored increment + B - stored over-native column|
        self.prop_src = {}      # 'S' / 'N6' -> (stored increment array, B array, stored over-native array)
        self.sel = None         # S's selected replacement: gain over native, 0 where S did not act; None if not stored
        self.s_exact = self.n6_exact = None
        self.n6_agg = None
        self.s_lower = self.n6_lower = None
        self.menu = {}          # window id -> (keys of R actions, e0, R errors), replaceable windows only
        self.dtype_note = ''


def oid(x):
    try:
        return str(int(x))
    except (TypeError, ValueError):
        return str(x)


def keys_of(spec, ident):
    """Physical keys ('R', outgoing object, incoming object) of a window's replacement actions, in stored order.
    T1 and WF: slot i (1..n) outer, candidate j inner (primitives.physical lines 53-58; deep_02.wf_expected)."""
    if spec[0] in ('T1', 'WF'):
        _, slots, outs = spec
        return [('R', oid(slots[i]), oid(outs[j])) for i in range(1, len(slots)) for j in range(len(outs))]
    _, w, R = spec
    x = ident[w]
    acts, sl, ca = x['action_ids'], x['slot_ids'], x['candidate_ids']
    return [('R', oid(sl[acts[j][1]]), oid(ca[acts[j][2]])) for j in R]


def t1_seed(root, seed):
    s = Seed()
    with open(os.path.join(root, 'restricted', seed, 'seed.json'), encoding='utf-8') as f:
        sj = json.load(f)
    need(type(sj['gate']['pass']) is bool, 'T1 gate')
    s.gate = sj['gate']['pass']
    s.boot = sj.get('bootstrap', {}).get('sha')
    H, B, fold, repl, sel, sact, n6a, idx = [], [], [], [], [], [], [], []
    tot = {k: [] for k in ARMS}
    w4, w1 = [], []
    has_sel = None
    with open(os.path.join(root, 'restricted', seed, 'actions.jsonl'), 'rb') as f:
        for line in f:
            if not line.strip():
                continue
            d = json.loads(line)
            l, n = len(d['outside']), len(d['slots']) - 1
            acts, v = d['actions'], d['action_ade']
            need(len(acts) == len(v) == 1 + n + n * l + n, 'T1 physical order')
            need(acts[0][0] == 'S0' and all(a[0] == 'D' for a in acts[1:1 + n]), 'T1 action kinds')
            rb = acts[1 + n:1 + n + n * l]
            need(all(a[0] == 'R' and a[1] == 1 + p // l and a[2] == p % l for p, a in enumerate(rb)) if l else True,
                 'T1 R block order')
            need(all(a[0] == 'O' for a in acts[1 + n + n * l:]), 'T1 O block')
            e0 = float(v[0])
            eR = np.array([float(x) for x in v[1 + n:1 + n + n * l]])
            h = max(0.0, e0 - float(eR.min())) if l else 0.0
            f0 = d['F0-29']
            c = float(f0['C_eval'])
            s.ids.append(d['id'])
            idx.append(int(d['index']))
            fold.append(int(d['fold']))
            repl.append(l >= 1)
            H.append(h)
            B.append(c)
            tot['S|F0'].append(float(f0['S']))
            tot['N6|F0'].append(float(f0['N6']))
            for k in TEN:
                if k != 'N6|F0':
                    tot[k].append(float(f0['other_totals'][k]))
            w4.append(float(f0['W4']))
            w1.append(float(f0['W1']))
            need(type(f0['S_abstain']) is bool, 'T1 S flag')
            a = not f0['S_abstain']
            sact.append(a)
            x = f0.get('N6_abstain', 'absent')
            n6a.append(None if x in ('absent', None) else (not x))
            h_s = 'S_action' in f0
            need(has_sel is None or has_sel == h_s, 'T1 S_action present in some windows only')
            has_sel = h_s
            sa = f0.get('S_action')
            if not h_s:
                sel.append(0.0)
            elif a:
                need(type(sa) is list and len(sa) == 3 and sa[0] == 'R' and l >= 1, 'T1 S_action of an acting window')
                p = (int(sa[1]) - 1) * l + int(sa[2])
                need(0 <= p < n * l and list(rb[p]) == list(sa), 'T1 S_action in the menu')
                sel.append(e0 - float(eR[p]))
            else:
                need(sa is None, 'T1 S_action where S did not act')
                sel.append(0.0)
            if l:
                s.menu[d['id']] = (('T1', tuple(d['slots']), tuple(d['outside'])), e0, eR)
    need(all(a < b for a, b in zip(idx, idx[1:])), 'T1 record order')
    s.repl, s.fold = np.array(repl, dtype=bool), np.array(fold, dtype=np.int64)
    s.H, s.B = np.array(H), np.array(B)
    tot = {k: np.array(x) for k, x in tot.items()}
    s.gain = dict(tot)
    W4, W1 = np.array(w4), np.array(w1)
    s.prop_src = {'N6': (W4, s.B, tot['N6|F0']), 'S': (W1, s.B, tot['S|F0'])}
    s.sel = np.array(sel) if has_sel else None
    s.s_exact = np.array(sact, dtype=bool)
    s.n6_exact = None if any(x is None for x in n6a) else np.array(n6a, dtype=bool)
    s.s_lower, s.n6_lower = W1 != 0.0, W4 != 0.0
    return s


def ab_seed(cfg, seed, ident):
    pa, pw, pg, ps = D.ab_files(cfg['AB_ROOT'], seed)
    with open(pa, encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    with open(pw, encoding='utf-8', newline='') as f:
        wq = {r['window_id']: r for r in csv.DictReader(f)}
    with open(pg, encoding='utf-8') as f:
        agg = json.load(f)
    need(len(rows) == len(wq) == int(agg['n']), 'AB support')
    s = Seed()
    s.gate = agg['gate']['pass']
    need(type(s.gate) is bool, 'AB gate')
    nm = lambda a: a.replace('|', '_')
    g = lambda col: np.array([float(r[col]) for r in rows])
    s.ids = [r['scenario_id'] for r in rows]
    s.repl = np.array([int(r['replaceable']) == 1 for r in rows], dtype=bool)
    Lw = np.array([int(wq[w]['L_w']) for w in s.ids])
    need(np.array_equal(s.repl, Lw >= 1), 'AB replaceable against L_w')
    s.fold = np.array([int(r['fold']) for r in rows], dtype=np.int64)
    s.H = np.array([float(wq[w]['H_top1']) for w in s.ids])
    s.B = g('C_eval_minus_S0_mm')
    tot = {k: g('%s_total_mm' % nm(k)) for k in ARMS}
    inc = {k: g('%s_increment_mm' % nm(k)) for k in ('S|F0', 'N6|F0')}
    s.gain = dict(tot)
    s.prop_src = {'N6': (inc['N6|F0'], s.B, tot['N6|F0']), 'S': (inc['S|F0'], s.B, tot['S|F0'])}
    srow = np.array([int(r['S_F0_action_row']) for r in rows], dtype=np.int64)
    s.s_exact = srow >= 0
    s.n6_agg = int(agg['arms']['acted_counts']['N6|F0'])
    s.s_agg = int(agg['arms']['acted_counts']['S|F0'])
    s.s_lower, s.n6_lower = inc['S|F0'] != 0.0, inc['N6|F0'] != 0.0
    e_s0 = g('S0_ADE_mm')
    with np.load(ps, allow_pickle=False) as z:
        top1_ade, offsets = z['top1_ade'].astype(np.float64), z['offsets'].astype(np.int64)
        wids = json.loads(bytes(z['window_ids_json']).decode('utf-8'))
    need(len(offsets) == len(wids) + 1 and set(wids) == set(s.ids), 'AB store windows')
    spos = {w: i for i, w in enumerate(wids)}
    sel = np.zeros(len(rows))
    bad_s0 = bad_h = 0
    for i, w in enumerate(s.ids):
        x = ident[w]
        e = top1_ade[offsets[spos[w]]:offsets[spos[w] + 1]]
        acts = x['action_ids']
        need(len(e) == len(acts) and acts[0][0] == 0, 'AB store length or S0 first')
        bad_s0 += int(abs(float(e[0]) - e_s0[i]) > PROP_TOL)
        R = [j for j, a in enumerate(acts) if a[0] == 2]
        need((len(R) > 0) == bool(s.repl[i]), 'AB R rows against replaceable')
        if R:
            eR = e[R]
            bad_h += int(abs(max(0.0, float(e[0]) - float(eR.min())) - s.H[i]) > PROP_TOL)
            s.menu[w] = (('AB', w, tuple(R)), float(e[0]), np.asarray(eR, dtype=np.float64))
        else:
            bad_h += int(s.H[i] != 0.0)
        if srow[i] >= 0:
            need(srow[i] < len(acts) and acts[srow[i]][0] == 2, 'AB S row is a replacement')
            sel[i] = float(e[0]) - float(e[srow[i]])
    need(bad_s0 == 0, 'AB store S0 error against ARM_GAINS S0_ADE_mm')
    need(bad_h == 0, 'AB H_top1 against the store')
    s.sel = sel
    return s


def ab_ident(cfg):
    out, dig = None, None
    for seed in SEEDS:
        c = cfg['AUTOBOT'][seed]
        b = D.read_checked(os.path.join(c['dir'], 'ACTION_IDENTITIES.jsonl'), c['identities'], 'AB identities')
        if out is None:
            out, dig = {}, sha(b)
            for line in b.decode('utf-8').splitlines():
                if line.strip():
                    x = json.loads(line)
                    need(x['scenario_id'] not in out, 'AB identity repeated')
                    out[x['scenario_id']] = x
        else:
            need(sha(b) == dig, 'AB identities differ across seeds')
    return out


def wf_seed(cfg, seed):
    z = D.wf_reduced(cfg['WF_ROOT'], seed)
    s_, draw, prelog, zv, loss, pair, stats, mu, receipt, rows, arms, b7 = z
    s = Seed()
    s.gate = zv['gate']['pass']
    need(type(s.gate) is bool and (rows is not None) == s.gate, 'WF gate')
    n = len(b7)
    need(n == len(rows) and arms.shape == (n, 18), 'WF shape')
    col = {k: arms[:, i].astype(np.float64) for i, k in enumerate(D.WF_ARMS + D.WF_PAIRED)}
    du = zv['duals']
    need(type(du) in (tuple, list) and len(du) == 3, 'WF duals structure')
    main = np.asarray(du[0], dtype=np.float64)
    need(main.shape == (n, 8), 'WF duals main shape')
    s.dtype_note = 'arms_dtype=%s duals_dtype=%s' % (arms.dtype, np.asarray(du[0]).dtype)
    s.ids = [x[0] for x in b7]
    L = np.array([int(x[1]) for x in b7])
    s.repl = L >= 1
    s.fold = np.array([fold_of(w) for w in s.ids], dtype=np.int64)
    s.H = np.array([float(x[3]) for x in b7])
    s.B = main[:, 0]
    s.gain = {k: col[k] + s.B for k in ARMS}
    s.prop_src = {'N6': (col['N6|F0'], s.B, main[:, 3]), 'S': (col['S|F0'], s.B, main[:, 6])}
    s.w4_cols = float(np.max(np.abs(col['N6|F0'] - main[:, 2]))), float(np.max(np.abs(col['S|F0'] - main[:, 5])))
    s.sel = None
    s.s_lower, s.n6_lower = col['S|F0'] != 0.0, col['N6|F0'] != 0.0
    bad_h = 0
    for (slots, outs, J, _pw, _mn, _mode), x in zip(rows, b7):
        keys = D.wf_expected(slots, outs)
        need(len(J) == len(keys), 'WF menu length')
        J = np.asarray(J, dtype=np.float64)
        need(abs(float(J[0]) - float(x[2])) <= 1e-9 * max(1.0, abs(float(x[2]))), 'WF J against b7 E')
        R = [j for j, k in enumerate(keys) if k[0] == 'R']
        if R:
            h = max(0.0, float(J[0]) - float(J[R].min()))
            bad_h += int(abs(h - float(x[3])) > PROP_TOL)
            ids = tuple(k for k in slots if k is not None)
            spec = ('WF', ids, tuple(outs))
            need([(k[1], k[2]) for k in (keys[j] for j in R)] ==
                 [(ids[i], o) for i in range(1, len(ids)) for o in outs], 'WF R order')
            s.menu[x[0]] = (spec, float(J[0]), J[R])
        else:
            bad_h += int(float(x[3]) != 0.0)
    need(bad_h == 0, 'WF H against J')
    return s


# ------------------------------------------------------------------------------------------------ computations
def take(s, perm):
    t = Seed()
    t.gate, t.boot, t.dtype_note = s.gate, s.boot, s.dtype_note
    t.ids = [s.ids[i] for i in perm]
    for k in ('repl', 'fold', 'H', 'B', 'sel', 's_exact', 'n6_exact', 's_lower', 'n6_lower'):
        v = getattr(s, k)
        setattr(t, k, None if v is None else v[perm])
    t.gain = {k: v[perm] for k, v in s.gain.items()}
    t.prop_src = {k: tuple(a[perm] for a in v) for k, v in s.prop_src.items()}
    t.n6_agg, t.menu = s.n6_agg, s.menu
    t.s_agg = getattr(s, 's_agg', None)
    t.w4_cols = getattr(s, 'w4_cols', None)
    return t


def align(s, canon):
    pos = {w: i for i, w in enumerate(s.ids)}
    need(set(pos) == set(canon) and len(pos) == len(s.ids), 'window set against the canonical list')
    return take(s, np.array([pos[w] for w in canon], dtype=np.int64))


def prop_check(src, tol=PROP_TOL):
    """(windows over tol, max abs) of |inc + B - total|."""
    inc, b, tot = src
    d = np.abs(inc + b - tot)
    return int((d > tol).sum()), float(d.max()) if len(d) else 0.0


def prop_mustfail(src):
    inc, b, tot = src
    before = prop_check(src)[0]
    inc2 = inc.copy()
    inc2[0] += ONE_MM
    return prop_check((inc2, b, tot))[0] == before + 1


def sel_check(sel, H, B):
    """(windows with sel > H + 1e-9, windows with sel + B > H + 1e-9)."""
    return int((sel > H + 1e-9).sum()), int((sel + B > H + 1e-9).sum())


def choose(G, U, fold, f, oof=True, pick=np.argmax):
    m = U & ((fold != f) if oof else (fold == f))
    if not m.any():
        return None
    return int(pick(np.array([G[k][m].mean() for k in TEN])))


def oof(G, S, U, fold, pick_in=np.argmax):
    """Returns (choices oof per fold, choices in-fold per fold, d_oof per window (NaN off U), point oof, point in)."""
    c_oof = {f: choose(G, U, fold, f, True) for f in range(5)}
    c_in = {f: choose(G, U, fold, f, False, pick_in) for f in range(5)}
    d = np.full(len(S), np.nan)
    d_in = np.full(len(S), np.nan)
    for f in range(5):
        m = U & (fold == f)
        if not m.any():
            continue
        d[m] = S[m] - G[TEN[c_oof[f]]][m]
        d_in[m] = S[m] - G[TEN[c_in[f]]][m]
    return c_oof, c_in, d, float(np.nanmean(d)), float(np.nanmean(d_in))


def cross_window(models, menus, w):
    """menus[m][w] = (keys, e0, eR).  Returns per model H, winner key, gain map, and per pair data."""
    out = {}
    for m in models:
        keys, e0, eR = menus[m][w]
        g = e0 - eR
        j = int(np.argmax(g))
        H = max(0.0, float(g[j]))
        gm = {}
        for k, v in zip(keys, g.tolist()):
            gm[k] = v if k not in gm else max(gm[k], v)
        out[m] = dict(H=H, win=keys[j] if g[j] > 0 else None, g=gm)
    return out


def common_window(per, models, agg=np.mean):
    shared = set.intersection(*[set(per[m]['g']) for m in models])
    sep = float(np.mean([per[m]['H'] for m in models]))
    if not shared:
        return 0.0, sep, 0
    best = max(float(agg([per[m]['g'][k] for m in models])) for k in shared)
    return max(0.0, best), sep, len(shared)


# ------------------------------------------------------------------------------------------------ selftest
def selftest():
    rng = np.random.default_rng(4)
    res = []
    n = 200
    B = rng.normal(size=n)
    inc = rng.normal(size=n)
    src = (inc, B, inc + B)
    res.append(('P1 property holds on consistent columns', prop_check(src)[0] == 0, prop_check(src)))
    res.append(('P2 must fail: +1 mm on one stored increment is counted', prop_mustfail(src), None))
    H = np.abs(rng.normal(size=n)) * 10
    sel = H * rng.uniform(0, 1, size=n)
    Bpos = np.abs(H) + 1.0
    c = sel_check(sel, H, Bpos)
    res.append(('P3 selected gain within H; with B added it breaks', c[0] == 0 and c[1] > 0, c))
    fold = rng.integers(0, 5, size=n)
    U = rng.uniform(size=n) < 0.7
    G = {k: rng.normal(loc=i * 0.1, size=n) for i, k in enumerate(TEN)}
    S = rng.normal(loc=1.0, size=n)
    co, ci, d, po, pi = oof(G, S, U, fold)
    res.append(('P4 in-fold choice gives a difference not larger', pi <= po + 1e-12, (po, pi)))
    co2, ci2, d2, po2, pi2 = oof(G, S, U, fold, pick_in=np.argmin)
    res.append(('P5 must fail: in-fold worst choice gives a larger difference', pi2 > po2, (po2, pi2)))
    res.append(('P6 d is NaN off the support and finite on it', bool(np.isnan(d[~U]).all() and np.isfinite(d[U]).all()),
                None))
    menus = {}
    for m in ('a', 'b', 'c'):
        keys = [('R', '1', str(k)) for k in range(5)] + [('R', m, '9')]
        menus[m] = {'w': (keys, 10.0, rng.uniform(5, 15, size=6))}
    per = cross_window(('a', 'b', 'c'), menus, 'w')
    cm, sp, ns = common_window(per, ('a', 'b', 'c'))
    res.append(('P7 common optimum <= separate optimum, shared keys = 5', cm <= sp + 1e-12 and ns == 5, (cm, sp, ns)))
    for m in menus:
        menus[m]['w'] = (menus[m]['w'][0], 10.0, np.array([4.0, 5, 6, 7, 8, 12]))
    per = cross_window(('a', 'b', 'c'), menus, 'w')
    cm2, sp2, _ = common_window(per, ('a', 'b', 'c'), agg=np.sum)
    res.append(('P8 must fail: summing instead of averaging over models breaks the inequality', cm2 > sp2 + 1e-9,
                (cm2, sp2)))
    keys = [('R', '1', '2'), ('R', '1', '2'), ('R', '3', '4')]
    menus2 = {'a': {'w': (keys, 10.0, np.array([9.0, 1.0, 8.0]))}}
    p2 = cross_window(('a',), menus2, 'w')
    res.append(('P10 repeated key keeps its larger gain, equal to the window optimum when it wins',
                p2['a']['g'][('R', '1', '2')] == 9.0 and p2['a']['win'] == ('R', '1', '2') and p2['a']['H'] == 9.0,
                p2['a']['win']))
    res.append(('P9 fold function: womd-fold-v1 sha256 mod 5 in 0..4',
                all(0 <= fold_of('x%d' % i) < 5 for i in range(50)), None))
    return res


# ------------------------------------------------------------------------------------------------ run
class Sink:
    def __init__(self, out):
        self.out, self.dt = out, []

    def put(self, model, text):
        if 'DenseTNT' in model:
            self.dt.append(text)
        else:
            print(text, flush=True)

    def close(self):
        d = os.path.join(self.out, 'densetnt')
        os.makedirs(d, mode=0o700, exist_ok=True)
        p = os.path.join(d, 'sec4_densetnt.txt')
        b = ('\n'.join(self.dt) + '\n').encode('utf-8')
        fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, 'wb') as f:
            f.write(b)
        print('DT_FILE sec4_densetnt.txt bytes', len(b), 'sha256', sha(b), flush=True)


def band(Tb, j):
    b = D.strict_band(Tb[:, j])
    return 'NA' if b is None else '%s,%s' % (fmt(b[0]), fmt(b[1]))


def rband(Tb, jg, jh):
    with np.errstate(divide='ignore', invalid='ignore'):
        b = D.strict_band(Tb[:, jg] / Tb[:, jh])
    return 'NA' if b is None else '%s,%s' % (fmt(b[0]), fmt(b[1]))


def smean(seeds, get):
    use = [s for s in seeds if s.gate]
    need(use, 'no passing seed')
    return np.mean(np.stack([get(s) for s in use]), axis=0)


def run(cfg, out):
    t0 = time.perf_counter()
    sink = Sink(out)
    raw = {}
    for m in ('NDPNet', 'DenseTNT'):
        root = cfg['NDP_ROOT'] if m == 'NDPNet' else cfg['DT_ROOT']
        raw[m] = [t1_seed(root, s) for s in SEEDS]
        print('LOADED', m, 'seconds', round(time.perf_counter() - t0, 1), flush=True)
    ident = ab_ident(cfg)
    raw['AutoBot'] = [ab_seed(cfg, s, ident) for s in SEEDS]
    print('LOADED AutoBot seconds', round(time.perf_counter() - t0, 1), flush=True)
    raw['Wayformer'] = [wf_seed(cfg, s) for s in SEEDS]
    print('LOADED Wayformer seconds', round(time.perf_counter() - t0, 1), flush=True)
    canon = raw['NDPNet'][0].ids
    n = len(canon)
    need(n == 5858, 'window count')
    R = {m: [align(s, canon) for s in v] for m, v in raw.items()}
    menus_raw = {m: [s.menu for s in v] for m, v in raw.items()}
    del raw
    for m in MODELS:
        need(all(np.array_equal(s.repl, R[m][0].repl) for s in R[m]), 'replaceable set across seeds ' + m)
    fold = np.array([fold_of(w) for w in canon], dtype=np.int64)
    print('FOLD womd-fold-v1 counts=%s' % [int((fold == f).sum()) for f in range(5)], flush=True)
    for m in MODELS:
        src = 'computed_womd-fold-v1' if m == 'Wayformer' else 'record_column'
        print('FOLD_CELL %s source=%s equal_to_womd_fold_v1_by_seed=%s' % (
            m, src, ','.join(fmt(bool(np.array_equal(s.fold, fold))) for s in R[m])), flush=True)
    M = D.build_matrix(n)
    dig = D.matrix_digest(M)
    need(all(s.boot == dig for s in R['NDPNet']), 'registered draw table digest')
    print('MATRIX rows=%d sha256=%s equal_to_ndpnet_records=yes' % (M.shape[0], dig), flush=True)
    common = np.logical_and.reduce([R[m][0].repl for m in MODELS])
    print('COMMON n=%d' % int(common.sum()), flush=True)
    cols, pos = [], {}

    def addcol(key, x, U):
        pos[key] = len(cols)
        cols.append(np.where(U, x, np.nan))

    pts = {}
    for m in MODELS:
        seeds = R[m]
        gates = ''.join('1' if s.gate else '0' for s in seeds)
        own = seeds[0].repl
        sink.put(m, 'S0_CELL %s gates=%s n=%d own=%d common=%d %s' % (m, gates, n, int(own.sum()), int(common.sum()),
                                                                       seeds[0].dtype_note))
        # item 1 property and item 2 checks, per seed
        for s, sd in zip(seeds, SEEDS):
            for arm in ('S', 'N6'):
                c, mx = prop_check(s.prop_src[arm])
                sink.put(m, 'S1_PROP %s %s %s over_tol=%d max_abs_mm=%s tol_mm=%s mustfail=%s' % (
                    m, sd, arm, c, fmt(mx), fmt(PROP_TOL), 'DETECTED' if prop_mustfail(s.prop_src[arm]) else 'MISSED'))
                need(c == 0, 'item 1 property ' + m)
            if getattr(s, 'w4_cols', None) is not None:
                sink.put(m, 'S1_WFCOLS %s %s arms_N6_vs_duals_W4_max=%s arms_S_vs_duals_W1_max=%s' % (
                    m, sd, fmt(s.w4_cols[0]), fmt(s.w4_cols[1])))
            if s.sel is not None:
                a, b = sel_check(s.sel, s.H, s.B)
                sink.put(m, 'S2_CHECK %s %s sel_over_H=%d sel_plus_B_over_H=%d' % (m, sd, a, b))
                need(a == 0, 'item 2 inequality ' + m)
        H = smean(seeds, lambda s: s.H)
        B = smean(seeds, lambda s: s.B)
        G = {k: smean(seeds, lambda s, k=k: s.gain[k]) for k in ARMS}
        sel = None if seeds[0].sel is None else smean(seeds, lambda s: s.sel)
        pts[m] = dict(H=H, B=B, G=G, sel=sel)
        for sup, U in (('own', own), ('common', common)):
            addcol((m, sup, 'H'), H, U)
            addcol((m, sup, 'B'), B, U)
            for k in ARMS:
                addcol((m, sup, k), G[k], U)
            if sel is not None:
                addcol((m, sup, 'sel'), sel, U)
            co, ci, d, po, pi = oof(G, G['S|F0'], U, fold)
            pts[m][sup, 'oof'] = (co, ci, po, pi)
            addcol((m, sup, 'oof'), d, U)
    t1 = time.perf_counter()
    Tb = D.draw_means(M, np.column_stack(cols))
    del M
    print('DRAWS columns=%d seconds=%s' % (len(cols), round(time.perf_counter() - t1, 1)), flush=True)
    for m in MODELS:
        P = pts[m]
        own = R[m][0].repl
        for sup, U in (('own', own), ('common', common)):
            h = float(P['H'][U].mean())
            jh = pos[m, sup, 'H']
            sink.put(m, 'S1_H %s %s n=%d H=%s A95=%s' % (m, sup, int(U.sum()), fmt(h), band(Tb, jh)))
            sink.put(m, 'S1_B %s %s B=%s A95=%s' % (m, sup, fmt(P['B'][U].mean()), band(Tb, pos[m, sup, 'B'])))
            for k in ARMS:
                g = float(P['G'][k][U].mean())
                j = pos[m, sup, k]
                sink.put(m, 'S1_ARM %s %s %s gain=%s A95=%s ratio_to_H=%s ratio_A95=%s' % (
                    m, sup, k, fmt(g), band(Tb, j), fmt(g / h), rband(Tb, j, jh)))
            if P['sel'] is not None:
                g = float(P['sel'][U].mean())
                j = pos[m, sup, 'sel']
                sink.put(m, 'S2_SEL %s %s gain=%s A95=%s ratio_to_H=%s ratio_A95=%s' % (
                    m, sup, fmt(g), band(Tb, j), fmt(g / h), rband(Tb, j, jh)))
            else:
                sink.put(m, 'S2_SEL %s %s NA record_holds_no_S_choice' % (m, sup))
            co, ci, po, pi = P[sup, 'oof']
            sink.put(m, 'S3_OOF %s %s S_minus_oof=%s A95=%s in_fold=%s in_fold_not_larger=%s arms=%s in_fold_arms=%s' % (
                m, sup, fmt(po), band(Tb, pos[m, sup, 'oof']), fmt(pi), fmt(pi <= po + 1e-12),
                ','.join(TEN[co[f]] for f in range(5)), ','.join(TEN[ci[f]] for f in range(5))))
            need(pi <= po + 1e-12, 'item 3 in-fold check ' + m)
        # item 5
        for s, sd in zip(R[m], SEEDS):
            nr = int(own.sum())
            for arm, ex, lo, agg in (('S', s.s_exact, s.s_lower, getattr(s, 's_agg', None)),
                                     ('N6', s.n6_exact, s.n6_lower, s.n6_agg)):
                exact = int(ex.sum()) if ex is not None else agg
                kind = 'flag' if ex is not None else ('aggregate' if agg is not None else 'none')
                lower = int(lo.sum())
                outside = int((lo & ~own).sum())
                gap = None if exact is None else exact - lower
                sink.put(m, 'S5_RATE %s %s %s exact_kind=%s exact=%s lower=%s repl=%d exact_rate=%s lower_rate=%s '
                         'gap=%s lower_outside_repl=%d aggregate=%s' % (
                             m, sd, arm, kind, fmt(exact), lower, nr, fmt(None if exact is None else exact / nr),
                             fmt(lower / nr), fmt(gap), outside, fmt(agg)))
    # item 4
    t2 = time.perf_counter()
    cw = [canon[i] for i in np.flatnonzero(common)]
    menus = {}
    for m in MODELS:
        use = [i for i, s in enumerate(R[m]) if s.gate]
        mm = {}
        nd = 0
        for w in cw:
            first = menus_raw[m][use[0]][w]
            for i in use[1:]:
                need(menus_raw[m][i][w][0] == first[0], 'menu differs across seeds ' + m)
            keys = keys_of(first[0], ident)
            need(len(keys) == len(first[2]), 'key count against errors ' + m)
            nd += int(len(set(keys)) != len(keys))
            mm[w] = (keys, float(np.mean([menus_raw[m][i][w][1] for i in use])),
                     np.mean(np.stack([menus_raw[m][i][w][2] for i in use]), axis=0))
        menus[m] = mm
        sink.put(m, 'S4_MENU %s seeds_used=%d windows=%d windows_with_repeated_keys=%d' % (m, len(use), len(cw), nd))
    del menus_raw, ident
    pairs = [(a, b) for a in MODELS for b in MODELS if a != b]
    acc = {p: dict(both=0, same=0, inmenu=0, keys=0, keys_in=0, gsum=0.0, hsum=0.0, nowin=0) for p in pairs}
    sets = [('NDPNet', 'AutoBot', 'Wayformer'), MODELS]
    cacc = {st: dict(common=0.0, separate=0.0, viol=0, noshared=0) for st in sets}
    for w in cw:
        per = cross_window(MODELS, menus, w)
        for a, b in pairs:
            q = acc[a, b]
            ka = per[a]['g']
            q['keys'] += len(ka)
            q['keys_in'] += sum(1 for k in ka if k in per[b]['g'])
            q['hsum'] += per[b]['H']
            wa, wb = per[a]['win'], per[b]['win']
            if wa is None:
                q['nowin'] += 1
                continue
            if wa in per[b]['g']:
                q['inmenu'] += 1
                q['gsum'] += per[b]['g'][wa]
            if wb is not None:
                q['both'] += 1
                q['same'] += int(wa == wb)
        for st in sets:
            cm, sp, ns = common_window(per, st)
            c = cacc[st]
            c['common'] += cm
            c['separate'] += sp
            c['viol'] += int(cm > sp + 1e-9)
            c['noshared'] += int(ns == 0)
    for a, b in pairs:
        q = acc[a, b]
        tag = a + '_' + b
        sink.put(tag, 'S4_PAIR %s %s windows=%d A_keys=%d A_keys_in_B_menu=%d A_winner_none=%d A_winner_in_B_menu=%d '
                 'both_winners=%d same_winner=%d same_share=%s retained=%s' % (
                     a, b, len(cw), q['keys'], q['keys_in'], q['nowin'], q['inmenu'], q['both'], q['same'],
                     fmt(q['same'] / q['both'] if q['both'] else None),
                     fmt(q['gsum'] / q['hsum'] if q['hsum'] else None)))
    for st in sets:
        c = cacc[st]
        tag = '_'.join(st)
        sink.put(tag, 'S4_COMMON %s windows=%d common_sum=%s separate_sum=%s ratio=%s common_over_separate_windows=%d '
                 'no_shared_key_windows=%d' % (tag, len(cw), fmt(c['common']), fmt(c['separate']),
                                               fmt(c['common'] / c['separate'] if c['separate'] else None), c['viol'],
                                               c['noshared']))
        need(c['viol'] == 0, 'item 4 common optimum above separate')
    print('CROSS seconds', round(time.perf_counter() - t2, 1), flush=True)
    sink.close()
    print('DONE seconds', round(time.perf_counter() - t0, 1), flush=True)
    return 0


def guard(out, W, cfg):
    sep = os.sep
    pre = [os.path.abspath(out) + sep] + [os.path.abspath(p) + sep for p in {sys.prefix, sys.base_prefix, sys.exec_prefix}]
    pre += [sep + 'proc' + sep, sep + 'dev' + sep, sep + 'sys' + sep]
    files = {os.path.abspath(os.path.join(W, 'deep_02.py'))}
    for root in (cfg['NDP_ROOT'], cfg['DT_ROOT']):
        for s in SEEDS:
            files |= {os.path.abspath(os.path.join(root, 'restricted', s, x)) for x in ('actions.jsonl', 'seed.json')}
    for s in SEEDS:
        files |= {os.path.abspath(p) for p in D.ab_files(cfg['AB_ROOT'], s)}
        files.add(os.path.abspath(os.path.join(cfg['AUTOBOT'][s]['dir'], 'ACTION_IDENTITIES.jsonl')))
        files.add(os.path.abspath(D.wf_path(cfg['WF_ROOT'], s)))
    pre = tuple(pre)
    opened = set()

    def hook(event, args):
        if event != 'open' or not args or isinstance(args[0], int):
            return
        ap = os.path.abspath(os.fsdecode(args[0]))
        if any(w in ap.lower() for w in TRUTH_WORDS):
            raise PermissionError('guard refused a truth-word path')
        if ap in files or ap.startswith(pre):
            opened.add(ap)
            return
        raise PermissionError('guard refused an open')
    sys.addaudithook(hook)
    return opened


def main(argv):
    global D
    with open(os.path.abspath(__file__), 'rb') as f:
        me = sha(f.read())
    print('PROGRAM', os.path.basename(__file__), me, 'numpy', np.__version__, 'python', sys.version.split()[0], flush=True)
    res = selftest()
    for name, ok, _ in res:
        print('SELFTEST', 'PASS' if ok else 'FAIL', name, flush=True)
    if not all(ok for _, ok, _ in res):
        print('STOP selftest')
        return 3
    print('SELFTEST %d/%d PASS' % (len(res), len(res)), flush=True)
    W = os.path.abspath(argv[1])
    D = load_deep(W)
    print('DEEP_02', DEEP_SHA, flush=True)
    if argv[0] == 'selftest':
        return 0
    need(argv[0] == 'run', 'mode')
    out = os.path.abspath(argv[2])
    need(os.path.isdir(out) and not os.listdir(out), 'out folder empty')
    cfg = dict(D.CFG)
    opened = guard(out, W, cfg)
    for probe in ('/mnt/evo/thsxw/womd_eval/__probe_truth_not_named__', '/home/thsxw/womd_recv_v1/densetnt/__probe__',
                  '/home/thsxw/womd_recv_v1/densetnt_b_cl1308/__probe__',
                  os.path.join(cfg['NDP_ROOT'], 'restricted', SEEDS[0], '__probe_not_named__')):
        try:
            open(probe, 'rb')
            print('STOP probe accepted')
            return 6
        except PermissionError:
            print('PROBE refused', probe, flush=True)
        except OSError as e:
            print('STOP probe reached the file system', type(e).__name__)
            return 6
    rc = run(cfg, out)
    stream = sum(1 for p in opened if '/womd_recv_v1/densetnt' in p or '/womd_recv_v1/ndpnet' in p)
    print('OPEN_CHECK opened=%d truth_word_paths=%d stream_paths=%d' % (
        len(opened), sum(1 for p in opened if any(w in p.lower() for w in TRUTH_WORDS)), stream), flush=True)
    return rc


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv[1:]))
    except Stop as e:
        print('STOP', str(e), flush=True)
        sys.exit(4)
    except Exception as e:
        import traceback
        frames = traceback.extract_tb(e.__traceback__)
        print('ERROR', type(e).__name__, ' < '.join('%s:%d %s' % (os.path.basename(f.filename), f.lineno, f.name)
                                                    for f in reversed(frames[-4:])), flush=True)
        sys.exit(1)

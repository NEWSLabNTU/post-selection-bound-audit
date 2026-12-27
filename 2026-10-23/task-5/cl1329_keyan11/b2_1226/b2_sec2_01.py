"""Second note 3c907ee3 section 2, items 1 and 2 (research 11, 2026-12-26; 241 only).
Post-hoc description, not a registered result.  Reads stored first-read records only (no truth, label, annotation or
stream file) through deep_sec4_01.py (e441bec0..., loaded by digest from <W>), which loads deep_02.py (72d391a8...,
by digest, from <W>).  Order: T5\\cl1329_keyan11\\ORDER_TONGCHOU_B2_B3_SCHEDULE_20261226.md item 2.

Item 1, D_A and O.  Per seed and window: X = S increment over calibration, Y = N6 increment over calibration (the stored
  columns deep_sec4_01 reads: T1 F0-29 W1 and W4; AutoBot S|F0 and N6|F0 increment columns; Wayformer REDUCED arms
  S|F0 and N6|F0); A = S acts (T1: not S_abstain; AutoBot: S_F0_action_row >= 0; Wayformer: X != 0, a lower-bound flag
  because no flag is stored).  D_A_w = 1_A (X - Y); O_w = 1_notA (-Y); R_w = 1_notA X; W2_w = X - Y = D_A_w + O_w + R_w
  (R_w = 0 when S's increment is 0 wherever S does not act).  Seed mean over passing seeds per window, windows equally
  weighted; supports: the model's own replaceable windows (asked) and all 5,858 windows (the note's definition); A95
  bands on the registered draw table.  Checks per seed: |W2 - (D_A + O + R)| <= 1e-9 mm in every window (STOP
  otherwise); windows where S does not act and X != 0; windows where S acts outside the replaceable set.
Item 2a, key structure.  Keys ('R', outgoing object, incoming object) of each replaceable window's menu, from the stored
  per-window lists (T1 records slots and outside; AutoBot ledger ACTION_IDENTITIES slot, candidate and action ids;
  Wayformer REDUCED rows slots and outs), through deep_sec4_01.keys_of.  Per model: outgoing objects (roster positions
  that can be swapped out), incoming objects (candidates) and menu size, distribution (min, p10, p50, p90, max, mean) on
  its own replaceable windows and on the common 3,247.  Per ordered pair on the common windows: menu sizes, common-key
  counts and their share of A's menu; A's keys not in B's menu split into: outgoing object not in B's roster only,
  incoming object not in B's candidates only, both, neither.
Item 2b, common-key recompute (seed-mean action errors per window, as deep_sec4_01 item 4).  Per ordered pair (A, B)
  and window, K = keys in both menus; A's winner and both upper bounds over K only (first maximum in A's stored order);
  same-winner share over K; retained over K = sum g_B(winner_A over K) / sum H_B over K; the upper bound over K as a
  share of the full-menu upper bound, for A and for B.  Sets (NDPNet, AutoBot, Wayformer) and all four: common optimum
  over the keys in every menu against the separate optima over the same keys.  Property: every winner and every
  maximum used lies in K (or in the shared keys of a set), so numerator and denominator use the same keys.  Must fail:
  the same check on A's full-menu winner counts the windows where that winner is outside K; an injected key outside K
  is counted (DETECTED).  The full-menu values (deep_sec4_01 item 4) are printed beside for reference.
DenseTNT: every line naming DenseTNT goes to one 0600 file in <O>/densetnt; stdout gets that file's size and digest.
usage: python -I -B b2_sec2_01.py selftest <W> | run <W> <O>"""
import hashlib
import importlib.util
import math
import os
import sys
import time

import numpy as np

S4_SHA = 'e441bec0d7a96128c22b547147cb01e51491ba190ac3eb5081b2a6ecaf29d5e0'
SEEDS = ('20261006', '20261007', '20261008')
MODELS = ('NDPNet', 'DenseTNT', 'AutoBot', 'Wayformer')
ID_TOL = 1e-9
NOT_A_KEY = ('R', '__not_an_object__', '__not_an_object__')
S4 = None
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


def load_s4(W):
    p = os.path.join(W, 'deep_sec4_01.py')
    with open(p, 'rb') as f:
        b = f.read()
    need(sha(b) == S4_SHA, 'deep_sec4_01 digest')
    spec = importlib.util.spec_from_file_location('s4', p)
    mod = importlib.util.module_from_spec(spec)
    sys.modules['s4'] = mod
    spec.loader.exec_module(mod)
    return mod


# ------------------------------------------------------------------------------------------------ item 1
def act_flag(model, s):
    """(A, kind).  T1 and AutoBot: the stored flag; Wayformer: S increment != 0 (no flag stored)."""
    if model == 'Wayformer':
        return np.asarray(s.s_lower, dtype=bool), 'increment_nonzero'
    need(s.s_exact is not None, 'stored S flag ' + model)
    return np.asarray(s.s_exact, dtype=bool), 'stored_flag'


def da_parts(X, Y, A):
    """Per window D_A, O, R, W2 (W2 = D_A + O + R)."""
    A = np.asarray(A, dtype=bool)
    return np.where(A, X - Y, 0.0), np.where(A, 0.0, -Y), np.where(A, 0.0, X), X - Y


def da_check(X, Y, A, repl):
    """(max |W2 - (D_A + O + R)|, windows with S not acting and X != 0, windows with S acting outside repl)."""
    A = np.asarray(A, dtype=bool)
    da, o, r, w2 = da_parts(X, Y, A)
    ident = float(np.max(np.abs(w2 - (da + o + r)))) if len(w2) else 0.0
    return ident, int((~A & (X != 0.0)).sum()), int((A & ~repl).sum())


# ------------------------------------------------------------------------------------------------ item 2
def dist(x):
    x = np.asarray(x, dtype=np.float64)
    if not len(x):
        return 'n=0'
    q = np.quantile(x, [0.0, 0.1, 0.5, 0.9, 1.0])
    return 'n=%d min=%s p10=%s p50=%s p90=%s max=%s mean=%s' % ((len(x),) + tuple(fmt(v) for v in q) + (fmt(x.mean()),))


def roster_cand(keys):
    return {k[1] for k in keys}, {k[2] for k in keys}


def classify(unmatched, ros_b, cand_b):
    """[outgoing object not in B's roster only, incoming object not in B's candidates only, both, neither]."""
    c = [0, 0, 0, 0]
    for k in unmatched:
        o, i = k[1] not in ros_b, k[2] not in cand_b
        c[0 if (o and not i) else 1 if (i and not o) else 2 if (o and i) else 3] += 1
    return c


def best_over(order, g, K):
    """First maximum of g over the keys of K, in the stored order: (max(0, that maximum), its key if positive)."""
    best = None
    for k in order:
        if k in K and (best is None or g[k] > g[best]):
            best = k
    if best is None:
        return 0.0, None
    v = g[best]
    return max(0.0, v), (best if v > 0 else None)


def pair_window(pa, pb, override=False, wa=None):
    """One window of the ordered pair (A, B) on the common keys K.  With override, wa replaces A's winner over K
    (the must-fail variants).  out_k counts used keys outside K; over counts g_B(A's winner) > H_B over K."""
    K = set(pa['g']) & set(pb['g'])
    ha, wak = best_over(pa['order'], pa['g'], K)
    hb, wbk = best_over(pb['order'], pb['g'], K)
    if override:
        wak = wa
    out_k = int(wak is not None and wak not in K) + int(wbk is not None and wbk not in K)
    gb = pb['g'].get(wak, 0.0) if wak is not None else 0.0
    return dict(K=len(K), ha=ha, hb=hb, wa=wak, wb=wbk, gb=gb, out_k=out_k,
                over=int(wak is not None and gb > hb + 1e-12))


def set_window(per, models, override=None):
    """Common optimum over the keys shared by every menu; separate optima over the same keys and over full menus.
    Returns (common, separate over shared, separate full, shared count, per-model max over shared, used keys outside
    the shared set).  override: model -> key replacing that model's maximiser (must-fail)."""
    shared = set.intersection(*[set(per[m]['g']) for m in models])
    sep_full = float(np.mean([per[m]['H'] for m in models]))
    hk, out = {}, 0
    for m in models:
        h, k = best_over(per[m]['order'], per[m]['g'], shared)
        if override and m in override:
            k = override[m]
        out += int(k is not None and k not in shared)
        hk[m] = h
    if not shared:
        return 0.0, 0.0, sep_full, 0, hk, out
    common = max(0.0, max(float(np.mean([per[m]['g'][k] for m in models])) for k in shared))
    return common, float(np.mean([hk[m] for m in models])), sep_full, len(shared), hk, out


# ------------------------------------------------------------------------------------------------ selftest
def selftest():
    res = []
    rng = np.random.default_rng(11)
    X, Y = rng.normal(size=50), rng.normal(size=50)
    A = rng.random(50) < 0.4
    X[~A] = 0.0
    repl = np.ones(50, dtype=bool)
    idm, xoff, aout = da_check(X, Y, A, repl)
    da, o, r, w2 = da_parts(X, Y, A)
    res.append(('D_A + O equals W2 when X is 0 off A', idm <= 1e-12 and xoff == 0 and aout == 0 and
                abs(float(da.mean() + o.mean() - w2.mean())) <= 1e-12, ''))
    X2 = X.copy()
    off = np.flatnonzero(~A)[:2]
    X2[off] = 1.0
    idm2, xoff2, _ = da_check(X2, Y, A, repl)
    da2, o2, r2, w22 = da_parts(X2, Y, A)
    res.append(('X != 0 off A is counted and carried by R', xoff2 == 2 and idm2 <= 1e-12 and
                abs(float(w22.mean() - da2.mean() - o2.mean()) - 2.0 / 50) <= 1e-12, ''))
    repl2 = repl.copy()
    repl2[np.flatnonzero(A)[0]] = False
    res.append(('acting outside the replaceable set is counted', da_check(X, Y, A, repl2)[2] == 1, ''))
    keys = [('R', 'a', 'x'), ('R', 'a', 'y'), ('R', 'b', 'x'), ('R', 'b', 'y')]
    g = {('R', 'a', 'x'): 1.0, ('R', 'a', 'y'): 3.0, ('R', 'b', 'x'): 3.0, ('R', 'b', 'y'): -1.0}
    res.append(('best over K: first maximum in stored order', best_over(keys, g, set(keys)) == (3.0, ('R', 'a', 'y'))
                and best_over(keys, g, {('R', 'b', 'x'), ('R', 'a', 'x')}) == (3.0, ('R', 'b', 'x'))
                and best_over(keys, g, {('R', 'b', 'y')}) == (0.0, None) and best_over(keys, g, set()) == (0.0, None), ''))
    pa = dict(order=keys, g=g, H=3.0, win=('R', 'a', 'y'))
    kb = [('R', 'a', 'x'), ('R', 'b', 'x'), ('R', 'c', 'x'), ('R', 'b', 'z')]
    gbm = {('R', 'a', 'x'): 2.0, ('R', 'b', 'x'): 0.5, ('R', 'c', 'x'): 4.0, ('R', 'b', 'z'): 1.0}
    pb = dict(order=kb, g=gbm, H=4.0, win=('R', 'c', 'x'))
    r = pair_window(pa, pb)
    res.append(('pair on K: winners and bounds over K only', r['K'] == 2 and r['wa'] == ('R', 'b', 'x') and r['ha'] == 3.0
                and r['wb'] == ('R', 'a', 'x') and r['hb'] == 2.0 and r['gb'] == 0.5 and r['out_k'] == 0 and r['over'] == 0,
                str(r)))
    rf = pair_window(pa, pb, True, pa['win'])
    ri = pair_window(pa, pb, True, NOT_A_KEY)
    res.append(('must fail: full-menu winner and injected key are counted', rf['out_k'] == 1 and rf['gb'] == 0.0
                and ri['out_k'] == 1, ''))
    rov = pair_window(pa, dict(order=kb, g={**gbm, ('R', 'a', 'y'): 9.0}, H=9.0, win=('R', 'a', 'y')),
                      True, ('R', 'a', 'y'))
    res.append(('must fail: a winner whose B gain exceeds H_B over K is counted', rov['over'] == 1, ''))
    ros_b, cand_b = roster_cand(kb)
    un = set(keys) - set(kb)
    res.append(('unmatched keys split by roster and candidates',
                classify(un, ros_b, cand_b) == [0, 2, 0, 0] and
                classify({('R', 'q', 'x'), ('R', 'q', 'w'), ('R', 'a', 'w'), ('R', 'c', 'z')}, ros_b, cand_b) == [1, 1, 1, 1],
                str(classify(un, ros_b, cand_b))))
    per = {'P': pa, 'Q': pb, 'T': dict(order=kb, g={k: 1.0 for k in kb}, H=1.0, win=kb[0])}
    c, sk, sf, ns, hk, out = set_window(per, ('P', 'Q', 'T'))
    res.append(('set: common <= separate over shared keys', ns == 2 and c <= sk + 1e-12 and out == 0 and
                abs(c - 1.5) <= 1e-12 and abs(sk - (3.0 + 2.0 + 1.0) / 3) <= 1e-12 and abs(sf - (3.0 + 4.0 + 1.0) / 3) <= 1e-12,
                '%s %s %s' % (c, sk, sf)))
    res.append(('set must fail: a maximiser outside the shared keys is counted',
                set_window(per, ('P', 'Q', 'T'), {'Q': ('R', 'c', 'x')})[5] == 1, ''))
    res.append(('distribution text', dist([1, 2, 3, 4, 5]) == 'n=5 min=1.0 p10=1.4 p50=3.0 p90=4.6 max=5.0 mean=3.0',
                dist([1, 2, 3, 4, 5])))
    return res


# ------------------------------------------------------------------------------------------------ run
class Sink:
    def __init__(self, out):
        self.out, self.dt = out, []

    def put(self, tag, text):
        if 'DenseTNT' in tag:
            self.dt.append(text)
        else:
            print(text, flush=True)

    def close(self):
        d = os.path.join(self.out, 'densetnt')
        os.makedirs(d, mode=0o700, exist_ok=True)
        p = os.path.join(d, 'b2sec2_densetnt.txt')
        b = ('\n'.join(self.dt) + '\n').encode('utf-8')
        fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, 'wb') as f:
            f.write(b)
        print('DT_FILE b2sec2_densetnt.txt bytes', len(b), 'sha256', sha(b), flush=True)


def band(Tb, j):
    b = D.strict_band(Tb[:, j])
    return 'NA' if b is None else '%s,%s' % (fmt(b[0]), fmt(b[1]))


def compute(R, menus_raw, ident, canon, M, sink, models=MODELS):
    n = len(canon)
    for m in models:
        need(all(np.array_equal(s.repl, R[m][0].repl) for s in R[m]), 'replaceable set across seeds ' + m)
    common = np.logical_and.reduce([R[m][0].repl for m in models])
    print('COMMON n=%d' % int(common.sum()), flush=True)
    allw = np.ones(n, dtype=bool)
    # item 1
    cols, pos, pts = [], {}, {}
    for m in models:
        seeds = R[m]
        own = seeds[0].repl
        for s, sd in zip(seeds, SEEDS):
            X, Y = s.prop_src['S'][0], s.prop_src['N6'][0]
            A, kind = act_flag(m, s)
            idm, xoff, aout = da_check(X, Y, A, own)
            sink.put(m, 'DA_CHECK %s %s gate=%s act_kind=%s acts=%d repl=%d acts_outside_repl=%d offact_X_nonzero=%d '
                        'identity_max_mm=%s' % (m, sd, fmt(s.gate), kind, int(A.sum()), int(own.sum()), aout, xoff,
                                                fmt(idm)))
            need(idm <= ID_TOL, 'D_A identity ' + m)
        use = [s for s in seeds if s.gate]
        need(use, 'no passing seed ' + m)
        parts = [da_parts(s.prop_src['S'][0], s.prop_src['N6'][0], act_flag(m, s)[0]) for s in use]
        P = {name: np.mean(np.stack([p[i] for p in parts]), axis=0) for i, name in enumerate(('D_A', 'O', 'R', 'W2'))}
        pts[m] = (P, len(use))
        for sup, U in (('repl', own), ('all', allw)):
            for name in P:
                pos[m, sup, name] = len(cols)
                cols.append(np.where(U, P[name], np.nan))
    t1 = time.perf_counter()
    Tb = D.draw_means(M, np.column_stack(cols))
    print('DRAWS columns=%d seconds=%s' % (len(cols), round(time.perf_counter() - t1, 1)), flush=True)
    for m in models:
        P, nu = pts[m]
        own = R[m][0].repl
        for sup, U in (('repl', own), ('all', allw)):
            v = {k: float(P[k][U].mean()) for k in P}
            sink.put(m, 'DA %s %s n=%d seeds_used=%d D_A=%s A95=%s O=%s A95=%s R=%s A95=%s W2=%s A95=%s '
                        'W2_minus_sum=%s' % (m, sup, int(U.sum()), nu, fmt(v['D_A']), band(Tb, pos[m, sup, 'D_A']),
                                             fmt(v['O']), band(Tb, pos[m, sup, 'O']), fmt(v['R']),
                                             band(Tb, pos[m, sup, 'R']), fmt(v['W2']), band(Tb, pos[m, sup, 'W2']),
                                             fmt(v['W2'] - v['D_A'] - v['O'] - v['R'])))
    # item 2a, per model
    t2 = time.perf_counter()
    for m in models:
        use = [i for i, s in enumerate(R[m]) if s.gate]
        own = R[m][0].repl
        st = {sup: dict(ros=[], cand=[], menu=[], rep=0) for sup in ('own', 'common')}
        for z in np.flatnonzero(own):
            w = canon[z]
            first = menus_raw[m][use[0]][w]
            for i in use[1:]:
                need(menus_raw[m][i][w][0] == first[0], 'menu differs across seeds ' + m)
            keys = S4.keys_of(first[0], ident)
            ros, cand = roster_cand(keys)
            for sup in (('own', 'common') if common[z] else ('own',)):
                st[sup]['ros'].append(len(ros))
                st[sup]['cand'].append(len(cand))
                st[sup]['menu'].append(len(set(keys)))
                st[sup]['rep'] += int(len(set(keys)) != len(keys))
        for sup in ('own', 'common'):
            q = st[sup]
            sink.put(m, 'KS_MODEL %s %s windows=%d not_replaceable_windows=%d windows_with_repeated_keys=%d' % (
                m, sup, len(q['menu']), int((~own).sum()), q['rep']))
            for name, lab in (('ros', 'roster_out_objects'), ('cand', 'candidates_in_objects'), ('menu', 'menu_keys')):
                sink.put(m, 'KS_DIST %s %s %s %s' % (m, sup, lab, dist(q[name])))
    print('KS_MODEL seconds', round(time.perf_counter() - t2, 1), flush=True)
    # item 2a pairs and item 2b, common windows
    cw = [canon[z] for z in np.flatnonzero(common)]
    menus = {}
    for m in models:
        use = [i for i, s in enumerate(R[m]) if s.gate]
        mm = {}
        for w in cw:
            first = menus_raw[m][use[0]][w]
            keys = S4.keys_of(first[0], ident)
            need(len(keys) == len(first[2]), 'key count against errors ' + m)
            mm[w] = (keys, float(np.mean([menus_raw[m][i][w][1] for i in use])),
                     np.mean(np.stack([menus_raw[m][i][w][2] for i in use]), axis=0))
        menus[m] = mm
    pairs = [(a, b) for a in models for b in models if a != b]
    acc = {p: dict(K_empty=0, nowinK=0, bothK=0, sameK=0, gsumK=0.0, haK=0.0, ha=0.0, hbK=0.0, hb=0.0, out_k=0, over=0,
                   mf_out=0, mf_over=0, nowin=0, both=0, same=0, gsum=0.0) for p in pairs}
    pst = {p: dict(ma=[], mb=[], k=[], share=[], cls=[0, 0, 0, 0], unmatched=0) for p in pairs}
    sets = [st for st in (('NDPNet', 'AutoBot', 'Wayformer'), tuple(MODELS)) if all(m in models for m in st)]
    sacc = {st: dict(common=0.0, sepK=0.0, sep=0.0, viol=0, noshared=0, out=0, mf_out=0,
                     hk={m: 0.0 for m in st}, h={m: 0.0 for m in st}) for st in sets}
    injected = None
    for w in cw:
        per = S4.cross_window(models, menus, w)
        for m in models:
            per[m]['order'] = menus[m][w][0]
        for a, b in pairs:
            pa, pb = per[a], per[b]
            ka, kb = set(pa['g']), set(pb['g'])
            s = pst[a, b]
            s['ma'].append(len(ka))
            s['mb'].append(len(kb))
            s['k'].append(len(ka & kb))
            s['share'].append(len(ka & kb) / len(ka) if ka else float('nan'))
            ros_b, cand_b = roster_cand(kb)
            un = ka - kb
            s['unmatched'] += len(un)
            s['cls'] = [x + y for x, y in zip(s['cls'], classify(un, ros_b, cand_b))]
            q = acc[a, b]
            r = pair_window(pa, pb)
            q['K_empty'] += int(r['K'] == 0)
            q['haK'] += r['ha']
            q['hbK'] += r['hb']
            q['ha'] += pa['H']
            q['hb'] += pb['H']
            q['out_k'] += r['out_k']
            q['over'] += r['over']
            if r['wa'] is None:
                q['nowinK'] += 1
            else:
                q['gsumK'] += r['gb']
                if r['wb'] is not None:
                    q['bothK'] += 1
                    q['sameK'] += int(r['wa'] == r['wb'])
            rf = pair_window(pa, pb, True, pa['win'])
            q['mf_out'] += rf['out_k']
            q['mf_over'] += rf['over']
            if injected is None and r['K'] > 0:
                injected = pair_window(pa, pb, True, NOT_A_KEY)['out_k'] >= 1
            wa, wb = pa['win'], pb['win']
            if wa is None:
                q['nowin'] += 1
            else:
                if wa in pb['g']:
                    q['gsum'] += pb['g'][wa]
                if wb is not None:
                    q['both'] += 1
                    q['same'] += int(wa == wb)
        for st in sets:
            c, sk, sf, ns, hk, out = set_window(per, st)
            mf = set_window(per, st, {m: per[m]['win'] for m in st})[5]
            z = sacc[st]
            z['common'] += c
            z['sepK'] += sk
            z['sep'] += sf
            z['viol'] += int(c > sk + 1e-9)
            z['noshared'] += int(ns == 0)
            z['out'] += out
            z['mf_out'] += mf
            for m in st:
                z['hk'][m] += hk[m]
                z['h'][m] += per[m]['H']
    rt = lambda x, y: fmt(x / y if y else None)
    for a, b in pairs:
        tag = a + '_' + b
        s = pst[a, b]
        sink.put(tag, 'KS_PAIR %s %s windows=%d A_keys_not_in_B=%d out_not_in_B_roster_only=%d '
                      'in_not_in_B_candidates_only=%d both=%d neither=%d' % ((a, b, len(cw), s['unmatched']) +
                                                                            tuple(s['cls'])))
        for name, lab in (('ma', 'menu_A'), ('mb', 'menu_B'), ('k', 'common_keys'), ('share', 'common_share_of_A')):
            sink.put(tag, 'KS_PAIR_DIST %s %s %s %s' % (a, b, lab, dist(s[name])))
        q = acc[a, b]
        sink.put(tag, 'CK_PAIR %s %s windows=%d K_empty=%d A_no_winner_K=%d both_winners_K=%d same_winner_K=%d '
                      'same_share_K=%s retained_K=%s HA_K_over_full=%s HB_K_over_full=%s used_keys_outside_K=%d '
                      'winnerA_gain_over_HB_K=%d' % (a, b, len(cw), q['K_empty'], q['nowinK'], q['bothK'], q['sameK'],
                                                     rt(q['sameK'], q['bothK']), rt(q['gsumK'], q['hbK']),
                                                     rt(q['haK'], q['ha']), rt(q['hbK'], q['hb']), q['out_k'],
                                                     q['over']))
        sink.put(tag, 'CK_PAIR_FULL %s %s same_share=%s retained=%s mustfail_full_winner_outside_K=%d '
                      'mustfail_full_winner_gain_over_HB_K=%d mustfail_injected=%s' % (
                          a, b, rt(q['same'], q['both']), rt(q['gsum'], q['hb']), q['mf_out'], q['mf_over'],
                          'DETECTED' if injected else 'MISSED'))
        need(q['out_k'] == 0 and q['over'] == 0, 'common-key property ' + tag)
    for st in sets:
        z = sacc[st]
        tag = '_'.join(st)
        sink.put(tag, 'CK_SET %s windows=%d no_shared_key_windows=%d common_sum=%s separate_K_sum=%s ratio_K=%s '
                      'separate_full_sum=%s ratio_full=%s common_over_separate_K=%d used_keys_outside_shared=%d '
                      'mustfail_full_maximiser_outside_shared=%d H_K_over_full=%s' % (
                          tag, len(cw), z['noshared'], fmt(z['common']), fmt(z['sepK']), rt(z['common'], z['sepK']),
                          fmt(z['sep']), rt(z['common'], z['sep']), z['viol'], z['out'], z['mf_out'],
                          ','.join('%s:%s' % (m, rt(z['hk'][m], z['h'][m])) for m in st)))
        need(z['viol'] == 0 and z['out'] == 0, 'set property ' + tag)
    print('CROSS seconds', round(time.perf_counter() - t2, 1), 'injected', 'DETECTED' if injected else 'MISSED',
          flush=True)
    need(injected, 'injected key not detected')
    return 0


def run(cfg, out):
    t0 = time.perf_counter()
    sink = Sink(out)
    raw = {}
    for m in ('NDPNet', 'DenseTNT'):
        root = cfg['NDP_ROOT'] if m == 'NDPNet' else cfg['DT_ROOT']
        raw[m] = [S4.t1_seed(root, s) for s in SEEDS]
        print('LOADED', m, 'seconds', round(time.perf_counter() - t0, 1), flush=True)
    ident = S4.ab_ident(cfg)
    raw['AutoBot'] = [S4.ab_seed(cfg, s, ident) for s in SEEDS]
    print('LOADED AutoBot seconds', round(time.perf_counter() - t0, 1), flush=True)
    raw['Wayformer'] = [S4.wf_seed(cfg, s) for s in SEEDS]
    print('LOADED Wayformer seconds', round(time.perf_counter() - t0, 1), flush=True)
    canon = raw['NDPNet'][0].ids
    need(len(canon) == 5858, 'window count')
    R = {m: [S4.align(s, canon) for s in v] for m, v in raw.items()}
    menus_raw = {m: [s.menu for s in v] for m, v in raw.items()}
    del raw
    M = D.build_matrix(len(canon))
    dig = D.matrix_digest(M)
    need(all(s.boot == dig for s in R['NDPNet']), 'registered draw table digest')
    print('MATRIX rows=%d sha256=%s equal_to_ndpnet_records=yes' % (M.shape[0], dig), flush=True)
    rc = compute(R, menus_raw, ident, canon, M, sink)
    sink.close()
    print('DONE seconds', round(time.perf_counter() - t0, 1), flush=True)
    return rc


def main(argv):
    global S4, D
    with open(os.path.abspath(__file__), 'rb') as f:
        me = sha(f.read())
    print('PROGRAM', os.path.basename(__file__), me, 'numpy', np.__version__, 'python', sys.version.split()[0], flush=True)
    res = selftest()
    for name, ok, info in res:
        print('SELFTEST', 'PASS' if ok else 'FAIL', name, '' if ok else info, flush=True)
    if not all(ok for _, ok, _ in res):
        print('STOP selftest')
        return 3
    print('SELFTEST %d/%d PASS' % (len(res), len(res)), flush=True)
    W = os.path.abspath(argv[1])
    S4 = load_s4(W)
    D = S4.load_deep(W)
    S4.D = D
    print('LOADED_PROGRAMS deep_sec4_01', S4_SHA, 'deep_02', S4.DEEP_SHA, flush=True)
    if argv[0] == 'selftest':
        return 0
    need(argv[0] == 'run', 'mode')
    out = os.path.abspath(argv[2])
    need(os.path.isdir(out) and not os.listdir(out), 'out folder empty')
    cfg = dict(D.CFG)
    opened = S4.guard(out, W, cfg)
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
        len(opened), sum(1 for p in opened if any(w in p.lower() for w in S4.TRUTH_WORDS)), stream), flush=True)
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

"""Split a replacement policy's gain into the choice of what goes out and the choice of what comes in.
读后补充，非登记终点. Reads no label. Contains no result.

r5: same rows as out_in_split_r4.py (6a56fedb...), plus the rows of SUPP07 (second version): how the loss of the windows that miss the best pair
depends on what counts as a miss, which side it sits on, how often and how badly the pick loses inside its class, and, when steps are given, its step length.

Usage: python -I -B out_in_split_r5.py INPUT.npz BANDS_PARENT OUTPUT.json
INPUT.npz holds three things only: per-action scores, the sealed actions, and the grouping that defines the weights.
  systems (S,) int
  city, vehicle_day, vehicle, date, recording   (N,) str    weights: window in recording, recording in vehicle-day, day, system
  r_ptr (N+1,), out_slot (R,), in_cand (R,)                 window i owns replacements r_ptr[i]:r_ptr[i+1]
                                                            in_cand codes follow the UTF-8 byte order of the candidate id (tie rule)
  d_ptr (N+1,), del_slot (Q,)                               deletions, same slot codes as out_slot
  pick_<policy> (S,N) int                                   position inside the window's own replacements, -1 = abstains. pick_S is required
  base_<menu> (S,N), rep_<menu> (S,R), del_<menu> (S,Q)     error in mm of no replacement, of each replacement, of each deletion;
                                                            leave del_<menu> out when it was not stored
  ref_menu str, ref_<arm> (S,N)                         optional: error in mm of a reference arm, and the menu whose base it is compared with
  step (S,R)                                            optional: step of each replacement in mm (30-frame mean distance between its scored trajectory
                                                            and the scored trajectory of no replacement); nan allowed where pick_S abstains
  stream (3,) int                                           seed, replicates, PCG64 jump
BANDS_PARENT contains the package wfr2 (day_bands, postlabel_analysis, stat_inference) of the registered run.
The number of slots and candidates is read from each window's own table; nothing is fixed to one model.
Structure rows (menus with stored deletions; definitions CL155 analysis 3 and CL172 tables B7):
  H = max(0, best replacement); R = max(0, best row mean); C = max(0, best column mean); X = max(R, C)
  zero-extended means run over all windows with 0 where nothing is replaceable, replaceable-only means over windows with candidates
  additive fit on windows with at least two candidates; fill table = replacement minus the deletion of the same slot
Improvement = error(no replacement in the same menu) - error(action); positive is better. Abstaining windows count as zero.
"""
import sys, json, os, hashlib
from collections import Counter
import numpy as np

LABEL = '读后补充，非登记终点'
ROWS = ('g', 'A', 'R', 'C', 'D', 'Dbar', 'g-A', 'R-A', 'g-R', 'C-A', 'g-C', 'g-R-C+A', 'R-D', 'D-Dbar')
NEED_D = ('D', 'Dbar', 'R-D', 'D-Dbar')
TOL_MM = 1e-6    # same stop line as the independent recomputation
TOL_SS = 1e-9    # sum-of-squares identity, relative to the window's sum of squared gains

def need(ok, why):
    if not ok: raise SystemExit('停下：' + why)

def table(out, inn, val):
    """Full out x in table of one window. Every pair must occur exactly once."""
    uo, a = np.unique(out, return_inverse=True); ui, b = np.unique(inn, return_inverse=True)
    need(len(out) == len(uo) * len(ui), '替换表缺格或有重复（行数）')
    hit = np.zeros((len(uo), len(ui)), np.int64); np.add.at(hit, (a, b), 1)
    need((hit == 1).all(), '替换表缺格或有重复（格子）')
    t = np.empty(hit.shape); t[a, b] = val
    return uo, ui, a, b, t

def split(z, menu, policy):
    """Per-window quantities (rows, N, S) for a policy's pick and for the best pair inside the windows where it acts."""
    base, rep, pick = z['base_' + menu], z['rep_' + menu], z['pick_' + policy]; has_d = 'del_' + menu in z
    dele = z['del_' + menu] if has_d else None; n, s = base.shape[1], base.shape[0]
    q = {k: {r: np.zeros((n, s)) for r in ROWS} for k in ('pick', 'best')}; top = {k: np.zeros((n, s)) for k in ('max_out_mean', 'max_in_mean')}
    allmean = np.zeros((n, s)); info = Counter(); worst = 0.; shape = Counter()
    for i in range(n):
        lo, hi = z['r_ptr'][i], z['r_ptr'][i + 1]
        if lo == hi: need((pick[:, i] < 0).all(), '不可替换窗却有动作'); continue
        out, inn = z['out_slot'][lo:hi], z['in_cand'][lo:hi]; dl = slice(z['d_ptr'][i], z['d_ptr'][i + 1]); ds = z['del_slot'][dl]
        for j in range(s):
            uo, ui, a, b, t = table(out, inn, base[j, i] - rep[j, lo:hi])
            if j == 0: shape[len(uo)] += 1
            m = t.mean(); allmean[i, j] = m
            if pick[j, i] < 0: continue
            need(pick[j, i] < hi - lo, '动作编号越界'); info[f'acted_{j}'] += 1
            rm, cm = t.mean(1), t.mean(0); top['max_out_mean'][i, j], top['max_in_mean'][i, j] = rm.max(), cm.max()
            best = np.argwhere(t == t.max()); info['best_ties'] += len(best) > 1; k = tuple(best[0])  # smallest slot, then smallest candidate code
            p = (a[pick[j, i]], b[pick[j, i]]); info['pick_is_best'] += p == k; info['same_out'] += p[0] == k[0]; info['same_in'] += p[1] == k[1]
            if has_d:
                dv = base[j, i] - dele[j, dl]; need(len(np.unique(ds)) == len(ds) and np.isin(uo, ds).all(), '删除表缺槽位或有重复'); dbar = dv[np.isin(ds, uo)].mean()
            for name, (o, c) in (('pick', p), ('best', k)):
                g, R, C = t[o, c], rm[o], cm[c]; v = dict(g=g, A=m, R=R, C=C); v.update({'g-A': g - m, 'R-A': R - m, 'g-R': g - R, 'C-A': C - m, 'g-C': g - C, 'g-R-C+A': g - R - C + m})
                worst = max(worst, abs(v['R-A'] + v['g-R'] - v['g-A']), abs(v['R-A'] + v['C-A'] + v['g-R-C+A'] - v['g-A']))
                if has_d:
                    d = float(dv[ds == uo[o]][0]); v.update({'D': d, 'Dbar': dbar, 'R-D': R - d, 'D-Dbar': d - dbar}); worst = max(worst, abs(v['D'] + v['R-D'] + v['g-R'] - g))
                for r, x in v.items(): q[name][r][i, j] = x
    if not has_d:
        for k in q:
            for r in NEED_D: q[k][r] = None
    return q, top, allmean, {k: int(v) for k, v in info.items()}, float(worst), {int(k): v for k, v in shape.items()}

def fit(t):
    """Balanced row + column fit of a full table. The residual is summed on its own, never obtained by subtraction."""
    mu = t.mean(); a, b = t.mean(1) - mu, t.mean(0) - mu; sst = float(((t - mu) ** 2).sum())
    f = dict(SST=sst, SS_o=float(t.shape[1] * (a ** 2).sum()), SS_i=float(t.shape[0] * (b ** 2).sum()), SSE=float(((t - (mu + a[:, None] + b[None, :])) ** 2).sum()), scale=float((t ** 2).sum()))
    return f, t.mean(1)

def pearson(x, y):
    x, y = x - x.mean(), y - y.mean(); d = float(np.sqrt((x * x).sum())) * float(np.sqrt((y * y).sum()))
    return float((x * y).sum()) / d if d > 0 else np.nan

def ranks(x):
    _, inv, cnt = np.unique(x, return_inverse=True, return_counts=True); return (np.cumsum(cnt) - (cnt - 1) / 2.)[inv]

ADD = ('R2', 'o_share', 'i_share', 'int_share', 'fill_o_share', 'fill_i_share', 'fill_int_share', 'row_vs_deletion_spearman', 'row_vs_deletion_pearson')
def structure(z, menu, policy='S'):
    """Per-window structure quantities (N, S); nan = not defined in that window."""
    base, rep, pick = z['base_' + menu], z['rep_' + menu], z['pick_' + policy]; has_d = 'del_' + menu in z; s, n = base.shape
    p = {k: np.zeros((n, s)) for k in ('H', 'R', 'C', 'X') + (('Gdel', 'Gfill') if has_d else ())}; p['rank1_slot'] = np.full((n, s), np.nan); p['L'] = np.zeros(n, int)
    for k in ADD + ('ss', 'fss'): p[k] = np.full((n, s), np.nan)
    p['parts'] = np.full((n, s, 8), np.nan); p['scale'] = np.full((n, s, 2), np.nan)
    for i in range(n):
        lo, hi = z['r_ptr'][i], z['r_ptr'][i + 1]
        if lo == hi: continue
        out, inn = z['out_slot'][lo:hi], z['in_cand'][lo:hi]; dl = slice(z['d_ptr'][i], z['d_ptr'][i + 1]); ds = z['del_slot'][dl]
        for j in range(s):
            uo, ui, a, b, t = table(out, inn, base[j, i] - rep[j, lo:hi]); p['L'][i] = len(ui)
            p['H'][i, j] = max(0., t.max()); p['R'][i, j] = max(0., t.mean(1).max()); p['C'][i, j] = max(0., t.mean(0).max()); p['X'][i, j] = max(p['R'][i, j], p['C'][i, j])
            if not has_d: continue
            need(len(np.unique(ds)) == len(ds) and np.isin(uo, ds).all(), '删除表缺槽位或有重复'); dele = z['del_' + menu][j, dl]; order = np.argsort(ds); pos = order[np.searchsorted(ds[order], uo)]
            if t.max() > 0:
                o, c = np.argwhere(t == t.max())[0]; raw = np.flatnonzero((out == uo[o]) & (inn == ui[c])); need(len(raw) == 1, '赢家不唯一对应一行')
                p['Gdel'][i, j] = base[j, i] - dele[pos[o]]; p['Gfill'][i, j] = dele[pos[o]] - rep[j, lo:hi][raw[0]]
                dv = base[j, i] - dele; p['rank1_slot'][i, j] = float(ds[dv == dv.max()].min() == uo[o])
            if len(ui) < 2 or len(uo) < 2: continue
            gd = base[j, i] - dele[pos]; f, rm = fit(t); g, _ = fit(t - gd[:, None])
            p['parts'][i, j] = [f['SST'], f['SS_o'], f['SS_i'], f['SSE'], g['SST'], g['SS_o'], g['SS_i'], g['SSE']]; p['scale'][i, j] = [f['scale'], g['scale']]
            if f['SST'] > 0: p['R2'][i, j] = 1 - f['SSE'] / f['SST']; p['o_share'][i, j], p['i_share'][i, j], p['int_share'][i, j] = (f[k] / f['SST'] for k in ('SS_o', 'SS_i', 'SSE'))
            if g['SST'] > 0: p['fill_o_share'][i, j], p['fill_i_share'][i, j], p['fill_int_share'][i, j] = (g[k] / g['SST'] for k in ('SS_o', 'SS_i', 'SSE'))
            p['row_vs_deletion_pearson'][i, j] = pearson(rm, gd); p['row_vs_deletion_spearman'][i, j] = pearson(ranks(rm), ranks(gd))
    return p

def hold(p):
    """The properties that must hold window by window. Returns the largest violation of each, in units of its own tolerance."""
    r = {'R <= X': (p['R'] - p['X']).max() / TOL_MM, 'C <= X': (p['C'] - p['X']).max() / TOL_MM, 'X <= H': (p['X'] - p['H']).max() / TOL_MM}
    if 'Gdel' in p:
        r['deletion part + fill part = H'] = np.abs(p['Gdel'] + p['Gfill'] - p['H']).max() / TOL_MM; q = p['parts']
        for k, name in ((0, 'SST = out + in + pairing'), (4, 'fill table: SST = out + in + pairing')): r[name] = float(np.nanmax(np.abs(q[..., k] - q[..., k + 1:k + 4].sum(-1)) / np.maximum(p['scale'][..., k // 4], 1e-300))) / TOL_SS
    return {k: float(v) for k, v in r.items()}

def level3(B, x, mask):
    """window -> recording -> vehicle-day -> equal days, over the windows where the quantity is defined. Also weighted quartiles."""
    mean = B.pa.mean; days = []; w = {}
    for r in B.groups.values():
        rec = [[i for i in ix if mask[i]] for ix in r.values()]; rec = [q for q in rec if q]
        if rec:
            days.append(mean([mean([float(x[i]) for i in q]) for q in rec])); w.update({i: 1. / len(rec) / len(q) for q in rec for i in q})
    if not days: return dict(mean=None, windows=0, days=0)
    ix = np.array(sorted(w)); v = x[ix]; o = np.argsort(v, kind='mergesort'); cw = np.cumsum(np.array([w[i] for i in ix])[o]); cw /= cw[-1]
    return dict(mean=mean(days), windows=len(ix), days=len(days), **{k: float(v[o][int(np.searchsorted(cw, q - 1e-15))]) for k, q in (('q1', .25), ('median', .5), ('q3', .75))})

def structure_rows(z, B, menu, q):
    """SUPP03 rows. q is split()'s output for the same menu, so g* is the same number as in the nine rows."""
    p = structure(z, menu); h = hold(p); need(all(v <= 1 for v in h.values()), '性质不成立 %s' % h); S = B.systems; out = dict(properties_in_units_of_tolerance=h); acted = (z['pick_S'] >= 0).T
    def ratio(a, b): return {k: (a[k]['point'] / b[k]['point'] if b[k]['point'] else None) for k in a}
    if 'Gdel' in p:
        rep = p['L'] > 0; full = {k: B(p[k]) for k in ('H', 'Gdel', 'Gfill', 'R', 'C', 'X')}; only = {k: {s: level3(B, p[k][:, j], rep) for j, s in enumerate(S)} for k in full}
        for k in only: only[k]['average'] = dict(mean=B.pa.mean([only[k][s]['mean'] for s in S]))
        same = {s: dict(windows=int(np.nansum(p['rank1_slot'][:, j])), of=int((~np.isnan(p['rank1_slot'][:, j])).sum()), day_equal=level3(B, np.nan_to_num(p['rank1_slot'][:, j]), ~np.isnan(p['rank1_slot'][:, j]))['mean']) for j, s in enumerate(S)}
        for v in same.values(): v['share'] = v['windows'] / v['of']
        same['average'] = {k: B.pa.mean([same[s][k] for s in S]) for k in ('share', 'day_equal')}
        out['all_replaceable'] = dict(zero_extended=full, replaceable_only=only, ratio_to_H={k: ratio(full[k], full['H']) for k in ('Gdel', 'Gfill', 'R', 'C', 'X')}, winner_out_is_best_deletion=same)
        add = {}
        for k in ADD:
            add[k] = {s: level3(B, np.nan_to_num(p[k][:, j]), ~np.isnan(p[k][:, j])) for j, s in enumerate(S)}; add[k]['average'] = dict(mean=B.pa.mean([add[k][s]['mean'] for s in S]))
        r9 = {s: level3(B, (np.nan_to_num(p['R2'][:, j]) > .9).astype(float), ~np.isnan(p['R2'][:, j]))['mean'] for j, s in enumerate(S)}; r9['average'] = B.pa.mean(list(r9.values())); two = ~np.isnan(p['parts'][..., 0])
        out['additivity_two_or_more_candidates'] = dict(rows=add, share_of_windows_R2_above_0_9=r9, windows={s: int(two[:, j].sum()) for j, s in enumerate(S)}, zero_total_sum_of_squares={s: [int((p['parts'][two[:, j], j, k] == 0).sum()) for k in (0, 4)] for j, s in enumerate(S)})
    side = {k: B(np.where(acted, p[k], 0.)) for k in ('H', 'R', 'C', 'X')}; side['g'] = B(q['pick']['g']); out['S_windows'] = dict(side, g_share={k: ratio(side['g'], side[k]) for k in ('H', 'R', 'C', 'X')}); return out

CLASSES = ('same_pair', 'same_slot_only', 'same_candidate_only', 'neither')
def hits(z, menu, policy='S'):
    """Class of the policy's pick against the best pair of the window (ties: smallest slot, then smallest candidate), 0 = abstains; and the sizes of the table."""
    base, rep, pick = z['base_' + menu], z['rep_' + menu], z['pick_' + policy]; s, n = base.shape; cls = np.zeros((n, s), int); size = np.ones((n, 2)); gap = np.full((n, s), np.nan)
    for i in range(n):
        lo, hi = z['r_ptr'][i], z['r_ptr'][i + 1]
        if lo == hi or (pick[:, i] < 0).all(): continue
        for j in range(s):
            if pick[j, i] < 0: continue
            uo, ui, a, b, t = table(z['out_slot'][lo:hi], z['in_cand'][lo:hi], base[j, i] - rep[j, lo:hi]); size[i] = t.shape; o, c = np.argwhere(t == t.max())[0]; x, y = a[pick[j, i]], b[pick[j, i]]
            cls[i, j] = 1 if (x == o and y == c) else 2 if x == o else 3 if y == c else 4; gap[i, j] = t.max() - t[x, y]
    return cls, size, gap

def hit_rows(z, B, menu, q):
    """SUPP04 second and third group. Contributions use the registered weights of all windows, so the four classes add up to the totals."""
    cls, size, gap = hits(z, menu); S = B.systems; pt = lambda x: {k: v['point'] for k, v in B(x, False).items()}; acted = cls > 0; n = acted.sum(0)
    need((acted == (z['pick_S'] >= 0).T).all(), '分类与出手窗不一致'); need((gap[cls == 1] == 0).all(), '第一类里有窗的收益不等于事后最优')
    cnt = lambda m: {**{k: int(m[:, j].sum()) for j, k in enumerate(S)}, 'pooled': int(m.sum())}; rate = lambda m: {**{k: float(m[:, j].sum() / n[j]) for j, k in enumerate(S)}, 'pooled': float(m.sum() / n.sum())}
    cells = dict(g=q['pick']['g'], g_minus_A=q['pick']['g-A'], best=q['best']['g']); rows = {c: dict(windows=cnt(cls == k), weight=pt((cls == k).astype(float)), **{f: pt(np.where(cls == k, v, 0.)) for f, v in cells.items()}) for k, c in enumerate(CLASSES, 1)}
    total = dict(windows=cnt(acted), weight=pt(acted.astype(float)), **{f: pt(v) for f, v in cells.items()}); K = list(S) + ['average']
    need(all(sum(rows[c]['windows'][k] for c in CLASSES) == total['windows'][k] for k in total['windows']), '四类窗数之和不等于出手窗数')
    gapmax = max(abs(sum(rows[c][f][k] for c in CLASSES) - total[f][k]) for f in ('weight', *cells) for k in K); need(gapmax <= TOL_MM, '四类贡献之和不等于总量')
    chance = lambda f: {**{k: float(f[acted[:, j]].mean()) for j, k in enumerate(S)}, 'pooled': float(np.concatenate([f[acted[:, j]] for j in range(len(S))]).mean())}
    return dict(classes=rows, total=total, sum_of_classes_minus_total_max_abs=gapmax, hit_rate=dict(slot=rate((cls == 1) | (cls == 2)), candidate=rate((cls == 1) | (cls == 3)), pair=rate(cls == 1)),
                chance_rate=dict(slot=chance(1 / size[:, 0]), candidate=chance(1 / size[:, 1]), pair=chance(1 / size[:, 0] / size[:, 1])))

def class_reference(t, o, c):
    """Class of every pair of one window against the pair (o, c), and the plain mean of the pairs of each class: what a uniform pick inside that class expects."""
    lab = np.full(t.shape, 4); lab[o, :] = 2; lab[:, c] = 3; lab[o, c] = 1
    return lab, np.array([t[lab == k].mean() if (lab == k).any() else np.nan for k in (1, 2, 3, 4)])

def composition(z, menu, policy='S'):
    """Per window where the policy acts: its class, M = mean of the pairs of that class, number of those pairs, and the largest error of 'every pair replaced by its class mean averages to A'."""
    base, rep, pick = z['base_' + menu], z['rep_' + menu], z['pick_' + policy]; s, n = base.shape; cls = np.zeros((n, s), int); M = np.zeros((n, s)); size = np.zeros((n, s), int); worst = 0.
    for i in range(n):
        lo, hi = z['r_ptr'][i], z['r_ptr'][i + 1]
        for j in range(s):
            if lo == hi or pick[j, i] < 0: continue
            _, _, a, b, t = table(z['out_slot'][lo:hi], z['in_cand'][lo:hi], base[j, i] - rep[j, lo:hi]); o, c = np.argwhere(t == t.max())[0]  # ties: smallest slot, then smallest candidate
            lab, ref = class_reference(t, o, c); k = lab[a[pick[j, i]], b[pick[j, i]]]; cls[i, j], M[i, j], size[i, j] = k, ref[k - 1], (lab == k).sum(); worst = max(worst, abs(ref[lab - 1].mean() - t.mean()))
    return cls, M, size, float(worst)

def composition_rows(z, B, menu, q):
    """SUPP05: g*-A = (g*-M) within the class + (M-A) from which classes are hit. Registered weights of all windows, so the pieces add up to g*-A."""
    cls, M, size, worst = composition(z, menu); S = B.systems; acted = cls > 0; g, A = q['pick']['g'], q['pick']['A']; K = list(S) + ['average']
    need((cls == hits(z, menu)[0]).all(), '分类与补充 04 不一致'); need((size[acted] > 0).all(), '参照集合为空'); need(worst <= TOL_MM, '各类参照的平均不等于 A'); need((g - M)[cls == 1].size == 0 or (np.abs((g - M)[cls == 1]) == 0).all(), '同一对一类里 g* 不等于参照')
    part = dict(within=np.where(acted, g - M, 0.), composition=np.where(acted, M - A, 0.)); rows = {c: {p: B(np.where(cls == k, v, 0.)) for p, v in part.items()} for k, c in enumerate(CLASSES, 1)}; total = {p: B(v) for p, v in part.items()}
    whole = B(q['pick']['g-A'], False); gap = max(abs(sum(rows[c][p][k]['point'] for c in CLASSES for p in part) - whole[k]['point']) for k in K); need(gap <= TOL_MM, '八项之和不等于 g*-A')
    x = [(g - M)[cls[:, j] == 4, j] for j in range(len(S))]; per = {k: float(v.mean()) if len(v) else None for k, v in zip(S, x)}; known = [v for v in per.values() if v is not None]
    return dict(classes=rows, total=total, pieces_minus_g_minus_A_max_abs=gap, class_means_average_to_A_max_abs=worst, neither_equal_window_mean_within={**per, 'average': B.pa.mean(known) if known else None, 'pooled': float(np.concatenate(x).mean()) if known else None},
                windows={c: {**{k: int((cls[:, j] == n).sum()) for j, k in enumerate(S)}, 'pooled': int((cls == n).sum())} for n, c in enumerate(CLASSES, 1)}, windows_with_one_pair_in_class={c: {**{k: int(((cls[:, j] == n) & (size[:, j] == 1)).sum()) for j, k in enumerate(S)}, 'pooled': int(((cls == n) & (size == 1)).sum())} for n, c in enumerate(CLASSES, 1)})

def reference_rows(z, B, menu, q):
    """SUPP04 first group: A, C, R of the policy minus each reference arm's own gain over the same base."""
    refs = [k[4:] for k in z if k.startswith('ref_') and k != 'ref_menu']
    if not refs or str(z['ref_menu']) != menu: return '未存'
    return {f'{r}-{a}': B(q['pick'][r] - (z['base_' + menu] - z['ref_' + a]).T) for r in ('A', 'C', 'R') for a in refs}

# ---- SUPP07: windows where the pick is not the best pair. All of it describes losses sorted after the fact; none of it says the decision was wrong.
GROUPS = {'pair': (2, 3, 4), 'slot': (3, 4), 'candidate': (2, 4)}      # classes that count as a miss under each two-way split
FACTORS = (1.5, 1.25, 2.)                                              # the first one gets bands
TOL_ID = 1e-9

def same_step_reference(g, s, f, fault=None):
    """For every cell of one class: mean gain of the OTHER cells with the same step. Without such a cell: cells within a factor f, at least one on each side,
    weighted so that the mean step of the reference equals the cell's own step. Returns reference gain, reference step, rule (0 none, 1 same step, 2 both sides)."""
    o = np.argsort(s, kind='stable'); v, x = s[o], g[o]; cs, cg = (np.concatenate(([0], np.cumsum(q.astype(np.longdouble)))) for q in (v, x))
    a, b = np.searchsorted(v, v, 'left'), np.searchsorted(v, v, 'right'); lo, hi = np.searchsorted(v, v / f, 'left'), np.searchsorted(v, v * f, 'right')
    ref, rs, rule = np.full(len(v), np.nan), np.full(len(v), np.nan), np.zeros(len(v), int); k = np.flatnonzero(b - a > 1)
    ref[k] = (cg[b[k]] - cg[a[k]] - x[k]) / (b[k] - a[k] - 1); rs[k] = v[k]; rule[k] = 1
    k = np.flatnonzero((b - a == 1) & (a > lo) & (hi > b)); l, h = (cs[a[k]] - cs[lo[k]]) / (a[k] - lo[k]), (cs[hi[k]] - cs[b[k]]) / (hi[k] - b[k])
    wl, wh = (h - v[k]) / (h - l), (v[k] - l) / (h - l)
    if fault == 'half': wl = wh = np.full(len(k), .5)
    ref[k] = wl * (cg[a[k]] - cg[lo[k]]) / (a[k] - lo[k]) + wh * (cg[hi[k]] - cg[b[k]]) / (hi[k] - b[k]); rs[k] = wl * l + wh * h; rule[k] = 2
    out = [np.empty(len(v)), np.empty(len(v)), np.empty(len(v), int)]
    for p, q in zip(out, (ref, rs, rule)): p[o] = q
    return out

def detail(z, menu, policy='S', fault=None):
    """Per window where the policy acts (N, S), nan elsewhere. `fault` builds a deliberately wrong version for the checks that must fail."""
    base, rep, pick = z['base_' + menu], z['rep_' + menu], z['pick_' + policy]; step = z.get('step'); s, n = base.shape; d = {}
    def put(k, i, j, v): d.setdefault(k, np.full((n, s), np.nan))[i, j] = v
    for i in range(n):
        lo, hi = z['r_ptr'][i], z['r_ptr'][i + 1]
        for j in range(s):
            if lo == hi or pick[j, i] < 0: continue
            uo, ui, a, b, t = table(z['out_slot'][lo:hi], z['in_cand'][lo:hi], base[j, i] - rep[j, lo:hi]); o, c = np.argwhere(t == t.max())[0]; x, y = a[pick[j, i]], b[pick[j, i]]; g, A = t[x, y], t.mean()
            lab, ref = class_reference(t, o, c); k = lab[x, y]; cnt = np.array([(lab == q).sum() for q in (1, 2, 3, 4)]); put('g', i, j, g); put('A', i, j, A); put('slots', i, j, t.shape[0])
            put('same_out', i, j, x == o); put('same_in', i, j, y == c); mask = {m: np.isin(lab, v) for m, v in GROUPS.items()}
            if fault == 'best pair in the reference': mask['pair'] = lab > 0
            if fault == 'best row in the reference': mask['slot'] = lab > 0
            for m, v in GROUPS.items():
                v = np.array(v) - 1; v = v[cnt[v] > 0]; M = t[mask[m]].mean() if mask[m].any() else np.nan; put('M_' + m, i, j, M)
                if len(v): put('coarse_error_' + m, i, j, abs(M - (ref[v] * cnt[v]).sum() / cnt[v].sum()))
            put('H_pair', i, j, t[o, c]); put('H_slot', i, j, t[o].mean()); put('H_candidate', i, j, t[:, c].mean())
            if k == 4:
                u = np.delete(np.delete(t, o, 0), c, 1); rm, cm = u.mean(1), u.mean(0); q = (x - (x > o), y - (y > c)); M = u.mean()
                if fault == 'whole table': rm, cm = np.delete(t.mean(1), o), np.delete(t.mean(0), c)
                put('sub_out', i, j, rm[q[0]] - M); put('sub_in', i, j, cm[q[1]] - M); put('sub_pairing', i, j, g - rm[q[0]] - cm[q[1]] + M); put('sub_error', i, j, max(abs(rm.mean() - M), abs(cm.mean() - M))); put('sub_rows', i, j, u.shape[0]); put('sub_columns', i, j, u.shape[1])
            own = {'class': lab == k, **{m: mask[m] for m in ('pair', 'slot') if k in GROUPS[m]}}
            if step is not None: u = np.empty(t.shape); u[a, b] = step[j, lo:hi]; need(np.isfinite(u).all(), '出手窗缺步长'); put('gain_over_step', i, j, (np.abs(t) - u).max()); sS = u[x, y]
            for m, w in own.items():
                if fault == 'pick left out': w = w.copy(); w[x, y] = False
                v = t[w]; M = t[own[m]].mean()
                if len(v):
                    e = g - v; pos, neg = np.maximum(e, 0).mean(), np.maximum(-e, 0).mean(); put(m + '|lower', i, j, (v < g).mean()); put(m + '|equal', i, j, (v == g).mean()); put(m + '|higher', i, j, (v > g).mean()); put(m + '|ahead', i, j, pos); put(m + '|behind', i, j, neg); put(m + '|order_error', i, j, abs(pos - neg - (g - M)))
                put(m + '|M', i, j, M); put(m + '|cells', i, j, own[m].sum())
                if step is None: continue
                sv = u[own[m]]; put(m + '|step_ratio', i, j, sS / sv.mean() if sv.mean() > 0 else np.nan); put(m + '|step_is_largest', i, j, sS == sv.max()); put(m + '|step', i, j, sS); put(m + '|step_mean', i, j, sv.mean())
                if m == 'class' and k != 4 or m == 'pair': continue
                G = t[own[m]]; me = int(np.flatnonzero(np.flatnonzero(own[m]) == x * t.shape[1] + y)[0])
                for f in FACTORS:
                    r, rs, rule = same_step_reference(G, sv, f, fault); ok = rule > 0; p = f'{m}|{f:g}|'; put(p + 'rule', i, j, rule[me]); put(p + 'matchable_cells', i, j, ok.sum())
                    two = rule == 2
                    if two.any(): put(p + 'step_error_all', i, j, (np.abs(rs[two] - sv[two]) / sv[two]).max())
                    if ok[me]: q = float((G[ok] - r[ok]).mean()); e = G[me] - r[me]; put(p + 'd', i, j, e); put(p + 'b', i, j, q); put(p + 'd-b', i, j, e - q); put(p + 'ref-M', i, j, r[me] - M)
                    if rule[me] == 2: put(p + 'step_error', i, j, abs(rs[me] - sS) / sS)
    return d

def misaligned(cls, d):
    """Windows whose class contradicts the row and column of the pick and of the best pair."""
    on = cls > 0; return int((on & ((np.isin(cls, (1, 2)) != (d['same_out'] == 1)) | (np.isin(cls, (1, 3)) != (d['same_in'] == 1)))).sum())

def largest(d, *names):
    v = [np.nanmax(d[k]) for k in names if k in d and np.isfinite(d[k]).any()]; return float(max(v)) if v else 0.

def registered_weights(B, n):
    w = np.zeros(n)
    for r in B.groups.values():
        for ix in r.values(): w[ix] = 1. / len(B.groups) / len(r) / len(ix)
    return w

def summary(B, x, mask, bands=True):
    """contribution: registered weights of all windows, zero outside the mask. weighted_mean: the same weights rescaled inside the mask. window_mean: every window of the mask counts the same."""
    c, w = B(np.where(mask, x, 0.), bands), B(mask.astype(float), False); per = {k: float(x[mask[:, j], j].mean()) if mask[:, j].any() else None for j, k in enumerate(B.systems)}; known = [v for v in per.values() if v is not None]
    return dict(contribution=c, weighted_mean={k: c[k]['point'] / w[k]['point'] if w[k]['point'] else None for k in c}, window_mean={**per, 'average': B.pa.mean(known) if known else None, 'pooled': float(x[mask].mean()) if mask.any() else None})

def medians(B, x, mask):
    """Plain median, and the smallest value at which the registered weights reach one half. r6: weights and sums in exact integers built from the counts, no tolerance."""
    from math import lcm
    den = [0] * len(x)
    for r in B.groups.values():
        for ix in r.values():
            for i in ix: den[i] = len(B.groups) * len(r) * len(ix)
    unit = lcm(*set(den)); need(unit > 0, '有窗不属于任何录制'); w = [unit // d for d in den]; out = {}
    for name, cols in [(k, [j]) for j, k in enumerate(B.systems)] + [('pooled', list(range(len(B.systems))))]:
        m = mask[:, cols]; v = x[:, cols][m]; row = np.repeat(np.arange(len(x))[:, None], len(cols), 1)[m].tolist()
        if not len(v): out[name] = None; continue
        total, c = sum(w[i] for i in row), 0
        for k in np.argsort(v, kind='stable').tolist():
            c += w[row[k]]
            if 2 * c >= total: break
        out[name] = dict(window_median=float(np.median(v)), weighted_median=float(v[k]))
    return out

def count(B, m): return {**{k: int(m[:, j].sum()) for j, k in enumerate(B.systems)}, 'pooled': int(m.sum())}

def miss_rows(z, B, menu, q, top, comp):
    """SUPP07. Part one from the scores alone, part two only when the input carries steps."""
    cls = hits(z, menu)[0]; d = detail(z, menu); on = cls > 0; p = q['pick']; K = list(B.systems) + ['average']; point = lambda x: {k: v['point'] for k, v in B(x, False).items()}; where = {c: cls == k for k, c in enumerate(CLASSES, 1)}; out = {}
    prop = {'2 misaligned windows': misaligned(cls, d), '3 coarse references': largest(d, *('coarse_error_' + m for m in GROUPS)), '4 sub-table means': largest(d, 'sub_error'), '5 ahead minus behind': largest(d, *(m + '|order_error' for m in ('class', 'pair', 'slot')))}
    # A0
    sens = {'four classes (delivered)': dict(within=comp['total']['within'], composition=comp['total']['composition'])}
    for m, miss in GROUPS.items():
        bad = np.isin(cls, miss); hit = on & ~bad; M, H = d['M_' + m], d['H_' + m]; within = np.where(bad, p['g'] - M, 0.)
        sens[m] = dict(windows=dict(hit=count(B, hit), miss=count(B, bad)), within=B(within), composition=B(p['g-A'] - within), hit_side=dict(reference_minus_A=B(np.where(hit, H - p['A'], 0.)), within=B(np.where(hit, p['g'] - H, 0.))), miss_side=dict(reference_minus_A=B(np.where(bad, M - p['A'], 0.)), window_mean_within=summary(B, p['g'] - M, bad, False)['window_mean']))
    out['sensitivity'] = sens; gA = {c: point(np.where(m, p['g-A'], 0.)) for c, m in where.items()}; slots = d['slots'][on].astype(int); m0 = int(slots.min()); room = point(np.maximum(0., top['max_out_mean'])); A = point(p['A'])
    low = {k: sum(gA[c][k] for c in CLASSES[1:]) for k in K}; high = {k: gA['same_candidate_only'][k] + gA['neither'][k] + (room[k] - A[k]) / (m0 - 1) for k in K} if m0 > 1 else None
    out['bounds'] = dict(smallest_slot_count=m0, slot_count_of_acted_windows={int(a): int(b) for a, b in zip(*np.unique(slots, return_counts=True))}, pair_within_at_least=low, slot_within_at_most=high)
    prop['bound on pair, below'] = max(low[k] - sens['pair']['within'][k]['point'] for k in K); prop['bound on slot, above'] = max(sens['slot']['within'][k]['point'] - high[k] for k in K) if high else 0.
    # A1
    names = [r for r in ('g-A', 'R-A', 'g-R', 'C-A', 'g-C', 'g-R-C+A', 'D-Dbar', 'R-D') if p[r] is not None]; rows = {r: {c: summary(B, p[r], m) for c, m in where.items()} for r in names}; out['rows_by_class'] = rows if len(names) == 8 else {**rows, 'D-Dbar': '未存', 'R-D': '未存'}
    prop['1 four classes add up to the row'] = max(abs(sum(rows[r][c]['contribution'][k]['point'] for c in CLASSES) - v) for r in names for k, v in point(p[r]).items())
    # A2
    far = where['neither']
    if far.any():
        out['sub_table_of_neither'] = dict(rows={k: summary(B, d['sub_' + k], far) for k in ('out', 'in', 'pairing')}, windows_with_one_row=count(B, d['sub_rows'] == 1), windows_with_one_column=count(B, d['sub_columns'] == 1))
        prop['4 three parts add up to g*-M'] = float(np.abs(d['sub_out'] + d['sub_in'] + d['sub_pairing'] - (p['g'] - d['class|M']))[far].max())
    # A3
    sets = {**{c: ('class', where[c]) for c in CLASSES[1:]}, 'pair miss': ('pair', np.isin(cls, GROUPS['pair'])), 'slot miss': ('slot', np.isin(cls, GROUPS['slot']))}
    out['order_within_class'] = {n: dict(windows=count(B, m), windows_with_one_cell=count(B, m & (d[k + '|cells'] == 1)), **{r: summary(B, d[f'{k}|{r}'], m, r in ('ahead', 'behind')) for r in ('lower', 'equal', 'higher', 'ahead', 'behind')}) for n, (k, m) in sets.items() if m.any()}
    if 'step' not in z: out['step'] = '未存'
    else:
        prop['6 gain minus step, mm'] = largest(d, 'gain_over_step'); S1 = {}
        for n, (k, m) in {CLASSES[0]: ('class', where[CLASSES[0]]), **sets}.items():
            if not m.any(): continue
            r = d[k + '|step_ratio']; ok = m & np.isfinite(r); S1[n] = dict(windows=count(B, m), class_mean_step_is_zero=count(B, m & ~np.isfinite(r)), windows_with_one_cell=count(B, m & (d[k + '|cells'] == 1)), ratio=summary(B, r, ok, False), ratio_median=medians(B, r, ok), is_largest=summary(B, d[k + '|step_is_largest'], m, False))
        out['step'] = S1; out['same_step'] = {}
        for n, k, m in (('neither', 'class', far), ('slot miss', 'slot', np.isin(cls, GROUPS['slot']))):
            if not m.any(): continue
            res = {}
            for f in FACTORS:
                h = f'{k}|{f:g}|'; full = f == FACTORS[0]; rule = d[h + 'rule']; ok = m & (rule > 0); x = p['g'] - d[k + '|M']; get = lambda a: d.get(h + a, np.full(cls.shape, np.nan))
                res[f'{f:g}'] = dict(windows=dict(matchable=count(B, ok), same_step=count(B, m & (rule == 1)), both_sides=count(B, m & (rule == 2)), not_matchable=count(B, m & (rule == 0)), one_matchable_cell=count(B, ok & (get('matchable_cells') == 1))), matchable_share=summary(B, (rule > 0).astype(float), m, False),
                                     matchable={'g-M': summary(B, x, ok, full), **{a: summary(B, get(a), ok, full) for a in ('d', 'b', 'd-b', 'ref-M')}}, not_matchable={'g-M': summary(B, x, m & (rule == 0), full)})
                e = 'step %s, factor %g: ' % (n, f); prop['7 ' + e + 'reference step, relative'] = largest(d, h + 'step_error', h + 'step_error_all'); prop[e + 'three parts add up to g*-M'] = float(np.abs(get('d-b') + get('b') + get('ref-M') - x)[ok].max()) if ok.any() else 0.
            out['same_step'][n] = res
    out['properties'] = prop; limit = lambda k: 0 if k[0] == '2' else TOL_MM if k[0] in '16' else TOL_ID; bad = {k: v for k, v in prop.items() if not v <= limit(k)}; need(not bad, '性质不成立 %s' % bad); return out

class Bands:
    """The registered run's own two bands on vehicle-day values, one shared draw."""
    def __init__(self, z, parent):
        sys.path.insert(0, parent)
        from wfr2 import day_bands as day, postlabel_analysis as pa, stat_inference as stat
        self.day, self.pa, self.stat, self.z = day, pa, stat, z; seed, reps, jump = (int(v) for v in z['stream'])
        need((seed, reps) == (day.SEED, day.REPLICATES), '随机流与带程序不符')
        self.groups = {}; self.meta = {}
        for i, k in enumerate(zip(z['city'].tolist(), z['vehicle_day'].tolist())):
            m = (str(z['vehicle'][i]), str(z['date'][i])); need(self.meta.setdefault(k, m) == m, '车日信息冲突'); self.groups.setdefault(k, {}).setdefault(str(z['recording'][i]), []).append(i)
        sig = day.signature(self.daily(np.zeros(len(z['city'])))); bg = np.random.PCG64(seed); rng = np.random.Generator(bg.jumped(jump) if jump else bg)
        self.binding = day.Binding(sig, stat.make_index_bundle(dict(Counter(c for c, _ in sig)), reps, seed, rng=rng)); self.systems = [str(s) for s in z['systems']]
    def daily(self, x):
        mean = self.pa.mean; return self.day.validated([self.day.Day(*k, *self.meta[k], mean([mean([float(x[i]) for i in ix]) for ix in r.values()])) for k, r in self.groups.items()])
    def average(self, rows):
        if len(rows) == 3: return self.day.shared_mean(rows)
        from math import fsum
        return [self.day.Day(d[0].city, d[0].identity, d[0].vehicle, d[0].date, fsum(x.value for x in d) / len(d)) for d in zip(*rows)]
    def __call__(self, x, bands=True):
        rows = {s: self.daily(x[:, j]) for j, s in enumerate(self.systems)}; rows['average'] = self.average(list(rows.values())); out = {}
        for k, d in rows.items():
            out[k] = dict(point=self.pa.mean([r.value for r in d]))
            if bands:
                a, b = self.day.call(d, self.stat, self.binding), self.pa.two_way(d); out[k].update(day=a, cluster=b)
                if a['usable'] and b['usable']: out[k]['zero'] = dict(zip(('case', 'position'), self.pa.positions(0., a, b)))
        return out

def run(z, parent):
    B = Bands(z, parent); menus = sorted(k[5:] for k in z if k.startswith('base_')); res = dict(label=LABEL, unit='mm, positive = smaller error than no replacement in the same menu', stream=dict(seed=int(z['stream'][0]), replicates=int(z['stream'][1]), jump=int(z['stream'][2]), index_sha256=B.binding.bundle.sha256), menus={})
    for m in menus:
        q, top, allmean, info, worst, shape = split(z, m, 'S'); acted = (z['pick_S'] >= 0).T.astype(float)
        r = dict(windows_by_slot_count=shape, identity_max_abs=worst, counts=info, acted_rate_raw={s: float(acted[:, j].mean()) for j, s in enumerate(B.systems)}, acted_rate_day={k: v['point'] for k, v in B(acted, False).items()}, uniform_all_windows=B(allmean))
        for name, key in (('S', 'pick'), ('best_in_S_windows', 'best')): r[name] = {k: ('未存' if v is None else B(v)) for k, v in q[key].items()}
        r['bounds_in_S_windows'] = {k: B(v) for k, v in top.items()}; r['bounds_in_S_windows'].update({k + '-A': B(v - q['pick']['A']) for k, v in top.items()}); r['structure'] = structure_rows(z, B, m, q); r['against_reference_arms'] = reference_rows(z, B, m, q); r['hits'] = hit_rows(z, B, m, q); r['hit_composition'] = composition_rows(z, B, m, q); r['miss_cost'] = miss_rows(z, B, m, q, top, r['hit_composition']); res['menus'][m] = r
    return res, B

if __name__ == '__main__':
    with np.load(sys.argv[1]) as f: z = {k: f[k] for k in f.files}
    res, _ = run(z, sys.argv[2]); res['script_sha256'] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest()
    with os.fdopen(os.open(sys.argv[3], os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), 'w') as f: json.dump(res, f, indent=1, ensure_ascii=False)
    for m, r in res['menus'].items(): print(m, 'slots', r['windows_by_slot_count'], 'identity', r['identity_max_abs'])

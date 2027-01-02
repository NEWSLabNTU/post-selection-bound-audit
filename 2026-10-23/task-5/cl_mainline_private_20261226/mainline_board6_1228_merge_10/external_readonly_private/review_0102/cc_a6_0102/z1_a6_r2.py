"""A6, r2 (SUPP01: two kinds of rank frequency, the ladder of coarse strata, the windows a correction leaves alone). The distribution behind the means, and three questions about the mechanism. 读后补充，非登记终点. Stored scores and label-free steps only; no label, no sealed package, no forward pass.
To use it on another cell, change CELL and nothing below it.
INPUT (npz), N windows, S systems, R replacements, Q deletions, all in mm:  systems (S,) | city vehicle_day vehicle date recording (N,) | r_ptr (N+1,) out_slot (R,) in_cand (R,) | d_ptr (N+1,) del_slot (Q,)
  pick_S (S,N) place of the chosen replacement inside the window, -1 = no action | arm_<name> (N,S) error of each arm | base_<menu> (S,N), rep_<menu> (S,R), del_<menu> (S,Q) error without and with each action
  step (S,R) 30-frame mean distance between the scored trajectory of the action and that of no action, nan where S does not act; step_del (S,Q) the same for deletions, optional | stream (3,) seed, replicates, jump of the bands
A file under "delivered" may be None on a cell that has none; the checks that need it are then listed under "unchecked", never passed in silence. Exit code 0 only when every check that ran has passed."""
CELL = dict(
    name='Wayformer nuPlan 留出',
    folder='/REDACTED/local_v2_0f2d1aa9f88740f11875517a/', npz='inputs_wf_nuplan.npz', npz_sha256='3f53e70c91ab2c4202d2780ceb013d1a1722d304628603a2059666f4c38c082b', out='a6_r2.json',
    tools=['/REDACTED/local_v2_506d36c1ba3c7a11994ae584', '/REDACTED/local_v2_ab3a6e52b1c72c4507ef1768'],      # out_in_split_r6.py, and the package wfr2 of the registered run
    bands_parent='/REDACTED/local_v2_506d36c1ba3c7a11994ae584', split_sha256='05881fc5ec214effc91c53352d37163f48ef480dcbbce0ee47925ddb9fd31425',
    arms=dict(none='C-med', policy='S', n6='N6', cg='CG(F0)'),                                                # column arm_<name>
    scored='calibrated', menus=['calibrated', 'native'], deletions=['native'],                               # scored: the menu whose base is the error of the arm "none"
    ranks='换出槽位号就是名次：当前帧到自车的平面距离从近到远，当前帧无效的排在最后。出处 writer/base_dataset_provenance_cl133.py 第 627–630 行',
    resample_jump=3, resample_weighted_jump=4, resamples=2000, workers=6,
    strata=dict(size='candidates', source_size='本窗换入候选的个数，在全部可替换窗里三等分，相等的不拆开',                     # size: 'candidates' or 'ranks' (number of legal ranks of the window)
                speed_npz='/REDACTED/local_v2_b46d29f1025d11124c4a3953', speed_sha256='3b99e4a5dd4053c07c126d3ab7c5c2fa383fe7d3bc02980966bfe84d401502f5', speed='v0', id='window_id', edges=[.5, 5.],      # edges None: thirds over all windows
                source_speed='登记的车速三档（小于 0.5、0.5 到 5、不小于 5 m/s）：正式评分程序 join_stats.py 第 14 行 V_BANDS，strata.py 第 159 行使用',
                least_windows=31, least_days=2, window_jump=6), ladder_sha256='89672b0d0798638ec6cf5a74ca12ad54ff3b347c7fd4add8c84656f6b722b986',
    delivered=dict(rows='/REDACTED/local_v2_fd3df1ac10891087ab20abb5', classes='/REDACTED/local_v2_16a5908e2f17d10967911a1b', formal='/REDACTED/local_v2_048f46ba9b99bb071614bdeb'))

import hashlib, json, multiprocessing, os, pickle, sys, time
import numpy as np
sys.path[:0] = CELL['tools']
import out_in_split_r6 as o, z6_ladder as zl

T0 = time.time(); NAMES = ('same_pair', 'same_slot_only', 'same_candidate_only', 'neither')
def say(*a): print(*a, '%.0fs' % (time.time() - T0), flush=True)
def stop(bad, why):
    if bad: raise SystemExit('停下：' + why)
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()

class U(pickle.Unpickler):
    def find_class(self, m, n):
        if (m, n) in (('collections', 'OrderedDict'), ('builtins', 'set'), ('builtins', 'frozenset')) or m.startswith('numpy'): return super().find_class(m, n)
        return type(n, (tuple,), {'__new__': lambda c, *a, **k: tuple.__new__(c, a)})

def rows_by_rank(z, menu, kind):
    """(N, S, ranks): gain of "rank k goes out, uniform over what comes in" (kind rep), or of deleting rank k (kind del); nan where the window has no such rank. ranks: the slot numbers."""
    base, val = z['base_' + menu], z[kind + '_' + menu]; ptr, slot = (z['r_ptr'], z['out_slot']) if kind == 'rep' else (z['d_ptr'], z['del_slot']); ranks = np.unique(z['out_slot']); s, n = base.shape; out = np.full((n, s, len(ranks)), np.nan)
    for i in range(n):
        q = slice(ptr[i], ptr[i + 1]); u, a, c = np.unique(slot[q], return_inverse=True, return_counts=True)
        if not len(u) or z['r_ptr'][i] == z['r_ptr'][i + 1]: continue
        keep = np.isin(u, ranks); k = np.searchsorted(ranks, u[keep]); stop(len(set(c.tolist())) > 1, '名次的行数不等')
        for j in range(s): out[i, j, k] = (np.bincount(a, base[j, i] - val[j, q]) / c)[keep]
    return out, ranks

def mixed(t, q):
    """per window, the expectation over its legal ranks; q (N,S,ranks) is rescaled on them"""
    legal = np.isfinite(t); p = np.where(legal, q, 0.); tot = p.sum(-1, keepdims=True); p = np.divide(p, tot, out=np.zeros_like(p), where=tot > 0); return (p * np.where(legal, t, 0.)).sum(-1), p, tot[..., 0]

def quart(v): return None if not len(v) else dict(zip(('q25', 'median', 'q75'), (float(x) for x in np.quantile(v, [.25, .5, .75]))))
def top(v, f):
    """share of the sum held by the largest ceil(f n) of n values, all of one sign"""
    v = np.sort(np.abs(v))[::-1]; return None if not len(v) else dict(windows=int(np.ceil(f * len(v))), share=float(v[:int(np.ceil(f * len(v)))].sum() / v.sum()))

TODO = []; BANDS = None
def later(x): d = {}; TODO.append((d, x)); return d          # both bands are worked out together at the end, in a few processes
def one(i): return BANDS(TODO[i][1])
RUNGS = {}; COUNTS = {}
def climb(k): return zl.ladder(RUNGS[k], COUNTS, *RUNGS['w'])

def main():
    global BANDS
    C = CELL; stop(sha(o.__file__) != C['split_sha256'] or sha(zl.__file__) != C['ladder_sha256'], '工具程序摘要不符'); F = C['folder']; stop(os.path.exists(F + C['out']), '输出已存在'); stop(sha(F + C['npz']) != C['npz_sha256'], '输入摘要不符')
    with np.load(F + C['npz']) as f: z = {k: f[k] for k in f.files}
    B = BANDS = o.Bands(z, C['bands_parent']); K = B.systems; S = len(K); n = len(z['city']); w = o.registered_weights(B, n); cols = [(k, [j]) for j, k in enumerate(K)] + [('pooled', list(range(S)))]; A = {k: z['arm_' + v] for k, v in C['arms'].items()}; m = C['scored']
    on = (z['pick_S'] >= 0).T; stop(not np.array_equal(z['base_' + m].T, A['none']), '不替换的误差与基准臂不同'); cls = o.hits(z, m)[0]; stop(not np.array_equal(cls > 0, on), '类别与出手窗不同')
    D = {'N6-C-med': A['none'] - A['n6'], 'S-N6': A['n6'] - A['policy'], 'S-CG(F0)': A['cg'] - A['policy'], 'S-C-med': A['none'] - A['policy']}; gain = D['S-C-med']
    stop((gain[~on] != 0).any(), 'A6-a：S 未出手的窗有不为 0 的差值'); res = dict(label=o.LABEL, cell=C['name'], unit='mm，正数表示前者误差低', ranks=C['ranks'], scope='登记的全窗权重，组外记零；窗数和中位数每窗同权', windows=n, unchecked=[]); say('loaded')
    point = lambda x: {k: v['point'] for k, v in B(x, False).items()}; share = lambda x: {**{k: float(w @ x[:, j]) for j, k in enumerate(K)}, 'average': float((w @ x).mean())}
    # 1 distributions
    def dist(x, inside):
        out = {}
        for name, c in cols:
            v = x[:, c][inside[:, c]]; W = np.repeat(w[:, None], len(c), 1)[inside[:, c]] / len(c); p, q = v[v > 0], v[v < 0]; stop(len(p) + len(q) + int((v == 0).sum()) != int(inside[:, c].sum()), 'A6-a：三个窗数之和')
            cut = np.ones(len(v), bool); cut[np.argsort(-np.abs(v), kind='stable')[:int(np.ceil(.01 * len(v)))]] = False
            out[name] = dict(windows=dict(positive=len(p), zero=int((v == 0).sum()), negative=len(q), all=len(v)), weight=dict(positive=float(W[v > 0].sum()), zero=float(W[v == 0].sum()), negative=float(W[v < 0].sum())), nonzero=quart(v[v != 0]),
                             positive_end={'1%': top(p, .01), '10%': top(p, .1)}, negative_end={'1%': top(q, .01), '10%': top(q, .1)}, mean=float(W @ v / W.sum()) if len(v) else None, mean_without_largest_1pct=float(W[cut] @ v[cut] / W[cut].sum()) if cut.any() else None, removed=int((~cut).sum()))
        return out
    allw = np.ones((n, S), bool); res['distribution'] = {**{k: dist(v, allw) for k, v in D.items()}, **{k + ' | ' + c: dist(D[k], cls == i) for k in ('S-N6', 'S-CG(F0)') for i, c in enumerate(NAMES, 1)}}; say('1 distributions')
    # 2 R against C
    res['R_minus_C'] = {}; parts = {}
    for t in C['menus']:
        q = o.split(z, t, 'S')[0]['pick']; parts[t] = q; x = q['R'] - q['C']
        res['R_minus_C'][t] = dict(row=later(x), R_above_C={k: float((x[:, c][on[:, c]] > 0).mean()) for k, c in cols}, equal={k: int((x[:, c][on[:, c]] == 0).sum()) for k, c in cols}, median={k: float(np.median(x[:, c][on[:, c]])) for k, c in cols})
    have = C['delivered']['rows'] is not None; done = json.load(open(C['delivered']['rows']))['menus'] if have else {}; res['unchecked'] += [] if have else ['A6-d', 'A6-e']; far = lambda t, src: max(abs(B(parts[t][r], False)[k]['point'] - done[src]['S'][r][k]['point']) for r in 'RC' for k in (*K, 'average'))
    good = max(far(t, t) for t in C['menus']) if have else 0.; other = dict(zip(C['menus'], C['menus'][::-1])); bad = {t: far(t, other[t]) for t in C['menus']} if have and len(C['menus']) == 2 else {}; say('A6-d R and C against the delivered, largest distance %.2g' % good, '| must fail, menus exchanged: menus that differ', sum(v > 1e-6 for v in bad.values()), 'of', len(bad)); stop(good > 1e-6, 'A6-d 不成立'); stop(any(v <= 1e-6 for v in bad.values()), 'A6-d 必须失败的情形没有失败')
    # 3 the envelope of size
    s = np.full((n, S), np.nan)
    for j in range(S): i = np.flatnonzero(on[:, j]); s[i, j] = z['step'][j, z['r_ptr'][i] + z['pick_S'][j, i]]
    E0 = A['none']; out_of = lambda d, s, e: int(((d < -s - 1e-3) | (d > np.minimum(s, 2 * e - s) + 1e-3)).sum()); v = [out_of(gain[on[:, j], j], s[on[:, j], j], E0[on[:, j], j]) for j in range(S)]; real = [out_of(gain[on[:, j], j], s[on[:, j], j], np.roll(E0[on[:, j], j], 1)) for j in range(S)]
    r = np.random.Generator(np.random.PCG64(20261021).jumped(5)); y, a, b = (np.cumsum(r.normal(0, x, (50000, 30, 2)), 1) for x in (60., 40., 60.)); ade = lambda u: np.linalg.norm(u, axis=2).mean(1); e, st = ade(y - a), ade(b); dd = e - ade(y - a - b); made = (out_of(dd, st, e), out_of(dd, st, np.roll(e, 1)))
    say('A6-c violations', v, '| made-up sample aligned, shifted', made, '| real data shifted by one window', real); res['envelope'] = dict(violations=dict(zip(K, v)), made_up=dict(aligned=made[0], shifted=made[1]), real_shifted=dict(zip(K, real))); stop(made[0] or not made[1], 'A6-c 的构造样例'); stop(any(v), 'A6-c 有违例')
    ratio = np.divide(s, E0, out=np.where(s > 0, np.inf, 0.), where=E0 > 0); zone = np.where(on, np.where(ratio <= 1, 1, np.where(ratio <= 2, 2, 3)), 0); ZN = ('s/E0 <= 1', '1 < s/E0 <= 2', 's/E0 > 2')
    def part(x, g, arms=('S-C-med',)):
        return dict(windows=o.count(B, g), weight=share(g.astype(float)), contribution={a: later(np.where(g, D[a], 0.)) for a in arms}, median={k: (float(np.median(gain[:, c][g[:, c]])) if g[:, c].any() else None) for k, c in cols}, positive_share={k: (float((gain[:, c][g[:, c]] > 0).mean()) if g[:, c].any() else None) for k, c in cols})
    res['envelope']['zones'] = {k: part(None, zone == i) for i, k in enumerate(ZN, 1)}; sure = np.where(on, np.maximum(0., s - 2 * E0), 0.); loss = np.maximum(0., -gain); a, b = share(sure), share(loss); res['envelope'].update(certain_loss=a, loss_of_losing_windows=b, certain_share={k: a[k] / b[k] for k in a}, zones_by_class={k: {c: o.count(B, (zone == i) & (cls == h)) for h, c in enumerate(NAMES, 1)} for i, k in enumerate(ZN, 1)}); say('3 envelope')
    # 4 groups known at decision time
    def sizes(extra):
        """step of the pick over the median, and over the largest, of every other action S can take (replacements); extra: count the deletions in as well"""
        rel, big, five = np.full((n, S), np.nan), np.full((n, S), np.nan), np.zeros((n, S), int); edges = {}
        for j, k in enumerate(K):
            i = np.flatnonzero(on[:, j])
            for h in i:
                rest = np.delete(z['step'][j, z['r_ptr'][h]:z['r_ptr'][h + 1]], z['pick_S'][j, h]); rest = np.r_[rest, z['step_del'][j, z['d_ptr'][h]:z['d_ptr'][h + 1]]] if extra else rest; stop(not np.isfinite(rest).all(), '出手窗缺步长'); med, mx = np.median(rest), rest.max(); rel[h, j] = s[h, j] / med if med > 0 else np.inf; big[h, j] = s[h, j] / mx if mx > 0 else np.inf
            p = np.array_split(i[np.argsort(rel[i, j], kind='stable')], 5); edges[k] = [[float(rel[q, j].min()), float(rel[q, j].max())] for q in p]
            for g, q in enumerate(p, 1): five[q, j] = g
        return rel, big, five, edges
    rel, big, five, edges = sizes(False); also = None
    if 'step_del' in z: _, b2, f2, _ = sizes(True); also = {'five': o.count(B, five != f2), **{'strict %g' % f: o.count(B, on & ((big > f) != (b2 > f))) for f in (1.5, 1.25, 2.)}}
    ALL = ('S-C-med', 'S-N6', 'S-CG(F0)'); G = {'five': {('group %d' % g if g else 'not acted'): part(None, five == g, ALL) for g in (1, 2, 3, 4, 5, 0)}, **{'strict %g' % f: {'above': part(None, on & (big > f), ALL), 'not above': part(None, on & ~(big > f), ALL), 'not acted': part(None, ~on, ALL)} for f in (1.5, 1.25, 2.)}}; res['groups'] = dict(ratio_edges_of_five=edges, windows_that_change_group_with_deletions=also, **G); say('4 groups')
    # 5 the same windows?
    def cross(x):
        out = {}
        for name, c in cols:
            g = on[:, c]; a, b = gain[:, c][g], x[:, c][g]; t = {p: {q: int(((np.sign(a) == u) & (np.sign(b) == v)).sum()) for q, v in (('positive', 1), ('zero', 0), ('negative', -1))} for p, u in (('positive', 1), ('negative', -1), ('zero', 0))}; both = (a != 0) & (b != 0)
            stop(sum(sum(q.values()) for q in t.values()) != int(g.sum()), '二乘三表的和'); out[name] = dict(table=t, windows_both_nonzero=int(both.sum()), rank_correlation=o.pearson(o.ranks(a[both]), o.ranks(b[both])) if both.sum() > 2 else None)
        return out
    direct = {'N6': D['N6-C-med'], 'CG(F0)': A['none'] - A['cg']}; res['S_against'] = {k: cross(v) for k, v in direct.items()}; res['S_where_arm_is_still'] = {k: part(None, on & (v == 0)) for k, v in direct.items()}
    off = [k for k in direct for c, _ in cols if res['S_where_arm_is_still'][k]['windows'][c] + res['S_against'][k][c]['windows_both_nonzero'] != int(on[:, dict(cols)[c]].sum())]; say('5 cross tables | A6-h sums that differ', len(off), 'of', 2 * len(cols)); stop(off, 'A6-h 不成立')
    # strata of the ladder, fixed before any gain is looked at
    G0 = C['strata']; stop(sha(G0['speed_npz']) != G0['speed_sha256'], '车速文件摘要不符')
    with np.load(G0['speed_npz']) as f: stop(f[G0['id']].tolist() != z['window_id'].tolist(), '车速的窗序不同'); v0 = f[G0['speed']]
    full = np.diff(z['r_ptr']) > 0; slots = np.array([len(np.unique(z['out_slot'][a:b])) for a, b in zip(z['r_ptr'], z['r_ptr'][1:])]); size = slots if G0['size'] == 'ranks' else np.diff(z['r_ptr']) // np.maximum(slots, 1); cut = zl.thirds(size[full]); edge = G0['edges'] or zl.thirds(v0); first = np.searchsorted(cut, size, side='left'); second = np.searchsorted(edge, v0, side='right' if G0['edges'] else 'left')
    sig = B.binding.signature; where = {k: i for i, k in enumerate(sig)}; day = np.array([where[k] for k in zip(z['city'].tolist(), z['vehicle_day'].tolist())]); lab = {}; res['strata'] = dict(size=G0['source_size'], size_cuts=[int(c) for c in cut], speed=G0['source_speed'], speed_edges=[float(e) for e in edge], least_windows=G0['least_windows'], least_days=G0['least_days'], systems={})
    for j, k in enumerate(K):
        i = np.flatnonzero(on[:, j]); l1, l2, log = zl.merge(first[i], second[i], day[i], G0['least_windows'], G0['least_days']); lab[j] = (i, l1, l2); res['strata']['systems'][k] = dict(joins=log, var1=[dict(size=sorted(set(first[i][l1 == q].tolist())), windows=int((l1 == q).sum()), days=len(set(day[i][l1 == q].tolist()))) for q in range(l1.max() + 1)], var12=[dict(size=sorted(set(first[i][l2 == q].tolist())), speed=sorted(set(second[i][l2 == q].tolist())), windows=int((l2 == q).sum()), days=len(set(day[i][l2 == q].tolist()))) for q in range(l2.max() + 1)])
    say('strata', [(len(v['var1']), len(v['var12']), len(v['joins'])) for v in res['strata']['systems'].values()], '(groups by size, by size and speed, joins)')
    kind = np.tile([0, 1], 20); ex = np.zeros((40, 2)); ex[np.arange(40), kind] = 1; ex = zl.Rungs(ex, kind, np.full(40, 1 / 40), np.ones(40), np.repeat(np.arange(10), 4), {'var1': kind, 'var12': kind}).merged(np.ones((40, 1)), 1.)[0]; say('hand example: all exchanged %.3f, inside the kind %.3f, own %.3f' % tuple(float(ex[k][0]) for k in ('global', 'var1', 'R'))); stop(abs(ex['global'][0] - .5) > 1e-12 or abs(ex['var1'][0] - 1) > 1e-12 or abs(ex['R'][0] - ex['var1'][0]) > 1e-12, '手算样例不符')
    # 6 exchange of ranks
    res['rank_exchange'] = {}; streams = {q: np.random.Generator(np.random.PCG64(int(z['stream'][0])).jumped(q)) for q in (C['resample_jump'], C['resample_weighted_jump'])}      # one stream each, read on from menu to menu
    own = np.full((n, S), -1)
    for j in range(S): i = np.flatnonzero(on[:, j]); own[i, j] = z['out_slot'][z['r_ptr'][i] + z['pick_S'][j, i]]
    for kind, t in [('rep', t) for t in C['menus']] + [('del', t) for t in C['deletions']]:
        x, ranks = rows_by_rank(z, t, kind); hot = own[..., None] == ranks; f = np.stack([hot[on[:, j], j].mean(0) for j in range(S)]); cut = lambda v: np.where(on, v, 0.); mine, _, _ = mixed(x, hot.astype(float)); even, _, _ = mixed(x, np.ones_like(x)); swap, p, tot = mixed(x, np.broadcast_to(f, x.shape)); stop((tot[on] <= 0).any(), '有出手窗没有合法名次可抽')
        R, E, M = cut(mine), cut(even), cut(swap); src = {'rep': ('R', 'A'), 'del': ('D', 'Dbar')}[kind]; ref = done[t]['S'] if have else {}; near = [max(abs(point(v)[k] - ref[c][k]['point']) for k in (*K, 'average')) if isinstance(ref.get(c), dict) else None for c, v in zip(src, (R, E))]; res['unchecked'] += [f'A6-e {t} {c}' for c, v in zip(src, near) if v is None and have]
        say('A6-e', kind, t, 'own rank and uniform against the delivered', near); stop(any(v is not None and v > 1e-6 for v in near), 'A6-e 不成立')
        fw = np.stack([(hot[on[:, j], j] * w[on[:, j], None]).sum(0) for j in range(S)]); mass = fw.sum(1, keepdims=True); raw, fw = fw, fw / mass; swap_p, p_p, _ = mixed(x, np.broadcast_to(fw, x.shape)); MP = cut(swap_p)
        gap = []
        for j in range(S):
            i = np.flatnonzero(on[:, j]); legal = np.isfinite(x[i, j]); kinds, which, many = np.unique(legal, axis=0, return_inverse=True, return_counts=True); g = i[which.ravel() == many.argmax()]; u = kinds[many.argmax()]; each = np.where(u, x[g, j], 0.).T @ w[g]; fr, pr = (np.where(u, v[j], 0.) / v[j][u].sum() for v in (f, fw)); left = float(w[g] @ (swap_p[g, j] - swap[g, j])); gap.append((abs(left - float((pr - fr) @ each)), abs(left - float((raw[j] * u - fr) @ each)), len(g), len(i)))
        say('A6-g', kind, t, 'largest %.2g' % max(v[0] for v in gap), '| must fail, weights not rescaled: systems off', sum(v[1] > 1e-6 for v in gap), 'of', S, '| all S windows have the same legal ranks', all(v[2] == v[3] for v in gap)); stop(max(v[0] for v in gap) > 1e-6, 'A6-g 不成立'); stop(any(v[1] <= 1e-6 for v in gap), 'A6-g 必须失败的情形没有失败')
        always = np.stack([np.nansum(np.where(on[:, j, None], x[:, j], np.nan) * w[:, None], 0) for j in range(S)]); always = np.vstack([always, always.mean(0)]); r0 = [point(R)[k] for k in (*K, 'average')]
        def again(p, jump):
            rng = streams[jump]; draws = np.zeros((S, C['resamples']))
            for j in range(S):
                i = np.flatnonzero(on[:, j]); c = np.cumsum(p[i, j], 1); c /= c[:, -1:]; last = (p[i, j] > 0).shape[1] - 1 - (p[i, j][:, ::-1] > 0).argmax(1); val = np.where(np.isfinite(x[i, j]), x[i, j], 0.) * w[i, None]
                for d in range(0, C['resamples'], 100):
                    u = rng.random((100, len(i))); k = np.minimum((u[:, :, None] >= c[None]).sum(-1), last); draws[j, d:d + 100] = val[np.arange(len(i)), k].sum(1)
            draws = np.vstack([draws, draws.mean(0)]); return {k: dict(low=float(np.quantile(v, .025)), high=float(np.quantile(v, .975)), at_least_R=float((v >= r).mean()), mean=float(v.mean())) for k, v, r in zip((*K, 'average'), draws, r0)}
        ahead = lambda d: dict(own_above={k: float((d[:, c][on[:, c]] > 0).mean()) for k, c in cols}, median={k: float(np.median(d[:, c][on[:, c]])) for k, c in cols}); kept = lambda v: {k: {int(a): float(b) for a, b in zip(ranks, v[j])} for j, k in enumerate(K)}; d, dp = R - M, R - MP; name = ('只删不换 ' if kind == 'del' else '') + t
        res['rank_exchange'][name] = dict(R=later(R), A=later(E), best_single_rank={k: dict(rank=int(ranks[v.argmax()]), value=float(v.max())) for k, v in zip((*K, 'average'), always)}, weighted_minus_counted=later(MP - M), distance_to_delivered=near,
            by_weight=dict(frequency=kept(fw), exchanged=later(MP), R_minus_exchanged=later(dp), exchanged_minus_A=later(MP - E), **ahead(dp), resampled=again(p_p, C['resample_weighted_jump'])), by_count=dict(frequency=kept(f), exchanged=later(M), R_minus_exchanged=later(d), exchanged_minus_A=later(M - E), **ahead(d), resampled=again(p, C['resample_jump'])))
        for how in ('by_weight', 'by_count'):
            q = []
            for j in range(S): i, l1, l2 = lab[j]; r = zl.Rungs(x[i, j], np.searchsorted(ranks, own[i, j]), w[i], w[i] if how == 'by_weight' else np.ones(len(i)), day[i], {'var1': l1, 'var12': l2}); r.ix = i; q.append(r)
            RUNGS[name, how] = q; side = point(MP if how == 'by_weight' else M); flat = max(abs(float(r.merged(np.ones((len(r.ix), 1)), 1.)[0]['global'][0]) - side[k]) for r, k in zip(q, K)); say('A6-f', name, how, 'one stratum, own day kept, against the exchange above %.2g' % flat); stop(flat > 1e-6, 'A6-f 不成立')
    say('6 ranks')
    COUNTS['窗级'] = np.random.Generator(np.random.PCG64(int(z['stream'][0])).jumped(G0['window_jump'])).multinomial(n, np.full(n, 1 / n), int(z['stream'][1])).astype(np.int16); COUNTS['车日整群'] = zl.day_counts(sig, B.binding.bundle); RUNGS['w'] = (w, day); todo = [k for k in RUNGS if k != 'w']
    with multiprocessing.get_context('fork').Pool(C['workers']) as p:
        res['ladder'] = {}
        for (a, how), (rows, fell) in zip(todo, p.imap(climb, todo, chunksize=1)): res['ladder'].setdefault(a, {})[how] = dict(rows=dict(zip((*K, 'average'), rows)), windows_that_fell_back=fell)
        say('ladder')
        for (d, _), r in zip(TODO, p.imap(one, range(len(TODO)))): d.update(r)
    say('bands', len(TODO), 'rows')
    if have:
        flat = lambda x, y: [abs(x[k][b][e] - y[k][b][e]) for k in (*K, 'average') for b in ('day', 'cluster') for e in ('low', 'high', 'se')]; mine = {t: res['rank_exchange'][t]['R'] for t in C['menus']}; worse = {t: max(flat(mine[t], done[t]['S']['R'])) for t in C['menus']}; swapped = {t: sum(v > 1e-6 for v in flat(mine[other[t]], done[t]['S']['R'])) for t in C['menus'] if other[t] != t}
        say('own check, r2: bands of R against the delivered bands, largest difference', {k: float('%.2g' % v) for k, v in worse.items()}, '| must fail, R of the other menu: values beyond 1e-6 mm', swapped, 'of 24 each'); stop(max(worse.values()) > 1e-6, 'R 的带与已交付的不同'); stop(not all(swapped.values()), 'R 的带核对必须失败的情形没有失败')
        apart = max(abs(rows['rows'][k][a]['point'] - done[t]['S'][a][k]['point']) for t in C['menus'] for rows in res['ladder'][t].values() for k in (*K, 'average') for a in 'RA'); say('ladder, first and last level against the delivered A and R, largest difference %.2g' % apart); stop(apart > 1e-6, '阶梯两端与已交付的不同')
    refs = []
    if C['delivered']['formal'] is not None:
        with open(C['delivered']['formal'], 'rb') as f: T = U(f).load()['bands']['tables']
        get = lambda d, k: d[int(k)] if int(k) in d else d[k]; refs.append({a: {**{k: float(get(T[a], k)['point']) for k in K}, 'average': float(T[a]['average']['point'])} for a in ALL})
    if C['delivered']['classes'] is not None:
        tab = json.load(open(C['delivered']['classes']))['A']['arms']; refs.append({a: {k: sum(x['contribution'][k]['point'] for x in tab[C['arms'][b]]['rows'].values()) for k in (*K, 'average')} for a, b in zip(ALL, ('none', 'n6', 'cg'))})
    if not refs: res['unchecked'].append('A6-b')
    gaps = {(name, a): max(abs(sum(x['contribution'][a][k]['point'] for x in rows.values()) - r[a][k]) for r in refs for k in (*K, 'average')) for name, rows in [('zones', res['envelope']['zones']), *G.items()] for a in (ALL[:1] if name == 'zones' else ALL)} if refs else {}
    say('A6-b sums against the stored rows, largest distance %.2g' % max(gaps.values(), default=np.nan), 'of', len(gaps), 'sums,', len(refs), 'stored sources'); stop(max(gaps.values(), default=0.) > 1e-6, 'A6-b 不成立')
    res['sums_against_stored_rows_max'] = max(gaps.values(), default=None); res['sources'] = dict(npz=C['npz_sha256'], **{os.path.basename(p): sha(p) for p in C['delivered'].values() if p}, script=sha(os.path.abspath(__file__)), out_in_split_r6=sha(o.__file__), z6_ladder=sha(zl.__file__), speed=G0['speed_sha256'])
    with os.fdopen(os.open(F + C['out'], os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), 'w') as f: json.dump(res, f, indent=1, ensure_ascii=False)
    say('END', time.strftime('%F %T %z'), sha(F + C['out']))
if __name__ == '__main__': print('START', time.strftime('%F %T %z'), flush=True); main()

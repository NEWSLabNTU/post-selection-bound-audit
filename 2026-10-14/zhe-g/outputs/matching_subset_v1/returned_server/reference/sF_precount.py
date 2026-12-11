"""Step 6 (F): matching pre-count.
Cache (setting-independent): for every target candidate i in C_w (all target windows) and every donor instance d of the same
city and type from another recording, the B.5 calipers except E <= l are evaluated vectorised; for caliper-passing pairs
the time tolerances, rank condition, naturalness of d placed in the target window (lane D/Phi for vehicle & bicycle,
non-overlap for all types; computed once per (target window, donor instance)), E and delta are stored.
Per-setting filters (never cached): donor library membership, E <= l, usage limit (trajectory = (recording, token):
used < u times in the target group and not used by another candidate of the same target window).
Assignment: per target group, candidates in SHA256("window|rank") order, donor = min delta, ties by SHA256("source window|token")."""
import sys
sys.path.insert(0, '/root/autodl-tmp/matching_precount_v1/code')
from common import *
from sD_features import window_context, naturalness_stats
from fractions import Fraction
from collections import Counter, defaultdict

SPLITS = [('2/3', Fraction(2, 3)), ('3/5', Fraction(3, 5)), ('1/2', Fraction(1, 2))]
LS = [2, 3, 4]; US = [1, 2, 3]

def read_cands(m):
    with gzip.open(WORK / f'cands_{m}.csv.gz', 'rt', encoding='utf-8') as f:
        return list(csv.DictReader(f))

def splits_for(groups_csv):
    """groups_csv rows -> {s_label: dict(T=set, D_target=set, D_none=set, per_city=...)}"""
    out = {}
    tg = defaultdict(list); none = set()
    for r in groups_csv:
        (tg[r['city']].append(r['group_id']) if r['has_target'] == '1' else none.add(r['group_id']))
    for lab, s in SPLITS:
        T = set(); Dt = set(); per = {}
        for c in CITIES:
            g = sorted(tg[c]); n = len(g)
            k = int(s * n + Fraction(1, 2)); k = min(max(k, 1), n - 1)
            T |= set(g[:k]); Dt |= set(g[k:])
            per[c] = dict(n=n, n_T=k, n_D_target=n - k, n_D_none=sum(1 for r in groups_csv if r['city'] == c and r['has_target'] == '0'))
        out[lab] = dict(T=T, D_target=Dt, D_none=set(none), per_city=per)
    return out

def build_cache(m, sigma, thr):
    plan, W = load_all(m)
    Wi = {w['sid']: w for w in W}
    C = read_cands(m)
    Dn = dict(np.load(WORK / f'donors_{m}.npz'))
    nd = len(Dn['rec'])
    d_hash = np.array([sha_text(f'{Dn["wid"][j]}|{Dn["token"][j]}') for j in range(nd)])
    d_x20 = Dn['rows'][:, 19, 0].astype(np.float64); d_y20 = Dn['rows'][:, 19, 1].astype(np.float64)
    raw = Dn['raw']; comps_d = Dn['comps']
    by_ct = defaultdict(list)
    for j in range(nd):
        by_ct[(str(Dn['city'][j]), str(Dn['type'][j]))].append(j)
    by_ct = {k: np.array(v) for k, v in by_ct.items()}
    # candidate arrays (all legal candidates; cache only for natural ones)
    n = len(C)
    ci = dict(wid=np.array([r['window_id'] for r in C]), pos=np.array([int(r['pool_pos']) for r in C]), rec=np.array([r['recording'] for r in C]),
              group=np.array([r['group_id'] for r in C]), city=np.array([r['city'] for r in C]), type=np.array([r['type'] for r in C]),
              token=np.array([r['token'] for r in C]), natural=np.array([int(r['natural']) for r in C]))
    rows = np.stack([Wi[w]['pool'][p] for w, p in zip(ci['wid'], ci['pos'])])
    key = native_key(rows); f = features(rows, key); cc = comps(f)
    check(np.array_equal(key.astype(np.float64), np.array([float(r['key']) for r in C])), 'candidate key mismatch vs D')
    check(np.allclose(cc, np.array([[float(r[k]) for k in COMP] for r in C]), rtol=0, atol=0), 'candidate comps mismatch vs D')
    AT = np.load(WORK / 'anchor_times.npz'); A = {str(s): a for s, a in zip(AT['sids'], AT['a'])}
    ci.update(rows=rows, key=key, raw=np.stack([f['sqrt_key'], f['r'], f['beta'], f['vbar'], f['h'], f['dh']], 1), comps=cc,
              g=rows[:, :, 8], a=np.stack([A[w] for w in ci['wid']]), keyK=np.array([np.float32(float(r['key_K'])) for r in C], np.float32),
              rank=ci['pos'] + 1, hash=np.array([sha_text(f'{w}|{p + 1}') for w, p in zip(ci['wid'], ci['pos'])]))
    P = defaultdict(list); nat_cache = {}
    t0 = time.time()
    wins = sorted(set(ci['wid'][ci['natural'] == 1]))
    for wn, wid in enumerate(wins):
        w = Wi[wid]; ctx = window_context(w)
        check(np.float32(ctx['key_K']) == ci['keyK'][ci['wid'] == wid][0], 'key_K mismatch ' + wid)
        cands = np.flatnonzero((ci['wid'] == wid) & (ci['natural'] == 1))
        per_c = []
        need = set()
        for i in cands:
            t = str(ci['type'][i]); J = by_ct.get((str(ci['city'][i]), t), np.zeros(0, int))
            J = J[Dn['rec'][J] != ci['rec'][i]]
            if not len(J):
                per_c.append((i, J)); continue
            ri = ci['raw'][i]; rd_ = raw[J]
            ok = (np.abs(ri[0] - rd_[:, 0]) <= 2.0) & (np.abs(ri[1] - rd_[:, 1]) <= 2.0) & (np.degrees(cd(ri[2], rd_[:, 2])) <= 15.0) \
                 & (np.abs(ri[3] - rd_[:, 3]) <= 1.0) & (np.degrees(cd(ri[4], rd_[:, 4])) <= 20.0) & (np.degrees(cd(ri[5], rd_[:, 5])) <= 20.0)
            J = J[ok]; per_c.append((i, J)); need.update(J.tolist())
        need = np.array(sorted(need), int)
        if len(need):
            ns = naturalness_stats(np.concatenate([Dn['rows'][need], np.zeros((len(need), 20, 5), np.float32)], -1), Dn['type'][need], ctx)
            loc = {int(j): k for k, j in enumerate(need)}
        for i, J in per_c:
            if not len(J):
                continue
            k = np.array([loc[int(j)] for j in J])
            t = str(ci['type'][i])
            dtg, dta = time_diffs(ci['g'][i][None], ci['a'][i][None], Dn['g'][J], Dn['a'][J])
            rank_ok = Dn['key'][J] > ci['keyK'][i]
            E = np.sqrt((ci['rows'][i, 19, 0].astype(np.float64) - d_x20[J]) ** 2 + (ci['rows'][i, 19, 1].astype(np.float64) - d_y20[J]) ** 2)
            dl = delta(ci['comps'][i][None] - comps_d[J], sigma[t])
            nc = ns['n_counted'][k]
            if t in ('vehicle', 'bicycle'):
                thD, thP = thr[t]['D_max'], thr[t]['Phi_max']
                lD = (nc == 0) | (not thD['applied']) | (ns['D_max'][k] <= (thD['P95'] if thD['applied'] else np.inf))
                lP = (nc == 0) | (not thP['applied']) | (ns['Phi_max'][k] <= (thP['P95'] if thP['applied'] else np.inf))
            else:
                lD = np.ones(len(J), bool); lP = np.ones(len(J), bool)
            ov = ~ns['overlap_fail'][k]
            for name, val in [('cand', np.full(len(J), i)), ('donor', J), ('dtg', dtg), ('dta', dta), ('grid_ok', dtg <= 0.005), ('anchor_ok', dta <= 0.005),
                              ('rank_ok', rank_ok), ('laneD_ok', lD), ('laneP_ok', lP), ('ovl_ok', ov), ('E', E), ('delta', dl),
                              ('d_Dmax', ns['D_max'][k]), ('d_Phimax', ns['Phi_max'][k]), ('d_Dmed', ns['D_med'][k]), ('d_ncount', nc),
                              ('d_ovlmin', ns['overlap_min_m'][k]), ('d_line20', ns['line20'][k]), ('d_lane_na', nc == 0)]:
                P[name].append(np.asarray(val))
        if (wn + 1) % 50 == 0:
            log(m, 'cache windows', wn + 1, '/', len(wins), 'pairs so far', sum(len(x) for x in P['cand']), f'{time.time() - t0:.0f}s')
    P = {k: np.concatenate(v) for k, v in P.items()}
    P['fixed_ok'] = P['grid_ok'] & P['anchor_ok'] & P['rank_ok'] & P['laneD_ok'] & P['laneP_ok'] & P['ovl_ok']
    np.savez_compressed(WORK / f'pairs_cache_{m}.npz', **P)
    return W, Wi, ci, Dn, d_hash, P

def candidate_lists(ci, Dn, d_hash, P):
    """per candidate: fixed-eligible pair indices sorted by (delta, SHA256(source window|token))."""
    L = defaultdict(list)
    idx = np.flatnonzero(P['fixed_ok'])
    for p in idx:
        L[int(P['cand'][p])].append(p)
    out = {}
    for i, ps in L.items():
        out[i] = sorted(ps, key=lambda p: (P['delta'][p], d_hash[P['donor'][p]]))
    return out

def assign(ci, Dn, P, lists, target_groups, lib_recs, l, u, count_usage=False):
    lib = np.isin(Dn['rec'], np.array(sorted(lib_recs)))
    tc = np.flatnonzero(np.isin(ci['group'], np.array(sorted(target_groups))) & (ci['natural'] == 1))
    match = {}; usage_block = Counter(); order = {}
    for g in sorted(target_groups):
        cs = sorted([i for i in tc if ci['group'][i] == g], key=lambda i: ci['hash'][i])
        used = Counter(); used_w = defaultdict(set)
        for n_, i in enumerate(cs):
            order[i] = n_; chosen = None
            for p in lists.get(i, []):                 # full scan so that usage-blocked pairs are counted completely
                d = P['donor'][p]
                if not lib[d] or P['E'][p] > l:
                    continue
                traj = (Dn['rec'][d], Dn['token'][d])
                if used[traj] >= u or traj in used_w[ci['wid'][i]]:
                    usage_block[i] += 1
                    continue
                if chosen is None:
                    chosen = (p, traj)
            if chosen is not None:
                p, traj = chosen
                match[i] = p; used[traj] += 1; used_w[ci['wid'][i]].add(traj)
    return match, usage_block, tc, order

def metrics(ci, Dn, P, sigma_ok, sigma, match, target_groups, legal_mask_T, tw_T):
    mi = np.array(sorted(match), int); pp = np.array([match[i] for i in mi], int)
    n_legal = int(legal_mask_T.sum()); n_tw = len(tw_T)
    qual_w = sorted(set(ci['wid'][mi])) if len(mi) else []
    cov_c = len(mi) / n_legal if n_legal else 0.0; cov_w = len(qual_w) / n_tw if n_tw else 0.0
    gc = len(set(ci['group'][mi])) if len(mi) else 0
    res = dict(T_legal=n_legal, T_target_windows=n_tw, matched=len(mi), cov_candidates=cov_c, qualified_windows=len(qual_w), cov_windows=cov_w,
               coverage_ok=bool(cov_c >= 0.5 and cov_w >= 0.7), Gc=gc, Gc_ok=bool(gc >= 20))
    if len(mi):
        ty = ci['type'][mi]
        e = ci['comps'][mi] - Dn['comps'][P['donor'][pp]]
        z = np.stack([e[j] / np.where(np.isfinite(sigma[ty[j]]), sigma[ty[j]], np.nan) for j in range(len(mi))])
        a = balance_means(z, ty, np.ones(len(mi)), sigma_ok)
        b = balance_means(z, ty, window_weights(ci['wid'][mi], ci['rec'][mi]), sigma_ok)
        strata = {}
        for c in CITIES:
            for t in TYPES:
                s = (ci['city'][mi] == c) & (ty == t)
                if s.sum() >= 30:
                    strata[f'{c}|{t}'] = balance_means(z[s], ty[s], np.ones(int(s.sum())), sigma_ok)
        allv = [a, b] + list(strata.values())
        mx = max(float(np.nanmax(np.abs(v))) if np.isfinite(v).any() else 0.0 for v in allv)
        res.update(balance_a=a.tolist(), balance_b=b.tolist(), balance_c={k: v.tolist() for k, v in strata.items()},
                   balance_a_maxabs=float(np.nanmax(np.abs(a))), balance_b_maxabs=float(np.nanmax(np.abs(b))),
                   balance_c_maxabs=max([float(np.nanmax(np.abs(v))) for v in strata.values()], default=None), balance_c_strata=len(strata),
                   balance_ok=bool(mx <= 0.1))
    else:
        res.update(balance_a=None, balance_b=None, balance_c={}, balance_a_maxabs=None, balance_b_maxabs=None, balance_c_maxabs=None, balance_c_strata=0,
                   balance_ok=False, balance_note='no matched pairs')
    res['all_ok'] = bool(res['coverage_ok'] and res['balance_ok'] and res['Gc_ok'])
    return res

def direct_check(m, ci, Dn, d_hash, Wi, sigma, thr, P, lists, target_groups, lib_recs, l, sample=200, seed=0):
    """Independent per-pair evaluation (scalar code, naturalness recomputed per pair) for a sample of target candidates;
    eligibility must equal cache + filters (excluding the usage limit, which is assignment-order dependent)."""
    tc = np.flatnonzero(np.isin(ci['group'], np.array(sorted(target_groups))) & (ci['natural'] == 1))
    rng = np.random.default_rng(seed); smp = rng.choice(tc, size=min(sample, len(tc)), replace=False)
    lib = set(lib_recs); mism = 0; checked = 0; elig_total = 0
    for i in smp:
        w = Wi[ci['wid'][i]]; ctx = window_context(w); t = str(ci['type'][i])
        cache_set = {int(P['donor'][p]) for p in lists.get(int(i), []) if Dn['rec'][P['donor'][p]] in lib and P['E'][p] <= l}
        direct = set()
        for d in range(len(Dn['rec'])):
            if Dn['city'][d] != ci['city'][i] or Dn['type'][d] != t or Dn['rec'][d] == ci['rec'][i] or Dn['rec'][d] not in lib:
                continue
            a, b = ci['raw'][i], Dn['raw'][d]
            if not (abs(a[0] - b[0]) <= 2 and abs(a[1] - b[1]) <= 2 and np.degrees(cd(a[2], b[2])) <= 15 and abs(a[3] - b[3]) <= 1
                    and np.degrees(cd(a[4], b[4])) <= 20 and np.degrees(cd(a[5], b[5])) <= 20):
                continue
            dx = float(ci['rows'][i, 19, 0]) - float(Dn['rows'][d, 19, 0]); dy = float(ci['rows'][i, 19, 1]) - float(Dn['rows'][d, 19, 1])
            E = float(np.sqrt(dx * dx + dy * dy))
            if E > l:
                continue
            gdiff = max(abs(float(x) - float(y)) for x, y in zip(ci['g'][i], Dn['g'][d])); adiff = max(abs(float(x) - float(y)) for x, y in zip(ci['a'][i], Dn['a'][d]))
            if gdiff > 0.005 or adiff > 0.005 or not (Dn['key'][d] > ci['keyK'][i]):
                continue
            rows = np.concatenate([Dn['rows'][d:d + 1], np.zeros((1, 20, 5), np.float32)], -1)
            ns = naturalness_stats(rows, np.array([t], object), ctx)
            if ns['overlap_fail'][0]:
                continue
            if t in ('vehicle', 'bicycle') and ns['n_counted'][0] > 0:
                if thr[t]['D_max']['applied'] and not ns['D_max'][0] <= thr[t]['D_max']['P95']:
                    continue
                if thr[t]['Phi_max']['applied'] and not ns['Phi_max'][0] <= thr[t]['Phi_max']['P95']:
                    continue
            direct.add(d)
        checked += 1; elig_total += len(direct); mism += int(direct != cache_set)
    return dict(candidates_checked=checked, eligible_pairs=elig_total, mismatching_candidates=mism)

def main():
    disk_guard()
    shaf = (LOGD / 'scales_thresholds.sha256').read_text().split()[0]
    check(sha_file(TAB / 'scales_thresholds.json') == shaf, 'scales_thresholds.json changed after hashing')
    SC = json.loads((TAB / 'scales_thresholds.json').read_text())
    F = dict(scales_thresholds_sha256=shaf, models={})
    for m in MODELS:
        t0 = time.time()
        sig = {t: np.array([SC['models'][m][t]['sigma'][k]['sigma'] if SC['models'][m][t]['sigma'][k]['available'] else np.nan for k in COMP], float) for t in TYPES}
        sig_ok = {t: np.isfinite(sig[t]) for t in TYPES}
        thr = {t: SC['models'][m][t]['thresholds'] for t in TYPES}
        W, Wi, ci, Dn, d_hash, P = build_cache(m, sig, thr)
        lists = candidate_lists(ci, Dn, d_hash, P)
        log(m, 'cache pairs', len(P['cand']), 'fixed-eligible', int(P['fixed_ok'].sum()), f'{time.time() - t0:.0f}s')
        with open(TAB / f'groups_{m}.csv', encoding='utf-8') as f:
            grows = list(csv.DictReader(f))
        g2recs = {r['group_id']: r['recordings'].split('|') for r in grows}
        SP = splits_for(grows)
        tw_all = {w['sid']: w for w in W if w['N'] > w['K']}
        ladder = []; passing = {}; res_all = {}
        for l in LS:
            for slab, s in SPLITS:
                sp = SP[slab]; lib = set(r for g in sp['D_target'] | sp['D_none'] for r in g2recs[g])
                legal_T = np.isin(ci['group'], np.array(sorted(sp['T'])))
                tw_T = [sid for sid, w in tw_all.items() if g2recs and Wi[sid]['rec'] in set(r for g in sp['T'] for r in g2recs[g])]
                for u in US:
                    match, ub, tc, order = assign(ci, Dn, P, lists, sp['T'], lib, l, u)
                    r = metrics(ci, Dn, P, sig_ok, sig, match, sp['T'], legal_T, tw_T)
                    passing[(l, slab, u)] = r['all_ok']; res_all[f'{l}|{slab}|{u}'] = r
                    ladder.append(dict(model=m, l_m=l, s=slab, u=u, T_groups=len(sp['T']), D_target_groups=len(sp['D_target']), D_none_groups=len(sp['D_none']),
                                       T_target_windows=r['T_target_windows'], T_legal_candidates=r['T_legal'], T_natural_candidates=int((legal_T & (ci['natural'] == 1)).sum()),
                                       matched=r['matched'], coverage_candidates=round(r['cov_candidates'], 6), qualified_windows=r['qualified_windows'],
                                       coverage_windows=round(r['cov_windows'], 6), coverage_ok=int(r['coverage_ok']),
                                       balance_a_maxabs=r['balance_a_maxabs'], balance_b_maxabs=r['balance_b_maxabs'], balance_c_maxabs=r['balance_c_maxabs'],
                                       balance_c_strata=r['balance_c_strata'], balance_ok=int(r['balance_ok']), Gc=r['Gc'], Gc_ok=int(r['Gc_ok']), all_ok=int(r['all_ok'])))
                    log(m, 'setting', l, slab, u, 'matched', r['matched'], 'cov', round(r['cov_candidates'], 3), round(r['cov_windows'], 3), 'bal', r['balance_ok'], 'Gc', r['Gc'], 'ok', r['all_ok'])
        write_csv(TAB / f'ladder_{m}.csv', ladder, list(ladder[0].keys()))
        sel = choose_setting(passing)
        M = dict(splits={k: dict(T=sorted(v['T']), D_target=sorted(v['D_target']), D_none=sorted(v['D_none']), per_city=v['per_city']) for k, v in SP.items()},
                 ladder_details=res_all, selected=None if sel is None else dict(l=sel[0], s=sel[1], u=sel[2]),
                 cache=dict(pairs_within_calipers=int(len(P['cand'])), fixed_eligible=int(P['fixed_ok'].sum()), seconds=time.time() - t0))
        if sel is not None:
            l, slab, u = sel; sp = SP[slab]
            lib_main = set(r for g in sp['D_target'] | sp['D_none'] for r in g2recs[g])
            lib_swap = set(r for g in sp['T'] | sp['D_none'] for r in g2recs[g])
            out = {}
            for name, tg, lib in [('main', sp['T'], lib_main), ('swap', sp['D_target'], lib_swap)]:
                match, ub, tc, order = assign(ci, Dn, P, lists, tg, lib, l, u)
                legal = np.isin(ci['group'], np.array(sorted(tg)))
                tw = [sid for sid in tw_all if Wi[sid]['rec'] in set(r for g in tg for r in g2recs[g])]
                r = metrics(ci, Dn, P, sig_ok, sig, match, tg, legal, tw)
                dc = direct_check(m, ci, Dn, d_hash, Wi, sig, thr, P, lists, tg, lib, l)
                out[name] = dict(metrics=r, direct_check=dc, matches=[[int(i), int(p)] for i, p in sorted(match.items())],
                                 usage_blocked={str(int(i)): int(v) for i, v in ub.items()}, processing_order={str(int(i)): int(v) for i, v in order.items()})
                log(m, name, 'matched', r['matched'], 'direct check', json.dumps(dc))
                check(dc['mismatching_candidates'] == 0, f'{m} {name}: cache+filter differs from direct per-pair evaluation')
            M['selected_runs'] = out
        F['models'][m] = M
        write_json(WORK / f'stepF_{m}.json', M)
    F['status'] = 'passed' if all(F['models'][m]['selected'] is not None for m in MODELS) else 'NO_SETTING_PASSED for ' + ','.join(m for m in MODELS if F['models'][m]['selected'] is None)
    write_json(WORK / 'stepF.json', dict(status=F['status'], selected={m: F['models'][m]['selected'] for m in MODELS}, scales_thresholds_sha256=shaf))
    dump_read('stepF'); print('STEP_F', F['status'])

if __name__ == '__main__':
    try:
        main()
    except Stop as e:
        write_json(WORK / 'stepF_STOPPED.json', dict(stopped=str(e))); print('STOPPED', e); sys.exit(2)

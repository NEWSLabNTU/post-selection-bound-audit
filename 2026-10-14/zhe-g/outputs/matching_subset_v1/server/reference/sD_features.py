"""Step 4 (D): real-candidate features, naturalness statistics, scales & thresholds (before any split),
then naturalness verdicts C_w. Non-finite inputs of a legal candidate -> STOP."""
import sys
sys.path.insert(0, '/root/autodl-tmp/matching_precount_v1/code')
from common import *
from collections import Counter

def window_context(w):
    """segments, ego xy, S0 xy/valid/ped of window w (all float64)."""
    K = w['K']; P = w['pool']
    S = seg_table(w['matrix'])
    s0 = P[:K].astype(np.float64)
    s0_valid = frame_valid(P[:K]); s0_ped = np.array([t == 'pedestrian' for t in agent_type(P[:K])], bool) if K and len(P) else np.zeros(0, bool)
    return dict(S=S, ego_xy=w['ego'][:, :2].astype(np.float64), s0_xy=s0[:, :, :2], s0_valid=s0_valid, s0_ped=s0_ped,
                key_K=native_key(P[K - 1:K])[0] if len(P) >= K else None)

def naturalness_stats(rows, types, ctx):
    """rows (M,20,9) float32 placed in the window of ctx; returns lane stats + overlap."""
    xy = rows[:, :, :2].astype(np.float64); th = rows[:, :, 2].astype(np.float64)
    ls = lane_stats(xy, th, ctx['S'])
    fail, mind = overlap(xy, np.array([t == 'pedestrian' for t in types], bool), ctx['ego_xy'], ctx['s0_xy'], ctx['s0_valid'], ctx['s0_ped'])
    ls['overlap_fail'] = fail; ls['overlap_min_m'] = mind
    return ls

def q(x, p):
    return float(np.quantile(np.asarray(x, np.float64), p, method='linear'))

def main():
    disk_guard()
    G = load_groups(); RES = dict(models={}); SC = dict(definition='column_value_rules_v2 / matching_precount_v1 Appendix B.6, B.8, B.9, B.12; numpy.std ddof=1; numpy.quantile method=linear; computed on all legal out-of-truncation real candidates before any split', models={})
    meta = {r['recording']: r['city'] for r in csv.DictReader(io.StringIO(rd(CL2 / 'extended_db_metadata.csv', ['recording', 'city']).decode('utf-8')))}
    CAND = {}
    for m in MODELS:
        plan, W = load_all(m)
        rows_all = []; nonfinite = []
        for w in W:
            if w['N'] <= w['K']:
                continue
            P = w['pool']; K = w['K']; L20 = legal20(P); ty = agent_type(P)
            idx = [i for i in range(K, w['N']) if L20[i]]
            if not idx:
                continue
            ctx = window_context(w)
            # non-finite inputs used for these candidates
            used = [P[idx], w['ego'], w['matrix'], P[:K][frame_valid(P[:K])]]
            if not all(np.isfinite(u).all() for u in used):
                nonfinite.append(w['sid']); continue
            R = P[idx]; key = native_key(R); f = features(R, key); c = comps(f)
            ns = naturalness_stats(R, ty[idx], ctx)
            for j, i in enumerate(idx):
                rows_all.append(dict(model=m, window_id=w['sid'], recording=w['rec'], group_id=G[m]['rec2group'][w['rec']], city=meta[w['rec']], type=ty[i],
                                     pool_pos=i, rank=i + 1, token=w['tokens'][i], key=float(key[j]), key_K=float(ctx['key_K']),
                                     sqrt_key=f['sqrt_key'][j], r=f['r'][j], beta=f['beta'][j], vbar=f['vbar'][j], h=f['h'][j], dh=f['dh'][j],
                                     **{COMP[k]: c[j, k] for k in range(9) if COMP[k] not in ('sqrt_key', 'r', 'vbar')},
                                     D_max=ns['D_max'][j], Phi_max=ns['Phi_max'][j], D_med=ns['D_med'][j], n_counted=int(ns['n_counted'][j]),
                                     line20=int(ns['line20'][j]), overlap_fail=bool(ns['overlap_fail'][j]), overlap_min_m=ns['overlap_min_m'][j],
                                     c_w=len(idx)))
        check(not nonfinite, f'{m}: non-finite inputs for legal candidates in windows {nonfinite[:10]}')
        check(len(rows_all) == {'SF': 9516, 'WF': 9025}[m], f'{m} candidate rows {len(rows_all)}')
        allc = np.array([[r[k] for k in COMP] for r in rows_all])
        check(np.isfinite(allc).all(), f'{m}: non-finite features')
        CAND[m] = rows_all
        # ---- scales & thresholds
        S_m = {}
        for t in TYPES:
            sel = [r for r in rows_all if r['type'] == t]; X = np.array([[r[k] for k in COMP] for r in sel]).reshape(-1, 9)
            sig = {}
            for k in range(9):
                x = X[:, k]; n = int(np.isfinite(x).sum())
                s = float(np.std(x[np.isfinite(x)], ddof=1)) if n >= 2 else None
                ok = (s is not None) and np.isfinite(s) and s > 0
                sig[COMP[k]] = dict(sigma=s if ok else None, n=n, available=bool(ok),
                                    note=None if ok else ('fewer than 2 valid samples' if n < 2 else ('sigma == 0' if s == 0 else 'non-finite sigma')))
            th = {}
            if t in ('vehicle', 'bicycle'):
                for name in ['D_max', 'Phi_max']:
                    app = [r[name] for r in sel if r['n_counted'] > 0]
                    th[name] = dict(P95=q(app, 0.95) if app else None, n_applicable=len(app), n_not_applicable=len(sel) - len(app),
                                    applied=bool(app), small_sample=bool(0 < len(app) < 20),
                                    note=None if app else 'no applicable sample: criterion not applied for this type')
            else:
                app = [r['D_med'] for r in sel if r['n_counted'] > 0]
                th['D_med'] = dict(P5=q(app, 0.05) if app else None, P95=q(app, 0.95) if app else None, n_applicable=len(app),
                                   n_not_applicable=len(sel) - len(app), small_sample=bool(0 < len(app) < 20), diagnostic_only=True,
                                   note=None if app else 'no applicable sample: diagnostic not computed')
            S_m[t] = dict(n_candidates=len(sel), sigma=sig, thresholds=th)
        SC['models'][m] = S_m
    TAB.mkdir(exist_ok=True)
    p = TAB / 'scales_thresholds.json'; write_json(p, SC); h = sha_file(p)
    (LOGD / 'scales_thresholds.sha256').write_text(f'{h}  scales_thresholds.json  written {time.strftime("%Y-%m-%dT%H:%M:%S%z")}\n')
    log('SCALES_THRESHOLDS_SHA256', h)
    # ---- naturalness verdicts
    for m in MODELS:
        S_m = SC['models'][m]; out = []
        for r in CAND[m]:
            t = r['type']; lane_na = r['n_counted'] == 0
            lD = lP = True
            if t in ('vehicle', 'bicycle') and not lane_na:
                th = S_m[t]['thresholds']
                if th['D_max']['applied']:
                    lD = r['D_max'] <= th['D_max']['P95']
                if th['Phi_max']['applied']:
                    lP = r['Phi_max'] <= th['Phi_max']['P95']
            r.update(lane_na=int(lane_na and t != 'pedestrian'), lane_D_fail=int(not lD), lane_Phi_fail=int(not lP), overlap_fail=int(r['overlap_fail']),
                     natural=int(lD and lP and not r['overlap_fail']))
            out.append(r)
        fields = list(out[0].keys())
        write_csv(WORK / f'cands_{m}.csv.gz', out, fields, gz=True)
        tab = {}
        for c in CITIES:
            for t in TYPES:
                s = [r for r in out if r['city'] == c and r['type'] == t]
                tab[f'{c}|{t}'] = dict(legal=len(s), natural=sum(r['natural'] for r in s), fail_lane_D=sum(r['lane_D_fail'] for r in s),
                                       fail_lane_Phi=sum(r['lane_Phi_fail'] for r in s), fail_overlap=sum(r['overlap_fail'] for r in s),
                                       lane_not_applicable=sum(r['lane_na'] for r in s))
        nat_w = Counter(r['window_id'] for r in out if r['natural'])
        RES['models'][m] = dict(legal=len(out), natural=sum(r['natural'] for r in out), by_city_type=tab,
                                target_windows_with_Cw_nonempty=len(nat_w))
        log(m, 'natural', RES['models'][m]['natural'], 'of', len(out))
    RES['scales_thresholds_sha256'] = h; RES['status'] = 'passed'
    write_json(WORK / 'stepD.json', RES); dump_read('stepD')
    print('STEP_D passed', h)

if __name__ == '__main__':
    try:
        main()
    except Stop as e:
        write_json(WORK / 'stepD_STOPPED.json', dict(stopped=str(e))); print('STOPPED', e); sys.exit(2)

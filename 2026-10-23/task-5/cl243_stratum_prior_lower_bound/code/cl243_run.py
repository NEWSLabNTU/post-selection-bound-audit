"""CL243 driver (241): SPEC_CL243_v1_0.md (12523913...) section 3, all quantities, one process.

Per system (seed): pass 1 constructs cl131.scoring.H5Truth('dev', h5, cache, 'scoring', <existing unlock>) (check_split
first) and gets the truth of every evaluation window once -> e (in memory only) and J(S0); priors are built from e; pass 2
reads only the ledger shards and scores every action with the priors.  Realized gains, U, bands, the P6 grid / selection
rule and the P7 quantities come from the frozen policy code v1.2 (cl162.core / labels / report) and the real label table;
the run checks that the label table equals the gains recomputed from the truth read here.

Exclusion sets ("keys"): outer fold a -> {a} (prior for fold-a windows); inner (a, b) -> {a, b} (held-out scores of the
fold-b windows when fold a is the outer test fold).  A prior for key K uses the replaceable windows of the days whose fold
is not in K.
"""
import argparse
import csv
import hashlib
import json
import math
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl240_core as C  # noqa: E402
import cl243_core as P  # noqa: E402

N_FOLDS = 5
STRATS = ('P3', 'P10')
TOL_LABEL_MM = 1e-6        # label table vs gains recomputed from the truth read here
TOL_U_MM = 1e-9            # in-run oracle checks


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def strip(o):
    if isinstance(o, dict):
        return {str(k): strip(v) for k, v in o.items() if not str(k).startswith('_')}
    if isinstance(o, (list, tuple)):
        return [strip(v) for v in o]
    if isinstance(o, np.floating):
        return float(o)
    if isinstance(o, np.integer):
        return int(o)
    if isinstance(o, np.ndarray):
        return o.tolist()
    if isinstance(o, float) and not math.isfinite(o):
        return repr(o)
    return o


def key_name(K):
    return '-'.join(str(x) for x in sorted(K))


def all_keys():
    ks = [frozenset({a}) for a in range(N_FOLDS)]
    ks += [frozenset({a, b}) for a in range(N_FOLDS) for b in range(a + 1, N_FOLDS)]
    return ks


def run(cfg, out_dir, log):
    sys.path.insert(0, cfg['v12_code'])
    from cl162 import core as PC
    from cl162 import labels as LB
    from cl162 import report as RP
    from cl131 import ledger as L
    from cl131 import scoring as SC
    from cl131.common import tools_sha256
    started = time.strftime('%Y-%m-%d %H:%M:%S %z')
    if os.path.exists(out_dir):
        raise SystemExit('%s exists' % out_dir)
    checks = {'inputs': {}, 'systems': {}}
    for name, (path, want) in cfg['files'].items():
        got = sha256_file(path)
        checks['inputs'][name] = got
        if got != want:
            raise RuntimeError('%s SHA %s != %s' % (name, got, want))
    if tools_sha256() != cfg['tools_sha256']:
        raise RuntimeError('tools_sha256')
    dev = PC.Dev(cfg['features'], verify=True, load_x=False)
    lab = LB.open_label_table(cfg['table'], cfg['features'], real_unlock=cfg['label_unlock'])
    SI = RP.load_stat_inference(cfg['stat_inference'])
    rep = RP.Reporter(dev, lab, float(cfg['delta']), SI, RP.Options())
    n = dev.n
    wids = list(dev.window_id)
    fold, day, rec, v0, repl = dev.fold, dev.day, dev.rec, dev.v0, dev.repl
    if sorted(set(fold.tolist())) != list(range(N_FOLDS)):
        raise RuntimeError('fold table')
    dry = cfg.get('dryrun')
    keys = all_keys()
    elig = {K: repl & ~np.isin(fold, sorted(K)) for K in keys}
    out = {'systems': {}, 'average': {}}
    per_sys = {name: [] for name in ()}
    collect = {}
    for si, sysv in enumerate(PC.SYSTEMS):
        if dry and sysv not in dry['systems']:
            continue
        sd = [x for x in cfg['seeds'] if int(x['system']) == sysv][0]
        lrows = L._ledger_rows(sd['ledger'])
        if sorted(lrows) != sorted(wids) or len(lrows) != n:
            raise RuntimeError('ledger windows differ from the evaluation windows')
        # ---------------- pass 1: truth
        log('[cl243] %d pass 1' % sysv)
        if dry:
            truth = None
        else:
            with open(sd['unlock'], encoding='utf-8') as f:
                truth = SC.H5Truth('dev', cfg['h5'], cfg['cache'], 'scoring', json.load(f))
        E = np.empty((n, C.SCORE_FRAMES, 2)); J0 = np.empty(n)
        t0 = time.time()
        for k, w in enumerate(wids):
            arrays, side = L.load_shard(sd['ledger'], lrows[w])
            if side['window_id'] != w:
                raise RuntimeError('shard id')
            kind = np.asarray(arrays['a_type']).astype(np.int64)
            s0 = int(np.flatnonzero(kind == C.A_S0)[0])
            Y0, _ = C.top1_xy(arrays['traj'][s0:s0 + 1], arrays['probs'][s0:s0 + 1])
            if dry:
                tt = np.arange(1, 31)[:, None] / 30.0
                y = np.round(Y0[0], 1) + tt * np.array([0.4 + 0.01 * (k % 7), -0.3])
            else:
                gt, mask = truth.get(w)
                if not np.asarray(mask)[:30].astype(bool).all():
                    raise RuntimeError('%s: scoring frames' % w)
                y = np.asarray(gt, dtype=np.float64)[:30, :2]
            E[k] = Y0[0] - y
            J0[k] = float(C.ade_mm(Y0[0], y))
        gate = {'dryrun': True} if dry else truth.gate
        del truth
        chk = {'truth_gate': gate, 'pass1_seconds': round(time.time() - t0, 1)}
        # ---------------- priors
        pri = {st: {K: P.build_prior(E, v0, day, rec, elig[K], st) for K in keys} for st in STRATS}
        fallback = {st: 0 for st in STRATS}

        def ebar_of(st, K, k):
            p = pri[st][K]
            s = int(p['strata'][k])
            if s in p['prior']:
                return p['prior'][s]
            fallback[st] += 1                                   # empty layer in the training data -> P3 prior
            q = pri['P3'][K]
            return q['prior'][int(q['strata'][k])]
        # ---------------- pass 2: ledger only
        log('[cl243] %d pass 2' % sysv)
        S = {(st, K): {'sw': np.full(n, np.nan), 'row': np.full(n, -1, dtype=np.int64),
                       'de': np.full(n, np.nan), 'slot': np.full(n, -1, dtype=np.int64)} for st in STRATS for K in keys}
        cpi = {(st, v): {'gain': np.empty(n), 'pred': np.empty(n)} for st in STRATS for v in ('full', 'x')}
        orc = {'sw': np.full(n, np.nan), 'row': np.full(n, -1, dtype=np.int64)}
        mx = {'label_D': 0.0, 'label_Gdel': 0.0, 'label_JS0': 0.0, 'dhat_eq_D_when_ebar_eq_e': 0.0}
        t0 = time.time()
        for k, w in enumerate(wids):
            g = int(fold[k])
            for st in STRATS:
                eb = ebar_of(st, frozenset({g}), k)
                for v, c in (('full', eb), ('x', P.x_only(eb))):
                    cpi[(st, v)]['gain'][k] = P.cpi_gain(E[k], c, J0[k])
                    cpi[(st, v)]['pred'][k] = P.cpi_pred(eb, c)
            mx['label_JS0'] = max(mx['label_JS0'], abs(J0[k] - float(lab['JS0'][si, 0, k])))
            if not repl[k]:
                continue
            arrays, side = L.load_shard(sd['ledger'], lrows[w])
            kind = np.asarray(arrays['a_type']).astype(np.int64)
            s0 = int(np.flatnonzero(kind == C.A_S0)[0])
            Y, _ = C.top1_xy(arrays['traj'], arrays['probs'])
            sw, de = kind == C.A_REP, kind == C.A_DEL
            wi = int(dev.widx[k]); a0, M = int(dev.row_off[wi]), int(dev.n_rows[wi])
            o_l = np.asarray(arrays['o_slot'])[sw].astype(np.int64); i_l = np.asarray(arrays['i_index'])[sw].astype(np.int64)
            if int(sw.sum()) != M or not (np.array_equal(o_l, dev.row_o[a0:a0 + M]) and np.array_equal(i_l, dev.row_i[a0:a0 + M])):
                raise RuntimeError('%s: ledger swaps do not match the x_oi rows' % w)
            if not np.array_equal(np.asarray(arrays['o_slot'])[de].astype(np.int64), np.arange(1, C.K + 1)):
                raise RuntimeError('%s: deletion slots' % w)
            D = C.gains(Y, s0, Y[s0] - E[k])
            mx['label_D'] = max(mx['label_D'], float(np.max(np.abs(D[sw] - lab['D'][si, 0, a0:a0 + M]))))
            mx['label_Gdel'] = max(mx['label_Gdel'], float(np.max(np.abs(D[de] - lab['Gdel'][si, 0, wi * C.K:(wi + 1) * C.K]))))
            dd = P.dhat(Y, s0, E[k])
            mx['dhat_eq_D_when_ebar_eq_e'] = max(mx['dhat_eq_D_when_ebar_eq_e'], float(np.max(np.abs(dd - D))))
            j, val = P.best_first(D[sw])
            orc['sw'][k], orc['row'][k] = val, a0 + j
            need = [frozenset({g})] + [frozenset({a, g}) for a in range(N_FOLDS) if a != g]
            stack, idx = [], []
            for st in STRATS:
                for K in need:
                    stack.append(ebar_of(st, K, k)); idx.append((st, K))
            dh = P.dhat(Y, s0, np.stack(stack))
            for p_, (st, K) in enumerate(idx):
                j, val = P.best_first(dh[p_][sw])
                S[(st, K)]['sw'][k], S[(st, K)]['row'][k] = val, a0 + j
                j, val = P.best_first(dh[p_][de])
                S[(st, K)]['de'][k], S[(st, K)]['slot'][k] = val, j + 1
            if (k + 1) % 500 == 0:
                log('[cl243]   pass 2 %d windows %.0f s' % (k + 1, time.time() - t0))
        chk.update(pass2_seconds=round(time.time() - t0, 1), max_abs_diff=mx, p10_empty_layer_fallbacks=fallback)
        if not dry and (mx['label_D'] > TOL_LABEL_MM or mx['label_Gdel'] > TOL_LABEL_MM or mx['label_JS0'] > TOL_LABEL_MM
                        or mx['dhat_eq_D_when_ebar_eq_e'] > TOL_U_MM):
            raise RuntimeError('%d: label / identity reconciliation failed %s' % (sysv, json.dumps(mx)))
        # ---------------- selection
        R = {}
        acts_all = {}
        r_idx = np.flatnonzero(repl)
        for st in STRATS:
            for pol, kind_ in (('S', 'swap'), ('D', 'del')):
                fam = 'swap' if kind_ == 'swap' else 'del'
                scol, bcol = ('sw', 'row') if kind_ == 'swap' else ('de', 'slot')
                sc_o = np.full(n, np.nan); b_o = np.full(n, -1, dtype=np.int64)
                for k in r_idx:
                    K = frozenset({int(fold[k])})
                    sc_o[k], b_o[k] = S[(st, K)][scol][k], S[(st, K)][bcol][k]
                vers = {}
                for vname, tau in (('always', -math.inf), ('positive', 0.0)):
                    vers[vname] = (PC.apply_threshold(dev, kind_, sc_o[r_idx], b_o[r_idx], tau, r_idx, pred=sc_o[r_idx]), None)
                parts, sels = [], []
                for a in range(N_FOLDS):
                    train_days = set(range(len(dev.day_names))) - dev.fold_days(a)
                    tr = np.array([k for k in r_idx if int(fold[k]) != a], dtype=np.int64)
                    sc_t = np.array([S[(st, frozenset({a, int(fold[k])}))][scol][k] for k in tr])
                    b_t = np.array([S[(st, frozenset({a, int(fold[k])}))][bcol][k] for k in tr], dtype=np.int64)
                    cands = PC.candidate_table(dev, lab, si, kind_, train_days, {None: (tr, sc_t, b_t, sc_t)})
                    ch = PC.select_candidate(cands)
                    te = np.array([k for k in r_idx if int(fold[k]) == a], dtype=np.int64)
                    parts.append(PC.apply_threshold(dev, kind_, sc_o[te], b_o[te], ch['tau'], te, pred=sc_o[te]))
                    sels.append({'outer_fold': a, 'chosen': ch, 'candidates': cands})
                vers['nested'] = (PC.merge(parts, dev), sels)
                for vname, (acts, sels) in vers.items():
                    name = '%s-PI|%s|%s' % (pol, st, vname)
                    res, _ = rep.policy(si, acts, name, fam)
                    res.update(rep.item9(si, acts))
                    on = acts.g
                    if kind_ == 'swap':
                        same = on & (acts.row == orc['row'])
                        res['x_same_as_oracle_share_of_acted'] = {'value': float(same.sum()) / float(on.sum()) if on.any() else math.nan,
                                                                  'same': int(same.sum()), 'acted': int(on.sum())}
                        allc = (b_o[r_idx] == orc['row'][r_idx])
                        res['x_argmax_same_as_oracle_share_of_replaceable'] = {'value': float(allc.mean()), 'same': int(allc.sum()),
                                                                               'windows': int(len(r_idx))}
                    if sels is not None:
                        res['x_selections'] = [{'outer_fold': x['outer_fold'], 'chosen': x['chosen']} for x in sels]
                    R[name] = res
                    acts_all[name] = acts
        # in-run oracle check: ebar = e (D^ = D), "D^ > 0" rule -> U = H-bar; always rule -> mean of max D
        ao = PC.apply_threshold(dev, 'swap', orc['sw'][r_idx], orc['row'][r_idx], 0.0, r_idx, pred=orc['sw'][r_idx])
        u_o = rep.mean_q(PC.window_values(dev, lab, si, ao), band=False)['value']
        h_o = rep.mean_q(rep.H[si, 0], band=False)['value']
        chk['oracle_prior_positive_U_minus_Hbar'] = u_o - h_o
        if not dry and abs(u_o - h_o) > TOL_U_MM:
            raise RuntimeError('oracle check: U %r vs H %r' % (u_o, h_o))
        # ---------------- C-PI and paired differences
        for st in STRATS:
            for v in ('full', 'x'):
                gain, pred = cpi[(st, v)]['gain'], cpi[(st, v)]['pred']
                res = {'1_U': rep.mean_q(gain), '2_action_rate_count': {'value': 1.0, 'acted': n, 'windows': n},
                       '9_pred_mean_acted': rep.mean_q(pred), '9_real_mean_acted': rep.mean_q(gain, band=False),
                       '1_U_replaceable_only_zero_extended': rep.mean_q(np.where(repl, gain, 0.0))}
                for key_, ind in (('D<0', gain < 0), ('D<-Delta', gain < -rep.delta), ('D>Delta', gain > rep.delta)):
                    res['5_share_of_acted_' + key_] = {'value': float(ind.mean())}
                    res['5_ind_' + key_] = rep.mean_q(ind.astype(float), band=False)
                R['C-PI|%s|%s' % (st, v)] = res
            for pol in ('S', 'D'):
                for vname in ('nested', 'always', 'positive'):
                    uw = PC.window_values(dev, lab, si, acts_all['%s-PI|%s|%s' % (pol, st, vname)])
                    for v in ('full', 'x'):
                        R['diff|%s-PI|%s|%s - C-PI|%s' % (pol, st, vname, v)] = {'1_U': rep.mean_q(uw - cpi[(st, v)]['gain'])}
        out['systems'][str(sysv)] = R
        collect[sysv] = R
        # ---------------- priors (aggregates only)
        allp = {st: P.build_prior(E, v0, day, rec, repl.copy(), st) for st in STRATS}
        chk['priors'] = {st: {key_name(K): {'count': {str(s): c for s, c in pri[st][K]['count'].items()}, 'cuts': pri[st][K]['cuts']}
                              for K in keys} for st in STRATS}
        out.setdefault('prior_curves_all_days', {})[str(sysv)] = {
            st: {'count': {str(s): c for s, c in allp[st]['count'].items()}, 'cuts': allp[st]['cuts'],
                 'curve_x_mm': {str(s): (1000.0 * p[:, 0]).tolist() for s, p in allp[st]['prior'].items()},
                 'curve_y_mm': {str(s): (1000.0 * p[:, 1]).tolist() for s, p in allp[st]['prior'].items()}} for st in STRATS}
        out.setdefault('prior_curves_outer_folds', {})[str(sysv)] = {
            st: {key_name(frozenset({a})): {'curve_x_mm': {str(s): (1000.0 * p[:, 0]).tolist() for s, p in pri[st][frozenset({a})]['prior'].items()},
                                            'curve_y_mm': {str(s): (1000.0 * p[:, 1]).tolist() for s, p in pri[st][frozenset({a})]['prior'].items()}}
                 for a in range(N_FOLDS)} for st in STRATS}
        checks['systems'][str(sysv)] = chk
        write_actions(out_dir + '.staging', sysv, wids, acts_all, cpi, fold, PC)
        del E
    # ---------------- three-system averages
    done = [s for s in PC.SYSTEMS if s in collect]
    names = list(collect[done[0]])
    for name in names:
        per = [collect[s][name] for s in done]
        out['average'][name] = rep.average(per)
    os.rename(out_dir + '.staging', out_dir)
    meta = {'started': started, 'finished': time.strftime('%Y-%m-%d %H:%M:%S %z'), 'numpy': np.__version__,
            'script_sha256': {f: sha256_file(os.path.join(HERE, f)) for f in ('cl243_run.py', 'cl243_core.py', 'cl240_core.py')},
            'spec_sha256': cfg['spec_sha256'], 'delta_mm': rep.delta}
    with open(os.path.join(out_dir, 'SUMMARY.json'), 'w', encoding='utf-8') as f:
        json.dump(strip({'meta': meta, 'results': out}), f, indent=1, sort_keys=True)
    with open(os.path.join(out_dir, 'RUN_CHECKS.json'), 'w', encoding='utf-8') as f:
        json.dump(strip(checks), f, indent=1, sort_keys=True)
    return 0


def write_actions(d, sysv, wids, acts_all, cpi, fold, PC):
    os.makedirs(d, exist_ok=True)
    names = sorted(acts_all)
    with open(os.path.join(d, 'ACTIONS_s%d.csv' % sysv), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['window_id', 'fold'] + ['%s|%s' % (nm, c) for nm in names for c in ('act', 'best', 'score', 'tau')] +
                   ['C-PI|%s|%s|gain' % (st, v) for st in STRATS for v in ('full', 'x')])
        for k, wid in enumerate(wids):
            row = [wid, int(fold[k])]
            for nm in names:
                a = acts_all[nm]
                best = int(a.row[k]) if a.kind == 'swap' else int(a.o[k])
                row += [int(a.g[k]), best if a.g[k] else '', repr(float(a.score[k])), repr(float(a.tau[k]))]
            row += [repr(float(cpi[(st, v)]['gain'][k])) for st in STRATS for v in ('full', 'x')]
            w.writerow(row)


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    r = sub.add_parser('run')
    r.add_argument('--config', required=True)
    r.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    with open(a.config, encoding='utf-8') as f:
        cfg = json.load(f)
    return run(cfg, a.out, lambda s: print(s, file=sys.stderr, flush=True))


if __name__ == '__main__':
    sys.exit(main())

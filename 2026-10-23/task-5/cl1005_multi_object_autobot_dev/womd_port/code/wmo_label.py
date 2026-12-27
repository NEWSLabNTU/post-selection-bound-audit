"""Label process of the WOMD multi-object analysis (design 20dcab0f..., dispatch CL1020-29).  One process, one opening.

  A  no label: code, config and input digests; three ledgers into RAM; registered products (S(F0), N6, stored per-fold
     choices, Delta_W, matrix receipt); label-free stage products; forward child started and compared with the ledger.
  B  start line in the access log (durable, read back) -> ACCESS record (exclusive) -> one scan for the three seeds.
  C  refit r-hat with the stored alpha; S(F0) and the k = 1 arm (ledger rows, scored by the code of k = 2, 3, 5) must
     equal the registered per-scene values bit for bit (design section 4, second check); S_k combinations -> child -> scores -> RESULTS_MAIN.json (S_k - N6, S_k - S(F0)).
  D  H_k, H'_k, deletions -> child -> scores -> RESULTS_DESCRIPTIVE.json.  A failure here leaves C's file in place.
  E  end line in the access log.
Truth, per-frame errors and r-hat stay in this process's RAM: they go to no file, no pipe and no message.  The child
receives action indices only.  Any failure after B ends the run: stop record, end line, exit 4; the same root refuses
a second start, and nothing reopens the labels.
usage: wmo_label.py --config CFG --config-sha SHA --mode standin|real --root ROOT [--release P --release-sha SHA --shared-line SHA]
"""
import argparse
import csv
import gc
import io
import json
import math
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import wmo_common as U  # noqa: E402
from wmo_pool import ForwardPool, PoolStop  # noqa: E402


class Injected(RuntimeError):
    pass


class Run:
    def __init__(self, a, cfg):
        self.a, self.cfg, self.root = a, cfg, a.root
        self.t0 = time.time()
        self.stage = 'start'
        self.started = self.opened = False                    # start line written / labels being opened
        self.test = cfg.get('test') or {}
        if self.test and a.mode != 'standin':
            raise U.Refused('test switches exist only in stand-in mode')

    def event(self, name, **k):
        U.append_line(os.path.join(self.root, 'run', 'EVENTS.jsonl'), dict(k, event=name, time=U.now(), seconds=round(time.time() - self.t0, 1)))
        print(U.now(), name, json.dumps(k), flush=True)

    def at(self, name):
        self.stage = name
        self.event('stage', stage=name)
        if self.test.get('fail_at') == name:
            raise Injected('injected failure')


def products(cfg, final_ids):
    """Registered per-scene values and choices, in the order of the registered final list."""
    out = {}
    thr = json.load(open(U.bound(cfg['products']['thresholds']), encoding='utf-8'))
    rec = json.load(open(U.bound(cfg['products']['index_receipt']), encoding='utf-8'))
    for s in U.SEEDS:
        p = cfg['products']['seeds'][str(s)]
        with open(U.bound(p['arm_gains']), newline='', encoding='utf-8') as f:
            rows = list(csv.DictReader(f))
        agg = json.load(open(U.bound(p['aggregates']), encoding='utf-8'))
        proj = json.load(open(U.bound(p['projection_sign']), encoding='utf-8'))
        if [r['scenario_id'] for r in rows] != final_ids:
            raise U.Refused('registered product order')
        col = lambda c: np.array([float(r[c]) for r in rows])  # noqa: E731
        out[s] = {'C': col('C_eval_minus_S0_mm'), 'S': col('S_F0_total_mm'), 'N6': col('N6_F0_total_mm'),
                  'S_row': np.array([int(r['S_F0_action_row']) for r in rows]), 'fold': np.array([int(r['fold']) for r in rows]),
                  'per_fold_S': agg['arms']['per_fold']['S|F0'], 'ratio_12a': agg['item12']['12a']['swap|donor']['point'],
                  'donor_sha': proj['donor_sequence']['item12_sha256']}
    return out, thr, rec


def warmup(pool, I, cfg):
    """The running child against the ledger on a few scenes per seed, before any label is opened: all actions of the
    scene in the ledger's own layout (one request per scene, batches of 128; supplement CL1020-33)."""
    from wmo_free import all_keys, compare
    pos = [i for i, w in enumerate(I.cache.ids) if int(I.metas[w]['L_w']) >= 1][::cfg['warmup_stride']]
    worst, same, count = [0.0], [0], [0]

    def jobs():
        for p in pos:
            yield p, p, {s: all_keys(*I.actions(s, I.cache.ids[p])) for s in U.SEEDS}

    def deliver(_t, p, res):
        for s in U.SEEDS:
            c = compare(*res[str(s)], I.actions(s, I.cache.ids[p])[0])
            worst[0] = max(worst[0], c['xy']); same[0] += int(c['bitwise']); count[0] += 1
            if c['top1_changes']:
                raise U.Refused('warm-up: Top-1 differs from the ledger')
    pool.run(jobs(), deliver)
    if worst[0] > float(cfg['tol_m']):
        raise U.Refused('warm-up: forward differs from the ledger')
    return {'scenes': len(pos), 'scene_seeds': count[0], 'bitwise': same[0], 'max_abs_xy_m': worst[0], 'layout': 'all actions, batches of 128'}


def run(R):
    a, cfg = R.a, R.cfg
    from womdr import environment as ENV, census as CS, draws as DR
    from womdr.common import donor_sequence_sha256, ids_digest
    import cl240_core as C
    import cl1005_core as M
    import wmo_core as W
    import wmo_gate as G
    # ==================================================================================== A: no label
    R.at('environment')
    ENV.establish(cfg, R.root)
    U.check_code(cfg)
    release = G.verify_release(a.release, a.release_sha, a.config_sha, R.root, a.shared_line) if a.mode == 'real' else None
    R.at('inputs')
    I = U.Inputs(cfg, lambda m: R.event('log', message=m))
    with open(U.bound(cfg['products']['final_ids']), encoding='utf-8') as f:
        fin = json.load(f)
    final = fin['ids']
    n = len(final)
    if ids_digest(final) != fin['ordered_ids_sha256'] or not set(final) <= set(I.cache.ids):
        raise U.Refused('registered final list')
    prod, thr, rec = products(cfg, final)
    passers = [s for s in U.SEEDS if thr['gates'][str(s)]]
    if len(passers) < 2:
        raise U.Refused('fewer than two passing seeds')
    delta = float(thr['delta_W_mm'])
    fold = np.array([I.mapping['fold'][w] for w in final])
    if any(not np.array_equal(fold, prod[s]['fold']) for s in U.SEEDS):
        raise U.Refused('folds differ from the registered product')
    pos = np.array([I.cache.pos[w] for w in final])
    Ls = [int(I.metas[w]['L_w']) for w in final]
    idx = [I.cache.indices[p] for p in pos]
    from womdr import inputs as IN
    hist = {r['scenario_id']: r for r in IN.load_table_csv(cfg['history'], 'history features')}
    acts, Y0, dX, rand = {}, {}, {}, {}
    for s in U.SEEDS:
        s0f = {r['scenario_id']: r for r in IN.load_table_csv(cfg['s0_features'][str(s)], 's0 features')}
        dX[s] = W.f0_matrix(final, fold, hist, s0f, Ls, idx)
        acts[s], Y0[s] = {}, np.empty((n, 30, 2))
        for i, w in enumerate(final):
            arrays, kind = I.actions(s, w)
            Y, kk = C.top1_xy(arrays['traj'], arrays['probs'])
            if not np.array_equal(kk, arrays['top1']):
                raise U.Refused('stored Top-1 differs')
            Y0[s][i] = Y[0]
            if Ls[i] >= 1:
                acts[s][i] = (Y, kind)
        with np.load(io.BytesIO(open(U.bound(cfg['free'][str(s)]), 'rb').read()), allow_pickle=False) as z:
            at = {int(p): i for i, p in enumerate(pos)}
            rand[s] = {}
            for p, k, sl, xy in zip(z['pos'], z['k'], z['slots'], z['xy']):
                if int(p) in at:
                    rand[s].setdefault(at[int(p)], {})[int(k)] = ([int(o) for o in sl[:k]], np.array(xy))
        R.event('loaded', seed=s, replaceable=len(acts[s]))
    M_ = DR.build_matrix(n)
    if DR.matrix_digest(M_) != rec['matrix_sha256_int64_le_c'] or rec['ordered_ids_sha256'] != ids_digest(final):
        raise U.Refused('bootstrap matrix differs from the registered one')
    D = DR.Draws(M_)
    R.at('child')
    work = os.path.join(R.root, 'work')
    os.mkdir(work)
    pool = ForwardPool(U.child_configs(cfg, work, a.mode, R.test.get('child')), os.path.join(work, 'child.err'),
                       max_restarts=int(cfg['max_restarts']), backoff=float(cfg['backoff_seconds']), on_event=R.event)
    try:
        pool.ensure()
        R.event('child_probe', result=pool.probe)
        R.event('warmup', **warmup(pool, I, cfg))
        # ================================================================================ B: the one opening
        R.at('before_access')
        start = {'event': 'reserved_before_open', 'purpose': G.PURPOSE, 'mode': a.mode, 'run_root': R.root, 'config_sha256': a.config_sha,
                 'release_sha256': a.release_sha, 'shared_log_start_line_sha256': a.shared_line, 'scan_tag': G.SCAN_TAG,
                 'seeds': list(U.SEEDS), 'pid': os.getpid(), 'time': U.now()}

        def on_stage(nm):
            R.started = True
            if nm == 'labels_opening':
                R.opened = True
            R.at(nm)
        validity, truth, boundary = G.open_once(a.mode, cfg, R.root, I.mapping, I.cache, release, start, on_stage)
        final2, _, census = CS.eligibility(I.mapping, I.cache, validity)
        if final2 != final:
            raise W.CheckStop('eligible scenes differ from the registered final list')
        y = np.stack([truth[w] for w in final])
        del truth, validity
        # ================================================================================ C: main readings
        R.at('refit')
        st, SC, checks = {}, {}, {}
        for si, s in enumerate(U.SEEDS):
            dev, X = dX[s]
            st[s] = W.SeedState(si, dev, X, acts[s], Y0[s], y, prod[s]['per_fold_S'], I.mapping['lexical'], R.test.get('flip'))
            tot, row = st[s].select_decision()
            tot1, row1, asked1 = st[s].k1_arm()
            checks[s] = {'C_eval_bitwise': bool(np.array_equal(st[s].Gc, prod[s]['C'])),
                         'S_F0_total_bitwise': bool(np.array_equal(tot, prod[s]['S'])),
                         'S_F0_action_row_identical': bool(np.array_equal(row, prod[s]['S_row'])),
                         'k1_arm_total_bitwise': bool(np.array_equal(tot1, prod[s]['S'])),
                         'k1_arm_action_row_identical': bool(np.array_equal(row1, prod[s]['S_row'])),
                         'k1_arm_no_forward': asked1 == 0}
            SC[s] = W.Scores(n)
            R.event('check_2', seed=s, **checks[s])
        del y
        if not all(v for c in checks.values() for v in c.values()):
            raise W.CheckStop('S(F0) does not reproduce the registered values')
        r_idx = [int(k) for k in st[U.SEEDS[0]].r_idx]
        r_fwd = r_idx[:int(R.test.get('forward_scenes', len(r_idx)))]          # stand-in switch: short failure rehearsals

        def phase(make):
            """Send the combinations of `make` scene by scene and score them."""
            J = {}

            def jobs():
                for k in r_fwd:
                    js = {s: make(st[s], k) for s in U.SEEDS}
                    need = {s: W.need_keys(js[s]) for s in U.SEEDS}
                    if any(need.values()):
                        J[k] = (js, need)
                        yield k, int(pos[k]), need
                    else:
                        for s in U.SEEDS:
                            SC[s].score(st[s], k, js[s], {})

            def deliver(k, _p, res):
                js, need = J.pop(k)
                for s in U.SEEDS:
                    out = {}
                    if need[s]:
                        traj, probs = res[str(s)]
                        out = dict(zip(need[s], W.top1(traj, probs)))
                    SC[s].score(st[s], k, js[s], out)
            t = time.time()
            i0 = pool.items
            pool.run(jobs(), deliver)
            return {'forwards': pool.items - i0, 'seconds': round(time.time() - t, 1)}

        def contrast(vecs, level=('A95', 'AF'), state=True):
            """Registered W2 arithmetic (womdr/readings.py:182-259): scene mean over passing seeds, 20,000 shared draws."""
            v = np.mean(np.stack([vecs[s] for s in passers]), axis=0)
            dm, _, _ = DR.mean_draws(D, v, M_.shape[0])
            bands = {lv: DR.strict_band(dm, lv)[0] for lv in level}
            o = W.reading(math.fsum(v.tolist()) / n, bands, delta) if state else dict(point=math.fsum(v.tolist()) / n, **bands)
            o['per_seed'] = {}
            for s in U.SEEDS:
                d1, _, _ = DR.mean_draws(D, vecs[s], M_.shape[0])
                o['per_seed'][str(s)] = {'point': math.fsum(vecs[s].tolist()) / n, 'A95': DR.strict_band(d1, 'A95')[0]}
            return o
        R.at('main_forwards')
        timing = {'main': phase(W.decision_jobs)}
        R.at('main_scores')
        S_tot, S_add, act = {}, {}, {}
        for kk in W.KS:
            for s in U.SEEDS:
                v, ad, _ = SC[s].arm('S_%d' % kk)
                S_tot[(kk, s)], S_add[(kk, s)] = st[s].Gc + v, st[s].Gc + ad
                act[(kk, s)] = np.array([k in st[s].S and st[s].s_combo(k, kk) is not None for k in range(n)])
        per = lambda f: {s: f(s) for s in U.SEEDS}  # noqa: E731
        main_ = {'S_k_minus_N6': {str(kk): contrast(per(lambda s: S_tot[(kk, s)] - prod[s]['N6'])) for kk in W.KS},
                 'S_k_minus_S': {str(kk): contrast(per(lambda s: S_tot[(kk, s)] - prod[s]['S'])) for kk in W.KS}}
        head = {'label': 'supplementary analysis; AutoBot only', 'mode': a.mode, 'design_sha256': cfg['design_sha256'], 'config_sha256': a.config_sha,
                'n': n, 'replaceable': len(r_idx), 'passing_seeds': passers, 'delta_W_mm': delta, 'units': 'mm', 'census': census}
        U.put_json(os.path.join(R.root, 'RESULTS_MAIN.json'), dict(
            head, main=main_,
            design_reading={nm: {'A95': M.design_reading({kk: x[str(kk)]['state_A95'] for kk in W.KS}),
                                 'AF': M.design_reading({kk: x[str(kk)]['state_AF'] for kk in W.KS})} for nm, x in main_.items()},
            reproduced={'S_minus_N6': contrast(per(lambda s: prod[s]['S'] - prod[s]['N6'])), 'S_minus_C_eval': contrast(per(lambda s: prod[s]['S'] - prod[s]['C']))},
            S_k_minus_C_eval={str(kk): contrast(per(lambda s: S_tot[(kk, s)] - prod[s]['C'])) for kk in W.KS},
            S_k_minus_C_eval_additive={str(kk): contrast(per(lambda s: S_add[(kk, s)] - prod[s]['C']), state=False) for kk in W.KS},
            acted={str(kk): {str(s): int(act[(kk, s)].sum()) for s in U.SEEDS} for kk in W.KS},
            additive_approximation={str(s): {'S_%d' % kk: W.approx_summary(SC[s].approx.get('S_%d' % kk, [])) for kk in W.KS} for s in U.SEEDS},
            checks={str(s): checks[s] for s in U.SEEDS}, timing=timing))
        cols, rows = ['scenario_id'] + ['%s_%d_total_mm_%d' % (nm, kk, s) for nm in ('S',) for kk in W.KS for s in U.SEEDS], []
        for i, w in enumerate(final):
            rows.append([w] + [repr(float(S_tot[(kk, s)][i])) for kk in W.KS for s in U.SEEDS])
        b = io.StringIO(); cw = csv.writer(b, lineterminator='\n'); cw.writerow(cols); cw.writerows(rows)
        U.put(os.path.join(R.root, 'SCENE_TOTALS_MAIN.csv'), b.getvalue().encode('utf-8'))
        R.event('main_written', sha256=U.sha_file(os.path.join(R.root, 'RESULTS_MAIN.json')))
        # ================================================================================ D: descriptive arms
        R.at('descriptive_select')
        h1, hp1, desc_checks = {}, {}, {}
        for s in U.SEEDS:
            h1[s], hp1[s] = st[s].select_hindsight()
            r_ = float(np.mean(hp1[s][np.isfinite(hp1[s])]) / np.mean(h1[s]))
            desc_checks[str(s)] = {'donor_sequence_identical': donor_sequence_sha256(final, st[s].dons) == prod[s]['donor_sha'],
                                   'ratio_12a_abs_diff': abs(r_ - prod[s]['ratio_12a'])}
            if not desc_checks[str(s)]['donor_sequence_identical'] or desc_checks[str(s)]['ratio_12a_abs_diff'] > 1e-9:
                raise W.CheckStop('donor placebo does not reproduce item 12a')
            R.event('check_12a', seed=s, **desc_checks[str(s)])
        R.at('descriptive_forwards')
        timing['descriptive'] = phase(W.hindsight_jobs)
        R.at('descriptive_scores')
        for s in U.SEEDS:
            for k, by in rand[s].items():
                _, _, _, der = st[s].menu(k)
                SC[s].score(st[s], k, [('DEL_rand_%d' % kk, 0, M.combo_key(os_, ()), [int(der[o - 1]) for o in os_]) for kk, (os_, _) in by.items()],
                            {M.combo_key(os_, ()): xy for os_, xy in by.values()})
        no_don = {s: np.array([len(d) == 0 for d in st[s].dons]) for s in U.SEEDS}

        def ratio(num, den):
            """Item 12a form: ratio of means over the scenes where the numerator exists / all scenes, seed-averaged scenes."""
            x, z = np.mean(np.stack([num[s] for s in passers]), axis=0), np.mean(np.stack([den[s] for s in passers]), axis=0)
            rd, _ = DR.ratio_of_means_draws(D, x, z, M_.shape[0])
            return {'point': float(np.nanmean(x) / np.mean(z)), 'A95': DR.strict_band(rd, 'A95')[0],
                    'per_seed': {str(s): float(np.nanmean(num[s]) / np.mean(den[s])) for s in U.SEEDS}}
        val = lambda nm: per(lambda s: SC[s].arm(nm)[0].copy())  # noqa: E731
        H = {1: h1, **{kk: val('H_%d' % kk) for kk in W.KS}}
        Hp = {1: hp1}
        for kk in W.KS:
            Hp[kk] = val('Hp_%d' % kk)
            for s in U.SEEDS:
                Hp[kk][s][no_don[s]] = np.nan
        dels = {nm: {str(kk): contrast(val('DEL_%s_%d' % (nm, kk)), ('A95',), False) for kk in W.KS} for nm in ('true', 'donor', 'rand')}
        fams = ('S', 'H', 'Hp', 'DEL_true', 'DEL_donor', 'DEL_rand')
        rep = np.array(Ls) >= 1
        nf = {str(s): {f: {'mean_replaceable': float(x[rep].mean()), 'median_replaceable': float(np.median(x[rep])), 'max': float(x.max()), 'total': float(x.sum())}
                       for f in fams for x in [SC[s].nf.get(f, np.zeros(n))]} for s in U.SEEDS}
        menu = 1 + 14 * np.array(Ls)[rep]
        U.put_json(os.path.join(R.root, 'RESULTS_DESCRIPTIVE.json'), dict(
            head, H_k={str(kk): contrast(H[kk], ('A95',), False) for kk in W.KALL},
            Hp_k={str(kk): {'point': float(np.mean([np.nanmean(Hp[kk][s]) for s in passers])), 'per_seed': {str(s): float(np.nanmean(Hp[kk][s])) for s in U.SEEDS}}
                  for kk in W.KALL},
            Hp_over_H={str(kk): ratio(Hp[kk], H[kk]) for kk in W.KALL}, H_k_over_H_1={str(kk): ratio(H[kk], H[1]) for kk in W.KS},
            deletions=dels, scenes_without_donor={str(s): int(no_don[s].sum()) for s in U.SEEDS},
            additive_approximation={str(s): {nm: W.approx_summary(x) for nm, x in sorted(SC[s].approx.items())} for s in U.SEEDS},
            additive_means={str(s): {nm: float(x.mean()) for nm, x in sorted(SC[s].add.items())} for s in U.SEEDS},
            new_forwards_per_scene=nf, stored_menu_forwards={'mean': float(menu.mean()), 'median': float(np.median(menu))},
            checks=desc_checks, timing=timing, child_failures=pool.failures, child_command_used=pool.at))
        R.event('descriptive_written', sha256=U.sha_file(os.path.join(R.root, 'RESULTS_DESCRIPTIVE.json')))
        R.at('finish')
        return {'boundary': boundary, 'child_failures': pool.failures, 'timing': timing}
    finally:
        pool.close()


def main(argv=None):
    ap = argparse.ArgumentParser()
    for x in ('--config', '--config-sha', '--root'):
        ap.add_argument(x, required=True)
    ap.add_argument('--mode', required=True, choices=('standin', 'real'))
    for x in ('--release', '--release-sha', '--shared-line'):
        ap.add_argument(x)
    a = ap.parse_args(argv)
    os.umask(0o077)
    R = None
    try:
        cfg = U.load_config(a.config, a.config_sha)
        if cfg['mode'] != a.mode:
            raise U.Refused('config is for another mode')
        if os.path.lexists(a.root):
            raise U.Refused('run root exists: a second start is not possible')
        os.makedirs(os.path.join(a.root, 'run'), mode=0o700)
        R = Run(a, cfg)
        info = run(R)
        out, rc = dict(info, outcome='complete', label_openings=1), 0
    except BaseException as e:  # noqa: BLE001  bounded labels only: an exception text could carry values
        known = isinstance(e, (U.Refused, PoolStop, Injected)) or type(e).__name__ in ('Stop', 'CheckStop', 'ReleaseRefused')
        out = {'outcome': 'stopped', 'stage': R.stage if R else 'launch', 'category': type(e).__name__, 'detail': str(e)[:200] if known else 'withheld',
               'label_openings': int(bool(R and R.opened))}
        rc = 4 if R and R.opened else 3
    gc.collect()
    if R is not None:
        res = {f: U.sha_file(os.path.join(a.root, f)) for f in ('RESULTS_MAIN.json', 'RESULTS_DESCRIPTIVE.json') if os.path.exists(os.path.join(a.root, f))}
        out = dict(out, results=res, exit_code=rc, time=U.now(), seconds=round(time.time() - R.t0, 1))
        U.put_json(os.path.join(a.root, 'run', 'DONE.json' if rc == 0 else 'STOP.json'), out)
        if R.started:                                         # a start line never stays without an end line
            U.append_line(R.cfg['access_log'], dict(out, event='closed', run_root=a.root, purpose='CL1005-WOMD-multi-object-single-read'))
    print(json.dumps(out), flush=True)
    return rc


if __name__ == '__main__':
    sys.exit(main())

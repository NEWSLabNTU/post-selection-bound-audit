"""CL307 adjudicator entry point (runs in the confined adjudicator view).

  python -I -B cl307_adjmain.py CONFIG.json
CONFIG carries the inherited pipe numbers, the CSV / control paths and hashes, the port output roots and the artifact root.
"""
import hashlib
import json
import math
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cl307_adj as A  # noqa: E402
import cl307_adjport as AP  # noqa: E402
import cl307_env as ENV  # noqa: E402
import cl307_guard as G  # noqa: E402

PASS_WORDING = ('We independently recomputed the listed sampled window quantities (baseline, F0, ridge probe, N4 projection, N6, '
                'S, S_donor, M1 and M2 as specified), the full N6 selection and the S/S_donor computations at the selected settings. '
                'For the other arms\' all-scene means we checked the reduction from the port\'s per-window gains. The S search at other '
                'settings was checked against the port\'s scalar candidate inventory.')


class Ctl:
    def __init__(self, fd_in, fd_out):
        self.i, self.o = fd_in, fd_out

    def send(self, obj):
        A.send_json(self.o, obj)

    def recv(self):
        return A.read_json_msg(self.i)


def worker_checks(pa, adj):
    """Sampled pass-2 recipients observed inside the forked workers (RUN_1): order of the executed lines (scoring before
    the residual read and the realisation), the consumed menus, donor, residual stack and lane results."""
    import cl307_adj as AA
    recs = [r for r in pa.wrk if r.get('attempt') == 'RUN_1' and r.get('phase') == 'triplet']
    sample = adj.REF['sample'][0]
    sk = sorted(m['k'] for m in sample['members'] if m['kind'] == 'R')
    for s in AA.SEEDS:
        S = adj.REF['seed'][s]
        hm, ha = S['head']
        got = {r['k']: r for r in recs if r.get('seed') == s}
        ok_cov = sorted(got) == sk
        adj.book.add('triplet:RUN_1:%d:WORKER-COVERAGE' % s, ok_cov, 'triplet', 'every sampled R observed in a pass-2 worker',
                     {'observed': len(got), 'expected': len(sk)})
        first = adj.REF['donors'][1]['first']
        f = pa.d['fold']
        for k in sk:
            r = got.get(k)
            if r is None:
                continue
            ln = r['lines']
            order_ok = (132 in ln and 124 in ln and ln.index(124) < ln.index(132) and
                        (r['d'] < 0 or (129 in ln and ln.index(129) < ln.index(132))) and
                        133 in ln and ln.index(132) < ln.index(133))
            menu_ok = r['menu'] == hm['menu_digest'][str(k)][:32]
            d = int(first[k])
            donor_ok = r['d'] == d and (d < 0 or r['donor_menu'] == hm['menu_digest'][str(d)][:32])
            R = S['R_of']
            res5 = np.stack([R['-'.join(str(x) for x in sorted({a, int(f[k])}))][k] for a in range(5)])
            res_ok = r['res5'] == A.canon(res5)[:32]
            ss = S['SS']
            lanes_ok = all(r[nm] == A.canon(np.ascontiguousarray(ss[arm][key][:, k]))[:32]
                           for nm, arm, key in (('sS', 'S', 'score'), ('jS', 'S', 'j'), ('uS', 'S', 'real'),
                                                ('sD', 'donor', 'score'), ('jD', 'donor', 'j'), ('uD', 'donor', 'real')))
            adj.book.add('triplet:RUN_1:%d:WORKER-%s' % (s, pa.ids[k]), order_ok and menu_ok and donor_ok and res_ok and lanes_ok, 'triplet',
                         'worker: scoring reads the source menu and prior; residual read and realisation after the own and donor winners; consumed menu / donor / residual / lane results = reference',
                         {'order': order_ok, 'menu': menu_ok, 'donor': donor_ok, 'residual': res_ok, 'lanes': lanes_ok})


def fault_specs(adj):
    sm = adj.REF['sample'][0]
    ft = sm['fault_targets']
    return {
        'fault1': {'target': ft['final_set'], 'match': ['FINAL-SET-MEMBERSHIP-ORDER'], 'handlers': ['final_table', 'truth'],
                   'group': 'Final set, features, rows'},
        'fault2': {'target': ft['donor_routing'], 'match': ['CORE-DONOR', 'M2-DONOR-GATHER'], 'handlers': ['score_ext_args', 'M2_ops'],
                   'group': 'N4 and donor routing'},
        'fault3': {'target': None, 'match': ['N6-TABLE', 'N6-CHOICE', 'N61SE-KEEP', 'N61SE-Z', 'N61SE-SE', 'N61SE-CHOICE', 'N61SE-ROWS'],
                   'handlers': ['N_cands', 'N6_1se', 'N6_field'], 'group': 'Tables, weighting, N6-1se'},
        'fault4': {'target': None, 'match': ['PAIR-'], 'handlers': ['same_scene'], 'group': 'Endpoints and reporting'},
    }


def coverage_ledger(adj, pa):
    rows = []
    d = pa.d
    raw = {'baseline (Gc, external, S0 ADE)': 'full-population real-input arithmetic', 'F0 (36 columns)': 'full-population real-input arithmetic',
           'ridge (all keys, alpha) and BASEB': 'full-population real-input arithmetic', 'N4 projection (probe a=0, alpha=10)': 'full-population real-input arithmetic',
           'N6 (fit, fields, full grid, choice, outer)': 'full-population real-input arithmetic', 'N6-1se': 'full-population real-input arithmetic',
           'M1': 'full-population real-input arithmetic', 'M2': 'full-population real-input arithmetic',
           'S (pass 2 all lanes, table, choice, outer)': 'full-population real-input arithmetic',
           'S_donor (pass 2 all lanes, table, choice, outer)': 'full-population real-input arithmetic',
           'C, CG, N1-N5': 'conditional selector on the complete port table + all-scene reduction from port per-window gains'}
    for s in A.SEEDS:
        for f in range(5):
            nR = int(np.sum((d['fold'] == f) & d['repl']))
            nN = int(np.sum((d['fold'] == f) & ~d['repl']))
            for arm, cat in raw.items():
                rows.append({'seed': s, 'outer_fold': f, 'arm': arm, 'category': cat, 'R_scenes': nR, 'nonR_scenes': nN})
    return rows


def finalize(adj, pa, ctl, msg):
    g = adj.guard
    b = adj.book
    REF = adj.REF
    pm, pa_arr = REF['population']
    sm = REF['sample'][0]
    ids_all = pm['ids']
    # ---- population
    final_idx = {int(p): j for j, p in enumerate(pa_arr['final_pos'])}
    cell = {mm['scenario_id']: mm for mm in sm['members']}
    rows = []
    for i, w in enumerate(ids_all):
        j = final_idx.get(i)
        c = cell.get(w)
        rows.append([w, int(pa_arr['sidx'][i]), i, int(pa_arr['lex_pos'][i]), int(pa_arr['fold'][i]), int(pa_arr['tier'][i]),
                     int(pa_arr['N'][i]), int(pa_arr['L'][i]), int(bool(pa_arr['R'][i])), int(bool(pa_arr['cv_ok'][i])), pm['reason'][i],
                     '' if j is None else j, '' if j is None else j, int(pa_arr['offsets'][i]), pm['future_digest'].get(w, ''),
                     'consumed', 'consumed' if j is not None else 'unconsumed', 'unconsumed (C has no lexical-rank operand)',
                     '' if c is None else '%d|%d' % tuple(c['cell']), '' if c is None else '%s:%d' % (c['kind'], c['rank'])])
    g.csv('STAND-IN_population.csv',
          ['scenario_id', 'stored_index', 'stored_ordinal_audit', 'lexical_ordinal_audit', 'fold', 'P3_tier', 'N', 'L', 'R', 'cv_valid',
           'cv_reason', 'compact_index', 'draw_row', 'replacement_offset', 'standin_future_sha256', 'cache_load', 'shard_load_both_seeds',
           'lexical_rank_use', 'sample_cell_fold_tier', 'sample_kind_rank'], rows)
    # ---- per-window scalars (verified port values) and the sample sidecar
    for s in A.SEEDS:
        res = pa.results.get('RUN_1', {}).get(s)
        if res is None:
            continue
        cols = list(res)
        g.csv('STAND-IN_window_s%d.csv' % s, ['scenario_id', 'stored_index', 'fold'] + cols,
              [[pa.ids[i], int(pa.d['sidx'][i]), int(pa.d['fold'][i])] + [(int(v[i]) if v.dtype.kind in 'iub' else float(v[i])) for v in res.values()]
               for i in range(pa.n)])
        S = REF['seed'][s]
        hm, ha = S['head']
        n6m, n6a = S['N6']
        r_pos = {int(k): j for j, k in enumerate(ha['r_idx'])}
        side = []
        for mm in sm['members']:
            k = mm['k']
            f = int(pa.d['fold'][k])
            row = [mm['scenario_id'], f, mm['kind']]
            if mm['kind'] == 'R':
                row += [float(x) for x in ha['X'][k]]
                ch = n6m['per_fold'][f]['chosen']
                F = S['N6_field'][(f, float(ch['alpha']))]
                j = r_pos[k]
                key = '-'.join(str(x) for x in sorted({f}))
                lay = int(S['table'][key][1]['strata10'][k])
                fit = S['N6_fit'][key][0]
                cnt = adj.REF['seed'][s]['table'][key][0]['count10'].get(str(lay), 0)
                mval = fit['m'][fit['layers'].index(lay)] if lay in fit['layers'] else None
                row += [float(ch['alpha']), float(ch['p']), G.Dist(ch['tau'], ch['S_size'], 'N6_tau_s%d_f%d' % (s, f)),
                        lay, G.Dist(mval, cnt, 'N6_m_s%d_K%s_L%d' % (s, key, lay)) if mval is not None else 'absent',
                        float(F['ip'][j]), bool(F['has'][j]), int(bool(n6a['act'][k])), float(n6a['inc'][k])]
                for arm in ('S', 'donor'):
                    am, aa = S['S_arm'][arm]
                    cs = am['per_fold'][f]['chosen']
                    lane = (f * 5 + AP.ALPHAS_IDX[float(cs['alpha'])]) * 8 + AP.LAMS_IDX[float(cs['lam'])]
                    ss = S['SS'][arm]
                    row += [float(cs['alpha']), float(cs['lam']), G.Dist(cs['tau'], cs['S_size'], '%s_tau_s%d_f%d' % (arm, s, f)),
                            int(ss['j'][lane, k]), float(ss['score'][lane, k]), float(ss['real'][lane, k]), int(bool(aa['act'][k])),
                            float(aa['inc'][k])]
                dn = int(REF['donors'][1]['first'][k])
                m2 = S['M2'][1]
                te = np.flatnonzero((pa.d['fold'] == f) & pa.d['repl'])
                t = int(np.flatnonzero(te == k)[0])
                row += [pa.ids[dn] if dn >= 0 else '', int(pa.d['fold'][dn]) if dn >= 0 else '', float(m2['ip2_%d' % f][t]),
                        int(bool(m2['ok2_%d' % f][t])), int(bool(m2['ga2_%d' % f][t])), float(m2['gi2_%d' % f][t])]
            side.append(row)
        head = ['scenario_id', 'fold', 'kind'] + ['F0_%02d' % (c + 1) for c in range(36)] + \
               ['N6_alpha', 'N6_kappa', 'N6_tau', 'N6_layer', 'N6_m_mm', 'N6_signed_inner', 'N6_layer_present', 'N6_act', 'N6_inc_mm']
        for arm in ('S', 'S_donor'):
            head += ['%s_alpha' % arm, '%s_lambda' % arm, '%s_tau' % arm, '%s_pregate_j' % arm, '%s_pregate_score_mm' % arm,
                     '%s_ungated_realized_mm' % arm, '%s_act' % arm, '%s_inc_mm' % arm]
        head += ['donor_id', 'donor_fold', 'M2_signed_inner', 'M2_valid', 'M2_act', 'M2_inc_mm']
        g.csv('STAND-IN_sample_sidecar_s%d.csv' % s, head, side)
    # ---- fits and choices
    fc = {}
    for s in A.SEEDS:
        S = REF['seed'][s]
        hm, ha = S['head']
        tabs = {}
        for key, (tm, ta) in S['table'].items():
            n_tr = tm['n_train']
            tabs[key] = {'n_train': n_tr, 'P10_cuts': [G.Dist(c, n_tr, 'cut_s%d_K%s_%d' % (s, key, i)) for i, c in enumerate(tm['cuts'])],
                         'P10_counts': tm['count10'], 'P3_counts': tm['count3'],
                         'table_sha256': G.Composite(A.canon(ta['values']), list(tm['count10'].values()) + list(tm['count3'].values()), 'cmed_s%d_K%s' % (s, key)),
                         'fallback_rows': int(ta['fallback'].sum())}
        em, ea = S['ext']
        n6m, _ = S['N6']
        fc[str(s)] = {'cmed_tables': tabs, 'ridge_training_masks': hm['fits_mask_digest'],
                      'standin_external': {'cuts': [G.Dist(c, int(sum(em['counts'])), 'ext_cut_s%d_%d' % (s, i)) for i, c in enumerate(em['cuts'])],
                                           'counts': em['counts'],
                                           'values_sha256': G.Composite(A.canon(ea['values']), em['counts'], 'ext_table_s%d' % s)},
                      'N6_layers': {k: {'layers': v[0]['layers'], 'm_mm': [G.Dist(m, n6m['fit_info'][k][str(l)]['count'] if str(l) in n6m['fit_info'][k] else n6m['fit_info'][k][l]['count'],
                                                                                   'N6_m_s%d_K%s_L%d' % (s, k, l)) for l, m in zip(v[0]['layers'], v[0]['m'])],
                                                 'counts': [n6m['fit_info'][k][str(l) if str(l) in n6m['fit_info'][k] else l]['count'] for l in v[0]['layers']]}
                                    for k, v in S['N6_fit'].items()},
                      'chosen': {}, 'minimum_support': hm['minimum_support'], 'cost': hm['cost'], 'timing_s': hm['timing']}
        for arm, src in (('N6(F0)', S['N6'][0]['per_fold']), ('S(F0)', S['S_arm']['S'][0]['per_fold']), ('S_donor(F0)', S['S_arm']['donor'][0]['per_fold']),
                         ('N6-1se〔%s〕' % A.FLAG, S['N6-1se'][0]['per_fold'])):
            out = []
            for p in src:
                ch = dict(p['chosen'])
                if 'tau' in ch:
                    ch['tau'] = G.Dist(ch['tau'], ch.get('S_size', 0), '%s_tau_s%d_f%d' % (arm, s, p['outer_fold'])) if isinstance(ch.get('grid'), int) and 2 <= ch['grid'] <= 10 else ch['tau']
                if 'tau_star' in ch:
                    ch['tau_star'] = G.Dist(ch['tau_star'], S['N6'][0]['per_fold'][p['outer_fold']]['chosen']['S_size'], 'N6_tau_alias_s%d_f%d' % (s, p['outer_fold']))
                if 'N6-1se' in arm:
                    ch['flag'] = A.FLAG
                out.append({'outer_fold': p['outer_fold'], 'chosen': ch})
            fc[str(s)]['chosen'][arm] = out
    g.json('STAND-IN_fits_and_choices.json', fc)
    # ---- array checks and the full check book
    g.json('STAND-IN_array_checks.json', {'checks': [it for it in b.items], 'counts': b.counts})
    # ---- reductions
    red = dict(getattr(pa, 'reductions', {}))
    red['summary_RUN_1'] = pa.summary.get('RUN_1')
    red['scope'] = A.SCOPE
    red['level'] = A.LEVEL
    red['draws_B'] = A.B_DRAWS
    red['means_by_seed'] = {str(s): {k: float(np.asarray(v, dtype=np.float64).mean()) for k, v in pa.results.get('RUN_1', {}).get(s, {}).items()
                                     if not k.endswith('_act') and k != 'S(F0)_replacement_row'} for s in A.SEEDS}
    g.json('STAND-IN_reductions.json', red)
    g.json('STAND-IN_coverage.json', {'ledger': coverage_ledger(adj, pa), 'sample_cells': sm['cells'], 'sample_cost': sm['cost'],
                                      'fixture_only_branches': (adj.fixtures or {}).get('branches'),
                                      'real_sample_support': (adj.fixtures or {}).get('real_support')})
    # ---- verdict
    faults = adj.fault
    all_faults = all(f.get('detected') for f in faults.values()) and len(faults) == 4
    hold = b.first_failure is not None or not all_faults or not adj.ref_seal['sealed'] or msg.get('resource_stop')
    verdict = {
        'scope_sentence': A.SCOPE,
        'decision': 'HOLD' if hold else 'PASS (conditional, at the stated coverage)',
        'pass_wording': None if hold else PASS_WORDING,
        'first_failure': b.first_failure,
        'counts': b.counts,
        'faults': faults,
        'fixtures': adj.fixtures,
        'reference_seal': adj.ref_seal,
        'sample_sha256': sm['sha256'],
        'sample_cost': sm['cost'],
        'environment': {'current_lock': adj.env_lock, 'historical': 'unverified beyond the documented versions/build and thread/worker configuration (CPython 3.10.22, NumPy 2.2.6, scipy-openblas 0.3.29 DYNAMIC_ARCH/Haswell, 4 threads, 8 workers, chunk 64)'},
        'historical_byte_parity': {k: v for k, v in sorted(((('%s|%s' % kk), 'checked') for kk in pa.file_ok))},
        'control_checks_whole_file': adj.control_result,
        'observer_errors': len(adj.observer_errors),
        'gates': pa.gates_log,
        'resources': msg.get('resources'),
        'unreached_or_limits': ['unsampled action arithmetic beyond the full pass-2 replay is covered; the real future mask, model accuracy, real C-train fitting, real gates and the third seed are outside CL307',
                                'C, CG, N1-N5: conditional selector checks on the complete port tables and all-scene reductions from port per-window gains only'],
        'elapsed_adjudicator_s': round(time.time() - adj.t0, 1),
    }
    g.json('STAND-IN_verdict.json', verdict)
    ctl.send({'event': 'verdict', 'decision': verdict['decision'], 'first_failure': (b.first_failure or {}).get('id'),
              'counts': b.counts, 'faults_detected': {k: bool(v.get('detected')) for k, v in faults.items()},
              'files': g.written})


def main(argv):
    try:
        import cl307_cov
        cl307_cov.start('adjudicator', os.environ.get('HOME', '/tmp'))
    except ImportError:
        pass
    with open(argv[1], encoding='utf-8') as f:
        cfg = json.load(f)
    man = ENV.manifest('adjudicator')
    hard = ENV.harden()
    fd = cfg['fd']
    adj = A.Adj(cfg)
    adj.manifests['adjudicator'] = dict(man, hardening=hard)
    ctl = Ctl(fd['ctl_in'], fd['ctl_out'])
    adj.read_reference(fd['ref'])
    adj.load_control()
    adj.provenance_join()
    for s in A.SEEDS:
        adj.provenance_join_s0(s)
    mr = adj.manifests.get('reference', {})
    adj.env_lock = {'reference_vs_adjudicator_same_numerics': ENV.comparable(mr) == ENV.comparable(man) if mr else None}
    sm = adj.REF['sample'][0]
    adj.guard.json('STAND-IN_sample.json', {'sha256': sm['sha256'], 'cells': sm['cells'], 'members': sm['members'],
                                            'total_order': sm['total_order'], 'cost': sm['cost'], 'fault_targets': sm['fault_targets']})
    d = adj.ref_dev()
    first, second = adj.REF['donors'][1]['first'], adj.REF['donors'][1]['second']
    ft = sm['fault_targets']
    fmeta = {'fault1': {'target_id': ft['final_set']}, 'fault3': {}, 'fault4': {}}
    if ft['donor_routing'] is not None:
        k2 = d['ids'].index(ft['donor_routing'])
        fmeta['fault2'] = {'target_id': ft['donor_routing'], 'target_k': int(k2), 'second_k': int(second[k2]),
                           'second_id': d['ids'][int(second[k2])], 'first_id': d['ids'][int(first[k2])], 'outer_fold': int(d['fold'][k2])}
    a3 = [a for a in range(5) if np.any(~d['repl'] & (d['fold'] != a))]
    fmeta['fault3'] = {'outer_fold': int(a3[0]) if a3 else None}
    adj.fault_meta = fmeta
    ctl.send({'event': 'reference_sealed', 'fault_meta': fmeta, 'ok': adj.ref_seal['sealed'] and adj.book.first_failure is None,
              'first_failure': (adj.book.first_failure or {}).get('id'), 'sample_sha256': sm['sha256'],
              'fault_targets': sm['fault_targets'], 'sample_k': [m['k'] for m in sm['members'] if m['kind'] == 'R']})
    pa = AP.PortAdj(adj)
    adj.control_result = None
    specs = fault_specs(adj)
    while True:
        msg = ctl.recv()
        if msg is None:
            break
        cmd = msg.get('cmd')
        if cmd == 'phase':
            name, mode = msg['name'], msg['mode']
            expect = specs.get(name) if mode == 'fault' else None
            if expect is not None and msg.get('fault_meta'):
                expect = dict(expect, **msg['fault_meta'])
            ph = pa.run_phase(name, mode, msg['obs'], msg.get('gate'), msg.get('wrk'), ctl, expect)
            out = {'event': 'phase_done', 'name': name, 'frames': ph.frames}
            if mode == 'fault':
                adj.fault[name] = {'group': expect['group'], 'target': expect.get('target'), 'detected': ph.detected,
                                   'confirmations': getattr(ph, 'confirmations', [])[:6],
                                   'clean_control': 'the same predicates passed in the clean observed triplet (RUN_1)'}
                adj.book.add('FAULT:%s' % name, ph.detected is not None, name, 'expected rejection identified (%s)' % expect['group'],
                             {'first_failed_predicate': (ph.detected or {}).get('check')})
                out['detected'] = ph.detected is not None
            if name == 'timing':
                adj.timing = getattr(ph, 'timing', None)
                if adj.timing is not None:
                    adj.guard.json('STAND-IN_TIMING_C.json', {'payload': adj.timing})
            if name == 'triplet':
                worker_checks(pa, adj)
            if name == 'fault2':
                fm = adj.fault_meta.get('fault2', {})
                rec = [r for r in pa.wrk if r.get('phase') == 'fault2' and r.get('k') == fm.get('target_k')]
                used_second = bool(rec) and rec[0].get('d') == fm.get('second_k')
                adj.fault[name]['worker_donor_menu'] = {'observed': bool(rec), 'used_id': fm.get('second_id') if used_second else None,
                                                        'independent_first_id': fm.get('first_id')}
                adj.book.add('fault2:WORKER-DONOR', not used_second, name, 'S_donor menu actually scored for the target = independent first-ranked donor',
                             {'observed_second_ranked_donor': used_second}, expected=used_second)
            out['first_failure'] = (adj.book.first_failure or {}).get('id')
            ctl.send(out)
        elif cmd == 'port_exit':
            if msg.get('name') == 'triplet' and msg.get('rc') == 0 and not os.path.exists(os.path.join(cfg['port_out']['triplet'], 'STAND-IN_CHECKS.json')):
                adj.book.add('PORT-EXIT', False, 'triplet', 'clean observed triplet returned without its CHECKS file')
            elif msg.get('name') == 'triplet' and msg.get('rc') == 0:
                p = os.path.join(cfg['port_out']['triplet'], 'STAND-IN_CHECKS.json')
                raw = open(p, 'rb').read()
                ok = hashlib.sha256(raw).hexdigest() == cfg.get('control_checks_sha256', A.CONTROL_CHECKS_SHA)
                adj.control_result = {'complete_CHECKS_matches_control': ok}
                adj.book.add('CONTROL-WHOLE-CHECKS', ok, 'triplet', 'complete deterministic STAND-IN_CHECKS.json whole-file SHA-256 = 4623b21f...')
                ri = json.load(open(os.path.join(cfg['port_out']['triplet'], 'STAND-IN_RUNINFO.json'), encoding='utf-8'))['STAND-IN']
                audit = {'keys': sorted(ri), 'env_threads': ri.get('env_threads'), 'numpy': ri.get('numpy'),
                         'started': ri.get('started'), 'finished': ri.get('finished'), 'wall_seconds': ri.get('wall_seconds')}
                adj.runinfo = audit
                tn = cfg.get('expect_threads', '4')
                adj.book.add('RUNINFO-AUDIT', ri.get('numpy') == cfg.get('expect_numpy', '2.2.6') and ri.get('env_threads') == {'OMP_NUM_THREADS': tn, 'MKL_NUM_THREADS': tn, 'OPENBLAS_NUM_THREADS': tn},
                             'triplet', 'RUNINFO audited separately (timestamps, numpy, thread environment)', audit)
            elif msg.get('name') == 'triplet':
                adj.book.add('PORT-EXIT', False, 'triplet', 'clean observed triplet ended without rc 0', {'rc': msg.get('rc')})
            ctl.send({'event': 'ack'})
        elif cmd == 'manifest':
            adj.manifests[msg['role']] = msg['manifest']
            ref_m = adj.manifests.get('reference')
            if msg['role'] == 'port' and ref_m:
                same = ENV.comparable(ref_m) == ENV.comparable(msg['manifest'])
                adj.env_lock['reference_vs_port'] = same
                adj.book.add('NUMERICAL-LOCK', same, 'environment', 'reference and observed port: same interpreter, NumPy extensions, BLAS/LAPACK bytes, threadpools, dispatch, FP state, affinity')
            ctl.send({'event': 'ack'})
        elif cmd == 'fixtures':
            res = A.read_json_msg(msg['fd'])
            adj.fixtures = res
            for it in (res or {}).get('items', []):
                adj.book.add('FIXTURE:%s' % it['id'], it['ok'], 'fixtures', it.get('scope', ''), it.get('detail'))
            if res is None:
                adj.book.add('FIXTURES', False, 'fixtures', 'fixture results missing')
            ctl.send({'event': 'fixtures_done', 'first_failure': (adj.book.first_failure or {}).get('id')})
        elif cmd == 'finalize':
            finalize(adj, pa, ctl, msg)
            break
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main(sys.argv))
    except Exception as e:
        tb = e.__traceback__
        while tb is not None and tb.tb_next is not None:
            tb = tb.tb_next
        sys.stderr.write('CL307-ADJ-FAIL %s at %s:%s\n' % (type(e).__name__, os.path.basename(tb.tb_frame.f_code.co_filename) if tb else '?',
                                                           tb.tb_lineno if tb else '?'))
        sys.exit(4)

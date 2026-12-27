"""CL999G supplement 04: the registered outputs after the one label join (acceptance plan section 3).

One function per output; each takes the context built by join_entry and returns a JSON-able dict.  A function that
cannot compute (a non-finite required loss after the join, an integrity error) raises; join_entry records the output
as NA with the reason and keeps every other output (2.1 and the 12:19 ruling: population and denominators unchanged).
Registration = HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md; v1.1 = its displacement supplement.
"""

import math
from collections import Counter, defaultdict

import numpy as np

import join_stats as st

PAIRS = ((0, 1), (0, 2), (1, 2))
DEV_B1 = {'1-2': 0.851, '1-3': 0.830, '2-3': 0.823}
O11_NOTE = ('Native-relative totals are context; the former endpoint on these quantities was withdrawn. On identical '
            'support N6 − S0 = (N6 − C-med) + (C-med − S0).')
O11_SENTENCE = 'The calibration baseline did not have lower error than the native prediction on these recordings.'
O3_NOTE = 'no band was specified for this contrast'
POST_HOC = '看过 dev 收益之后设计的次要描述'
FLAGS = ('vehicle_seen_dev', 'vehicle_seen_training', 'date_seen_dev', 'same_city_date_seen_training')


def _sys(ctx):
    return range(3)


def incr(ctx, s, a, b):
    """Window increment 'a - b' = J(b) - J(a) of system s (positive: a has lower error)."""
    arms = ctx.arms[s]
    return arms[b] - arms[a]


def _three(ctx, per):
    """per: list of three point dicts with 'value'; arithmetic mean when all three present."""
    return st.mean_of_three(per)


# ------------------------------------------------------------------------------------------------ 1.6 row 33
def coverage_table(ctx):
    e = ctx.common['eligibility']
    pop = ctx.pop
    return {'candidate_keys': e['protected_coverage']['expected'], 'observed_keys': e['protected_coverage']['observed'],
            'partial_valid_excluded': e['protected_coverage']['partial_excluded'],
            'eligible': e['protected_coverage']['qualified'], 'replaceable': int(pop.repl.sum()),
            'L0_windows': int((~pop.repl).sum()), 'effective_days': len(pop.day_names),
            'recordings': len(pop.rec_names), 'split_vehicle_days': ctx.split_days,
            'days_without_eligible_window': ctx.split_days - len(pop.day_names),
            'decision_coverage': e['decision_coverage'], 'windows_read': ctx.windows_read,
            'mask_mismatch_windows': int((~ctx.valid).sum())}


# ------------------------------------------------------------------------------------------------ 1.6 rows 34-35, 4.2
def contrasts_and_theta(ctx):
    prelabel = {sid: {'windows': ctx.rows[s], 'unavailable': ctx.unavail[s]} for s, sid in enumerate(ctx.sids)}
    labels = {sid: ctx.labels[s] for s, sid in enumerate(ctx.sids)}
    refs = {name: (0., ctx.PA.DELTA) for name in ctx.PA.THETA}          # acceptance plan D1
    out = ctx.PA.analyze(prelabel, labels, ctx.SI, refs)
    out['tables'] = {name: {str(k): v for k, v in t.items()} for name, t in out['tables'].items()}
    out['theta_references'] = {k: list(v) for k, v in refs.items()}
    return out


def prepared_series(ctx):
    """The day series exactly as postlabel_analysis.analyze forms them (used for the bundle allocation replay)."""
    prelabel = {sid: {'windows': ctx.rows[s], 'unavailable': ctx.unavail[s]} for s, sid in enumerate(ctx.sids)}
    prepared = {}
    for name in (*ctx.PA.CONTRASTS, *ctx.PA.THETA):
        series = prepared[name] = {}
        for s, sid in enumerate(ctx.sids):
            try:
                series[sid] = ctx.PA.daily(prelabel[sid], ctx.labels[s], name)
            except (ctx.DB.IntegrityError, KeyError):
                series[sid] = None
        try:
            series['average'] = ctx.DB.shared_mean([series[sid] for sid in ctx.sids])
        except ctx.DB.IntegrityError:
            series['average'] = None
    return prepared


def o3_pairs(ctx):
    out = {'note': O3_NOTE, 'systems': {}}
    pts = {'N6-1se - C-med': [], 'N6-1se - N6': []}
    for s, sid in enumerate(ctx.sids):
        if ctx.actions[s].get('N6_1se') is None:
            out['systems'][str(sid)] = {'status': 'N6-1se undefined (11.3)', 'handoff': ctx.o3_status[s]}
            for k in pts:
                pts[k].append({'value': None})
            continue
        row = {}
        for name, (a, b) in (('N6-1se - C-med', ('N6-1se', 'C-med')), ('N6-1se - N6', ('N6-1se', 'N6'))):
            q = st.mean3(ctx.PC, ctx.pop, incr(ctx, s, a, b))
            row[name] = {k: q[k] for k in ('value', 'windows', 'recordings', 'days')}
            pts[name].append(q)
        out['systems'][str(sid)] = row
    out['average'] = {k: _three(ctx, v) for k, v in pts.items()}
    return out


def o11_totals(ctx):
    out = {'note': O11_NOTE, 'systems': {}}
    pts = defaultdict(list)
    for s, sid in enumerate(ctx.sids):
        row = {}
        for name, a in (('C-med - S0', 'C-med'), ('N6 - S0', 'N6'), ('S - S0', 'S')):
            q = st.mean3(ctx.PC, ctx.pop, incr(ctx, s, a, 'S0'))
            row[name] = {k: q[k] for k in ('value', 'windows', 'recordings', 'days')}
            pts[name].append(q)
        out['systems'][str(sid)] = row
    out['average'] = {k: _three(ctx, v) for k, v in pts.items()}
    c = out['average']['C-med - S0']
    if c is not None and math.isfinite(c) and c <= 0:
        out['sentence'] = O11_SENTENCE
    return out


# ------------------------------------------------------------------------------------------------ 1.6 rows 36-37 (A13)
def theta_descriptors(ctx):
    """Stage 2 A13 point 4 for theta1-theta4 (supplement 05 items 2, 3, 5): per system; scalar descriptors also as
    the arithmetic mean of the three systems; list descriptors per system only (plan D4)."""
    pop = ctx.pop
    flags = {tuple(f['day']): f for f in ctx.common['exposure']['daily_flags']}
    day_pairs = {ident: (veh, date) for (city, ident), f in flags.items()
                 for veh, date in [pop.day_meta[pop.day_names.index(ident)]]}
    sizes, block = st.connected_blocks(day_pairs)
    blocks_ok = sizes == [150, 92, 1]
    out = {'connected_blocks': {'sizes': sizes, 'used': blocks_ok,
                                'reason': None if blocks_ok else 'component sizes are not exactly (150, 92, 1)'},
           'date_seen_note': 'date seen = date_seen_dev OR same_city_date_seen_training; the training side is '
                             'same-city only (narrower than the Stage 2 wording)', 'theta': {}}
    prelabel = {sid: {'windows': ctx.rows[s], 'unavailable': ctx.unavail[s]} for s, sid in enumerate(ctx.sids)}
    for name in ctx.PA.THETA:
        per, scal = {}, defaultdict(list)
        for s, sid in enumerate(ctx.sids):
            try:
                days = ctx.PA.daily(prelabel[sid], ctx.labels[s], name)
            except (ctx.DB.IntegrityError, KeyError) as exc:
                per[str(sid)] = {'status': 'NA', 'reason': str(exc)}
                for k in ('median', 'trimmed_mean', 'window_equal_mean', 'positive_day_share',
                          'positive_vehicle_share', 'positive_date_share'):
                    scal[k].append(None)
                continue
            values = {d.identity: d.value for d in days}
            names = {d.identity: d.identity for d in days}
            r = {}
            by_city = defaultdict(list)
            for d in days:
                by_city[d.city].append(d.value)
            r['by_city'] = {c: {'value': math.fsum(v) / len(v), 'days': len(v)} for c, v in sorted(by_city.items())}
            if blocks_ok:
                by_block = defaultdict(list)
                for d in days:
                    by_block[block[d.identity]].append(d.value)
                r['by_block'] = {str(b): {'value': math.fsum(v) / len(v), 'days': len(v)} for b, v in sorted(by_block.items())}
            else:
                r['by_block'] = {'status': 'NA', 'reason': out['connected_blocks']['reason']}
            seen = defaultdict(list)
            for d in days:
                f = flags[(d.city, d.identity)]
                a, b = f.get('date_seen_dev'), f.get('same_city_date_seen_training')
                state = True if (a is True or b is True) else (False if (a is False and b is False) else None)
                seen['seen' if state is True else 'unseen' if state is False else 'unknown'].append(d.value)
            r['by_date_seen'] = {k: {'value': math.fsum(v) / len(v), 'days': len(v)} for k, v in sorted(seen.items())}
            r['median'] = st.day_median(values)
            r['trimmed_mean'] = st.trimmed_mean(values)
            r['top5_days'] = st.top_days(values, names)
            wins = Counter(pop.vday)
            r['windows_per_day'] = dict(sorted(Counter(wins[d.identity] for d in days).items()))
            contrib = [ctx.PA.theta_contribution(row, ctx.labels[s][row['key']], name) for row in ctx.rows[s]]
            r['window_equal_mean'] = math.fsum(contrib) / len(contrib)
            veh = {d.identity: d.vehicle for d in days}
            dat = {d.identity: d.date for d in days}
            pv, pd = st.positive_shares(values, veh), st.positive_shares(values, dat)
            r['positive_day_share'] = pv['days']
            r['positive_vehicle_share'] = pv['units']
            r['positive_date_share'] = pd['units']
            per[str(sid)] = r
            for k in ('median', 'trimmed_mean', 'window_equal_mean', 'positive_day_share',
                      'positive_vehicle_share', 'positive_date_share'):
                scal[k].append(r[k])
        per['average'] = {k: st.mean_of_three(v) for k, v in scal.items()}
        out['theta'][name] = per
    return out


def reporter(ctx):
    if ctx.reporter is None:
        lab = {k: np.stack([ctx.lab[s][k] for s in range(3)]) for k in ('D', 'Gdel', 'JS0')}
        ctx.reporter = ctx.RP.Reporter(ctx.pop, lab, ctx.PA.DELTA, ctx.SI, ctx.RP.Options())
    return ctx.reporter


def policy_tables(ctx):
    """Policy P7 via cl162 report.py on the five sealed references; item 9 for G_direct and P_del; B11 for H_cv and
    G_direct; R_swap.  No positive control, B* or P8 (supplement 05 item 4): the held-out package has no inputs."""
    from join_labels import Acts
    R = reporter(ctx)
    out = {'not_computed': {'positive_control': 'no input in the held-out package', 'B_star': 'no input in the held-out '
                            'package', 'P8': 'no input in the held-out package'}, 'policies': {}}
    for name, kind in (('H_cv', 'swap'), ('H_cv_tau0', 'swap'), ('G_direct', 'swap'), ('G_direct_forced', 'swap'),
                       ('P_del', 'del')):
        per = []
        entry = {}
        for s, sid in enumerate(ctx.sids):
            acts = Acts(ctx.pop, ctx.actions[s]['references'][name], kind)
            res, comp = R.policy(s, acts, name, kind)
            if name in ('G_direct', 'P_del'):
                res.update(R.item9(s, acts))
            if name in ('H_cv', 'G_direct'):
                res['B11'] = R.b11(s, comp['U'])
            per.append(res)
            entry[str(sid)] = res
        entry['average'] = R.average(per)
        out['policies'][name] = ctx.RP.strip_private(entry)
    rs = [R.rswap(s)[0] for s in range(3)]
    out['R_swap'] = ctx.RP.strip_private({**{str(sid): rs[s] for s, sid in enumerate(ctx.sids)}, 'average': R.average(rs)})
    return out


# ------------------------------------------------------------------------------------------------ 1.6 rows 38-39
def _selected(src, which):
    if which == 'system':
        return set(np.asarray(src['system']['selected'], dtype=np.int64).tolist())
    sel = set()
    for entry in src['recordings'].values():
        sel |= set(np.asarray(entry['selected'], dtype=np.int64).tolist())
    return sel


def action_rates(ctx):
    pop = ctx.pop
    out = {}
    for s, sid in enumerate(ctx.sids):
        a = ctx.actions[s]
        flags = {'N6': a['N6']['acted'], 'S': a['S']['acted'], 'M1': a['M1']['acted'], 'M2': a['M2']['acted']}
        if a.get('N6_1se') is not None:
            flags['N6-1se'] = a['N6_1se']['acted']
        for arm, src in (('W-N6', a['W_N6']), ('W-S', a['W_S'])):
            for which in ('system', 'recording'):
                ind = np.zeros(pop.n, dtype=bool)
                ind[sorted(_selected(src, which))] = True
                flags['%s-%s' % (arm, which)] = ind
        row = {}
        for arm, ind in flags.items():
            ind = np.asarray(ind, dtype=bool)
            q = st.mean3(ctx.PC, pop, ind.astype(float))
            row[arm] = {'acted': int(ind.sum()), 'windows': pop.n, 'raw_rate': ind.sum() / pop.n if pop.n else None,
                        'day_equal_rate': q['value']}
            if arm.endswith(('system', 'recording')) and ('%s' % arm) in ctx.unavail[s]:
                row[arm]['matching_status'] = 'shortfall: unavailable (6.3)'
        if a.get('N6_1se') is None:
            row['N6-1se'] = {'status': 'undefined (11.3)'}
        out[str(sid)] = row
    return out


def matching_rates(ctx):
    out = {}
    for s, sid in enumerate(ctx.sids):
        a = ctx.actions[s]
        row = {}
        for pol, src, acted in (('N6', a['W_N6'], a['N6']['acted']), ('S', a['W_S'], a['S']['acted'])):
            on = set(np.flatnonzero(np.asarray(acted, dtype=bool)).tolist())
            r = {}
            for which in ('system', 'recording'):
                arm = 'W-%s-%s' % (pol, which)
                if arm in ctx.unavail[s]:
                    r[which] = {'status': 'unavailable (shortfall, 6.3)'}
                    continue
                sel = _selected(src, which)
                r[which] = {'acted': len(on), 'not_selected': len(on - sel),
                            'divergence_rate': len(on - sel) / len(on) if on else None}
            if all('status' not in r[w] for w in ('system', 'recording')):
                ss, sr = _selected(src, 'system'), _selected(src, 'recording')
                matched = len(ss) if len(ss) == len(sr) else None
                r['shared_share'] = (len(ss & sr) / matched) if matched else None
                r['matched_count'] = matched
            else:
                r['shared_share'] = None
            row[pol] = r
        out[str(sid)] = row
    return out


# ------------------------------------------------------------------------------------------------ 1.6 rows 40-42
def o3_selection(ctx):
    rows, pairs = {}, []
    for s, sid in enumerate(ctx.sids):
        h = ctx.handoffs[s]
        one = {k.split('.', 1)[1]: v[0].item() for k, v in h.items() if k.startswith('n6_1se.')}
        n6 = int(h['n6.grid'][0])
        defined = bool(one['defined'])
        rows[str(sid)] = {'m': int(one['m']), 'se_mm': one['se_mm'] if defined else None,
                          'tau': one['tau'] if defined else None, 'status': 'defined' if defined else 'undefined',
                          'pair': [n6, int(one['grid']) if defined else None]}
        pairs.append(rows[str(sid)]['pair'])
    rows['average_row'] = {'pairs_in_seed_order': pairs}
    return rows


def o16_table(ctx):
    pop = ctx.pop
    out = {}
    for s, sid in enumerate(ctx.sids):
        a = ctx.actions[s]
        c = a['n6_pool_counts']
        N = int(c['all_replaceable'])
        four = {'1_empty_bucket': int(c['empty_layer']), '2_nonfinite_projection': int(c['nonfinite']),
                '3_signed_zero': int(c['signed_zero']), '4_finite_nonzero': int(c['finite_nonzero'])}
        r = {'N': N, 'sum_check': sum(four.values()) == N, 'counts': four,
             'rates': {k: (v / N if N else None) for k, v in four.items()},
             'nonempty_bucket': N - four['1_empty_bucket'],
             'conditional_zero_rate': (four['3_signed_zero'] / (four['3_signed_zero'] + four['4_finite_nonzero'])
                                       if four['3_signed_zero'] + four['4_finite_nonzero'] else None),
             's_best_score_nonfinite': int(a['s_nonfinite'])}
        score = np.asarray(a['N6']['score'], dtype=np.float64)
        ind4 = pop.repl & np.isfinite(score) & (score != 0)
        if int(ind4.sum()) == four['4_finite_nonzero']:
            q = st.mean3(ctx.PC, pop, ind4.astype(float), pop.repl)
            r['day_equal'] = {'4_finite_nonzero': q['value']}
        else:
            r['day_equal'] = {'4_finite_nonzero': None,
                              'reason': 'class 4 from the sealed N6 score does not match the sealed count'}
        for k in ('1_empty_bucket', '2_nonfinite_projection', '3_signed_zero'):
            r['day_equal'][k] = None
        r['day_equal']['reason_1_3'] = 'the seal stores only the totals of classes 1-3 (acceptance plan D3)'
        out[str(sid)] = r
    return out


def m2_diagnostics(ctx):
    return {str(sid): dict(ctx.actions[s]['M2']['counts']) for s, sid in enumerate(ctx.sids)}


# ------------------------------------------------------------------------------------------------ 1.6 row 43 (O4/O5/O13)
def _cell_quantities(ctx, s, keep):
    """11.13 quantities on one cell's support; each quantity gated by its own finite support."""
    pop, arms, a = ctx.pop, ctx.arms[s], ctx.actions[s]
    R = reporter(ctx)
    H = R.H[s, 0]
    base = st.counts(pop, keep)
    q = {'counts': base}
    for name, vals in (('J_native', arms['S0']), ('H_native', H), ('C-med - S0', arms['S0'] - arms['C-med']),
                       ('N6 - C-med', arms['C-med'] - arms['N6']), ('S - N6', arms['N6'] - arms['S'])):
        sup = keep & np.isfinite(vals)
        q[name] = st.gated(st.mean3(ctx.PC, pop, np.where(sup, vals, 0.0), sup))
    for arm, flag in (('N6', a['N6']['acted']), ('S', a['S']['acted'])):
        flag = np.asarray(flag, dtype=bool)
        n = int(keep.sum())
        rate = st.gated(st.mean3(ctx.PC, pop, flag.astype(float), keep))
        q[arm + '_rate'] = {'raw': (int((flag & keep).sum()) / n) if n else None, 'day_equal': rate}
    return q


def _table(ctx, s, quint, band, label):
    pop = ctx.pop
    cells, suppressed = {}, {'cells': 0, 'windows': 0, 'days': 0}
    for qi in range(1, 6):
        for bi, (bname, _, _) in enumerate(st.L_BANDS):
            keep = pop.repl & (quint == qi) & (band == bi)
            c = _cell_quantities(ctx, s, keep)
            if not st.shown(c['counts']):
                suppressed['cells'] += 1
                suppressed['windows'] += c['counts']['windows']
                suppressed['days'] += c['counts']['days']
            cells['Q%d|%s' % (qi, bname)] = c
    margins = {}
    for qi in range(1, 6):
        margins['Q%d|all L' % qi] = _cell_quantities(ctx, s, pop.repl & (quint == qi) & (band >= 0))
    for bi, (bname, _, _) in enumerate(st.L_BANDS):
        margins['all Q|%s' % bname] = _cell_quantities(ctx, s, pop.repl & (band == bi) & (quint >= 1))
    return {'label': label, 'cells': cells, 'margins': margins, 'suppressed': suppressed,
            'L0_excluded': int((~pop.repl).sum())}


def difficulty_tables(ctx):
    pop = ctx.pop
    out = {'P_diff': {}, 'actual_J': {}, 'note_actual_J': '按结果分层，仅作描述'}
    for s, sid in enumerate(ctx.sids):
        a = ctx.actions[s]
        cells = a['cells']
        band = np.asarray(cells['L_band'], dtype=np.int64)
        pq = np.asarray(cells['quintile'], dtype=np.int64)
        pdiff = np.asarray(a['P_diff'], dtype=np.float64)
        fin = pop.repl & np.isfinite(pdiff)
        t = _table(ctx, s, np.where(fin, pq, 0), band, 'P_diff quintile x L')
        t.update(cuts=[float(c) for c in cells['cuts']] if cells['cuts'] is not None else None,
                 status=cells['status'], blind_members=int(fin.sum()), unavailable=int((pop.repl & ~fin).sum()))
        out['P_diff'][str(sid)] = t
        J = ctx.arms[s]['S0']
        finj = pop.repl & np.isfinite(J)
        cuts = st.quintile_cuts(ctx.PC, J[finj])
        jq = np.zeros(pop.n, dtype=np.int64)
        if cuts is not None:
            jq[finj] = st.quintile_of(cuts, J[finj])
        t = _table(ctx, s, jq, band, 'actual native J quintile x L')
        t.update(cuts=cuts, degenerate=bool(cuts is not None and len(set(cuts)) == 1 and len(np.unique(J[finj])) == 1),
                 unavailable=int((pop.repl & ~finj).sum()))
        out['actual_J'][str(sid)] = t
    for table in ('P_diff', 'actual_J'):
        mean = {}
        for cell in out[table][str(ctx.sids[0])]['cells']:
            m = {}
            for qn in ('J_native', 'H_native', 'C-med - S0', 'N6 - C-med', 'S - N6'):
                m[qn] = st.mean_of_three([out[table][str(sid)]['cells'][cell][qn] for sid in ctx.sids])
            mean[cell] = m
        out[table]['average_same_name_cells'] = mean
    pair_cuts = {}
    for a, b in PAIRS:
        Ja, Jb = ctx.arms[a]['S0'], ctx.arms[b]['S0']
        sup = pop.repl & np.isfinite(Ja) & np.isfinite(Jb)
        pair_cuts['%d-%d' % (a + 1, b + 1)] = {'cuts': st.quintile_cuts(ctx.PC, ((Ja + Jb) / 2)[sup]),
                                               'windows': int(sup.sum())}
    out['B1_pair_mean_J_cuts'] = pair_cuts
    return out


# ------------------------------------------------------------------------------------------------ 1.6 row 44 (O8)
def speed_table(ctx):
    pop = ctx.pop
    fin = np.isfinite(pop.v0)
    out = {'label': POST_HOC, 'unavailable_speed_windows': int((~fin).sum()), 'bands': {}}
    for bname, lo, hi in st.V_BANDS:
        keep = fin & (pop.v0 >= lo) & (pop.v0 < hi)
        per, pts = {}, defaultdict(list)
        for s, sid in enumerate(ctx.sids):
            arms, a = ctx.arms[s], ctx.actions[s]
            r = {'counts': st.counts(pop, keep)}
            for name, vals in (('J_native', arms['S0']), ('C-med - S0', arms['S0'] - arms['C-med']),
                               ('N6 - C-med', arms['C-med'] - arms['N6']), ('S - N6', arms['N6'] - arms['S'])):
                sup = keep & np.isfinite(vals)
                r[name] = st.gated(st.mean3(ctx.PC, pop, np.where(sup, vals, 0.0), sup))
                pts[name].append(r[name])
            for arm in ('N6', 'S'):
                flag = np.asarray(a[arm]['acted'], dtype=bool)
                n = int(keep.sum())
                r[arm + '_rate'] = {'raw': int((flag & keep).sum()) / n if n else None,
                                    'day_equal': st.gated(st.mean3(ctx.PC, pop, flag.astype(float), keep))}
            per[str(sid)] = r
        per['average'] = {k: st.mean_of_three(v) for k, v in pts.items()}
        out['bands'][bname] = per
    return out


# ------------------------------------------------------------------------------------------------ 1.6 row 45 (O10)
def o10_spearman(ctx):
    pop = ctx.pop
    out, vals = {}, []
    for s, sid in enumerate(ctx.sids):
        pdiff = np.asarray(ctx.actions[s]['P_diff'], dtype=np.float64)
        J = ctx.arms[s]['S0']
        blind = pop.repl & np.isfinite(pdiff)
        sup = blind & np.isfinite(J)
        c = st.counts(pop, sup)
        rho = st.spearman(pdiff[sup], J[sup])
        r = {'counts': c, 'P_diff_unavailable': int((pop.repl & ~np.isfinite(pdiff)).sum()),
             'J_unavailable': int((blind & ~np.isfinite(J)).sum()), 'blind_members': int(blind.sum())}
        r['value'] = rho if (rho is not None and st.shown(c)) else None
        if rho is None:
            r['status'] = 'NA (fewer than two pairs or a constant variable)'
        elif not st.shown(c):
            r['status'] = 'counts only'
        vals.append(r['value'])
        out[str(sid)] = r
    out['average'] = {'value': st.mean_of_three(vals), 'note': 'system summary, not a pooled correlation'}
    return out


# ------------------------------------------------------------------------------------------------ 1.6 rows 46-49 (B1-B3)
def b1_adjusted(ctx):
    pop = ctx.pop
    R = reporter(ctx)
    out = {}
    for a, b in PAIRS:
        Ha, Hb = R.H[a, 0], R.H[b, 0]
        Ja, Jb = ctx.arms[a]['S0'], ctx.arms[b]['S0']
        L = pop.L.astype(np.float64)
        base = pop.repl & np.isfinite(Ha) & np.isfinite(Hb) & np.isfinite(Ja) & np.isfinite(Jb)
        sup = base & np.isfinite(pop.v0)
        key = '%d-%d' % (a + 1, b + 1)
        c = st.counts(pop, sup)
        adj = st.rank_residual_corr(Ha[sup], Hb[sup], [Ja[sup], Jb[sup], L[sup], pop.v0[sup]],
                                    ['rank(J_a)', 'rank(J_b)', 'rank(L)', 'rank(v0)'])
        un = st.spearman(Ha[sup], Hb[sup])
        r = {'counts': c, 'missing_speed_excluded': int((base & ~np.isfinite(pop.v0)).sum()),
             'adjusted': adj, 'unadjusted': un, 'dev_history': DEV_B1[key],
             'dev_history_label': 'dev、原支撑、登记前计算'}
        if not st.shown(c):
            r['adjusted'] = {**adj, 'value': None, 'display': 'counts only'}
            r['unadjusted'] = None
        out[key] = r
    return out


def b1_cells(ctx):
    pop = ctx.pop
    R = reporter(ctx)
    out = {}
    band = st.l_band_index(pop.L)
    for a, b in PAIRS:
        Ha, Hb = R.H[a, 0], R.H[b, 0]
        Ja, Jb = ctx.arms[a]['S0'], ctx.arms[b]['S0']
        both = pop.repl & np.isfinite(Ja) & np.isfinite(Jb)
        cuts = st.quintile_cuts(ctx.PC, ((Ja + Jb) / 2)[both])
        pre_excluded = int((pop.repl & ~both).sum())
        cells, num, den, dropped = {}, [], 0, {'cells': 0, 'windows': 0}
        if cuts is not None:
            q = np.zeros(pop.n, dtype=np.int64)
            q[both] = st.quintile_of(cuts, ((Ja + Jb) / 2)[both])
            for qi in range(1, 6):
                for bi, (bname, _, _) in enumerate(st.L_BANDS):
                    sup = both & (q == qi) & (band == bi) & np.isfinite(Ha) & np.isfinite(Hb)
                    n = int(sup.sum())
                    rho = st.spearman(Ha[sup], Hb[sup]) if n >= 30 else None
                    cell = {'windows': n, 'spearman': rho}
                    if n < 30 or rho is None:
                        cell['weight'] = 0
                        cell['reason'] = 'fewer than 30 windows' if n < 30 else 'constant H'
                        dropped['cells'] += 1
                        dropped['windows'] += n
                    else:
                        cell['weight'] = n
                        num.append(n * rho)
                        den += n
                    cells['Q%d|%s' % (qi, bname)] = cell
        out['%d-%d' % (a + 1, b + 1)] = {'cuts': cuts, 'cells': cells, 'excluded': dropped,
                                         'finite_pair_excluded': pre_excluded,
                                         'value': math.fsum(num) / den if den else None,
                                         'total_weight': den}
    return out


def b2_auc(ctx):
    pop = ctx.pop
    out = {}
    for s, sid in enumerate(ctx.sids):
        row = {}
        for arm in ('N6', 'S'):
            flag = np.asarray(ctx.actions[s][arm]['acted'], dtype=bool)
            for sname, score in (('J_native', ctx.arms[s]['S0']),
                                 ('P_diff', np.asarray(ctx.actions[s]['P_diff'], dtype=np.float64))):
                sup = pop.repl & np.isfinite(score)
                w = st.support_weights(pop, sup)
                auc = st.weighted_auc(score[sup], flag[sup], w[sup])
                row['%s|%s' % (arm, sname)] = {'value': auc, 'support': int(sup.sum()),
                                               'excluded': int((pop.repl & ~sup).sum()),
                                               'status': None if auc is not None else 'NA (a class has zero weight)'}
        out[str(sid)] = row
    return out


def b3_marginal(ctx):
    pop = ctx.pop
    R = reporter(ctx)
    out = {}
    for s, sid in enumerate(ctx.sids):
        H, J, L = R.H[s, 0], ctx.arms[s]['S0'], pop.L.astype(np.float64)
        r = {}
        for name, other in (('spearman_H_J', J), ('spearman_H_L', L)):
            sup = pop.repl & np.isfinite(H) & np.isfinite(other)
            r[name] = {'value': st.spearman(H[sup], other[sup]), 'windows': int(sup.sum())}
        out[str(sid)] = r
    return out


# ------------------------------------------------------------------------------------------------ 1.6 rows 50-52
def _day_flags(ctx):
    pop = ctx.pop
    flags = {tuple(f['day']): f for f in ctx.common['exposure']['daily_flags']}
    per_window = {name: np.array([flags[(pop.city[e], pop.vday[e])].get(name) for e in range(pop.n)], dtype=object)
                  for name in FLAGS}
    return per_window


def _side(ctx, keep):
    pop = ctx.pop
    idx = np.flatnonzero(keep)
    return {**st.counts(pop, keep), 'vehicles': len({pop.vehicle[e] for e in idx}),
            'dates': len({pop.date[e] for e in idx}),
            'cities': dict(sorted(Counter(pop.day_city[d] for d in {int(pop.day[e]) for e in idx}).items()))}


def _side_values(ctx, keep):
    R = reporter(ctx)
    per, pts = {}, defaultdict(list)
    for s, sid in enumerate(ctx.sids):
        arms = ctx.arms[s]
        r = {}
        for name, vals in (('H', R.H[s, 0]), ('J_native', arms['S0']), ('N6 - C-med', arms['C-med'] - arms['N6']),
                           ('S - N6', arms['N6'] - arms['S']), ('C-med - S0 (background)', arms['S0'] - arms['C-med'])):
            sup = keep & np.isfinite(vals)
            r[name] = st.gated(st.mean3(ctx.PC, ctx.pop, np.where(sup, vals, 0.0), sup))
            pts[name].append(r[name])
        per[str(sid)] = r
    per['average'] = {k: st.mean_of_three(v) for k, v in pts.items()}
    return per


def o18_marginal(ctx):
    pop = ctx.pop
    flags = _day_flags(ctx)
    out = {'all': {'counts': _side(ctx, np.ones(pop.n, dtype=bool)),
                   'values': _side_values(ctx, np.ones(pop.n, dtype=bool))}, 'indicators': {}}
    for name in FLAGS:
        f = flags[name]
        seen = np.array([v is True for v in f])
        unseen = np.array([v is False for v in f])
        unknown = np.array([v is None for v in f])
        r = {'unknown': _side(ctx, unknown), 'seen': {'counts': _side(ctx, seen), 'values': _side_values(ctx, seen)},
             'unseen': {'counts': _side(ctx, unseen), 'values': _side_values(ctx, unseen)}}
        unit = 'vehicles' if name.startswith('vehicle') else 'dates'
        single = r['seen']['counts'][unit] < 2 or r['unseen']['counts'][unit] < 2
        diff = {}
        for sid in [str(x) for x in ctx.sids] + ['average']:
            d = {}
            for q in ('H', 'J_native', 'N6 - C-med', 'S - N6', 'C-med - S0 (background)'):
                a = r['unseen']['values'][sid][q]
                b = r['seen']['values'][sid][q]
                a = a.get('value') if isinstance(a, dict) else a
                b = b.get('value') if isinstance(b, dict) else b
                if single:
                    d[q] = '单一车辆／日期侧，不显示'
                else:
                    d[q] = (a - b) if (a is not None and b is not None) else None
            diff[sid] = d
        r['unseen_minus_seen'] = diff
        if name == 'same_city_date_seen_training' and all(v is None for v in f):
            r = {'status': 'NA', 'reason': 'same-city training date flag not computed before the seal'}
        out['indicators'][name] = r
    return out


def o18_joint(ctx):
    pop = ctx.pop
    flags = _day_flags(ctx)
    cells = defaultdict(list)
    for e in range(pop.n):
        key = '|'.join('%s=%s' % (n, {True: 'seen', False: 'unseen', None: 'unknown'}[flags[n][e]]) for n in FLAGS)
        cells[key].append(e)
    out = {}
    for key, idx in sorted(cells.items()):
        keep = np.zeros(pop.n, dtype=bool)
        keep[idx] = True
        c = _side(ctx, keep)
        c.pop('cities')
        out[key] = c
    return out


def q9_exclusion(ctx):
    pop = ctx.pop
    R = reporter(ctx)
    exp = ctx.common['exposure']
    pos = {k: e for e, k in enumerate(pop.keys)}
    out = {}
    for tier in ('tight', 'wide'):
        hits = np.zeros(pop.n, dtype=bool)
        for k in exp['%s_hit_keys' % tier]:
            hits[pos[k]] = True
        und = exp.get('%s_undetermined_keys' % tier)
        r = {'original': st.counts(pop, np.ones(pop.n, dtype=bool)), 'hits': int(hits.sum())}
        if und is None:
            r['undetermined'] = {'status': 'NA', 'reason': 'the sealed exposure has no undetermined-key field'}
        else:
            r['undetermined'] = int(len(und))
        keep = ~hits
        r['kept'] = st.counts(pop, keep)
        per, pts = {}, defaultdict(list)
        for s, sid in enumerate(ctx.sids):
            arms = ctx.arms[s]
            v = {}
            for name, vals in (('J_native', arms['S0']), ('H', R.H[s, 0]), ('N6 - C-med', arms['C-med'] - arms['N6']),
                               ('S - N6', arms['N6'] - arms['S'])):
                sup = keep & np.isfinite(vals)
                v[name] = st.gated(st.mean3(ctx.PC, pop, np.where(sup, vals, 0.0), sup))
                pts[name].append(v[name])
            per[str(sid)] = v
        per['average'] = {k: st.mean_of_three(x) for k, x in pts.items()}
        r['values'] = per
        out[tier] = r
    return out


# ------------------------------------------------------------------------------------------------ v1.1 section 4
def displacement_v11(ctx):
    """v1.1 section 4 through the bound cl949 modules; anchors on the twelve-contrast batch's original bundles."""
    pop = ctx.pop
    windows = pop.windows(ctx.DISP)
    prepared = prepared_series(ctx)
    bundles = ctx.DB.allocate((rows for name in ctx.PA.CONTRASTS for rows in prepared[name].values()), ctx.SI)
    reg = ctx.registered_contrasts
    runs, terms, out = {}, {}, {'systems': {}}
    for s, sid in enumerate(ctx.sids):
        payload = ctx.PRE.read_after_connection(sid, ctx.a1_root / 'displacement', windows, ctx.bindings[s]['ledger'])
        if not np.array_equal(np.asarray(payload['selected_rows']) >= 0, np.asarray(ctx.actions[s]['S']['acted'], bool)):
            raise ValueError('displacement acted set differs from the sealed S actions')
        arms = ctx.arms[s]
        xp = arms['C-med'] - arms['S']
        x = arms['N6'] - arms['S']
        run = ctx.DISP.apply_increments(windows, payload, xp, x)
        runs[sid] = run
        geo = ctx.POST.check_geometry(run)
        r = {'A': run['A'], 'cuts': list(run['cuts']), 'violations': run['violations'], 'geometry_check': geo,
             'C_x': run['C_x'], 'groups': {}}
        for name, term in run['terms'].items():
            r['groups'][name] = {**ctx.DISP.display_group(term, geo['passed']), 'V': term['V'],
                                 'acted_U': term['acted_U'], 'acted_per_mm': term['acted_per_mm']}
        r['cells'] = {c: {k: ctx.DISP.display_group(t, True) for k, t in v.items()} for c, v in run['cells'].items()}
        anchors = {}
        for name, contrast, xs in (('x_prime', 'S-C-med', xp), ('x', 'S-N6', x)):
            days = run['anchors'][name]
            ref_days = {(d.city, d.identity): (d.value, d.vehicle, d.date) for d in prepared[contrast][sid]}
            sig = ctx.BANDS.signature(ref_days)
            binding = bundles.get(ctx.DB.signature(prepared[contrast][sid]))
            ref = {'days': ref_days, 'point': reg['tables'][contrast][str(sid)]['point'],
                   'day': reg['tables'][contrast][str(sid)]['day'], 'cluster': reg['tables'][contrast][str(sid)]['cluster']}
            anchors[name] = ctx.POST.check_anchor(days, ref, (sig, binding.bundle), ctx.SI)
        r['anchors'] = anchors
        full_sig = ctx.DB.signature(prepared['S-C-med'][sid])
        full = bundles[full_sig]
        r['placebo'] = ctx.POST.placebo(windows, payload, xp, (full_sig, full.bundle), ctx.SI)
        r['closure'] = ctx.POST.check_closure(windows, payload, xp, x, run)
        out['systems'][str(sid)] = r
        terms[sid] = run
    batch = ctx.BANDS.registered_batch({sid: runs[sid]['band_series'] for sid in ctx.sids}, ctx.SI)
    out['bands'] = {name: {str(k): v for k, v in e.items()} for name, e in batch['effects'].items()}
    out['band_bundles'] = batch['bundles']
    means = {}
    for name in ('V_prime', 'V_double', 'V'):
        means[name] = ctx.DISP.mean_description([terms[sid]['terms'][name] for sid in ctx.sids],
                                                ('pi', 'sigma', 'group_U', 'group_per_mm'))
    out['three_system_descriptions'] = means
    return out

"""Joint readings: pooled endpoints and states, descriptive readings, 12a/12b pooled, search/retest literals, forecasts.

All literal text is extracted at run time from the frozen addendum (A, bound by SHA-256 in the configuration) at the
registered line numbers, so sentences, reading cells and disclosures are byte-exact (spec rows 141, 157, 176-178, 207,
228-235, 270; A:244-298, 440-485, 651-685).
"""
import csv
import json
import math
import os

import numpy as np

from . import draws as DR
from .common import (LEVEL, LIT_COMPANION, LIT_ITEM10_INCOMPLETE, LIT_TWO_OF_THREE, PAIRS, SEEDS, SUPPRESS_AT, Stop,
                     check_sha)

STATE_CN = {'jia': '甲', 'yi': '乙', 'bing': '丙', 'ding': '丁', 'wu': '戊'}
DISCLOSURE_IDS = ('16.2', '16.4', '20.1', '21.4', '22.1', '22.3', '23.1', '23.5')


class Frozen:
    def __init__(self, spec):
        path, want = spec
        check_sha(path, want, 'frozen addendum')
        with open(path, encoding='utf-8') as f:
            self.lines = f.read().split('\n')

    def quote(self, ln):
        s = self.lines[ln - 1].strip()
        if not s.startswith('> '):
            raise Stop('frozen_literal', 'registered line is not a quotation')
        return s[2:]

    def cells(self, first, last):
        out = {}
        for ln in range(first, last + 1):
            parts = [p.strip() for p in self.lines[ln - 1].strip().strip('|').split('|')]
            out[parts[0]] = parts[1]
        return out

    def quoted(self, ln, i):
        """The i-th straight-quoted segment of registered line ln (A:448, 480-482, 485)."""
        parts = self.lines[ln - 1].split('"')
        if len(parts) < 2 * i + 3:
            raise Stop('frozen_literal', 'registered sentence absent')
        return parts[2 * i + 1]

    def arrows(self, ln):
        """'condition -> reading' segments of registered line ln (A:463-464), readings in line order."""
        body = self.lines[ln - 1].split('\uff1a', 1)[1]
        out = []
        for seg in body.split('\uff1b'):
            if '\u2192' not in seg:
                break                                        # explanatory sentences follow the three cases
            out.append(seg.split('\u2192', 1)[1].strip().split('\u3002', 1)[0])
        if len(out) != 3:
            raise Stop('frozen_literal', 'registered reading cases')
        return out

    def disclosures(self):
        out = []
        for i, ln in enumerate((657, 661, 665, 669, 673, 677, 681, 685)):
            head = self.lines[ln - 3]
            if not head.startswith('### ' + DISCLOSURE_IDS[i]):
                raise Stop('frozen_literal', 'disclosure heading')
            out.append({'id': DISCLOSURE_IDS[i], 'text': self.quote(ln)})
        return out


def rd_csv(p):
    with open(p, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def band(dm, level, strict=True):
    if strict:
        return DR.strict_band(dm, level)[0]
    return DR.nan_band(dm, level)


def state(point, b, delta):
    import cl253_core as K5
    if b is None or point is None or delta is None:
        return None
    return K5.state(point, b[0], b[1], delta)


def pass_status(npass):
    """Applicability of pooled quantities and section-7 readings by passer count (A:388-397; spec 59)."""
    if npass >= 3:
        return None
    if npass == 2:
        return LIT_TWO_OF_THREE
    if npass == 1:
        return 'NA: only one passing seed (numbers only; no pool, Delta_W, state or section-7 reading)'
    return 'NA: no passing seed'


def assemble(cfg, root, final, passers, complete, agg, results, pairs, n2, D, R, delta_w, P):
    F = Frozen(cfg['addendum'])
    out_rows, readings, fc = [], {'census': results['census'], 'thresholds': results['thresholds']}, []
    n = len(final)
    npass = len(passers)
    plabel = pass_status(npass)
    small = n <= SUPPRESS_AT                   # joint-path pooled points and bands: suppressed before the first write
    pool_ok = npass >= 2 and not small
    if npass >= 2 and small:
        plabel = 'suppressed_small_cell: <= 4 final scenes (spec 439)'

    def seed_status(s):
        return 'descriptive' if s in passers else 'archived: usability gate failed (not interpreted)'

    def put(row, q, scope, level, point, b, support, status='', note=''):
        out_rows.append((row, q, scope, level, point, b[0] if b else None, b[1] if b else None, support, status, note))

    # ------------------------------------------------------------------------------------------------ rows 001-004
    for s in complete:
        rc = (agg[s].get('receipts') or {}).get('controls') or {}
        for row, key in (('001', 'native_input'), ('002', 'repeat_forward'), ('003', 'write_back'), ('004', 'slot_identity')):
            c = (rc.get(key) or {}).get('counts') or [None, None]
            note = 'passing / required %s / %s; receipt sha256 %s' % (c[0], c[1], (rc.get(key) or {}).get('sha256'))
            if key == 'repeat_forward':
                pb = (rc.get(key) or {}).get('producer_bitwise_check') or {}
                note += '; %s; producer extra bitwise check (not the criterion): %s / %s windows' % (
                    (rc.get(key) or {}).get('criterion'), pb.get('windows_bitwise_equal'), pb.get('windows'))
            put(row, key, str(s), '', c[0], None, None, (rc.get(key) or {}).get('status', 'absent'), note)
    readings['receipts'] = {str(s): agg[s].get('receipts') for s in complete}
    # ------------------------------------------------------------------------------------------------ frozen items 1-8
    for s in complete:
        st = agg[s]['items_1_8']
        g = agg[s]['gate']
        lo_hi = None if (g.get('suppressed_small_cell') or g.get('high') is None) else [g.get('low'), g.get('high')]
        put('007', 'usability gate model_minus_CV', str(s), 'F95', g.get('point'), lo_hi, g.get('n'),
            'pass' if g['pass'] else 'fail', 'suppressed_small_cell: endpoints not written' if
            g.get('suppressed_small_cell') else '')
        for row, key in (('009', 'E'), ('010', 'H'), ('011', 'Hdel'), ('012', 'Hdelall'), ('013', 'Hcomb'), ('014', 'W'),
                         ('015', 'random_swap'), ('016', 'boundary'), ('017', 'boundary_absolute'), ('006', 'CV'),
                         ('026', 'R2'), ('027', 'R2_above_09'), ('029', 'interaction_rms'), ('030', 'row_only_rmse'),
                         ('031', 'col_only_rmse'), ('032', 'holdout_R2'), ('035', 'holdout_unavailable'),
                         ('036', 'holdout_undefined'), ('051', 'order_mean'), ('052', 'order_absolute_mean'),
                         ('053', 'order_max')):
            v = st.get(key) or {}
            sup = 'suppressed_small_cell' if v.get('suppressed_small_cell') else ''
            put(row, key, str(s), 'F95', v.get('mean'), v.get('ci95'), v.get('n'), sup or seed_status(s),
                'scenario-equal mean, mm' if key not in ('R2', 'R2_above_09', 'holdout_R2', 'random_swap') else '')
            if key in ('R2', 'holdout_R2'):                  # rows 028 / 033: median with quartiles and F95 median
                mrow = '028' if key == 'R2' else '033'
                put(mrow, '%s median' % key, str(s), 'F95 median', v.get('median'), v.get('median_ci95'), v.get('n'),
                    sup or seed_status(s), 'median of defined fits; quartiles below')
                for q in ('q25', 'q75'):
                    if v.get('n'):
                        put(mrow, '%s|%s' % (key, q), str(s), '', v.get(q), None, v.get('n'), sup or seed_status(s),
                            'realized quartile')
                continue
            for q in ('median', 'q25', 'q75'):                    # CL197 shared fields (statistics_core.bootstrap)
                if v.get('n'):
                    put(row, '%s|%s' % (key, q), str(s), '', v.get(q), None, v.get('n'), sup or seed_status(s),
                        'scene distribution, numpy quantile')
        for row, key in (('021', 'E'), ('022', 'H'), ('023', 'Hdel'), ('024', 'W')):
            v = st.get(key) or {}
            put(row, '%s median' % key, str(s), 'F95', v.get('median'), v.get('median_ci95'), v.get('n'),
                ('suppressed_small_cell' if v.get('suppressed_small_cell') else seed_status(s)),
                'median of the 2,000 prefix-draw medians band (statistics_core.bootstrap)')
        for row, key in (('018', 'H_over_E'), ('019', 'Hcomb_over_E'), ('020', 'top_5pct_H_share')):
            v = st.get(key) or {}
            put(row, key, str(s), 'F95', v.get('value'), v.get('ci95'), v.get('n'),
                'suppressed_small_cell' if v.get('suppressed_small_cell') else seed_status(s))
    # ------------------------------------------------------------------------------------------------ pooled arms
    gains = {}
    for s in passers:
        rows = P.csv(s, 'ARM_GAINS.csv')
        if [r['scenario_id'] for r in rows] != list(final):
            raise Stop('joint_identity', 'ARM_GAINS order')
        gains[s] = {c: np.array([float(r[c]) for r in rows]) for c in rows[0] if c.endswith('_mm')}
    readings['endpoints'] = {}
    defs = {'W4': ('N6_F0_total_mm', 'C_eval_minus_S0_mm'), 'W2': ('S_F0_total_mm', 'N6_F0_total_mm'),
            'W1': ('S_F0_total_mm', 'C_eval_minus_S0_mm'), 'W3': ('C_train_minus_S0_mm', None)}
    pooled = {}
    if pool_ok:
        for nm, (x, z) in defs.items():
            v = np.mean(np.stack([gains[s][x] - (gains[s][z] if z else 0.0) for s in passers]), axis=0)
            pooled[nm] = v
        for nm, (x, z) in (('N6-M1', ('N6_F0_total_mm', 'M1_total_mm')), ('M2-C-eval', ('M2_total_mm', 'C_eval_minus_S0_mm')),
                           ('N6-M2', ('N6_F0_total_mm', 'M2_total_mm')), ('N6-1se-N6', ('N6-1se_total_mm', 'N6_F0_total_mm')),
                           ('C-eval-C-train', ('C_eval_minus_S0_mm', 'C_train_minus_S0_mm'))):
            pooled[nm] = np.mean(np.stack([gains[s][x] - gains[s][z] for s in passers]), axis=0)
        pooled['_W_identity_max'] = float(np.max(np.abs(pooled['W1'] - (pooled['W2'] + pooled['W4']))))
    cells_w = F.cells(442, 446)
    cells_w2 = F.cells(454, 458)
    draws = {}
    for nm in ('W1', 'W2', 'W3', 'W4', 'N6-M1', 'M2-C-eval', 'N6-M2', 'N6-1se-N6', 'C-eval-C-train'):
        if nm not in pooled:
            continue
        dm, _, _ = DR.mean_draws(D, pooled[nm], R)
        draws[nm] = dm
    if 'W1' in draws:
        idw = float(np.max(np.abs(draws['W1'] - (draws['W2'] + draws['W4']))))
        pt_d = abs(math.fsum(pooled['W1'].tolist()) / n - (math.fsum(pooled['W2'].tolist()) / n +
                                                            math.fsum(pooled['W4'].tolist()) / n))
        readings['W1_eq_W2_plus_W4'] = {'scene_max_abs_mm': pooled['_W_identity_max'], 'point_abs_mm': pt_d,
                                        'draw_max_abs_mm': idw,
                                        'pass': pooled['_W_identity_max'] <= 1e-9 and pt_d <= 1e-9 and idw <= 1e-9}
        if not readings['W1_eq_W2_plus_W4']['pass']:          # finding 19: completion withheld on a failed identity
            raise Stop('arms_identity', 'W1 = W2 + W4 fails by scene, point or draw')
    # rows 209-223 (A:331-358,405): per seed and within-scene passing-seed pool, A95
    ARM_ROWS = (('209', 'C-train-S0', 'C_train_minus_S0_mm', None), ('210', 'C-eval-S0', 'C_eval_minus_S0_mm', None),
                ('211', 'C(F0)-C-eval', 'C_F0_total_mm', 'C_eval_minus_S0_mm'),
                ('212', 'CG(F0)-C-eval', 'CG_F0_total_mm', 'C_eval_minus_S0_mm'),
                ('213', 'S(F0)-C-eval', 'S_F0_total_mm', 'C_eval_minus_S0_mm'),
                ('214', 'N1-C-eval', 'N1_F0_total_mm', 'C_eval_minus_S0_mm'),
                ('215', 'N2-C-eval', 'N2_F0_total_mm', 'C_eval_minus_S0_mm'),
                ('216', 'N3-C-eval', 'N3_F0_total_mm', 'C_eval_minus_S0_mm'),
                ('217', 'N4-C-eval', 'N4_F0_total_mm', 'C_eval_minus_S0_mm'),
                ('218', 'N5-C-eval', 'N5_F0_total_mm', 'C_eval_minus_S0_mm'),
                ('219', 'N6-C-eval', 'N6_F0_total_mm', 'C_eval_minus_S0_mm'),
                ('220', 'S_donor-C-eval', 'Sdonor_F0_total_mm', 'C_eval_minus_S0_mm'),
                ('221', 'M1-C-eval', 'M1_total_mm', 'C_eval_minus_S0_mm'),
                ('222', 'M2-C-eval', 'M2_total_mm', 'C_eval_minus_S0_mm'),
                ('223', 'N6-1se-C-eval', 'N6-1se_total_mm', 'C_eval_minus_S0_mm'))
    DESC_KEY = {'C-train-S0': 'C-train-S0', 'C-eval-S0': 'C-eval-S0', 'C(F0)-C-eval': 'C|F0-C-eval',
                'CG(F0)-C-eval': 'CG|F0-C-eval', 'S(F0)-C-eval': 'S|F0-C-eval', 'N1-C-eval': 'N1|F0-C-eval',
                'N2-C-eval': 'N2|F0-C-eval', 'N3-C-eval': 'N3|F0-C-eval', 'N4-C-eval': 'N4|F0-C-eval',
                'N5-C-eval': 'N5|F0-C-eval', 'N6-C-eval': 'N6|F0-C-eval', 'S_donor-C-eval': 'Sdonor|F0-C-eval',
                'M1-C-eval': 'M1-C-eval', 'M2-C-eval': 'M2-C-eval', 'N6-1se-C-eval': 'N6-1se-C-eval'}
    readings['arms_pooled'] = {}
    for row, nm, x, z in ARM_ROWS:
        for s in complete:
            d = ((agg[s].get('arms') or {}).get('descriptive') or {}).get(DESC_KEY[nm]) or {}
            put(row, nm, str(s), 'A95', d.get('point'), d.get('A95'), d.get('n'),
                'suppressed_small_cell' if d.get('suppressed_small_cell') else seed_status(s), '95% descriptive, mm')
        if pool_ok:
            v = np.mean(np.stack([gains[s][x] - (gains[s][z] if z else 0.0) for s in passers]), axis=0)
            dm, _, _ = DR.mean_draws(D, v, R)
            pt, b95 = math.fsum(v.tolist()) / n, band(dm, 'A95')
            put(row, nm, 'pooled', 'A95', pt, b95, n, 'descriptive', '; '.join(
                x_ for x_ in ('95% descriptive, mm', plabel or '') if x_))
            readings['arms_pooled'][nm] = {'point': pt, 'A95': b95, 'label': plabel}
        else:
            put(row, nm, 'pooled', 'A95', None, None, None, plabel, '95% descriptive, mm')
    for nm in ('W4', 'W2', 'W1', 'W3'):
        if nm not in pooled or delta_w is None:
            readings['endpoints'][nm] = {'state': None, 'reading': '无法判定' if npass == 1 else 'NA', 'reason': plabel}
            put({'W4': '232', 'W2': '233', 'W1': '234', 'W3': '235'}[nm], nm, 'pooled', 'A95', None, None,
                n if small else None, '无法判定' if npass == 1 else 'NA', plabel)
            continue
        pt = math.fsum(pooled[nm].tolist()) / n
        b95 = band(draws[nm], 'A95')
        bAF = band(draws[nm], 'AF')
        st = state(pt, b95, delta_w)
        cell = (cells_w2 if nm == 'W2' else cells_w).get(STATE_CN.get(st, ''), None)
        extra = ''
        if st == 'ding' and b95 and b95[1] < 0:
            extra = 'N6 高于 S' if nm == 'W2' else '该策略比它的参照差'
        elif st == 'jia' and nm in ('W1', 'W4'):                  # A:448 optional registered sentence
            extra = F.quoted(448, 0 if nm == 'W1' else 1)
        readings['endpoints'][nm] = {'point': pt, 'A95': b95, 'state': STATE_CN.get(st), 'reading': cell or '无法判定',
                                     'reading_extra': extra, 'AF': bAF, 'AF_state': STATE_CN.get(state(pt, bAF, delta_w)),
                                     'label': LIT_TWO_OF_THREE if npass == 2 else None}
        put({'W4': '232', 'W2': '233', 'W1': '234', 'W3': '235'}[nm], nm, 'pooled', 'A95', pt, b95, n,
            STATE_CN.get(st) or 'NA', '; '.join(x_ for x_ in ('mm; state reading: %s' % (cell or '无法判定'), plabel or '') if x_))
    # descriptive readings with companions (A:462-476; rows 225-229)
    DESC_SENT = {'N6-M1': dict(zip(('lower>0', 'upper<0', 'contains0'), F.arrows(463))),
                 'M2-C-eval': dict(zip(('upper<0', 'lower>0', 'contains0'), F.arrows(464)))}
    for nm in ('N6-M1', 'M2-C-eval', 'N6-M2', 'N6-1se-N6', 'C-eval-C-train'):
        if nm not in pooled:
            readings.setdefault('descriptive', {})[nm] = {'point': None, 'A95': None, 'reading': None, 'reason': plabel}
            row = {'N6-M1': '225', 'N6-M2': '226', 'N6-1se-N6': '227', 'C-eval-C-train': '224', 'M2-C-eval': '229'}[nm]
            put(row, nm, 'pooled', 'A95', None, None, None, plabel, 'no pooled band, reading or flag below two passers')
            continue
        pt = math.fsum(pooled[nm].tolist()) / n
        b95 = band(draws[nm], 'A95')
        rec = {'point': pt, 'A95': b95}
        if nm in ('N6-M1', 'M2-C-eval'):
            b98 = band(draws[nm], 'A98')
            rec['companion'] = {'label': LIT_COMPANION, 'A98': b98}
            c95, c98 = desc_cat(nm, b95), desc_cat(nm, b98)
            rec['reading_category'] = c95
            rec['reading'] = DESC_SENT[nm][c95] if c95 else None          # A:463-464 registered sentence
            rec['level_flag'] = None if c95 is None else \
                ('98.75% 带不可用' if b98 is None else ('取决于水平' if c95 != c98 else None))
            rec['label'] = plabel
        if nm != 'M2-C-eval':                          # its primary row is 222 (arm loop above)
            row = {'N6-M1': '225', 'N6-M2': '226', 'N6-1se-N6': '227', 'C-eval-C-train': '224'}[nm]
            put(row, nm, 'pooled', 'A95', pt, b95, n, 'descriptive', plabel or '')
            for s in complete:
                d = ((agg[s].get('arms') or {}).get('descriptive') or {}).get(nm) or {}
                put(row, nm, str(s), 'A95', d.get('point'), d.get('A95'), d.get('n'), seed_status(s))
        if nm in ('N6-M1', 'M2-C-eval'):
            put({'N6-M1': '228', 'M2-C-eval': '229'}[nm], nm + ' companion', 'pooled', 'A98', pt, rec['companion']['A98'],
                n, rec['reading'] or 'NA: band missing', '; '.join(x_ for x_ in (LIT_COMPANION, rec['level_flag'] or '',
                                                                                plabel or '') if x_))
        readings.setdefault('descriptive', {})[nm] = rec
    # ------------------------------------------------------------------------------------------------ 12a / 12b pooled
    readings['12a'] = {}
    ROW12 = {'swap|donor': ('163', '164'), 'swap|sign': ('165', '166'), 'swap|rot': ('167', '168'),
             'native|donor': ('169', '170'), 'native|sign': ('171', '172'), 'native|rot': ('173', '174')}
    for key in ('swap|donor', 'native|donor', 'swap|sign', 'native|sign', 'swap|rot', 'native|rot'):
        for s in complete:
            c = agg[s]['item12']['12a'][key]
            put(ROW12[key][0], key, str(s), 'A95', c.get('point'), c.get('A95'), c.get('numerator_support'),
                'suppressed_small_cell' if c.get('suppressed_small_cell') else seed_status(s),
                'ratio of means; denominator support %s' % c.get('denominator_support'))
            if key.endswith('donor'):
                put('175' if key.startswith('swap') else '177', key + ' empty pool', str(s), '', c.get('empty_pool'),
                    None, c.get('denominator_support'), seed_status(s), 'count, no donor imputation')
        vals = [agg[s]['item12']['12a'][key].get('point') for s in passers]
        pool = (math.fsum(vals) / len(vals)) if npass >= 2 and all(v is not None for v in vals) else None
        r = {'pooled_mean_of_ratios': pool, 'per_seed': {str(s): agg[s]['item12']['12a'][key] for s in passers},
             'label': plabel}
        if key.endswith('donor'):
            r['reading'] = None if pool is None else F.quoted(485, 0 if pool >= 0.5 else 1)   # A:485; NA -> no text
            put('176' if key.startswith('swap') else '178', key + ' reading', 'pooled', '', pool, None, npass,
                r['reading'] or 'NA: no sentence', plabel or '')
        put(ROW12[key][1], key + ' pooled', 'pooled', '', pool, None, npass,
            'point only' if pool is not None else (plabel or 'NA: a seed ratio is undefined'), plabel or '')
        readings['12a'][key] = r
    bias = {str(s): agg[s]['item12']['bias_direction'] for s in passers}
    readings['bias_direction'] = bias_reading(bias, npass, F)
    readings['bias_direction']['per_seed'] = {
        str(s): {'E': agg[s]['item12']['bias_direction']['E'], 'T': agg[s]['item12']['bias_direction']['T'],
                 'T_over_E': bias_ratio(agg[s]['item12']['bias_direction']), 'status': seed_status(s)} for s in complete}
    # ------------------------------------------------------------------------------------------------ items 9 / 10
    readings['search'] = search_reading(F, agg, passers)
    readings['retest'] = retest_reading(F, cfg, results, passers)
    integ = results.get('integrity') or {}
    readings['item10_integrity'] = {'integrity_stop': integ.get('integrity_stop', []),
                                    'original_implicated': bool(integ.get('original_implicated'))}
    if integ.get('integrity_stop'):                    # spec 505: cleared values incomplete, not interpreted
        readings['item10_integrity']['cleared_values_label'] = LIT_ITEM10_INCOMPLETE
    if integ.get('original_implicated'):               # spec 505: lead disposition before any interpretation
        hold = 'held: an implicated original ledger or winner requires lead disposition before any interpretation'
        readings['interpretations_held'] = hold
        for k in ('search', 'retest'):
            readings[k] = {'reading': hold, 'sentences': [], 'withheld': readings[k]}
    readings['item11'] = results.get('item11')
    readings['step1a'] = results.get('step1a')
    # rows 154-155 (A:281): 1 - R and R - T may be listed as numbers; no component is assigned to these differences
    tg = ((results.get('step1a') or {}).get('targets') or {})
    numeric = {}
    for s in passers:
        t = tg.get(str(s)) or {}
        T = ((t.get('ordinary') or {}).get('T') or {}).get('point')
        for eps in ('0.01', '0.1'):
            R = (((t.get('eps') or {}).get(eps) or {}).get('R') or {}).get('point')
            one_minus_r = None if R is None else 1.0 - R
            put('154', '1-R', '%d|%s' % (s, eps), '', one_minus_r, None, None, 'numeric only' if R is not None else 'NA',
                'no component interpretation')
            numeric['%d|%s|1-R' % (s, eps)] = one_minus_r
        R1 = (((t.get('eps') or {}).get('0.1') or {}).get('R') or {}).get('point')
        r_minus_t = None if (R1 is None or T is None) else R1 - T
        put('155', 'R-T', '%d|0.1' % s, '', r_minus_t, None, None, 'numeric only' if r_minus_t is not None else 'NA',
            'no component interpretation')
        numeric['%d|0.1|R-T' % s] = r_minus_t
    readings['step1a_numeric_only'] = numeric
    readings['n2'] = results.get('n2')
    readings['disclosures'] = F.disclosures()
    readings['three_seed_means'] = three_seed_means(agg, results, passers)
    tsm = readings['three_seed_means']
    if tsm.get('status') == 'not applicable':
        put('158', 'three-seed arithmetic means', 'pooled', '', None, None, npass, 'not applicable',
            'all three passing seeds required')
    else:
        for k in sorted(tsm):
            put('158', k, 'three passing seeds', '', tsm[k]['mean'], None, 3, tsm[k].get('status', 'point only'),
                tsm[k].get('reason', 'arithmetic mean of the three seed values'))
    readings['population'] = population(agg, complete, results)
    for side in ('training', 'evaluation'):
        for k, v in sorted(readings['population'][side].items()):
            if isinstance(v, int):
                put('269', '%s|%s' % (side, k), 'bound receipts', '', v, None, None, 'reconciled')
    for k in ('C', 'F', 'cap', 'n'):
        put('269', 'evaluation|final_census_%s' % k, 'this read', '', readings['population']['read_census'][k], None,
            None, 'census')
    for key, lab in (('cl429_training_ego_records', 'CL429 profile records (distinct training-ego population)'),
                     ('cl429_fast_records', 'CL429 moving records (v0 >= 0.5 m/s; C-train ten-layer total)'),
                     ('cl429_high_speed_records', 'CL429 high-speed records (v0 >= 5 m/s; P3=high cell)')):
        for k, v in sorted((readings['population'].get(key) or {}).items()):
            put('269', lab, k, '', v, None, None, 'reconciled with the registered count')
    # ------------------------------------------------------------------------------------------------ forecasts
    fc = forecasts(readings, results, pairs, passers, agg, delta_w)
    if npass == 2:                                     # A:389: label wherever pooled results are shown
        fc = [r if r[0] != 'P' or r[4] in ('not applicable',) else r[:5] + ('; '.join(x for x in (r[5], LIT_TWO_OF_THREE)
                                                                                     if x),) for r in fc]
    return {'results': out_rows, 'readings': readings, 'forecasts': fc}


SEARCH_STATS = ('P_bar', 'signed_gain', 'worst_loss', 'rho', 'P_vs_H_spearman_replaceable', 'aligned_max')
N2_STATS = ('R', 'H_vs_Hprime_spearman', 'within_D_agreement', 'D_agreement_exclusions', 'same_winner_fraction',
            'native_error_change', 'Hprime_over_H')
STEP1A_STATS = ('R', 'Tprime', 'Sprime', 'Hprime_over_H')


def _value(rec, stat):
    """A registered number: dict with 'point' -> its point; a scalar -> itself; absent -> None."""
    v = (rec or {}).get(stat)
    if isinstance(v, dict):
        v = v.get('point')
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) else None


def _mean3(v):
    return (math.fsum(v) / 3) if all(x is not None for x in v) else None


def three_seed_means(agg, results, passers):
    """Row 158 (A:207,394,407; N01:38-43): arithmetic mean across the three passing seeds of corresponding registered
    numbers, keyed by method, amplitude and statistic. Point only; readings use individual seeds."""
    if len(passers) < 3:
        return {'status': 'not applicable', 'reason': 'all three passing seeds required', 'passers': len(passers)}
    out = {}

    def issue(key, vals):
        m = _mean3(vals)
        out[key] = {'mean': m} if m is not None else {
            'mean': None, 'status': 'NA', 'reason': 'operand missing or undefined for seed(s) %s' % ', '.join(
                str(s) for s, v in zip(passers, vals) if v is None)}
    from .common import DELTAS
    for m_ in ('N1', 'N1b'):
        for amp in DELTAS:
            k = '%s|%g' % (m_, amp)
            for stat in SEARCH_STATS:
                issue('search|%s|%s' % (k, stat),
                      [_value(((agg[s].get('noise') or {}).get('search') or {}).get(k), stat) for s in passers])
    n2 = results.get('n2', {})
    for eps in ('0.01', '0.1'):
        for stat in N2_STATS:
            issue('N2|%s|%s' % (eps, stat), [_value(n2.get('%d|%s' % (s, eps)), stat) for s in passers])
    tg = ((results.get('step1a') or {}).get('targets') or {})
    for eps in ('0.01', '0.1'):
        for stat in STEP1A_STATS + (('S',) if eps == '0.1' else ()):
            issue('step1a|%s|%s' % (eps, stat),
                  [_value(((tg.get(str(s)) or {}).get('eps') or {}).get(eps), stat) for s in passers])
    issue('step1a|ordinary|T', [_value((tg.get(str(s)) or {}).get('ordinary'), 'T') for s in passers])
    return out


def population(agg, complete, results):
    """Row 269 (B:12-13; B2:7-9; StageA:9-11; A:555): counts come from the bound receipts (receipts.bind_population,
    reconciled in every seed process before access); all seed processes must report the same receipts. The final
    census (C, F, cap, n) and the evaluation exclusions by reason (row 005) are attached."""
    pops = [agg[s].get('population') for s in complete]
    if not pops or any(p is None for p in pops):
        raise Stop('population_receipt', 'seed without bound population receipts')
    same = [{k: v for k, v in p.items() if k != 'training_config'} for p in pops]
    ref = json.dumps(same[0], sort_keys=True)
    if any(json.dumps(p, sort_keys=True) != ref for p in same[1:]):
        raise Stop('population_receipt', 'seed processes bound different population receipts')
    # the eligibility census of this read (row 005; identical in every seed process): C, F, cap, n
    cens = [dict(agg[s].get('census') or {}, n=agg[s].get('n')) for s in complete]
    if any(json.dumps(c, sort_keys=True) != json.dumps(cens[0], sort_keys=True) for c in cens[1:]):
        raise Stop('population_receipt', 'seed processes report different eligibility censuses')
    out = {'training': pops[0]['training'], 'evaluation': pops[0]['evaluation'], 'checks': pops[0]['checks'],
           'receipts_sha256': pops[0]['receipts_sha256'], 'registered_compared': pops[0]['registered_compared'],
           'read_census': dict({k: cens[0][k] for k in ('C', 'F', 'cap')}, n=int(agg[complete[0]]['n']))}
    out['cl429_training_ego_records'] = {str(s): agg[s]['population']['cl429']['records'] for s in complete}
    out['cl429_high_speed_records'] = {str(s): agg[s]['population']['cl429']['high_speed_records'] for s in complete}
    out['cl429_fast_records'] = {str(s): agg[s]['population']['cl429']['fast_records'] for s in complete}
    out['training_epochs_batch_source'] = 'authenticated per-seed training configuration'
    out['note'] = 'CL429 profile records form a distinct training-ego population'
    return out


def desc_cat(nm, b):
    """Which registered case of A:463-464 the band falls in (endpoint exactly 0 counts as containing 0)."""
    if b is None or not all(math.isfinite(x) for x in b):
        return None
    lo, hi = b
    if lo > 0:
        return 'lower>0'
    if hi < 0:
        return 'upper<0'
    return 'contains0'


def bias_ratio(v):
    e, t = (v.get('E') or {}).get('mean'), (v.get('T') or {}).get('mean')
    return (t / e) if (e is not None and t is not None and e > 0) else None


def bias_reading(bias, npass, F):
    """A:478-483 with the passer rules of A:390-391 and spec row 203: zero passers -> NA; one passer -> not applied
    (numbers only); P3 is 不适用 below two passers."""
    if npass == 0:
        return {'reading': 'NA', 'reason': 'no passing seed', 'P3_applicable': False}
    if npass == 1:
        return {'reading': None, 'reason': 'only one passing seed: numbers only (A:390)', 'P3_applicable': False}
    small = [s for s, v in bias.items() if v['E']['n'] <= 4 or v['T']['n'] <= 4 or v['E']['mean'] is None
             or v['T']['mean'] is None]
    if small:
        return {'reading': 'NA', 'reason': 'small or empty high-speed cell', 'cells': {s: (v['E']['n'], v['T']['n'])
                                                                                       for s, v in bias.items()},
                'P3_applicable': True, 'P3_event': None}
    Eb = math.fsum(v['E']['mean'] for v in bias.values()) / npass
    Tb = math.fsum(v['T']['mean'] for v in bias.values()) / npass
    if Eb <= 0:
        r = F.quoted(482, 0)
    elif Tb <= 0:
        r = F.quoted(482, 1)
    else:
        r = F.quoted(480, 0) if Tb / Eb >= 0.5 else F.quoted(481, 0)
    return {'E_bar': Eb, 'T_bar': Tb, 'ratio': (Tb / Eb) if Eb > 0 and Tb > 0 else None, 'reading': r,
            'label': LIT_TWO_OF_THREE if npass == 2 else None, 'P3_applicable': True,
            'P3_event': bool(Eb > 0 and Tb > 0 and Tb / Eb >= 0.5)}


def search_reading(F, agg, passers):
    if len(passers) < 3:
        return {'reading': 'not applicable', 'reason': 'fewer than three usable seeds'}
    bands = {}
    for s in passers:
        sr = (agg[s].get('noise') or {}).get('search', {})
        for m in ('N1', 'N1b'):
            r = (sr.get('%s|0.1' % m) or {}).get('rho') or {}
            bands[(s, m)] = r.get('A98')
    missing = [('%d %s' % k) for k, b in bands.items() if b is None or not all(math.isfinite(x) for x in b)]
    if missing:
        return {'reading': 'numbers only', 'missing_bands': missing}
    hi = {m: all(bands[(s, m)][0] > 0.50 for s in passers) for m in ('N1', 'N1b')}
    sent = []
    if hi['N1'] or hi['N1b']:
        txt = F.quote(244)
        for m, word in (('N1', 'single-object'), ('N1b', 'all-object')):
            if hi[m]:
                sent.append(txt.replace('[single-object / all-object]', word))
        if hi['N1b'] and not hi['N1']:
            sent.append(F.quote(248))
        return {'reading': 'high', 'sentences': sent}
    if all(bands[k][1] <= 0.20 for k in bands):
        return {'reading': 'low', 'sentences': [F.quote(252)]}
    return {'reading': 'numbers only'}


def witnesses(F, tg, passers):
    out = []
    for s in sorted(passers):
        e = tg.get(str(s), {}).get('eps', {}).get('0.1', {})
        for nm, ln in (('S', 284), ('Sprime', 286)):
            b = (e.get(nm) or {}).get('A98')
            if b is not None and b[1] < 0:
                out.append({'seed': s, 'statistic': nm, 'sentence': F.quote(ln).replace('{B}', str(s))})
    return out


def retest_reading(F, cfg, results, passers):
    s1a = results.get('step1a', {})
    if len(passers) < 3:
        return {'reading': 'not applicable', 'reason': 'fewer than three usable seeds'}
    tg = s1a.get('targets', {})
    gate_v = bool(results.get('noise_gate_V_pass'))
    r01 = {s: (tg.get(str(s), {}).get('eps', {}).get('0.01', {}).get('R') or {}).get('point') for s in passers}
    r1 = {s: (tg.get(str(s), {}).get('eps', {}).get('0.1', {}).get('R') or {}).get('point') for s in passers}
    missing_r = ['%d|%s' % (s, e) for s in passers for e, r in (('0.01', r01[s]), ('0.1', r1[s])) if r is None]
    if (results.get('integrity') or {}).get('integrity_stop'):
        # spec 505 / X:54-56: suppress every retest sentence at both amplitudes, record each unissued witness,
        # investigate any simultaneously missing required R; cleared values are incomplete and not interpreted
        return {'reading': 'integrity stop', 'label': LIT_ITEM10_INCOMPLETE, 'sentences': [],
                'unissued_witnesses': witnesses(F, tg, passers), 'R_investigation': missing_r}
    if not gate_v or missing_r or any(r01[s] < r1[s] for s in passers):
        return {'reading': 'step 1 failed or required R missing: investigate', 'sentences': [],
                'R_investigation': missing_r, 'gate_V_pass': gate_v}
    sent = [w['sentence'] for w in witnesses(F, tg, passers)]
    if sent:
        return {'reading': 'branch 2', 'sentences': sent}
    six = [((tg.get(str(s), {}).get('eps', {}).get('0.1', {}).get(nm) or {}).get('A98')) for s in passers
           for nm in ('S', 'Sprime')]
    if any(b is None for b in six):
        return {'reading': 'numbers only', 'reason': 'required 0.1 m band missing'}
    if all(b[0] >= 0.80 for b in six):
        return {'reading': 'branch 3', 'sentences': [F.quote(290)]}
    if all(b[0] >= 0.50 for b in six):
        return {'reading': 'branch 4', 'sentences': [F.quote(294)]}
    if all(b[0] <= 0 <= b[1] <= 0.20 for b in six):
        return {'reading': 'branch 5', 'sentences': [F.quote(298)]}
    return {'reading': 'branch 6: numbers only'}


def forecasts(readings, results, pairs, passers, agg, delta_w):
    rows = []
    npass = len(passers)
    ep = readings.get('endpoints', {})

    def st_af(w):
        return (ep.get(w) or {}).get('AF_state')

    def binary(pid, event, prob, value):
        if npass < 2:
            rows.append(('P', pid, event, prob, 'not applicable', 'fewer than two passing seeds'))
        elif value is None:
            rows.append(('P', pid, event, prob, 'not applicable', 'required operand missing'))
        else:
            rows.append(('P', pid, event, prob, 'hit' if value else 'miss', ''))
    binary('P1', 'W1 state A (AF)', '0.50', None if st_af('W1') is None else st_af('W1') == '甲')
    binary('P2', 'W3 state A (AF)', '0.60', None if st_af('W3') is None else st_af('W3') == '甲')
    bd = readings.get('bias_direction', {})
    binary('P3', 'E_bar>0, T_bar>0, T_bar/E_bar>=0.5', '0.70', bd.get('P3_event') if 'P3_event' in bd else None)
    sd = (readings['12a'].get('swap|donor') or {}).get('pooled_mean_of_ratios')
    nd = (readings['12a'].get('native|donor') or {}).get('pooled_mean_of_ratios')
    binary('P4', 'swap donor ratio in [0.6,0.9]', '0.75', None if sd is None else 0.6 <= sd <= 0.9)
    binary('P5', 'native donor ratio in [0.6,0.9]', '0.75', None if nd is None else 0.6 <= nd <= 0.9)
    w1 = (ep.get('W1') or {}).get('point')
    w3 = (ep.get('W3') or {}).get('point')
    binary('P6', 'W1 point >= Delta_W', '0.65', None if (w1 is None or delta_w is None) else w1 >= delta_w)
    binary('P7', 'W3 point >= Delta_W', '0.80', None if (w3 is None or delta_w is None) else w3 >= delta_w)
    binary('P8', 'swap donor ratio in [0.6,0.9]', '0.70', None if sd is None else 0.6 <= sd <= 0.9)
    w2s = st_af('W2')
    cat = None if w2s is None else ('A' if w2s == '甲' else ('C or D' if w2s in ('丙', '丁') else 'other'))
    for pid, prob in (('P9', '0.25/0.30/0.45'), ('P10.1', '0.15/0.40/0.45'), ('P11.1', '0.18/0.50/0.32'),
                      ('P12.1', '0.12/0.55/0.33')):
        rows.append(('P', pid, 'W2 category A / C or D / other (AF)', prob,
                     'not applicable' if (cat is None or npass < 2) else 'not scored: categorical forecast',
                     '' if cat is None else 'observed category: %s' % cat))
    for pid, prob in (('P10.2', '0.40'), ('P11.2', '0.55'), ('P12.2', '0.40')):
        binary(pid, 'W4 state A (AF)', prob, None if st_af('W4') is None else st_af('W4') == '甲')
    for pid, prob in (('P10.3', '0.45'), ('P11.3', '0.72'), ('P12.3', '0.50')):
        binary(pid, 'W1 state A (AF)', prob, None if st_af('W1') is None else st_af('W1') == '甲')
    desc = readings.get('descriptive', {})
    for pid, nm, ev, prob in (('P13', 'N6-M1', 'contains zero', '0.70'), ('P14', 'M2-C-eval', 'upper < 0', '0.65')):
        r = desc.get(nm) or {}
        b95, b98 = r.get('A95'), (r.get('companion') or {}).get('A98')
        if npass < 2:
            rows.append(('P', pid, ev, prob, 'not applicable', 'fewer than two passing seeds'))
        elif b95 is None or b98 is None:
            rows.append(('P', pid, ev, prob, '不判分：带不可用', ''))
        else:
            f = (lambda b: b[0] <= 0 <= b[1]) if pid == 'P13' else (lambda b: b[1] < 0)
            e95, e98 = f(b95), f(b98)
            rows.append(('P', pid, ev, prob, ('hit' if e95 else 'miss') if e95 == e98 else '取决于水平，不判分', ''))
    p15 = (desc.get('N6-1se-N6') or {}).get('point')
    binary('P15', 'N6-1se - N6 point in [-1.0 Delta_W, +0.5 Delta_W]', '0.70',
           None if (p15 is None or delta_w is None) else -1.0 * delta_w <= p15 <= 0.5 * delta_w)
    rows.append(('P', "P1'", 'archival W1 vs C-train (98.33%)', '0.50', 'not scored: archival', ''))
    # ---------------------------------------------------------------- separate forecasts A1-C1 (Disposition 7)
    def disp7(fid, inst, lo, hi):
        if not inst:
            rows.append(('F', fid, '[%s, %s]' % (lo, hi), '', 'not applicable: no applicable instance', ''))
            return
        miss = [(k, v) for k, v in inst if v is not None and math.isfinite(v) and not ((lo is None or v >= lo) and
                                                                                        (hi is None or v <= hi))]
        undef = [k for k, v in inst if v is None or not math.isfinite(v)]
        if miss:
            rows.append(('F', fid, '[%s, %s]' % (lo, hi), '', 'miss', '; '.join('%s=%r' % m for m in miss)))
        elif undef:
            rows.append(('F', fid, '[%s, %s]' % (lo, hi), '', 'not applicable: undefined value', ', '.join(undef)))
        else:
            rows.append(('F', fid, '[%s, %s]' % (lo, hi), '', 'hit', ''))
    st = {s: agg[s]['items_1_8'] for s in passers}
    disp7('A1', [(str(s), (st[s].get('R2') or {}).get('mean')) for s in passers], 0.93, None)
    disp7('A2', [(str(s), (st[s].get('R2_above_09') or {}).get('mean')) for s in passers], 0.85, None)
    disp7('A3', [(str(s), (st[s].get('holdout_R2') or {}).get('mean')) for s in passers], 0.85, None)
    pp = [p for p in pairs if pairs[p]['interpretable']]
    v168 = {p: pairs[p]['cl168']['values'] for p in pp}
    v176 = {p: pairs[p]['cl176']['values'] for p in pp}
    disp7('B1', [('%d-%d' % p, v168[p].get('T1|rep')) for p in pp], 0.75, 0.90)
    disp7('B2', [('%d-%d' % p, v168[p].get('T2|mean')) for p in pp], 0.10, 0.35)
    disp7('B3', [('%d-%d %s' % (p[0], p[1], d), v168[p].get('T3|%s|ratio' % d)) for p in pp for d in ('st', 'ts')],
          0.40, 0.65)
    rep = {p: sum(1 for r in pairs[p]['cl168']['rows'] if r['L_w'] >= 1) for p in pp}
    disp7('B4', [('%d-%d' % p, (v168[p].get('T4|same') / rep[p]) if rep[p] else None) for p in pp], None, 0.15)
    disp7('B5', [('%d-%d %s' % (p[0], p[1], d), v168[p].get('T4|%s|gd_ratio' % d)) for p in pp for d in ('st', 'ts')],
          0.40, 0.65)
    disp7('B6', [('%d-%d %s' % (p[0], p[1], f), v176[p].get('T1|%s' % f)) for p in pp for f in ('r_out', 'r_in')],
          0.05, 0.35)
    disp7('C1', [('%d-%d' % p, (v168[p]['T1|rep'] - v168[p]['T2|mean']) if (v168[p].get('T1|rep') is not None and
                                                                              v168[p].get('T2|mean') is not None) else None)
                 for p in pp], 0.40, None)
    f_rows = [r for r in rows if r[0] == 'F']
    h = sum(1 for r in f_rows if r[4] == 'hit')
    m = sum(1 for r in f_rows if r[4] == 'miss')
    inst = {r[1]: r for r in f_rows}
    dirs = {'B3': 2 * len(pp), 'B5': 2 * len(pp), 'B6': 2 * len(pp)}
    rows.append(('F', 'count', '10 forecasts', '', '%d hit, %d missed, %d not scorable' % (h, m, 10 - h - m),
                 'passing seeds %d; applicable pairs %d; applicable directions B3 %d, B5 %d, B6 %d; scored forecasts %s'
                 % (npass, len(pp), dirs['B3'], dirs['B5'], dirs['B6'], ', '.join(sorted(inst)))))
    binary_items = [r for r in rows if r[0] == 'P' and r[1] in ('P1', 'P2', 'P3', 'P4', 'P5', 'P6', 'P7', 'P8', 'P10.2',
                                                                  'P10.3', 'P11.2', 'P11.3', 'P12.2', 'P12.3', 'P13',
                                                                  'P14', 'P15')]
    counts = {}
    for r in binary_items:
        counts[r[4]] = counts.get(r[4], 0) + 1
    rows.append(('P', 'count', '17 binary items', '', '; '.join('%s: %d' % kv for kv in sorted(counts.items())),
                 'categorical items: P9, P10.1, P11.1, P12.1 listed separately'))
    return rows

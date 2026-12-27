"""Item 10 step 1a and the ordinary T/S (rows 149-156; A:213-234; X A6-A7; spec 59, 61-62, 85, 121, 505).

Supplement 02 findings 13-14. Only passing seeds act as sources or targets of T/T'/S/S' (failed seeds are archived after
scoring); each surviving incoming direction is retained, and a summary needs both passing incoming sources. Each
source's explicit original winner (WINNERS.jsonl, one record per expected final scene) is validated before counting:
exact roster, seed, ledger role, kind, genuine abstention (no positive swap on the source's original ledger) or the
source's own positive maximum under the CL168 tie rule, both IDs on the source and target ledgers, and the target
ledger / amplitude. D' = J_B(S0') - J_B(action), signed; an abstention contributes 0. Q'_A = M(D'_A) / M(H'_B);
T' = (Q'_A + Q'_C) / 2; S' = (R_B(eps) - T') / (1 - T'). Ordinary: Q_A = M(g(A->B on B original)) / M(H_B); T_B;
S_B = (R_B(0.1) - T_B) / (1 - T_B). Every quantity is recomputed on each of the 20,000 shared draws from keyed per-scene
numerators and denominators. The ordinary-path directed series (CL168 wrapper) and this path are compared on the shared
2,000-row prefix, value and defined state, and any disagreement stops.
"""
import math

import numpy as np

from . import draws as DR
from .common import EPSILONS, SEEDS, SUPPRESS_AT, Stop

INTEGRITY = ('missing_record', 'duplicate_record', 'unexpected_record', 'wrong_seed_or_ledger', 'bad_record',
             'false_abstention', 'not_original_winner', 'source_id_mismatch', 'unmatched_action', 'duplicate_action',
             'misbound')
ORIGINAL_IMPLICATED = ('wrong_seed_or_ledger', 'bad_record', 'false_abstention', 'not_original_winner',
                       'source_id_mismatch')
TOL_PREFIX = 1e-9


def original_winner(actions):
    """The source's positive legal swap maximum (CL168 tie rule: smallest outgoing slot, then incoming ID bytes) or None."""
    sw = [a for a in actions if a[0] == 2]
    if not sw:
        return None, 0
    best = max(a[6] for a in sw)
    if best <= 0:
        return None, 0
    tied = [a for a in sw if a[6] == best]
    return min(tied, key=lambda a: (a[1], a[3].encode('utf-8'))), len(tied)


def join_source(final, winners, A, src_ledger, target_ledger, target_label):
    """Returns (D' per scene (n,), counts, fail, implicated)."""
    if target_ledger['label'] != target_label:
        raise Stop('step1a_join', 'target ledger or amplitude differs from the requested join')
    cnt = {c: 0 for c in INTEGRITY}
    cnt['non_abstaining'] = 0
    by = {}
    for r in winners:
        sid = r.get('scenario_id')
        if sid in by:
            cnt['duplicate_record'] += 1
        by[sid] = r
    out = np.zeros(len(final))
    for k, w in enumerate(final):
        r = by.get(w)
        if r is None:
            cnt['missing_record'] += 1
            continue
        if r.get('seed') != A or r.get('ledger') != 'original':
            cnt['wrong_seed_or_ledger'] += 1
            continue
        win, ties = original_winner(src_ledger['actions'][w])
        if r.get('kind') == 'abstain':
            if any(f in r for f in ('a_type', 'o_slot', 'i_index', 'o_id', 'i_id')):
                cnt['bad_record'] += 1
            elif win is not None:
                cnt['false_abstention'] += 1
            continue
        if r.get('kind') != 'swap' or r.get('a_type') != 2 or not isinstance(r.get('o_slot'), int) or \
                not isinstance(r.get('i_index'), int) or not isinstance(r.get('o_id'), str) or \
                not isinstance(r.get('i_id'), str):
            cnt['bad_record'] += 1
            continue
        cnt['non_abstaining'] += 1
        if win is None or (win[1], win[4]) != (r['o_slot'], r['i_index']) or r.get('positive_ties') != ties:
            cnt['not_original_winner'] += 1
            continue
        if (win[2], win[3]) != (r['o_id'], r['i_id']):
            cnt['source_id_mismatch'] += 1
            continue
        hits = [a for a in target_ledger['actions'][w] if a[0] == 2 and a[1] == r['o_slot'] and a[4] == r['i_index']]
        if not hits:
            cnt['unmatched_action'] += 1
            continue
        if len(hits) > 1:
            cnt['duplicate_action'] += 1
            continue
        a = hits[0]
        if a[2] != r['o_id'] or a[3] != r['i_id']:
            cnt['misbound'] += 1
            continue
        out[k] = a[6]                                       # D_mm on the target ledger = J0' - J'(action)
    cnt['unexpected_record'] = len(set(by) - set(final))
    fail = any(cnt[c] for c in INTEGRITY)
    implicated = any(cnt[c] for c in ORIGINAL_IMPLICATED)
    return out, cnt, fail, implicated


def compare_prefix(ordinary, rd, sn, cn):
    """Ordinary-path ratio transfer/Hbar and numerator mean vs this path on draws 0-1999: defined state and value."""
    tr, hb = ordinary['transfer'], ordinary['Hbar']
    with np.errstate(divide='ignore', invalid='ignore'):
        o_ratio = np.where(np.isfinite(tr) & np.isfinite(hb) & (hb != 0), tr / hb, np.nan)
        a_num = np.where(cn[:2000] > 0, sn[:2000] / cn[:2000], np.nan)
    a_ratio = rd[:2000]
    same_state = bool(np.array_equal(np.isfinite(o_ratio), np.isfinite(a_ratio)) and
                      np.array_equal(np.isfinite(tr), np.isfinite(a_num)))
    fin = np.isfinite(o_ratio) & np.isfinite(a_ratio)
    finn = np.isfinite(tr) & np.isfinite(a_num)
    d1 = float(np.max(np.abs(o_ratio[fin] - a_ratio[fin]))) if fin.any() else 0.0
    d2 = float(np.max(np.abs(tr[finn] - a_num[finn]))) if finn.any() else 0.0
    rec = {'draws': 2000, 'defined_state_equal': same_state, 'max_abs_ratio_diff': d1, 'max_abs_numerator_diff': d2,
           'undefined_draws': int((~np.isfinite(a_ratio)).sum())}
    if not same_state or d1 > TOL_PREFIX or d2 > TOL_PREFIX:
        raise Stop('step1a_prefix', 'ordinary and addendum directed series disagree on the shared prefix')
    return rec


def step1a(final, passers, led, n2, pairs, D, R, n, winners):
    comp_rows = []
    res = {'targets': {}}
    integ = {'counts': {}, 'input_status': {}, 'integrity_stop': [], 'prefix_check': {}, 'original_implicated': False}
    Hdst = {s: np.array([float(led[s]['windows'][w]['H_w_mm']) for w in final]) for s in SEEDS}

    def series(num, den, key, target, source, eps):
        rd, (sn, cn, sd, cd) = DR.ratio_of_means_draws(D, num, den, R)
        pn, pd_ = math.fsum(num.tolist()) / n, math.fsum(den.tolist()) / n
        point = pn / pd_ if pd_ != 0 else None
        comp_rows.append((key, target, source, eps, 'point', math.fsum(num.tolist()), n, math.fsum(den.tolist()), n,
                          point, int(point is not None), '' if point is not None else 'zero denominator'))
        for b in range(R):
            ok = bool(np.isfinite(rd[b]))
            comp_rows.append((key, target, source, eps, b, sn[b], int(cn[b]), sd[b], int(cd[b]),
                              rd[b] if ok else None, int(ok), '' if ok else 'zero denominator'))
        return point, rd, sn, cn

    for B in SEEDS:
        others = [s for s in SEEDS if s != B]
        tb = {'ordinary': {}, 'eps': {}, 'archive_only': B not in passers}
        src = [A for A in others if A in passers] if B in passers else []
        for A in others:
            if A not in src:
                integ['input_status']['%d->%d' % (A, B)] = 'archived: source or target failed its usability gate'
        # ---------------- ordinary incoming Q_A (B's original ledger), T_B
        Qd, Qp = {}, {}
        for A in src:
            p = (min(A, B), max(A, B))
            d = 'st' if A == p[0] else 'ts'
            g = np.array([r['g_' + d] for r in pairs[p]['cl168']['rows']])
            Qp[A], Qd[A], sn, cn = series(g, Hdst[B], 'Q', B, A, 'original')
            integ['prefix_check']['%d->%d' % (A, B)] = compare_prefix(pairs[p]['cl168']['series'][d], Qd[A], sn, cn)
            tb['ordinary']['Q_%d' % A] = {'point': Qp[A], 'A98': DR.strict_band(Qd[A], 'A98')[0]}
        if len(Qd) == 2:
            T = (Qd[src[0]] + Qd[src[1]]) / 2.0
            Tpt = None if None in (Qp[src[0]], Qp[src[1]]) else (Qp[src[0]] + Qp[src[1]]) / 2.0
            tb['ordinary']['T'] = {'point': Tpt, 'A98': DR.strict_band(T, 'A98')[0]}
        else:
            T, Tpt = None, None
            tb['ordinary']['T'] = {'point': None, 'A98': None, 'reason': 'two passing incoming sources required'}
        # ---------------- per epsilon: R_B, T'_B, S'_B; S_B at 0.1 m
        for ei, eps in enumerate(EPSILONS):
            x = n2[(B, ei)]
            entry = {}
            g = np.array([r['g_st'] for r in x['rows']])
            Hp = np.array([r['H_t'] for r in x['rows']])
            Ho = np.array([r['H_s'] for r in x['rows']])
            Rpt, Rd, _, _ = series(g, Hp, 'R', B, B, eps)
            entry['R'] = {'point': Rpt, 'A98': DR.strict_band(Rd, 'A98')[0]}
            entry['Hprime_over_H'] = (math.fsum(Hp.tolist()) / math.fsum(Ho.tolist())) if math.fsum(Ho.tolist()) else None
            Qpd, Qpp, stop = {}, {}, False
            for A in src:
                key = 'step1a|%d->%d|%g' % (A, B, eps)
                Dp, cnt, fail, impl = join_source(final, winners[A], A, led[A], x['ledger'], '%d/eps%d' % (B, ei))
                integ['counts'][key] = cnt
                integ['original_implicated'] |= impl
                if fail:
                    stop = True
                    continue
                Qpp[A], Qpd[A], _, _ = series(Dp, Hp, "Q'", B, A, eps)
                entry["Q'_%d" % A] = {'point': Qpp[A], 'A98': DR.strict_band(Qpd[A], 'A98')[0]}
            if stop:
                integ['integrity_stop'].append({'target': B, 'epsilon': eps})
                entry['Tprime'] = entry['Sprime'] = {'status': 'integrity stop'}
                for A in list(Qpd):                                 # no partial means or substitution
                    entry.pop("Q'_%d" % A, None)
            elif len(Qpd) == 2:
                Tp = (Qpd[src[0]] + Qpd[src[1]]) / 2.0
                Tpp = None if None in Qpp.values() else (Qpp[src[0]] + Qpp[src[1]]) / 2.0
                with np.errstate(divide='ignore', invalid='ignore'):
                    Sp = np.where((Tp != 1) & np.isfinite(Tp) & np.isfinite(Rd), (Rd - Tp) / (1 - Tp), np.nan)
                Spp = None if (Tpp is None or Rpt is None or Tpp == 1) else (Rpt - Tpp) / (1 - Tpp)
                entry['Tprime'] = {'point': Tpp, 'A98': DR.strict_band(Tp, 'A98')[0]}
                entry['Sprime'] = {'point': Spp, 'A98': DR.strict_band(Sp, 'A98')[0]}
            else:
                entry['Tprime'] = entry['Sprime'] = {'point': None, 'A98': None,
                                                     'reason': 'two passing incoming sources required'}
            if eps == 0.1 and T is not None:
                with np.errstate(divide='ignore', invalid='ignore'):
                    S = np.where((T != 1) & np.isfinite(T) & np.isfinite(Rd), (Rd - T) / (1 - T), np.nan)
                Spt = None if (Tpt is None or Rpt is None or Tpt == 1) else (Rpt - Tpt) / (1 - Tpt)
                entry['S'] = {'point': Spt, 'A98': DR.strict_band(S, 'A98')[0]}
            elif eps == 0.1:
                entry['S'] = {'point': None, 'A98': None, 'reason': 'two passing incoming sources required'}
            tb['eps'][str(eps)] = entry
        res['targets'][str(B)] = tb
    if n <= SUPPRESS_AT:                       # every step-1a ratio is supported by all n final scenes (spec 439)
        res = {'targets': {str(B): {'suppressed_small_cell': True, 'units': n, 'archive_only': B not in passers}
                           for B in SEEDS}}
        comp_rows = [('all', '', '', '', 'point', None, n, None, n, None, 0, 'suppressed_small_cell')]
        integ['prefix_check'] = {k: {'draws': v['draws'], 'defined_state_equal': v['defined_state_equal']}
                                 for k, v in integ['prefix_check'].items()}
    return res, comp_rows, integ

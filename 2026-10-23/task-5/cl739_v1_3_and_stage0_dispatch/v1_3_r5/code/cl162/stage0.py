"""CL739 v1.3: stage 0 of the planted-signal control (label-free; addendum 05 s3 "stage 0", family 2 per addendum 06
draft v0.2 s1-s2, counting and rule per DERIVATION_FAMILY2_FEASIBILITY_v1_2 s2 and s4).  Reads no gain.

Quantities (addendum 05 s3): A(f), A(f_g), A(a_8 f_n), A(f_del), every a_k; gate-open windows and ties at the
quantile; the alpha-weighted sign balance of the negative control; the size of the historical uncentered formulas
(with their constants); the substitute-retention counts of family 2 next to family 1 (derivation v1.2 s2 items 1-5):
N_r, per-draw and summed S_1,r and S_2,r, R, kappa_r, the integer rule of s4 for G_direct and P_del, the joint
(slot, candidate) retention of both families, recordings and per-recording pair counts, and the retention of the
superseded addendum 05 construction (k1, k2 ranks) on the same pairs.

Retention on an object table with source 'cache' (the real object IDs) is refused unless --retention-gate names a
file whose SHA-256 equals --retention-gate-sha (the PUSH63_DONE.md copy; dispatch CL739 s3 item 5).
"""
import argparse
import hashlib
import json
import math
import os
import sys

import numpy as np

from . import core as C
from . import planted as P

B_MAX = 19


def sha256_file(path):
    return C.sha256_file(path)


def adjacent_pairs(dev, objects):
    """Derivation v1.2 s2 item 1: per recording, all evaluation windows sorted by start time; consecutive pairs.
    Returns (pairs [(eval index e, e')], stop_reason or None)."""
    pairs = []
    for r, members in enumerate(dev.rec_members):
        st = []
        for e in members:
            t = objects.windows[dev.window_id[e]].get('start_time')
            if not isinstance(t, int):
                return [], 'window %s has no start time' % dev.window_id[e]
            st.append((t, e))
        ts = [t for t, _ in st]
        if len(set(ts)) != len(ts):
            return [], 'recording %s has two windows with the same start time' % dev.rec_names[r]
        st.sort()
        pairs += [(st[k][1], st[k + 1][1]) for k in range(len(st) - 1)]
    return pairs, None


def old05_substitutes(dev, objects, draw):
    """Superseded addendum 05 construction (descriptive only): per (draw, recording) keys (k1, k2) for the union of
    the recording's objects; in each window and role the object ranked r by k1 takes the gains of the object ranked r
    by k2.  Returns {role: [list of substitute IDs per replaceable window]}."""
    keys = {}
    for r in range(len(dev.rec_names)):
        objs = sorted(set(objects.objects[(r, P.ROLE_SLOT)]) | set(objects.objects[(r, P.ROLE_CAND)]),
                      key=lambda t: t.encode('utf-8'))
        rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([P.SEED_BASE, P.STREAM_OLD05, int(draw), r])))
        kv = rng.random((len(objs), 2))
        keys[r] = {o: (float(kv[j, 0]), float(kv[j, 1])) for j, o in enumerate(objs)}
    out = {P.ROLE_SLOT: [], P.ROLE_CAND: []}
    for w in range(dev.n_repl):
        kk = keys[int(objects.rec_of_w[w])]
        for role in (P.ROLE_SLOT, P.ROLE_CAND):
            ids = objects.ids(w, role)
            by1 = sorted(ids, key=lambda o: kk[o][0])
            by2 = sorted(ids, key=lambda o: kk[o][1])
            m = {by1[q]: by2[q] for q in range(len(ids))}
            out[role].append([m[o] for o in ids])
    return out


def substitute_ids(dev, objects, family, draw):
    """{role: per replaceable window, the substitute object ID of each of the window's objects (in ID-list order)}."""
    if family == 'old05':
        return old05_substitutes(dev, objects, draw)
    perms = P.Permutations(dev, family, draw, objects if family == 2 else None)
    out = {P.ROLE_SLOT: [], P.ROLE_CAND: []}
    for w in range(dev.n_repl):
        s, c = objects.ids(w, P.ROLE_SLOT), objects.ids(w, P.ROLE_CAND)
        out[P.ROLE_SLOT].append([s[int(j)] for j in perms.pi[w]])
        out[P.ROLE_CAND].append([c[int(j)] for j in perms.rho[w]])
    return out


Z_LIMIT = 4.0       # supplement 01 s2: |actual - expected| above 4 sampling SE is reported as inconsistent


def role_set(dev, objects, e, role):
    """Derivation v1.2 s2 item 2: the role's objects of evaluation window e in its derived table (empty when the
    window is not replaceable: it has no derived table)."""
    return set(objects.ids(int(dev.widx[e]), role)) if dev.repl[e] else set()


def overlap(dev, objects, pairs):
    """CL739 r2 supplement 01 s1: per adjacent pair and role |W1|, |W2|, |W1 & W2|, |W1 | W2| and IoU."""
    rows = []
    for e, e2 in pairs:
        r = {'window_1': dev.window_id[e], 'window_2': dev.window_id[e2], 'recording_id': dev.rec_names[dev.rec[e]]}
        for role in (P.ROLE_SLOT, P.ROLE_CAND):
            a, b = role_set(dev, objects, e, role), role_set(dev, objects, e2, role)
            i, u = len(a & b), len(a | b)
            nm = P.ROLES[role]
            r.update({'%s_W1' % nm: len(a), '%s_W2' % nm: len(b), '%s_inter' % nm: i, '%s_union' % nm: u,
                      '%s_iou' % nm: (i / u) if u else None})
        rows.append(r)
    summ = {}
    for nm in P.ROLES:
        iou = np.array([r['%s_iou' % nm] for r in rows if r['%s_iou' % nm] is not None], dtype=np.float64)
        w = np.array([r['%s_inter' % nm] for r in rows if r['%s_iou' % nm] is not None], dtype=np.float64)
        q = (lambda p: float(np.quantile(iou, p, method='linear'))) if len(iou) else (lambda p: math.nan)
        summ[nm] = {'pairs_all': len(rows), 'pairs_with_nonempty_union': int(len(iou)),
                    'pairs_with_nonempty_intersection': int(np.sum(w > 0)),
                    'iou': {'min': q(0.0), 'q25': q(0.25), 'median': q(0.5), 'q75': q(0.75), 'max': q(1.0),
                            'mean': float(iou.mean()) if len(iou) else math.nan,
                            'mean_weighted_by_intersection': (math.fsum((w * iou).tolist()) / math.fsum(w.tolist()))
                            if w.sum() > 0 else math.nan},
                    'sum_intersection': int(w.sum()),
                    'sum_intersection_times_iou': math.fsum((w * iou).tolist())}
        for k in ('W1', 'W2', 'inter', 'union'):
            v = np.array([r['%s_%s' % (nm, k)] for r in rows], dtype=np.float64)
            summ[nm][k] = {'min': float(v.min()), 'q25': float(np.quantile(v, 0.25)), 'median': float(np.median(v)),
                           'q75': float(np.quantile(v, 0.75)), 'max': float(v.max()), 'mean': float(v.mean())} \
                if len(v) else {}
    summ['definition'] = ('all adjacent pairs of derivation v1.2 s2 item 1; W = the role\'s objects in the window\'s '
                          'derived table (s2 item 2; empty for a window without a derived table); IoU undefined when '
                          'the union is empty; quantiles: numpy linear (Hyndman-Fan type 7)')
    return rows, summ


def expected_check(S_per_draw, sum_iw, draws):
    """Supplement 01 s2: E[S_2,r] = draws x sum over pairs of |W1 & W2| x IoU.  Sampling SE of the summed count from
    the spread of the independent per-draw totals: sd(per-draw S, ddof 1) x sqrt(draws)."""
    S = float(sum(S_per_draw))
    E = draws * sum_iw
    if len(S_per_draw) >= 2:
        m = S / len(S_per_draw)
        sd = math.sqrt(math.fsum((x - m) ** 2 for x in S_per_draw) / (len(S_per_draw) - 1))
    else:
        sd = math.nan
    se = sd * math.sqrt(len(S_per_draw)) if math.isfinite(sd) else math.nan
    z = (S - E) / se if se and math.isfinite(se) and se > 0 else (0.0 if S == E else math.inf)
    return {'actual': S, 'expected': E, 'difference': S - E, 'se_of_sum': se, 'z': z,
            'consistent': bool(abs(z) <= Z_LIMIT), 'z_limit': Z_LIMIT,
            'se_method': 'sd of the per-draw totals (ddof 1) x sqrt(number of draws); draws are independent streams'}


def retention(dev, objects, draws):
    pairs, stop = adjacent_pairs(dev, objects)
    res = {'stop_reason': stop, 'n_adjacent_pairs_all': len(pairs)}
    if stop:
        return res, []
    ov_rows, ov_sum = overlap(dev, objects, pairs)
    res['overlap'] = ov_sum
    # pairs where both windows have a derived table (replaceable): common objects per role
    work = []
    per_rec = {r: [0, 0] for r in range(len(dev.rec_names))}
    for e, e2 in pairs:
        if not (dev.repl[e] and dev.repl[e2]):
            continue
        w, w2 = int(dev.widx[e]), int(dev.widx[e2])
        com = []
        for role in (P.ROLE_SLOT, P.ROLE_CAND):
            a, b = objects.ids(w, role), objects.ids(w2, role)
            pa, pb = {x: j for j, x in enumerate(a)}, {x: j for j, x in enumerate(b)}
            com.append([(pa[x], pb[x]) for x in sorted(set(a) & set(b), key=lambda t: t.encode('utf-8'))])
        r = int(dev.rec[e])
        per_rec[r][0] += len(com[0])
        per_rec[r][1] += len(com[1])
        work.append((w, w2, com))
    N = [sum(len(c[2][role]) for c in work) for role in (P.ROLE_SLOT, P.ROLE_CAND)]
    N_joint = sum(len(c[2][0]) * len(c[2][1]) for c in work)
    fams = (1, 2, 'old05')
    S = {f: {role: [] for role in (0, 1)} for f in fams}
    SJ = {f: [] for f in fams}
    for j in range(1, draws + 1):
        for f in fams:
            sub = substitute_ids(dev, objects, f, j)
            tot = [0, 0]
            joint = 0
            for w, w2, com in work:
                kept = []
                for role in (P.ROLE_SLOT, P.ROLE_CAND):
                    k = sum(1 for p1, p2 in com[role] if sub[role][w][p1] == sub[role][w2][p2])
                    tot[role] += k
                    kept.append(k)
                joint += kept[0] * kept[1]
            for role in (0, 1):
                S[f][role].append(tot[role])
            SJ[f].append(joint)
    res.update(N_r={'slot': N[0], 'cand': N[1]}, N_joint_per_draw=N_joint, draws=draws,
               n_pairs_with_derived_tables=len(work))
    fam_out = {}
    for f in fams:
        key = 'family%s' % f if f != 'old05' else 'old05_superseded'
        fam_out[key] = {}
        for role in (0, 1):
            tot = int(sum(S[f][role]))
            fam_out[key][P.ROLES[role]] = {'S_per_draw': [int(x) for x in S[f][role]], 'S_sum': tot,
                                           'R': tot / (draws * N[role]) if N[role] else math.nan,
                                           'R_per_draw': [x / N[role] if N[role] else math.nan for x in S[f][role]]}
        fam_out[key]['joint'] = {'kept_per_draw': [int(x) for x in SJ[f]], 'kept_sum': int(sum(SJ[f])),
                                 'ratio': sum(SJ[f]) / (draws * N_joint) if N_joint else math.nan}
    res['families'] = fam_out
    # derivation v1.2 s4: kappa and the integer rule per role, then per policy
    rule = {}
    for role in (0, 1):
        nm = P.ROLES[role]
        n = N[role]
        s1, s2 = fam_out['family1'][nm]['S_sum'], fam_out['family2'][nm]['S_sum']
        den = draws * n - s1
        lhs, rhs = 2 * (s2 - s1), den
        passed = n > 0 and den != 0 and lhs > rhs
        rule[nm] = {'N_r': n, 'S_1': s1, 'S_2': s2, 'lhs_2(S2-S1)': lhs, 'rhs_19N-S1': rhs,
                    'kappa': ((s2 - s1) / den) if den else None, 'kappa_defined': den != 0, 'passes': bool(passed)}
    res['rule'] = rule
    res['conclusion'] = {'P_del': '可行' if rule['slot']['passes'] else '不可行',
                         'G_direct': '可行' if (rule['slot']['passes'] and rule['cand']['passes']) else '不可行',
                         'basis': 'derivation v1.2 s4: role passes iff N_r > 0 and 2(S_2,r - S_1,r) > 19 N_r - S_1,r '
                                  '(draws = %d); P_del uses the slot role, G_direct both' % draws}
    counts = [per_rec[r] for r in range(len(dev.rec_names))]
    res['per_recording'] = {'n_recordings': len(counts)}
    for role in (0, 1):
        v = sorted(c[role] for c in counts)
        res['per_recording'][P.ROLES[role]] = {'min': v[0], 'median': float(np.median(v)), 'max': v[-1]}
    # supplement 01 s2: family-2 retention against the overlap (exact expectation); the superseded construction and
    # family 1 are run through the same check (old05 must come out inconsistent; family 1 is shown for reference)
    chk = {}
    for nm in P.ROLES:
        if ov_sum[nm]['sum_intersection'] != N[P.ROLES.index(nm)]:
            raise RuntimeError('overlap intersection sum %d differs from N_r %d' % (ov_sum[nm]['sum_intersection'],
                                                                                 N[P.ROLES.index(nm)]))
        sw = ov_sum[nm]['sum_intersection_times_iou']
        chk[nm] = {key: expected_check(fam_out[key][nm]['S_per_draw'], sw, draws)
                   for key in ('family2', 'old05_superseded', 'family1')}
    res['family2_expected_check'] = chk
    return res, ov_rows


def sign_balance(dev, surf):
    e = dev.repl_eval
    al = dev.alpha[e]
    return {'sum_alpha_sigma_replaceable': math.fsum((al * surf.sigma).tolist()),
            'sum_alpha_replaceable': math.fsum(al.tolist()),
            'normalized': math.fsum((al * surf.sigma).tolist()) / math.fsum(al.tolist()),
            'n_plus': int(np.sum(surf.sigma > 0)), 'n_minus': int(np.sum(surf.sigma < 0)),
            'definition': 'alpha_w = three-level weight of the evaluation window (cl162.core.Dev.alpha, sums to 1 over '
                          'all 2,915 evaluation windows); sigma_w on replaceable windows only'}


def run(a):
    os.makedirs(a.out, exist_ok=False)
    dev = C.Dev(a.features, load_x=False)
    surf = P.Surfaces(dev)
    objects = P.ObjectTable(a.object_ids, dev)
    out = {'format': 'cl739-stage0-v1', 'features_manifest_sha256': sha256_file(os.path.join(a.features, 'MANIFEST.json')),
           'object_ids_sha256': objects.sha256, 'object_ids_source': objects.source,
           'start_time': {'field': objects.meta.get('start_time_field'), 'file': objects.meta.get('start_time_file')},
           'addendum05_sha256': P.ADDENDUM05_SHA256, 'addendum06_draft_sha256': P.ADDENDUM06_DRAFT_SHA256,
           'addendum06_frozen_sha256': P.ADDENDUM06_FROZEN_SHA256,
           'derivation_sha256': P.DERIVATION_V1_2_SHA256, 'seed_rule': P.seed_rule()}
    amp = surf.amplitude_record()
    out['amplitude'] = amp
    out['ladders_not_run'] = [f for f in ('main', 'sparse', 'del') if not amp['valid'][f]]
    out['sign_balance'] = sign_balance(dev, surf)
    if objects.source == 'cache':
        if not (a.retention_gate and a.retention_gate_sha and os.path.isfile(a.retention_gate)
                and sha256_file(a.retention_gate) == a.retention_gate_sha):
            raise SystemExit('REFUSED: retention on the real object IDs needs --retention-gate (PUSH63_DONE.md copy) '
                             'with a matching --retention-gate-sha')
        out['retention_gate_sha256'] = a.retention_gate_sha
    out['retention'], ov_rows = retention(dev, objects, a.draws)
    if ov_rows:
        import csv
        cols = list(ov_rows[0].keys())
        with open(os.path.join(a.out, 'overlap_pairs.csv'), 'w', newline='', encoding='utf-8') as f:
            wr = csv.DictWriter(f, fieldnames=cols, lineterminator='\n')
            wr.writeheader()
            for r in ov_rows:
                wr.writerow({k: ('' if r[k] is None else (repr(r[k]) if isinstance(r[k], float) else r[k])) for k in cols})
    if out['retention'].get('stop_reason'):
        out['retention']['conclusion'] = {'P_del': '不可行', 'G_direct': '不可行',
                                          'basis': 'stage 0 stopped (derivation v1.2 s4): %s' % out['retention']['stop_reason']}
    perm1 = [P.Permutations(dev, 1, j).digest() for j in range(0, a.draws + 1)]
    perm2 = [P.Permutations(dev, 2, j, objects).digest() for j in range(0, a.draws + 1)]
    out['permutation_digests'] = {'family1': perm1, 'family2_on_this_object_table': perm2}
    data = json.dumps(C_strip(out), indent=1, sort_keys=True, ensure_ascii=False, allow_nan=False).encode('utf-8')
    with open(os.path.join(a.out, 'stage0.json'), 'wb') as f:
        f.write(data + b'\n')
    return 0 if not out['retention'].get('stop_reason') else 5


def C_strip(obj):
    from .report import strip_private
    return strip_private(obj)


def main(argv=None):
    ap = argparse.ArgumentParser(description='CL739 stage 0 (label-free)')
    ap.add_argument('--features', required=True)
    ap.add_argument('--object-ids', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--draws', type=int, default=B_MAX)
    ap.add_argument('--retention-gate', default=None)
    ap.add_argument('--retention-gate-sha', default=None)
    return run(ap.parse_args(argv))


if __name__ == '__main__':
    sys.exit(main())

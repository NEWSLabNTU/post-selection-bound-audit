"""CL966 self-test of script 2 (d2_f1), label-free.  Uses only the vehicle-day names and strata of a day table (the
segment-A rehearsal table, built from synthetic labels) and replaces every value with generated numbers.
Prints one line per check: OK/FAIL, name, observed, expected.  Writes the lines to --out.

P2 replicate mean: production replicate_means vs a slow per-replicate loop on the same indices; must-fail mutants:
   fixed denominator N, and cluster means averaged with equal cluster weight.
P3 streams: fresh PCG64(20261021) per scheme reproduces the recorded index SHA; B = 10,000; the four thetas share one
   index matrix; must-fail mutant: each theta drawn from the continuing generator.
P4 NA: a non-finite day value in theta3 makes theta3 NA in every scheme with a reason, keeps 10,000 replicates for the
   others and leaves their SEs unchanged; G < 2 gives NA; must-fail mutant: drop the non-finite day and compute an SE.
P5 disclosure: every 2A and DE_veh record of every scope carries the fixed Boston text; the unknown-city group is
   listed with its count from f1_cluster_structure.json; must-fail mutant: one record without the text.
P9 resampling: R tables of i.i.d. N(0,1) day values (null) and R tables with a shared vehicle effect u_v ~ N(0, 4)
   plus N(0,1) day noise (planted), production run_scheme with B = 10,000.  Pooled DE = sum SE_scheme^2 / sum SE_day^2.
   Null expectation (first order, i.i.d. days, multinomial cluster counts): c = (N - sum n_c^2 / N) / (N - 1).
   Null interval c * exp(+-delta), delta = 3.29 * sqrt(v_data + v_mc),
     v_data = (2 sum n_c^2 / N^2 + 2 / N) / R   (relative variance of the two variance estimates, pooled, correlation
                                                   ignored = wider),
     v_mc   = 2 * 2 / (B - 1) / R             (Monte Carlo relative variance of two variances from B replicates).
   Pass: null DE_veh and DE_date inside their intervals; planted DE_veh > max(c_A * exp(delta_A), exp(delta_A)).
   Must-fail mutant: the vehicle scheme resamples vehicle-days -> planted DE_veh = 1 exactly, not above the bound.
usage: python d2_selftest_f1.py --day-table T --facts J --out OUT.txt [--R 200]
"""
import argparse
import copy
import math
import os
import sys

import numpy as np

import d2_f1 as F

lines = []


def chk(name, ok, observed, expected):
    lines.append('%s %s | observed: %s | expected: %s' % ('OK  ' if ok else 'FAIL', name, observed, expected))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--day-table', required=True)
    ap.add_argument('--facts', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--R', type=int, default=200)
    a = ap.parse_args(argv)
    if os.path.exists(a.out):
        print('refused: output exists', file=sys.stderr)
        return 2
    import json
    facts = json.load(open(a.facts, encoding='utf-8'))
    tab = F.read_day_table(a.day_table)
    vds = sorted(tab[F.SYSTEMS[0]], key=F.ukey)
    city = {vd: tab[F.SYSTEMS[0]][vd][0] for vd in vds}
    N = len(vds)
    gen = np.random.Generator(np.random.PCG64(966001))
    X = gen.normal(0.0, 1.0, size=(N, 4))
    B = F.B_DEFAULT

    # ---------------- P2
    _, mem = F.clusters(vds, '2A')
    G = len(mem)
    idx, _ = F.draw(G, 20, F.SEED)
    prod = F.replicate_means(X, mem, idx)
    slow = np.array([[math.fsum([X[j, k] for c in row for j in mem[c]]) / sum(len(mem[c]) for c in row)
                      for k in range(4)] for row in idx])
    d = float(np.max(np.abs(prod - slow)))
    chk('P2 production replicate mean == slow loop (20 replicates, 2A, 4 thetas)', d <= 1e-12, d, '<= 1e-12')
    fixedN = np.array([[math.fsum([X[j, k] for c in row for j in mem[c]]) / N for k in range(4)] for row in idx])
    dm = float(np.max(np.abs(fixedN - slow)))
    chk('P2 mutant fixed denominator N is detected', dm > 1e-9, dm, '> 1e-9 (check fails on the mutant)')
    cm = np.array([[np.mean([np.mean(X[mem[c], k]) for c in row]) for k in range(4)] for row in idx])
    dc = float(np.max(np.abs(cm - slow)))
    chk('P2 mutant equal-weight cluster means is detected', dc > 1e-9, dc, '> 1e-9 (check fails on the mutant)')

    # ---------------- P3
    R0 = F.analyse_scope(X, vds, city, B, F.SEED)
    for sch in ('2A', '2B', 'day'):
        _, m = F.clusters(vds, sch)
        idx2, rec2 = F.draw(len(m), B, F.SEED)
        st = R0['streams'][sch]
        chk('P3 %s fresh PCG64(20261021) reproduces recorded index SHA' % sch, rec2['index_sha256'] == st['index_sha256'],
            st['index_sha256'][:16], rec2['index_sha256'][:16])
        chk('P3 %s B and generator' % sch, st['B'] == B and st['bit_generator'] == 'PCG64' and st['seed'] == F.SEED,
            (st['B'], st['bit_generator'], st['seed']), (B, 'PCG64', F.SEED))
        reps = F.replicate_means(X, m, idx2)
        se_shared = [float(np.std(reps[:, k], ddof=1)) for k in range(4)]
        se_prod = [R0['schemes'][sch][th]['se'] for th in F.THETAS]
        chk('P3 %s four thetas use the one shared index matrix' % sch, se_shared == se_prod, se_prod[1], se_shared[1])
    g = np.random.Generator(np.random.PCG64(F.SEED))
    _, m = F.clusters(vds, '2A')
    mut = []
    for k in range(4):                       # mutant: theta k uses the k-th block of the continuing stream
        ik = g.integers(0, len(m), size=(B, len(m)))
        mut.append(float(np.std(F.replicate_means(X, m, ik)[:, k], ddof=1)))
    chk('P3 mutant per-theta draws is detected (theta2 SE differs from the shared-index SE)',
        mut[1] != R0['schemes']['2A']['theta2']['se'], mut[1], '!= %r' % R0['schemes']['2A']['theta2']['se'])

    # ---------------- P4
    Xn = X.copy()
    Xn[3, 2] = float('nan')
    R1 = F.analyse_scope(Xn, vds, city, B, F.SEED)
    na3 = all(R1['schemes'][s]['theta3']['na'] and 'non-finite' in R1['schemes'][s]['theta3']['na'] for s in ('2A', '2B', 'day'))
    chk('P4 non-finite theta3 input -> theta3 NA with reason in all schemes', na3,
        [R1['schemes'][s]['theta3']['na'] for s in ('2A', '2B', 'day')], 'NA, reason contains non-finite')
    same = all(R1['schemes'][s][t]['se'] == R0['schemes'][s][t]['se'] for s in ('2A', '2B', 'day')
               for t in ('theta1', 'theta2', 'theta4'))
    chk('P4 other thetas unchanged by theta3 NA', same, 'equal' if same else 'differ', 'equal')
    reps_kept = all(R1['schemes'][s][t].get('replicates') == B for s in ('2A', '2B', 'day') for t in ('theta1', 'theta2', 'theta4'))
    chk('P4 replicate count kept at 10,000 (nothing dropped)', reps_kept, reps_kept, True)
    de3 = R1['DE']['theta3']['DE_veh']
    chk('P4 DE of the NA theta is NA with reason', de3['value'] is None and bool(de3['na']), de3['na'], 'NA with reason')
    keep = np.isfinite(Xn[:, 2])
    _, md = F.clusters([vd for vd, k in zip(vds, keep) if k], 'day')
    mut_se = float(np.std(F.replicate_means(Xn[keep], md, F.draw(len(md), B, F.SEED)[0])[:, 2], ddof=1))
    chk('P4 mutant drop-then-SE is detected (it yields a finite SE where NA is required)',
        math.isfinite(mut_se) and R1['schemes']['day']['theta3']['se'] is None, mut_se, 'finite on mutant, NA in production')
    one = ['d%02d_vehX' % j for j in range(N)]            # N distinct days, one vehicle
    if len(set(one)) == len(one):
        R2 = F.analyse_scope(X, one, {v: 'x' for v in one}, B, F.SEED)
        chk('P4 G < 2 -> 2A NA with reason, DE_veh NA', R2['schemes']['2A']['theta1']['na'] is not None and
            R2['DE']['theta1']['DE_veh']['value'] is None, R2['schemes']['2A']['theta1']['na'], 'NA (G = 1)')
    else:
        chk('P4 G < 2 case could not be built (two days share a date)', False, len(set(one)), len(one))

    # ---------------- P5
    ok5, n5 = True, 0
    for th in F.THETAS:
        for rec in (R0['schemes']['2A'][th], R0['DE'][th]['DE_veh']):
            n5 += 1
            ok5 = ok5 and rec.get('fixed_disclosure') == F.BOSTON_DISCLOSURE
    chk('P5 fixed Boston disclosure on every 2A and DE_veh record', ok5, '%d records' % n5, 'all carry the text')
    exp_unk = facts['group_vehicle_day_counts'].get(F.UNKNOWN_GROUP)
    chk('P5 unknown-city group listed with its count', R0['city_unknown']['n_vehicle_days'] == exp_unk,
        R0['city_unknown']['n_vehicle_days'], exp_unk)
    Rm = copy.deepcopy(R0)
    del Rm['DE']['theta2']['DE_veh']['fixed_disclosure']
    okm = all(r.get('fixed_disclosure') == F.BOSTON_DISCLOSURE for th in F.THETAS
              for r in (Rm['schemes']['2A'][th], Rm['DE'][th]['DE_veh']))
    chk('P5 mutant missing disclosure is detected', not okm, okm, False)

    # ---------------- P9
    R = a.R
    vehs = sorted({F.split_vd(vd)[1] for vd in vds}, key=F.ukey)
    vix = np.array([vehs.index(F.split_vd(vd)[1]) for vd in vds])
    gnull = np.random.Generator(np.random.PCG64(966009))
    acc = {'null': {'2A': 0.0, '2B': 0.0, 'day': 0.0}, 'planted': {'2A': 0.0, '2B': 0.0, 'day': 0.0},
           'mutant': {'2A': 0.0, 'day': 0.0}}
    mem = {s: F.clusters(vds, s)[1] for s in ('2A', '2B', 'day')}
    for r in range(R):
        Xnull = gnull.normal(0.0, 1.0, size=(N, 4))
        u = gnull.normal(0.0, 2.0, size=(len(vehs), 4))
        Xpl = u[vix] + gnull.normal(0.0, 1.0, size=(N, 4))
        for kind, XX in (('null', Xnull), ('planted', Xpl)):
            for s in ('2A', '2B', 'day'):
                res, _ = F.run_scheme(XX, mem[s], B, F.SEED)
                acc[kind][s] += res['theta1']['se'] ** 2
        res, _ = F.run_scheme(Xpl, mem['day'], B, F.SEED)        # mutant: "2A" resamples vehicle-days
        acc['mutant']['2A'] += res['theta1']['se'] ** 2
        acc['mutant']['day'] += res['theta1']['se'] ** 2
    v_mc = 2.0 * 2.0 / (B - 1) / R
    out9 = {}
    for s in ('2A', '2B'):
        n = np.array([len(m) for m in mem[s]], dtype=np.float64)
        c = (N - float(np.sum(n ** 2)) / N) / (N - 1)
        v_data = (2.0 * float(np.sum(n ** 2)) / N ** 2 + 2.0 / N) / R
        delta = 3.29 * math.sqrt(v_data + v_mc)
        de_null = acc['null'][s] / acc['null']['day']
        out9[s] = (c, delta)
        chk('P9 null pooled %s DE inside c*exp(+-delta)' % ('DE_veh' if s == '2A' else 'DE_date'),
            c * math.exp(-delta) <= de_null <= c * math.exp(delta), de_null,
            '[%r, %r] (c=%r, delta=%r, R=%d)' % (c * math.exp(-delta), c * math.exp(delta), c, delta, R))
    cA, dA = out9['2A']
    bound = max(cA * math.exp(dA), math.exp(dA))
    de_pl = acc['planted']['2A'] / acc['planted']['day']
    chk('P9 planted pooled DE_veh above the null bound', de_pl > bound, de_pl, '> %r' % bound)
    de_mut = acc['mutant']['2A'] / acc['mutant']['day']
    chk('P9 mutant (vehicle scheme resamples days) is detected: planted DE_veh not above the bound',
        not (de_mut > bound), de_mut, '<= %r on the mutant' % bound)
    de_pl_date = acc['planted']['2B'] / acc['planted']['day']
    lines.append('     info: planted pooled DE_date = %r (no criterion)' % de_pl_date)
    with open(a.out, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
    print('\n'.join(lines))
    nf = sum(1 for l in lines if l.startswith('FAIL'))
    print('FAIL count: %d' % nf)
    return 1 if nf else 0


if __name__ == '__main__':
    sys.exit(main())

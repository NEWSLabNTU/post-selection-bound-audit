"""CL715 supplement 01 self-tests (own tools; acceptance plan rows K1-K5). Synthetic data only; numpy only.
  K1 e: identical trajectories -> 0; a copy whose Top-1 trajectory is shifted by (3 mm, 4 mm) on all 30 frames -> e = 5 mm exactly;
     differing Top-1 indices -> e computed from each ledger's own selection (not NaN).
  K2 certificate: two swaps, e = 0.2 mm each, e(S0) = 0.1 mm: gain gap 0.5 mm (> 0.4) -> certified; 0.35 mm (< 0.4) -> not certified;
     best is abstain: all gains < -(e(S0) + e(b)) -> certified; one gain -0.05 mm with e(S0) + e(b) = 0.3 mm -> not certified.
  K3 reading: agg3 on a known hierarchy equals the hand value; widening by b computed from per-window bounds: small bounds keep a band
     [-1.0, 3.1] below Delta = 3.185 (unchanged); the same windows with one window's bound enlarged so that b > 0.085 -> changed.
  K4 pairs: fast count with threshold 2c equals the brute-force exact count when every e = c; known small example -> known count.
  K5 groups: 300 actions -> 256 in full batches, 44 in the partial last batch, 2 last rows of full batches; 256 actions -> all full.
usage: python -E -s -B cl715_k_selftest.py OUT.json   (on 241: python -B)
"""
import json
import os
import sys

import numpy as np

import cl715_cert as C
import cl715_lib as X


def main():
    out = sys.argv[1]
    if os.path.exists(out):
        print('STOP: output exists'); return 2
    rng = np.random.default_rng(7151)
    r = {}
    n, M = 5, 6
    ft = rng.normal(size=(n, M, 60, 5)).astype(np.float32) * 10
    ftop = np.array([0, 1, 2, 3, 4])
    nt = np.ascontiguousarray(ft[:, :, :30, :2]).copy()
    r['K1_identical_zero'] = bool(np.all(C.e_per_action(ft, ftop, nt, ftop) == 0))
    nt2 = nt.astype(np.float64).copy()
    nt2[2, ftop[2], :, 0] += 0.003
    nt2[2, ftop[2], :, 1] += 0.004
    e = C.e_per_action(ft.astype(np.float64), ftop, nt2, ftop)
    r['K1_shift_5mm'] = bool(abs(e[2] - 5.0) < 1e-9 and np.all(e[[0, 1, 3, 4]] == 0))
    ntop = ftop.copy(); ntop[1] = 5
    e = C.e_per_action(ft, ftop, nt, ntop)
    r['K1_top1_differs_computed'] = bool(np.isfinite(e[1]) and e[1] > 0)
    c = C.certificate([10.0, 9.5], [0.2, 0.2], 0, 0.1)
    r['K2_gap_above_certified'] = c['certified'] and c['kind'] == 'best_swap'
    c = C.certificate([10.0, 9.65], [0.2, 0.2], 0, 0.1)
    r['K2_gap_below_not_certified'] = (not c['certified']) and c['competitors'] == 1
    c = C.certificate([-1.0, -2.0], [0.2, 0.2], 0, 0.1)
    r['K2_abstain_certified'] = c['certified'] and c['kind'] == 'best_abstain'
    c = C.certificate([-0.05, -2.0], [0.2, 0.2], 0, 0.1)
    r['K2_abstain_not_certified'] = (not c['certified']) and c['competitors'] == 1
    vals = [1.0, 3.0, 5.0, 10.0, 2.0]
    recs = ['r1', 'r1', 'r2', 'r3', 'r3']
    days = ['d1', 'd1', 'd1', 'd2', 'd2']
    hand = (((1 + 3) / 2 + 5) / 2 + (10 + 2) / 2) / 2
    r['K3_agg3_hand'] = abs(C.agg3(vals, recs, days) - hand) < 1e-12
    delta = 3.185
    small = C.agg3([0.001] * 5, recs, days)
    ok_small = C.reading_check(0.5, -1.0, 3.1, small, delta)
    big_b = C.agg3([0.001, 0.001, 0.001, 0.4, 0.001], recs, days)
    ok_big = C.reading_check(0.5, -1.0, 3.1, big_b, delta)
    r['K3_small_unchanged'] = ok_small['band_reading_unchanged'] is True
    r['K3_enlarged_changed'] = big_b > 0.085 and ok_big['band_reading_unchanged'] is False
    D = rng.normal(size=60) * 3
    cst = 0.7
    fast = C.pairs_within(D, 2 * cst)
    brute = C.pairs_within_bruteforce(D, np.full(D.size, cst))
    r['K4_fast_equals_brute'] = fast == brute
    r['K4_known'] = C.pairs_within([0.0, 1.0, 1.5, 5.0], 1.0) == (2, 6)
    full, last = C.batch_groups(300)
    r['K5_300'] = int(full.sum()) == 256 and int((~full).sum()) == 44 and int(last.sum()) == 2 and bool(last[127] and last[255])
    full, last = C.batch_groups(256)
    r['K5_256_all_full'] = bool(full.all()) and int(last.sum()) == 2
    r = {k: bool(v) for k, v in r.items()}
    r['ALL_PASS'] = all(r.values())
    X.write_new(out, X.canonical(r) + '\n')
    print(json.dumps(r))
    return 0 if r['ALL_PASS'] else 1


if __name__ == '__main__':
    sys.exit(main())

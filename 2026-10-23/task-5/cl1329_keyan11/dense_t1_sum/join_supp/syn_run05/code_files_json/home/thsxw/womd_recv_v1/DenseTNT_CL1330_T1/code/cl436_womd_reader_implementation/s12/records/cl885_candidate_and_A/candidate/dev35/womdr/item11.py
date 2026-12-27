"""Item 11 conditional cross-seed stability (rows 159-162; A:305-310; W:103). Point-only, descriptive.

Inputs per passing pair on replaceable scenes (L >= 1): H_A, H_B, E_A = J0_A, E_B = J0_B, L (from the CL168 per-scene rows).
"""
from fractions import Fraction

import numpy as np

from .wrappers import avg_ranks, spearman168


def _rank_exact(gram):
    """Exact rank of a small integer matrix (Fraction Gaussian elimination)."""
    m = [[Fraction(int(v)) for v in row] for row in gram]
    rank, rows, cols = 0, len(m), len(m[0]) if m else 0
    for c in range(cols):
        piv = next((r for r in range(rank, rows) if m[r][c] != 0), None)
        if piv is None:
            continue
        m[rank], m[piv] = m[piv], m[rank]
        for r in range(rows):
            if r != rank and m[r][c] != 0:
                f = m[r][c] / m[rank][c]
                m[r] = [a - f * b for a, b in zip(m[r], m[rank])]
        rank += 1
    return rank


def in_covariate_span(y2, X2):
    """Exact test that the integer-scaled rank vector y2 lies in the column span of the integer matrix X2 (zero
    least-squares residual, including a constant y): rank([X y]) == rank(X), via the exact integer Gram matrices."""
    A = np.column_stack([X2, y2]).astype(object)
    G = A.T.dot(A)
    return _rank_exact(G) == _rank_exact(G[:-1, :-1])


def item11(rows):
    rep = [r for r in rows if r['L_w'] >= 1]
    out = {'support': len(rep)}
    if not rep:
        out.update(partial=None, stratified=None, cuts=None, reason='no eligible scenes')
        return out
    if len(rep) <= 4:                                          # small cell: count and suppression only (spec 439)
        out.update(suppressed_small_cell=True, units=len(rep))
        return out
    HA = np.array([r['H_s'] for r in rep])
    HB = np.array([r['H_t'] for r in rep])
    EA = np.array([r['J0_s'] for r in rep])
    EB = np.array([r['J0_t'] for r in rep])
    L = np.array([r['L_w'] for r in rep], dtype=np.float64)
    out['uncontrolled_spearman'] = spearman168(HA, HB)
    X = np.column_stack([np.ones(len(rep)), avg_ranks(EA), avg_ranks(EB), avg_ranks(L)])
    # average ranks are multiples of 1/2: the doubled ranks are exact integers (exact zero-residual test, A:307-309)
    X2 = np.rint(2 * X).astype(np.int64)
    exact = [in_covariate_span(np.rint(2 * avg_ranks(h)).astype(np.int64), X2) for h in (HA, HB)]
    res = []
    for h in (HA, HB):
        y = avg_ranks(h)
        coef, *_ = np.linalg.lstsq(X, y, rcond=None)
        res.append(y - X @ coef)
    if any(exact):
        out['partial'] = None
        out['partial_reason'] = 'ranked H exactly explained by the covariates (zero residual)'
    else:
        ra, rb = res[0] - res[0].mean(), res[1] - res[1].mean()
        out['partial'] = float(np.dot(ra, rb) / np.sqrt(np.dot(ra, ra) * np.dot(rb, rb)))
    e = (EA + EB) / 2.0
    ce = np.quantile(e, [0.2, 0.4, 0.6, 0.8])
    cl = np.quantile(L, [1 / 3, 2 / 3])
    be = np.searchsorted(ce, e, side='right')                  # bin = number of cuts <= value (equal -> upper bin)
    bl = np.searchsorted(cl, L, side='right')
    out['cuts'] = {'E_quintiles': ce.tolist(), 'L_tertiles': cl.tolist()}
    num, wsum = 0.0, 0
    under = {'cells': 0, 'windows': 0}
    const = {'cells': 0, 'windows': 0}
    for i in range(5):
        for j in range(3):
            m = (be == i) & (bl == j)
            k = int(m.sum())
            if k < 30:
                under['cells'] += 1
                under['windows'] += k
                continue
            rho = spearman168(HA[m], HB[m])
            if rho is None:
                const['cells'] += 1
                const['windows'] += k
                continue
            num += k * rho
            wsum += k
    out['stratified'] = (num / wsum) if wsum else None
    if not wsum:
        out['stratified_reason'] = 'no counted cell'
    out['undersized'] = under
    out['constant'] = const
    return out

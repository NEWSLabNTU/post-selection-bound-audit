"""Shared scene-index matrix M and the draw reducers (spec lines 69-73; X A2-A3; W:87-105).

M: one Generator(PCG64(20261115)); integers(0,n,(2000,n)) then integers(0,n,(18000,n)) on the advanced state; rows 0-1999
are the frozen matrix (B:78), verified elementwise against a fresh generator (prefix receipt).

Reducer families
  cl197_*   frozen items 1-8: per draw, mean over finite (defined) scenes with multiplicity; band = linear nanquantile
            over defined draws (statistics_core.bootstrap). Uses draws 0-1999 only.
  pair_*    ordinary item-7 banded rows: same finite-draw means on draws 0-1999, two fields P95 / P9875 (X A3).
  strict_*  addendum quantities (items 9-15): any undefined required draw makes the band NA; linear quantile over
            draws 0-19999 at the registered level.
"""
import math

import numpy as np

from .common import (LEVEL, MATRIX_SEED, PREFIX_ROWS, EXTRA_ROWS, TOTAL_ROWS, Stop, ids_digest, sha256_bytes)

CHUNK = 500
_COUNTS = {}    # CL1329 timing tree D: (n, r0, r1) -> (copy of the index rows, their multiplicities)


# ------------------------------------------------------------------------------------------------ matrix
def build_matrix(n):
    if n <= 0:
        raise Stop('empty_final_set', 'n=0')
    rng = np.random.Generator(np.random.PCG64(MATRIX_SEED))
    first = rng.integers(0, n, size=(PREFIX_ROWS, n))
    rest = rng.integers(0, n, size=(EXTRA_ROWS, n))
    M = np.concatenate((first, rest), axis=0).astype('<i8', copy=False)
    return np.ascontiguousarray(M)


def matrix_digest(M):
    return sha256_bytes(np.ascontiguousarray(M, dtype='<i8').tobytes())


def prefix_receipt(M, ids):
    """Independent fresh generator, frozen first call; elementwise comparison with M[0:2000] (X A2a)."""
    n = len(ids)
    ref = np.random.Generator(np.random.PCG64(MATRIX_SEED)).integers(0, n, size=(PREFIX_ROWS, n)).astype('<i8')
    pre = np.ascontiguousarray(M[:PREFIX_ROWS], dtype='<i8')
    ok = bool(ref.shape == pre.shape and np.array_equal(ref, pre))
    return {'pass': ok, 'n': n, 'rows': PREFIX_ROWS, 'ordered_ids_sha256': ids_digest(ids),
            'prefix_sha256': sha256_bytes(pre.tobytes()), 'reference_sha256': sha256_bytes(ref.tobytes()),
            'generator': 'numpy.random.Generator(PCG64(%d)).integers(0,n,size=(2000,n))' % MATRIX_SEED,
            'numpy': np.__version__}


def index_receipt(M, ids, fold_digest, mapping_digest):
    return {'n': len(ids), 'shape': list(M.shape), 'ordered_ids_sha256': ids_digest(ids),
            'matrix_sha256_int64_le_c': matrix_digest(M), 'fold_sha256': fold_digest, 'mapping_sha256': mapping_digest,
            'generator': 'numpy.random.Generator(PCG64(%d)); integers(0,n,(2000,n)); integers(0,n,(18000,n))' % MATRIX_SEED,
            'draw_ids': [0, TOTAL_ROWS - 1], 'numpy': np.__version__}


# ------------------------------------------------------------------------------------------------ weighted sums
class Draws:
    """Weighted sums over the shared rows. X: (n, K) float array, NaN = undefined (excluded from that draw's support)."""

    def __init__(self, M):
        self.M = np.asarray(M)
        self.R, self.n = self.M.shape

    def counts(self, r0, r1):
        n = self.n
        rows = self.M[r0:r1]
        hit = _COUNTS.get((n, r0, r1))
        if hit is not None and hit[0].shape == rows.shape and hit[0].dtype == rows.dtype and np.array_equal(hit[0], rows):
            return hit[1]
        off = (np.arange(len(rows), dtype=np.int64) * n)[:, None]
        C = np.bincount((rows + off).ravel(), minlength=len(rows) * n).reshape(len(rows), n).astype(np.float64)
        C.setflags(write=False)
        _COUNTS[n, r0, r1] = (np.array(rows, copy=True), C)
        return C

    def sums(self, X, rows=TOTAL_ROWS):
        """Returns (S, N): (rows, K) weighted sum of finite values and the multiplicity count of finite values."""
        X = np.asarray(X, dtype=np.float64)
        if X.ndim == 1:
            X = X[:, None]
        fin = np.isfinite(X)
        V = np.where(fin, X, 0.0)
        F = fin.astype(np.float64)
        S = np.empty((rows, X.shape[1]))
        N = np.empty((rows, X.shape[1]))
        for r0 in range(0, rows, CHUNK):
            r1 = min(rows, r0 + CHUNK)
            C = self.counts(r0, r1)
            S[r0:r1] = C @ V
            N[r0:r1] = C @ F
        return S, N


def point_sums(X):
    X = np.asarray(X, dtype=np.float64)
    if X.ndim == 1:
        X = X[:, None]
    fin = np.isfinite(X)
    return np.where(fin, X, 0.0).sum(axis=0), fin.sum(axis=0).astype(np.float64)


# ------------------------------------------------------------------------------------------------ bands
def nan_band(draws, level):
    """Missing-ignoring linear percentiles of the defined draws (CL197 statistics_core.bootstrap convention)."""
    d = np.asarray(draws, dtype=np.float64)
    if not np.isfinite(d).any():
        return None
    lo, hi = LEVEL[level]
    q = np.nanquantile(np.where(np.isfinite(d), d, np.nan), [lo, hi])
    return [float(q[0]), float(q[1])]


def strict_band(draws, level):
    """Addendum rule: any undefined required draw -> band NA (None, reason). Otherwise linear numpy.quantile."""
    d = np.asarray(draws, dtype=np.float64)
    bad = int((~np.isfinite(d)).sum())
    if bad:
        return None, bad
    lo, hi = LEVEL[level]
    q = np.quantile(d, [lo, hi])
    return [float(q[0]), float(q[1])], 0


def ordinary_band(draws, level):
    """numpy.quantile over all draws (H/E, Hcomb/E; Disposition 2): any nonfinite draw -> NA."""
    d = np.asarray(draws, dtype=np.float64)
    if not np.isfinite(d).all():
        return None
    lo, hi = LEVEL[level]
    q = np.quantile(d, [lo, hi])
    return [float(q[0]), float(q[1])]


def mean_draws(D, X, rows):
    """Per-draw means of a column vector X over its finite support (with multiplicity); NaN where the support is empty."""
    S, N = D.sums(X, rows)
    with np.errstate(divide='ignore', invalid='ignore'):
        return (S / N)[:, 0], S[:, 0], N[:, 0]


def point_mean(X):
    s, c = point_sums(X)
    return (float(s[0] / c[0]) if c[0] else None), float(s[0]), int(c[0])


def ratio_of_means_draws(D, Xnum, Xden, rows):
    """Ratio of draw means; each component on its own finite support; zero denominator or empty support -> NaN."""
    S, N = D.sums(np.column_stack([np.asarray(Xnum, float), np.asarray(Xden, float)]), rows)
    with np.errstate(divide='ignore', invalid='ignore'):
        mn, md = S[:, 0] / N[:, 0], S[:, 1] / N[:, 1]
        r = np.where((N[:, 0] > 0) & (N[:, 1] > 0) & (md != 0), mn / md, np.nan)
    return r, (S[:, 0], N[:, 0], S[:, 1], N[:, 1])


def safe_div(a, b):
    if a is None or b is None or not (math.isfinite(a) and math.isfinite(b)) or b == 0:
        return None
    return a / b

"""CL172 sampler (registration amendment v1.0 FROZEN 9bc95cf8..., B7 items 2 and 3; B8 E-rand substream).

Takes only (model name, window_id, K, L_w, design, m).  It never receives a gain, a loss or any label.

Substream (B7 item 2): the UTF-8 bytes of "20261113|<model>|<window_id>|<design>|<m>" -> SHA-256 -> first 8 bytes read as
a big-endian unsigned integer -> numpy.random.Generator(PCG64(that integer)).  <m> is the cell count actually used
after the cap.  Designs: 'cross', 'randconn' (E-add, B7 item 3), 'erand' (E-rand, B8; <m> = the budget value).

Numbering (B7 item 3): row r = 0..K-1 <-> o slot ascending (slot r+1); column c = 0..L_w-1 <-> the ledger's native
candidate order; row vertices 0..K-1, column vertices K..K+L_w-1; cell linear index = r*L_w + c.
"""
import hashlib
from collections import deque

import numpy as np

REG_SEED = 20261113
MODEL = 'autobot'
K_AUTOBOT = 14
N_ERAND_DRAWS = 1000


def substream(model, window_id, design, m):
    key = '%d|%s|%s|%s|%d' % (REG_SEED, model, window_id, design, int(m))
    seed = int.from_bytes(hashlib.sha256(key.encode('utf-8')).digest()[:8], 'big')
    return np.random.Generator(np.random.PCG64(seed)), key, seed


def ceil_pct(pct, M):
    """ceil(pct% * M) in exact integer arithmetic."""
    return (pct * M + 99) // 100


def budget_grid(M):
    """B8 / B7 item 3 grid {1, 5, 10, ceil(5% M), ceil(10% M), ceil(25% M)}: (labelled list, deduplicated ascending)."""
    labelled = [('1', 1), ('5', 5), ('10', 10), ('5%', ceil_pct(5, M)), ('10%', ceil_pct(10, M)), ('25%', ceil_pct(25, M))]
    return labelled, sorted({v for _, v in labelled})


def cross_design(window_id, K, L, model=MODEL):
    """One m = K + L - 1: r = rng.integers(K), then c = rng.integers(L); all cells of row r and column c."""
    m = K + L - 1
    rng, key, seed = substream(model, window_id, 'cross', m)
    r = int(rng.integers(K))
    c = int(rng.integers(L))
    cells = sorted({r * L + cc for cc in range(L)} | {rr * L + c for rr in range(K)})
    return {'design': 'cross', 'm': m, 'key': key, 'seed': seed, 'r': r, 'c': c, 'cells': cells}


def randconn_m_values(K, L):
    """Nominal {K + L - 1, 2(K + L)}, each capped at M_w = K L (order kept: first, second)."""
    M = K * L
    return [min(K + L - 1, M), min(2 * (K + L), M)]


def randconn_design(window_id, K, L, m, model=MODEL):
    """Random spanning tree by the queue rule of B7 item 3, then uniform fill to m cells (m already capped)."""
    M = K * L
    if not (K + L - 1 <= m <= M):
        raise ValueError('m=%d outside [K+L-1, K*L]' % m)
    rng, key, seed = substream(model, window_id, 'randconn', m)
    q = deque(int(v) for v in rng.permutation(K + L))
    in_tree = [q.popleft()]
    in_set = set(in_tree)
    tree = []
    while len(in_set) < K + L:
        v = q.popleft()
        v_is_row = v < K
        U = sorted(u for u in in_set if (u >= K) == v_is_row)          # tree vertices on the other side
        if U:
            u = U[int(rng.integers(len(U)))]
            row_v, col_v = (v, u) if v_is_row else (u, v)
            tree.append(row_v * L + (col_v - K))
            in_set.add(v)
        else:
            q.append(v)
    chosen = set(tree)
    R = [x for x in range(M) if x not in chosen]
    extra = rng.choice(len(R), size=m - (K + L - 1), replace=False)
    fill = [R[int(k)] for k in extra]
    cells = sorted(chosen | set(fill))
    return {'design': 'randconn', 'm': m, 'key': key, 'seed': seed, 'tree': tree, 'fill': fill, 'cells': cells}


def erand_draws(window_id, M, m, n=N_ERAND_DRAWS, model=MODEL):
    """E-rand (B8 (3)): n successive draws of m distinct cells out of M (rng.choice without replacement), from the
    'erand' substream of budget m (m capped at M).  Returns an (n, m) int array of linear cell indices."""
    m = min(int(m), M)
    rng, key, seed = substream(model, window_id, 'erand', m)
    out = np.empty((n, m), dtype=np.int64)
    for k in range(n):
        out[k] = rng.choice(M, size=m, replace=False)
    return out, key, seed


def erand_draws_perm(window_id, M, m, n=N_ERAND_DRAWS, model=MODEL):
    """Alternative reading of the per-draw primitive (census AMB-20, not the primary): each draw is the first m entries
    of rng.permutation(M), from the same 'erand' substream key.  Same shape and key as erand_draws."""
    m = min(int(m), M)
    rng, key, seed = substream(model, window_id, 'erand', m)
    out = np.empty((n, m), dtype=np.int64)
    for k in range(n):
        out[k] = rng.permutation(M)[:m]
    return out, key, seed


def golden_fixture():
    """Sampled cells for fixed synthetic inputs; recorded in SAMPLER_BINDING.md to confirm identical streams on the
    machine that runs both seeds."""
    h = hashlib.sha256()
    for wid in ('synthetic|golden-a|ego', 'synthetic|golden-b|ego'):
        for L in (1, 2, 3, 26, 27, 52, 53, 292):
            M = K_AUTOBOT * L
            h.update(repr(cross_design(wid, K_AUTOBOT, L)['cells']).encode())
            for m in randconn_m_values(K_AUTOBOT, L):
                h.update(repr(randconn_design(wid, K_AUTOBOT, L, m)['cells']).encode())
            for m in budget_grid(M)[1]:
                h.update(erand_draws(wid, M, m, n=20)[0].tobytes())
                h.update(erand_draws_perm(wid, M, m, n=20)[0].tobytes())
    return h.hexdigest()


def connected(cells, K, L):
    """True iff the bipartite row/column graph spanned by the cells is connected over all K + L vertices."""
    parent = list(range(K + L))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for x in cells:
        a, b = find(x // L), find(K + x % L)
        if a != b:
            parent[a] = b
    return len({find(v) for v in range(K + L)}) == 1

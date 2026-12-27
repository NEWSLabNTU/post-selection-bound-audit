"""CL1005 core: AutoBot multi-object replacement and multi-deletion on the dev set (design page
DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md, 20dcab0f...).  Pure functions: no file, truth, ledger or model access.

Notation as cl240_core / cl243_core: Y (n_act, 30, 2) Top-1 trajectories of the ledger actions of one window (float64),
s0 its S0 row, delta_a = Y[a] - Y[s0].  Swaps are in ledger order (o = 1..14 ascending, then i = 0..L-1 ascending), so
swap index q has o = q // L + 1 and i = q % L.

Additive output of a pick list [q1, ..., qt] (design 2): Y[q1] + sum_{s >= 2} delta_{qs}; with one pick it is the ledger
row itself (bit for bit), so k = 1 reproduces the single-action quantities exactly.
"""
import numpy as np

import cl240_core as C
import cl243_core as P

KS = (2, 3, 5)                       # design 2
K_MAX = 5
RAND_PREFIX = (20261211, 1005)       # random-k deletion stream (step-0 report)
SCORE_FRAMES = 30


# ------------------------------------------------------------------------------------------------ identities
def swap_oi(q, L):
    """Swap index q (ledger order) -> (original slot o, candidate index i)."""
    q, L = int(q), int(L)
    return q // L + 1, q % L


def combo_key(dels=(), swaps=()):
    """Canonical key of a combination: deleted slots ascending; swaps ascending by slot."""
    return (tuple(sorted(int(o) for o in dels)), tuple(sorted((int(o), int(i)) for o, i in swaps)))


def combo_ids(slot_ids, cand_ids, key):
    """Post-combination slot ids: kept rows in native order, then the incoming candidates (ascending slot o),
    then None.  Raises ValueError on an illegal combination (target removed, repeated slot or candidate, candidate
    already present)."""
    dels, swaps = key
    A = len(slot_ids)
    out_slots = list(dels) + [o for o, _ in swaps]
    if len(set(out_slots)) != len(out_slots):
        raise ValueError('a slot is used twice')
    nv = sum(1 for x in slot_ids if x is not None)
    if any(not 1 <= o < nv for o in out_slots):
        raise ValueError('only occupied non-target slots can be removed')
    ins = [cand_ids[i] for _, i in swaps]
    if len(set(ins)) != len(ins):
        raise ValueError('a candidate is used twice')
    before = set(x for x in slot_ids if x is not None)
    if any(c in before for c in ins):
        raise ValueError('candidate already in S0')
    kept = [slot_ids[s] for s in range(A) if s not in set(out_slots)]
    after = kept + ins
    after = after + [None] * (A - len(after))
    if after[0] != slot_ids[0]:
        raise ValueError('target is not in slot 0')
    return after


def build_combo(s0, cand, key, fields):
    """Agent tensors of one combination: dict field -> (A, ...).  s0[f]: (A, ...); cand[f]: (L, ...).
    All removed slots (deletions and replaced slots) are dropped, the remaining rows (padding included) keep their
    order and move up, the incoming candidate rows follow in ascending order of the slot they replace, the rest of the
    tail is zero.  One action gives exactly cl131.semantics.build_actions."""
    dels, swaps = key
    removed = set(dels) | set(o for o, _ in swaps)
    out = {}
    for f in fields:
        src = s0[f]
        A = src.shape[0]
        dst = np.zeros_like(src)
        kept = [s for s in range(A) if s not in removed]
        dst[:len(kept)] = src[kept]
        for j, (_, i) in enumerate(swaps):
            dst[len(kept) + j] = cand[f][i]
        out[f] = dst
    return out


# ------------------------------------------------------------------------------------------------ additive outputs
def additive(Y, s0, rows):
    """Additive output of the action rows [r1, ..., rt]: Y[r1] + sum_{s >= 2} (Y[rs] - Y[s0])."""
    rows = [int(r) for r in rows]
    out = Y[rows[0]].copy()
    for r in rows[1:]:
        out = out + (Y[r] - Y[s0])
    return out


def realized(Ys0, Yout, ytruth):
    """J(S0) - J(out) in mm under truth ytruth (30, 2) (cl240_core.gains on the two-row stack)."""
    return float(C.gains(np.stack([Ys0, Yout]), 0, ytruth)[1])


# ------------------------------------------------------------------------------------------------ greedy (design 2)
def greedy(Y, s0, sw, L, ebars, kmax=K_MAX, chunk=64, pchunk=16):
    """Greedy additive selection of up to kmax swaps for every stand-in error ebar of ebars (P, 30, 2).

    Step 1 is the existing single best action: cl243_core.dhat on the window's actions, first maximum
    (cl243_core.best_first) over the swap rows (the computation of cl259_core.pick_dhat, chunks of 64 priors).
    Step 1 is always taken.  Steps 2..kmax: among swaps whose slot o and candidate i are both unused, the first maximum
    of the predicted gain of (current additive output + delta_q) under the same stand-in truth Y[s0] - ebar; it is
    taken only when it is larger than the current predicted gain, otherwise the greedy stops.

    Returns picks (P, kmax) swap indices (ledger order; -1 after a stop) and gains (P, kmax) predicted gain after each
    step (the last value repeated after a stop)."""
    ebars = np.asarray(ebars, dtype=np.float64)
    Pn = len(ebars)
    sw = np.asarray(sw, dtype=bool)
    swr = np.flatnonzero(sw)
    m = len(swr)
    picks = np.full((Pn, kmax), -1, dtype=np.int64)
    gains = np.full((Pn, kmax), np.nan)
    for c0 in range(0, Pn, chunk):
        dh = P.dhat(Y, s0, ebars[c0:c0 + chunk])
        for p_ in range(len(dh)):
            j, val = P.best_first(dh[p_][sw])
            picks[c0 + p_, 0] = j
            gains[c0 + p_, 0] = val
    if kmax == 1:
        return picks, gains
    D = Y[swr] - Y[s0][None]                                    # (m, 30, 2)
    o_of = np.arange(m) // int(L) + 1
    i_of = np.arange(m) % int(L)
    for c0 in range(0, Pn, pchunk):
        pc = slice(c0, min(Pn, c0 + pchunk))
        npc = pc.stop - pc.start
        yp = Y[s0][None] - ebars[pc]                            # stand-in truth (npc, 30, 2)
        J0 = 1000.0 * np.linalg.norm(Y[s0][None] - yp, axis=-1).sum(axis=-1) / SCORE_FRAMES
        first = picks[pc, 0]
        cur = Y[swr[first]].copy()                              # additive output after step 1 (ledger rows)
        gcur = gains[pc, 0].copy()
        used = np.zeros((npc, m), dtype=bool)
        alive = np.ones(npc, dtype=bool)
        for p_ in range(npc):
            used[p_] = (o_of == o_of[first[p_]]) | (i_of == i_of[first[p_]])
        for step in range(1, kmax):
            gains[pc, step] = gcur
            if not alive.any():
                continue
            act_p = np.flatnonzero(alive)
            diff = (cur[act_p] - yp[act_p])[:, None] + D[None]  # (na, m, 30, 2)
            J = 1000.0 * np.linalg.norm(diff, axis=-1).sum(axis=-1) / SCORE_FRAMES
            g = J0[act_p][:, None] - J
            g[used[act_p]] = -np.inf
            for t, p_ in enumerate(act_p):
                row = g[t]
                if not np.isfinite(row).any():
                    alive[p_] = False
                    continue
                q = int(np.argmax(row))
                if not row[q] > gcur[p_]:
                    alive[p_] = False
                    continue
                picks[c0 + p_, step] = q
                gains[c0 + p_, step] = row[q]
                gcur[p_] = row[q]
                cur[p_] = cur[p_] + D[q]
                used[p_] |= (o_of == o_of[q]) | (i_of == i_of[q])
    return picks, gains


def prefix(picks_row, k):
    """Swap indices of the k-combination (the first k picks, shorter where the greedy stopped)."""
    return [int(q) for q in picks_row[:k] if q >= 0]


def gain_at(gains_row, k):
    """Predicted gain of the k-combination (the value after step k; repeated after a stop)."""
    return float(gains_row[k - 1])


# ------------------------------------------------------------------------------------------------ multi-deletion (design 2)
def delete_order(Dd):
    """Slots (1-based, ledger order of the deletions) sorted by single-deletion gain, largest first; ties -> ledger
    order.  The Beyond-Accuracy 'bottom k' are the first k (removal lowers the error most)."""
    Dd = np.asarray(Dd, dtype=np.float64)
    return (np.argsort(-Dd, kind='stable') + 1).astype(np.int64)


def random_deletions(seed_no, window_no, n_occ, ks=KS):
    """Random k deletions for k in ks, in that order, from Generator(PCG64(SeedSequence([20261211, 1005, seed number,
    window number]))): choice(n_occ, k, replace=False) + 1, returned sorted."""
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([RAND_PREFIX[0], RAND_PREFIX[1], int(seed_no),
                                                                       int(window_no)])))
    return {k: np.sort(rng.choice(int(n_occ), size=min(int(k), int(n_occ)), replace=False) + 1).astype(np.int64)
            for k in ks}


# ------------------------------------------------------------------------------------------------ readings (design 3)
def design_reading(states):
    """states: {k: state name or None} for S_k - N6, k = 2, 3, 5.  Positive: any k is jia.  Negative: the band upper
    end is below Delta for all three k (states bing / ding).  Otherwise undetermined."""
    vals = [states[k] for k in KS]
    if any(s == 'jia' for s in vals):
        return 'positive'
    if all(s in ('bing', 'ding') for s in vals):
        return 'negative'
    return 'undetermined'

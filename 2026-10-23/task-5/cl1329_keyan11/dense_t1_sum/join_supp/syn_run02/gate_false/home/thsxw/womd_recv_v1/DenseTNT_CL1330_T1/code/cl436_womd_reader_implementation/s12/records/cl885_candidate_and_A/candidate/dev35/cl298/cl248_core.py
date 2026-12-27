"""CL248 core (SPEC_CL248_v1_0.md f976be46...): forward-derived feature blocks and the gated correction.

Every feature function takes only stored predictor outputs (trajectories, probabilities, action identities) and
window structure; none takes truth, e, r or a label.  Pure functions.
"""
import numpy as np

SCORE = 30
ALPHAS = (0.01, 0.1, 1.0, 10.0, 100.0, 1000.0, 10000.0)


def f1_extra(traj_s0, probs_s0):
    """F1 block (122 values) from the S0 output only: y_mix - y_top1 (60), probability-weighted per-time per-
    component standard deviation of the 6 modes around y_mix (60), Top-1 probability, probability entropy (nats,
    0 log 0 = 0).  p = probs / sum(probs).  Top-1 = argmax of the stored probabilities (lowest index on ties)."""
    p = np.asarray(probs_s0, dtype=np.float64)
    k1 = int(np.argmax(p))
    p = p / p.sum()
    t = np.asarray(traj_s0, dtype=np.float64)[:, :SCORE, :2]          # (6, 30, 2)
    mix = np.einsum('k,ktc->tc', p, t)
    dev = t - mix[None]
    disp = np.sqrt(np.einsum('k,ktc->tc', p, dev * dev))
    nz = p > 0
    ent = float(-(p[nz] * np.log(p[nz])).sum())
    return np.concatenate([(mix - t[k1]).reshape(-1), disp.reshape(-1), [float(p[k1]), ent]])


def cheap_set(L, n_occ=14, o0_idx=13, i0=0):
    """Swap indices (ledger order o asc, i asc) of the cheap action set: row o0 (all i) union column i0 (all o);
    each action once -> L + n_occ - 1 actions."""
    row = [o0_idx * L + i for i in range(L)]
    col = [o * L + i0 for o in range(n_occ)]
    return np.array(sorted(set(row) | set(col)), dtype=np.int64)


def delta_stats(delta):
    """Per-time per-component mean and standard deviation (ddof 0) of the offsets delta (m, 30, 2) -> 120 values."""
    d = np.asarray(delta, dtype=np.float64)
    return np.concatenate([d.mean(axis=0).reshape(-1), d.std(axis=0).reshape(-1)])


def gate_score(p):
    """Gate score of a correction p (30, 2) or (m, 30, 2): 1000 * mean_t |p_t| (mm)."""
    return 1000.0 * np.linalg.norm(np.asarray(p, dtype=np.float64), axis=-1).mean(axis=-1)


def gated(inc, score, tau):
    """CG increment: the correction's increment where score > tau, else 0 (tau = -inf -> inc everywhere finite)."""
    inc = np.asarray(inc, dtype=np.float64)
    act = np.isfinite(score) & (np.asarray(score) > tau)
    return np.where(act, inc, 0.0), act


# ------------------------------------------------------------------------------------------------ v1.1 (amendment 01)
LAM_GATED = tuple(round(0.1 * k, 1) for k in range(1, 11)) + (1.5, 2.0)     # CG and S: lambda jointly with tau, no 0


def alpha_by_error(errs):
    """errs: [(alpha, mean prediction error)] -> alpha with the smallest error; exact ties -> larger alpha."""
    return min(errs, key=lambda t: (t[1], -t[0]))[0]


def pred_error(R, Rhat):
    """Window-equal mean over windows of mean_t |r_t - rhat_t| (per-frame Euclidean)."""
    return float(np.linalg.norm(np.asarray(R) - np.asarray(Rhat), axis=-1).mean(axis=-1).mean())


def select_joint(cands, tol):
    """Joint (lambda, tau) choice: maximum U; candidates within tol of the maximum (P6 tolerance) are ties;
    ties -> smaller lambda, then the P6 rule (lower rate, then smaller grid point)."""
    umax = max(c['U'] for c in cands)
    kept = [c for c in cands if umax - c['U'] <= tol]
    return min(kept, key=lambda c: (c['lam'], c['rate'], c['grid']))

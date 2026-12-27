"""CL244 core (SPEC_CL244_v1_0.md 7f650e9e..., ruling RULING_CL244_STOP_01 36e82f8b...): pure functions only.

Notation as CL243: y0 = S0 Top-1 trajectory, delta_a = Yhat[a] - y0, e = y0 - y (m, 30 x 2).
"""
import numpy as np

SCORE = 30
LAMBDAS = tuple(round(0.1 * k, 1) for k in range(11))          # 0, 0.1, ..., 1.0
ALPHAS = (0.1, 1.0, 10.0, 100.0, 1000.0)
FRAMES_123 = (9, 19, 29)                                        # +1.0, +2.0, +3.0 s (output frames 10, 20, 30)


# ------------------------------------------------------------------------------------------------ corrections
def corr_gain(e, c):
    """Realized gain (mm) of the corrected prediction y0 - c: 1000 (mean_t |e_t| - mean_t |e_t - c_t|).
    Works on (30, 2) or stacked (..., 30, 2).  c = 0 gives exactly 0."""
    e = np.asarray(e, dtype=np.float64)
    c = np.asarray(c, dtype=np.float64)
    return 1000.0 * (np.linalg.norm(e, axis=-1).mean(axis=-1) - np.linalg.norm(e - c, axis=-1).mean(axis=-1))


def stratum_median(E, members):
    """Per-time, per-component median of E[members] (window-equal)."""
    members = np.asarray(members, dtype=np.int64)
    return None if len(members) == 0 else np.median(E[members], axis=0)


def ensemble(Y0s):
    """Point-wise mean of the systems' S0 Top-1 trajectories, written as Y_1 + sum_k (Y_k - Y_1) / n so that identical
    inputs return Y_1 bit for bit.  Y0s: (n_sys, ..., 30, 2)."""
    Y0s = np.asarray(Y0s, dtype=np.float64)
    n = Y0s.shape[0]
    out = Y0s[0].copy()
    for k in range(1, n):
        out = out + (Y0s[k] - Y0s[0]) / n
    return out


def ens_gain(y0_s, y_ens, y):
    """Gain (mm) of the ensemble for system s: J_s(S0) - ADE(ensemble), both 1000 * mean_t |.|."""
    return 1000.0 * (np.linalg.norm(np.asarray(y0_s) - y, axis=-1).mean(axis=-1)
                     - np.linalg.norm(np.asarray(y_ens) - y, axis=-1).mean(axis=-1))


# ------------------------------------------------------------------------------------------------ features / ridge
def s0_summary(traj_s0, probs_s0):
    """S0 output summary (15 values): 6 mode probabilities (stored order); Top-1 minus second-highest probability;
    Top-1 trajectory x, y at +1, +2, +3 s; standard deviation (ddof 0) over the 6 modes of the +3 s endpoint x and y."""
    p = np.asarray(probs_s0, dtype=np.float64)
    t = np.asarray(traj_s0, dtype=np.float64)[:, :SCORE, :2]
    k = int(np.argmax(p))
    ps = np.sort(p)[::-1]
    top = t[k]
    pts = np.concatenate([top[f] for f in FRAMES_123])
    end = t[:, SCORE - 1, :]
    return np.concatenate([p, [ps[0] - ps[1]], pts, end.std(axis=0)])


class Ridge:
    """Closed-form ridge, 60 outputs.  X standardized with the training mean / sd (ddof 0); a column with sd 0 on the
    training windows is set to 0 everywhere.  Intercept = training mean of Y (unpenalized).
    beta = (Xs' Xs + alpha I)^-1 Xs' (Y - Ybar)."""

    def __init__(self, X, Y, alpha):
        X = np.asarray(X, dtype=np.float64); Y = np.asarray(Y, dtype=np.float64)
        self.mu = X.mean(axis=0)
        sd = X.std(axis=0)
        self.keep = sd > 0
        self.sd = np.where(self.keep, sd, 1.0)
        Xs = self._std(X)
        self.ybar = Y.mean(axis=0)
        A = Xs.T @ Xs + alpha * np.eye(X.shape[1])
        self.beta = np.linalg.solve(A, Xs.T @ (Y - self.ybar))

    def _std(self, X):
        Z = (np.asarray(X, dtype=np.float64) - self.mu) / self.sd
        Z[:, ~self.keep] = 0.0
        return Z

    def predict(self, X):
        return self.ybar + self._std(X) @ self.beta


def select_lam_alpha(cands):
    """cands: dicts {lam, alpha (None for C-shrink), U}.  Max U; exact ties -> smaller lam, then larger alpha."""
    return min(cands, key=lambda c: (-c['U'], c['lam'], -(c['alpha'] if c['alpha'] is not None else 0.0)))


# ------------------------------------------------------------------------------------------------ S-PI-cheap
def cheap_delta(D_full, L, o0_idx, i0):
    """Additive approximation of the swap offsets.  D_full: (14 * L, 30, 2) true offsets in ledger order (o asc, i asc);
    only row o0 and column i0 are read: d~(o, i) = d(o, i0) + d(o0, i) - d(o0, i0)."""
    d = np.asarray(D_full, dtype=np.float64).reshape(-1, L, SCORE, 2)
    col = d[:, i0][:, None]                 # (14, 1, 30, 2)
    row = d[o0_idx][None]                   # (1, L, 30, 2)
    return (col + row - d[o0_idx, i0][None, None]).reshape(-1, SCORE, 2)


def r2_flat(approx, true):
    """1 - SS_res / SS_tot over all swaps of a window, each swap a 60-vector; SS_tot around the mean 60-vector."""
    a = np.asarray(approx).reshape(len(approx), -1); t = np.asarray(true).reshape(len(true), -1)
    sst = float(((t - t.mean(axis=0)) ** 2).sum())
    return None if sst == 0 else 1.0 - float(((a - t) ** 2).sum()) / sst


def cheap_Y(Y, sw, s0, L, o0_idx, i0):
    """Copy of the window's Top-1 trajectories with every swap replaced by y0 + d~ (the additive approximation)."""
    Yc = np.array(Y, dtype=np.float64, copy=True)
    d = Yc[sw] - Yc[s0][None]
    Yc[sw] = Yc[s0][None] + cheap_delta(d, L, o0_idx, i0)
    return Yc

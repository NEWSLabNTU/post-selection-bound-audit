"""K parameterization of audited v1.1 features. No added feature or normalization."""
import numpy as np
from .common import require
from .legacy_core import future_features, valid_rows


def axes(n, k):
    require(n >= k > 0, 'Candidate count below native budget; do not invent agents')
    o, i = np.meshgrid(np.arange(k), np.arange(k, n), indexing='ij')
    return o.ravel(), i.ravel()


def pair(f, k):
    o, i = axes(len(f), k)
    return np.column_stack([f[o], f[i], f[i] - f[o], np.abs(f[i] - f[o])])


def history16(pool):
    rows = []
    for agent in pool:
        valid = valid_rows(agent)
        a = agent[valid]
        require(len(a) >= 2 and np.all(np.diff(a[:, 8]) > 0), 'Invalid candidate history')
        xy = a[:, :2]
        d = np.linalg.norm(xy, axis=1)
        v = (xy[-1] - xy[0]) / (a[-1, 8] - a[0, 8])
        rows.append([*xy[-1], *v, d[-1], d.min(), d.mean(), *a[-1, 5:8],
                     a[-1, 3], a[:, 3].mean(), np.sin(a[-1, 2]), np.cos(a[-1, 2]),
                     valid.mean(), a[-1, 8] - a[0, 8]])
    return np.asarray(rows)


def shared120(inputs, k):
    pool, ego, present = (inputs[x] for x in ('pool', 'ego', 'present'))
    n = len(pool)
    af = history16(pool)
    o, i = axes(n, k)
    rank = np.column_stack([(o + 1) / k, (i + 1) / n, (i - o) / n,
                           np.full(len(o), n / 100), np.full(len(o), (n - k) / 100)])
    ctx = np.r_[af[:k].mean(0), ego[-1, 3], ego[-1, 4], ego[-1, 6]]
    current = np.column_stack([present[:, :2], present[:, 3:5], np.sin(present[:, 2]),
                               np.cos(present[:, 2]), present[:, 5:7]])
    x = np.column_stack([rank, pair(af, k), np.tile(ctx, (len(o), 1)), pair(current, k)])
    require(x.shape == (k * (n - k), 120) and np.isfinite(x).all(), 'Bad shared120')
    return x.astype(np.float32)


def build184(inputs, descriptors, k):
    f = np.asarray(descriptors, dtype=np.float32)
    require(f.shape == (len(inputs['pool']), 16) and np.isfinite(f).all(), 'Bad frozen future16')
    x = np.column_stack([shared120(inputs, k), pair(f, k)])
    require(x.shape[1] == 184 and np.isfinite(x).all(), 'Bad184')
    return x.astype(np.float32)


def recover_future16(x, n, k=18):
    """Recover per-agent frozen descriptors from EXISTING cross-fit X without retraining."""
    require(n > k and x.shape == (k * (n - k), 184), 'Bad donor X shape')
    r = x.reshape(k, n - k, 184)
    out, inc = r[:, 0, 120:136].copy(), r[0, :, 136:152].copy()
    require(np.max(np.abs(r[:, :, 120:136] - out[:, None])) < 1e-5, 'Outgoing action order changed')
    require(np.max(np.abs(r[:, :, 136:152] - inc[None])) < 1e-5, 'Incoming action order changed')
    f = np.concatenate([out, inc])
    require(np.allclose(pair(f, k), x[:, 120:], rtol=0, atol=1e-5), 'Pair difference columns changed')
    return f


def select(scores, n, k):
    score = np.asarray(scores).reshape(-1)
    require(score.shape == (k * (n - k),) and np.isfinite(score).all(), 'Bad action scores')
    if not len(score) or score.max() <= 0:
        return None, tuple(range(k))
    j = int(score.argmax())
    o, column = divmod(j, n - k)
    subset = tuple(sorted(set(range(k)) - {o} | {k + column}))
    require(len(subset) == len(set(subset)) == k, 'Same-K violation')
    return j, subset

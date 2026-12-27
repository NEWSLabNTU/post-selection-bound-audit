"""CL474 window statistics. All distances and gains are expressed in mm."""
import numpy as np
import cl240_core as C


def unit(e):
    length = np.linalg.norm(e, axis=-1, keepdims=True)
    return e / np.where(length > 0, length, 1.)


def best_mode(ade, top):
    # An exact tie that includes the probability winner retains that winner.
    # All other ties use the lowest index among the ADE minimizers.
    first = np.argmin(ade, axis=1)
    row = np.arange(len(ade))
    return np.where(ade[row, top] == ade[row, first], top, first)


def window_fields(traj, probs, y, s0):
    xy = np.asarray(traj[:, :, :30, :2], dtype=np.float64)
    top_xy, top = C.top1_xy(traj, probs)
    ade = C.ade_mm(xy, y)
    best = best_mode(ade, top)
    rows = np.arange(len(xy))
    winner = xy[rows, best]
    fixed = xy[:, best[s0]]
    gain6 = ade[s0, best[s0]] - ade[rows, best]
    motion = 1000. * np.linalg.norm(xy - xy[s0], axis=-1).mean(axis=-1).mean(axis=-1)
    fields = {
        "top1": (C.gains(top_xy, s0, y), top_xy - top_xy[s0], top != top[s0], unit(top_xy[s0] - y)),
        "min6": (gain6, winner - winner[s0], best != best[s0], unit(winner[s0] - y)),
        "fixed6": (gain6, fixed - fixed[s0], best != best[s0], unit(winner[s0] - y)),
    }
    return motion, fields


def project(delta, direction):
    return -1000. * np.einsum("mtk,tk->m", delta, direction) / C.SCORE_FRAMES


def correlations(d, g):
    if len(d) < 3 or np.all(d == d[0]) or np.all(g == g[0]):
        return None, None
    return C.pearson(d, g), C.spearman(d, g)


def summary(values):
    if not values:
        return dict.fromkeys(("mean", "median", "q05", "q25", "q75", "q95"))
    q05, q25, median, q75, q95 = np.quantile(values, [.05, .25, .5, .75, .95])
    return dict(mean=np.mean(values), median=median, q05=q05, q25=q25, q75=q75, q95=q95)


def pooled_spearman(x, y):
    # Same midranks as CL240; vectorization keeps the multi-million-action pool on one CPU.
    def ranks(v):
        _, inverse, counts = np.unique(v, return_inverse=True, return_counts=True)
        return (np.cumsum(counts) - .5 * (counts - 1))[inverse]
    if len(x) < 2:
        return None
    return C.pearson(ranks(x), ranks(y))


class SignStats:
    def __init__(self):
        self.n = self.windows = 0
        self.total = np.zeros(3)
        self.window_sum = np.zeros(3)

    def add(self, d, g, donors, mask):
        if not np.any(mask):
            return
        signs = np.sign(d[mask])
        values = np.array([(signs == np.sign(g[mask])).sum(), (signs > 0).sum(),
                           (signs[:, None] == np.sign(donors[mask])).sum() / C.R_DONOR])
        self.total += values
        self.window_sum += values / len(signs)
        self.windows += 1
        self.n += len(signs)

    def finish(self):
        out = dict(actions=self.n, windows=self.windows)
        for label, totals, n in [("action", self.total, self.n), ("window", self.window_sum, self.windows)]:
            hit, pos, donor = totals / n if n else (None, None, None)
            out[label] = dict(hit=hit, majority=max(pos, 1-pos) if n else None, donor=donor)
        return out


class Group:
    def __init__(self):
        self.parts = []
        self.corr = {"pearson": [], "spearman": []}
        self.windows = self.too_few = self.switched = self.best_hits = self.best_n = 0
        self.sign = {(str(cut), part): SignStats() for cut in (0, 1) for part in ("all", "stay", "switch")}

    def add(self, d, g, m, switch, donors):
        self.windows += 1
        self.too_few += int(len(d) < 3)
        if not len(d):
            return
        self.parts.append((d, g, m))
        self.switched += int(switch.sum())
        self.best_n += 1
        self.best_hits += int(np.argmax(d) == np.argmax(g))
        for key, value in zip(self.corr, correlations(d, g)):
            if value is not None:
                self.corr[key].append(value)
        for cut in (0, 1):
            keep = np.abs(d) > cut
            for part, mask in [("all", keep), ("stay", keep & ~switch), ("switch", keep & switch)]:
                self.sign[str(cut), part].add(d, g, donors, mask)

    def finish(self):
        d, g, m = (map(np.concatenate, zip(*self.parts)) if self.parts else (np.array([]),) * 3)
        out = dict(actions=len(d), windows=self.windows, top_windows=self.best_n,
                   top_agreement=self.best_hits / self.best_n if self.best_n else None,
                   switch_rate=self.switched / len(d) if len(d) else None,
                   pooled=pooled_spearman(d, g), magnitude_motion=pooled_spearman(np.abs(d), m),
                   sign_motion=pooled_spearman(np.sign(d), m))
        for key, values in self.corr.items():
            out[key] = dict(summary(values), n=len(values), excluded=self.windows-len(values),
                            too_few=self.too_few, constant=self.windows-self.too_few-len(values))
        out["sign"] = {c: {p: self.sign[c, p].finish() for p in ("all", "stay", "switch")} for c in ("0", "1")}
        return out

"""How far the two separately written calculations of a seed are apart, and how far S0 of the certificate lies from S0 of the main ledger.
Guaranteed: fit29/independent.py is not touched and decides as before. While an Apart is open, three names of that module are wrapped in memory;
each wrapper hands the same arguments to the original and returns or raises what the original returns or raises. The distances are taken before
the original compares, so a refusal still says by how much. A distance that cannot be formed is a word, and changes nothing either.
The comparisons measured: independent.compare_fold (thresholds, C, W4, W1, W2) and the line of independent.review that compares the 36 features.
Units: C, W1, W2, W4 and the thresholds of S are mm. A threshold of N6 is a projection of a forecast in metres, not mm; the registered program
compares it with the same tolerance.
Not guaranteed: anything about real labels: in the label-free pass both fits learn from the stand-in truth."""
import math

import numpy as np

from fit29 import independent

VALUES = ('C', 'W4', 'W1', 'W2')
SHARE = 100                                              # supplement 01, section 3: below a hundredth of the tolerance


def gap(a, b):
    """Largest distance; equal infinities are no distance. A word where there is no finite number."""
    try:
        a, b = np.asarray(a, np.float64), np.asarray(b, np.float64)
        if a.shape != b.shape or not a.size:
            return 'not comparable'
        d = float(np.where(a == b, 0., np.abs(np.where(a == b, 0., a) - np.where(a == b, 0., b))).max())
        return d if math.isfinite(d) else 'not finite'
    except Exception:
        return 'not comparable'


def larger(a, b):
    """A word stays."""
    return a if isinstance(a, str) else b if isinstance(b, str) else max(a, b)


class Apart:
    NAMES = ('review', 'rebuild', 'compare_fold')

    def __init__(self):
        self.mm, self.feature, self.windows, self.unequal, self.rows = {}, 0., 0, None, None

    def __enter__(self):
        self.right = {k: getattr(independent, k) for k in self.NAMES}
        for k in self.NAMES:
            setattr(independent, k, getattr(self, k))
        return self

    def __exit__(self, *_):
        for k, f in self.right.items():
            setattr(independent, k, f)
        self.rows = None

    def review(self, rows, *more):
        self.rows, self.windows, self.feature = rows, 0, 0.
        return self.right['review'](rows, *more)

    def rebuild(self, *a):
        out = self.right['rebuild'](*a)
        try:
            self.feature = larger(self.feature, gap(self.rows[self.windows].X, out[1]))
        except Exception:
            self.feature = 'not comparable'
        self.windows += 1
        return out

    def compare_fold(self, observed, reference, eps):
        try:
            self.take(observed, reference)
        except Exception:
            self.mm = {k: 'not comparable' for k in ('threshold_N6', 'threshold_S') + VALUES}
        return self.right['compare_fold'](observed, reference, eps)

    def take(self, observed, reference):
        t, b, unequal = observed.totals, observed.baseline, 0
        for arm, key, step in (('N6', 'N6|F0', 'p'), ('S', 'S|F0', 'lam')):
            chosen, other = [observed.per_fold[key][a]['chosen'] for a in range(5)], [reference['parameters'][arm, a] for a in range(5)]
            self.mm['threshold_' + arm] = gap([x['tau'] for x in chosen], [v[3] for v in other])
            unequal += sum((x['alpha'], x[step], x['grid']) != v[:3] for x, v in zip(chosen, other))
            unequal += int((np.asarray(observed.acted[key]) != reference['acted'][arm]).sum())
        self.unequal = unequal + int((np.asarray(observed.s_choice) != reference['choice']).sum())
        for k, x in zip(VALUES, (b, t['N6|F0'] - b, t['S|F0'] - b, t['S|F0'] - t['N6|F0'])):
            self.mm[k] = gap(x, reference[k])

    def document(self, tolerance, context):
        """For the receipt. unequal: settings, actions and choices that are not the same; below: every distance under a hundredth of its tolerance."""
        both = larger(self.feature, context)
        under = lambda x, tol: not isinstance(x, str) and x < tol / SHARE
        return dict(apart_mm=dict(self.mm), apart_feature=both, apart_windows=self.windows, unequal='not taken' if self.unequal is None else self.unequal,
                    below_a_hundredth=bool(self.mm) and all(under(x, tolerance[0]) for x in self.mm.values()) and under(both, tolerance[1]))


def s0(raw):
    """S0 of one window: row 0 of the ledger is the unchanged input, its forecast the path with the highest probability; metres, (30, 2)."""
    return np.array(raw['traj'][0, int(raw['top1'][0])], np.float64)


class Shift:
    """Per window the mean distance over the thirty frames between S0 of F and S0 of C, in mm. Windows come in the same order in both."""

    def __init__(self):
        self.first, self.mm = [], []

    def formal(self, raw):
        self.first.append(s0(raw))

    def certificate(self, raw):
        self.mm.append(1000. * float(np.linalg.norm(s0(raw) - self.first[len(self.mm)], axis=1).mean()))

    def document(self):
        if not self.mm or len(self.mm) != len(self.first) or not np.isfinite(self.mm).all():
            raise ValueError('S0 of the two ledgers')
        return dict(windows=len(self.mm), mean=math.fsum(self.mm) / len(self.mm), median=float(np.median(self.mm)), largest=max(self.mm))

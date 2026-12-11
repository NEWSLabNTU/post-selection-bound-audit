"""M1: registered displacement groups, window contrasts and display support."""

from collections import Counter, defaultdict
from dataclasses import dataclass
from math import fsum, isfinite

import numpy as np


SYSTEMS = (20261006, 20261007, 20261008)
CELLS = ('00', '01', '10', '11')
TOL = 1e-9
GEOMETRY_TOL = 1e-6


@dataclass(frozen=True)
class Windows:
    keys: tuple
    alpha: np.ndarray
    recording: tuple
    day: tuple
    city: tuple
    vehicle: tuple
    date: tuple

    def counts(self, mask):
        indices = np.flatnonzero(mask)
        return {'windows': len(indices), 'recordings': len({self.recording[i] for i in indices}),
                'days': len({self.day[i] for i in indices})}

    def series(self, values):
        if len(values) != len(self.keys) or not np.isfinite(values).all():
            raise ValueError('invalid full-support contrast')
        recs = defaultdict(list)
        meta = {}
        for i, value in enumerate(values):
            identity = (self.city[i], self.day[i])
            recs[identity, self.recording[i]].append(float(value))
            pair = (self.vehicle[i], self.date[i])
            if meta.setdefault(identity, pair) != pair:
                raise ValueError('inconsistent day metadata')
        days = defaultdict(list)
        for (day, _), records in recs.items():
            days[day].append(fsum(records) / len(records))
        return {k: (fsum(v) / len(v), *meta[k]) for k, v in days.items()}

    def binding(self):
        windows = Counter(zip(self.day, self.recording))
        rec_by_day = Counter(day for day, _ in windows)
        return {'days': len(rec_by_day), 'recordings_per_day': sorted(rec_by_day.items()),
                'windows_per_recording': sorted((day, rec, n) for (day, rec), n in windows.items())}


def ade_mm(a, b):
    a, b = np.asarray(a, dtype=np.float64), np.asarray(b, dtype=np.float64)
    if a.shape[-2:] != (30, 2) or b.shape[-2:] != (30, 2):
        raise ValueError('trajectory arrays must contain the 30 scoring frames and xy')
    return 1000.0 * np.linalg.norm(a - b, axis=-1).sum(axis=-1) / 30


def ratio(a, b):
    return a / b if b > 0 else None


def group_geometry(acted, distance, alpha):
    if not acted.any():
        return {'distance': distance, 'cut': None, 'members': np.zeros_like(acted), 'pi': None, 'sigma': None,
                'weight': 0.0, 'acted_weight': 0.0, 'mass': 0.0, 'acted_mass': 0.0}
    selected = distance[acted]
    if not np.isfinite(selected).all() or (selected < 0).any():
        raise ValueError('invalid displacement on acted support')
    cut = float(np.quantile(selected, .80))
    member = acted & (distance > cut)
    weight = fsum(alpha[member])
    acted_weight = fsum(alpha[acted])
    mass = fsum(alpha[member] * distance[member])
    acted_mass = fsum(alpha[acted] * selected)
    return {'distance': distance, 'cut': cut, 'members': member, 'pi': ratio(weight, acted_weight),
            'sigma': ratio(mass, acted_mass), 'weight': weight, 'acted_weight': acted_weight,
            'mass': mass, 'acted_mass': acted_mass}


def _geometry(windows, rows, acted, n6_acted, selected_modes, selected_probs, s0_modes, s0_probs,
              s_output, n6_output):
    """Private pre-label result consumed by M2/M3; rows/probabilities align with Windows.keys."""
    acted, n6_acted = np.asarray(acted, dtype=bool), np.asarray(n6_acted, dtype=bool)
    rows = np.asarray(rows, dtype=np.int64)
    if rows.shape != acted.shape or n6_acted.shape != acted.shape or len(rows) != len(windows.keys):
        raise ValueError('window alignment')
    if (rows[acted] < 0).any():
        raise ValueError('acted window without selected action')
    idx = np.flatnonzero(acted)
    k_s = np.argmax(np.asarray(selected_probs)[idx], axis=1)
    k_0 = np.argmax(np.asarray(s0_probs)[idx], axis=1)
    chosen = np.asarray(selected_modes)[idx, k_s]
    native = np.asarray(s0_modes)[idx]
    d1, d2 = np.full(len(rows), np.nan), np.full(len(rows), np.nan)
    d1[idx] = ade_mm(chosen, np.asarray(s0_modes)[idx, k_0])
    d2[idx] = ade_mm(np.asarray(s_output)[idx], np.asarray(n6_output)[idx])
    k_near = np.argmin(ade_mm(chosen[:, None], native), axis=1)
    top1_change, nearest_change = np.zeros_like(acted), np.zeros_like(acted)
    top1_change[idx] = k_s != k_0
    nearest_change[idx] = k_near != k_0
    return {'selected_rows': np.where(acted, rows, -1), 'acted': acted, 'n6_acted': n6_acted,
            'first': group_geometry(acted, d1, windows.alpha), 'second': group_geometry(acted, d2, windows.alpha),
            'top1_change': top1_change, 'nearest_change': nearest_change}


def _point(series):
    return fsum(v[0] for v in series.values()) / len(series) if series else None


def use_group(windows, x, acted, geo):
    """One registered increment/displacement pairing with a fixed full-denominator share."""
    members = geo['members']
    g = np.where(members, x, 0.0)
    a = np.where(acted, x, 0.0)
    group_point, acted_point = _point(windows.series(g)), _point(windows.series(a))
    sigma = geo['sigma']
    z = None if sigma is None else g - sigma * a
    daily = None if z is None else windows.series(z)
    counts = windows.counts(members)
    return {'counts': counts, 'display': counts['windows'] >= 30 and counts['days'] >= 5,
            'pi': geo['pi'], 'sigma': sigma, 'mass': geo['mass'], 'acted_mass': geo['acted_mass'],
            'weight': geo['weight'], 'acted_weight': geo['acted_weight'],
            'group_U': group_point, 'acted_U': acted_point,
            'group_per_mm': ratio(group_point, geo['mass']), 'acted_per_mm': ratio(acted_point, geo['acted_mass']),
            'z': z, 'days': daily, 'V': None if daily is None else _point(daily)}


def apply_increments(windows, sealed, x_prime, x):
    """After label connection: compute the registered window-level and aggregate quantities."""
    x_prime, x = np.asarray(x_prime, dtype=np.float64), np.asarray(x, dtype=np.float64)
    a = sealed['acted']
    # Full-denominator input and finite-input semantics shared with the anchors.
    anchors = {'x_prime': windows.series(x_prime), 'x': windows.series(x)}
    first, second = sealed['first'], sealed['second']
    violations = {'first': int(np.count_nonzero(a & (np.abs(x_prime) > first['distance'] + GEOMETRY_TOL))),
                  'second': int(np.count_nonzero(a & (np.abs(x) > second['distance'] + GEOMETRY_TOL)))}
    terms = {'V_prime': use_group(windows, x_prime, a, first), 'V_double': use_group(windows, x, a, second),
             'V': use_group(windows, x, a, first)}
    x_acted = np.where(a, x, 0.0)
    cx_daily = windows.series(x_acted)
    cells = {}
    for cell in CELLS:
        member = a & (sealed['top1_change'] == (cell[0] == '1')) & (sealed['nearest_change'] == (cell[1] == '1'))
        cell_group = {**first, 'members': member, 'mass': fsum(windows.alpha[member] * first['distance'][member]),
                      'weight': fsum(windows.alpha[member])}
        cell_group.update(pi=ratio(cell_group['weight'], first['acted_weight']), sigma=ratio(cell_group['mass'], first['acted_mass']))
        cells[cell] = {k: use_group(windows, y, a, cell_group) for k, y in (('x_prime', x_prime), ('x', x))}
    band_series = {'V_prime': terms['V_prime']['days'] if violations['first'] == 0 else None,
                   'V_double': terms['V_double']['days'] if violations['second'] == 0 else None,
                   'C_x': cx_daily}
    return {'A': windows.counts(a), 'cuts': (first['cut'], second['cut']), 'terms': terms,
            'C_x': _point(cx_daily), 'C_x_windows': x_acted, 'C_x_days': cx_daily,
            'anchors': anchors, 'violations': violations, 'cells': cells, 'band_series': band_series}


def display_group(term, available):
    """Return only counts when the registered within-group support is insufficient."""
    out = {'counts': term['counts']}
    if term['display'] and available:
        out.update({k: term[k] for k in ('pi', 'sigma', 'group_U', 'group_per_mm')})
    return out


def mean_description(entries, fields):
    """v1.1 display: counts in system order and arithmetic means of system ratios."""
    allowed = len(entries) == 3 and all(e['display'] for e in entries)
    return {'counts': [e['counts'] for e in entries], 'display': allowed,
            **{k: fsum(e[k] for e in entries) / 3 if allowed and all(e[k] is not None for e in entries) else None
               for k in fields}}

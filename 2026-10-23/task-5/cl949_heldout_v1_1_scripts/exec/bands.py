"""M5: registered day bootstrap and vehicle/date cluster bands."""

from collections import Counter, defaultdict
from math import fsum, isfinite, sqrt

import numpy as np
from scipy.stats import t

from displacement import SYSTEMS


CITIES = ('boston', 'las_vegas', 'pittsburgh', 'singapore', '未认证')
SEED = 20261021
REPLICATES = 10000
EFFECTS = ('V_prime', 'V_double', 'C_x')


def signature(days):
    return tuple(sorted(days, key=lambda k: tuple(s.encode('utf-8') for s in k)))


def point(days):
    return fsum(v[0] for v in days.values()) / len(days) if days else None


def paired_mean(series):
    if any(s is None for s in series):
        return None
    if any(signature(s) != signature(series[0]) for s in series[1:]):
        raise ValueError('three-system day signatures differ')
    result = {}
    for key in series[0]:
        metadata = series[0][key][1:]
        if any(s[key][1:] != metadata for s in series[1:]):
            raise ValueError('three-system vehicle or date metadata differs')
        result[key] = (fsum(s[key][0] for s in series) / 3, *metadata)
    return result


def missing(reason, **extra):
    return {'usable': False, 'reasons': [reason], **extra}


def day_band(days, binding, stat):
    if not days:
        return missing('no evaluable days' if days is not None else 'effect undefined')
    if any(not isfinite(v[0]) for v in days.values()) or len({k[1] for k in days}) != len(days):
        raise ValueError('invalid or duplicate day row')
    sig, bundle = binding
    if signature(days) != sig:
        raise ValueError('day signature does not match bound index bundle')
    sizes = Counter(city for city, _ in sig)
    order = tuple(sorted(sizes, key=lambda c: c.encode('utf-8')))
    if bundle.seed != SEED or bundle.replicates != REPLICATES or bundle.cities != order:
        raise ValueError('index bundle parameters differ from registration')
    for city, size in sizes.items():
        if bundle.indices[city].shape != (REPLICATES, size) or bundle.indices[city].dtype != np.int32:
            raise ValueError('index bundle shape or dtype differs')
    rows = [{'city': c, 'vehicle_day': day, 'B': 1.0, 'D': days[c, day][0]} for c, day in sig]
    band = stat.analyze_effect(rows, expected_cities=CITIES, replicates=REPLICATES, seed=SEED, bundle=bundle)
    out = {'usable': bool(band['usable']), 'reasons': band['reasons'], 'index_sha256': bundle.sha256,
           'invalid_bootstrap_replicates': band.get('invalid_bootstrap_replicates')}
    if band['usable']:
        out.update(low=band['ci_low'], high=band['ci_high'], se=band['se'])
    return out


def _cluster_component(residual, keys):
    groups = defaultdict(list)
    for key, error in zip(keys, residual):
        groups[key].append(error)
    n = len(groups)
    if n < 2:
        return None
    return (n / (n - 1)) * fsum((fsum(g) / len(residual)) ** 2 for g in groups.values())


def cluster_band(days):
    if not days:
        return missing('no evaluable days' if days is not None else 'effect undefined')
    sig = signature(days)
    observations = [days[k] for k in sig]
    vehicles, dates = [r[1] for r in observations], [r[2] for r in observations]
    if any(v is None or not v for v in (*vehicles, *dates)):
        return missing('missing vehicle or date')
    df = min(len(set(vehicles)), len(set(dates))) - 1
    if df < 1:
        return missing('fewer than two effective vehicles or dates')
    g = point(days)
    if not isfinite(g):
        return missing('non-finite point')
    residual = [r[0] - g for r in observations]
    parts = [_cluster_component(residual, key) for key in (vehicles, dates, sig)]
    if any(v is None or not isfinite(v) or v < 0 for v in parts):
        return missing('missing, non-finite or negative corrected variance component')
    v = parts[0] + parts[1] - parts[2]
    fallback = v <= 0
    if fallback:
        v = max(parts)
    if v <= 0:
        return missing('maximum corrected variance component is nonpositive', df=df, fallback=True, components=parts)
    se = sqrt(v)
    half = float(t.ppf(.99375, df)) * se
    return {'usable': True, 'reasons': [], 'low': g - half, 'high': g + half, 'se': se,
            'df': df, 'fallback': fallback, 'components': parts}


def allocate_bundles(day_series, stat):
    signatures = sorted({signature(d) for d in day_series if d}, key=repr)
    stream = np.random.Generator(np.random.PCG64(SEED))
    return {sig: stat.make_index_bundle(dict(Counter(city for city, _ in sig)), REPLICATES, SEED, rng=stream)
            for sig in signatures}


def registered_batch(systems, stat):
    """Dedicated V′, V″, C_x batch; systems maps each registered system to day rows per effect."""
    selected = {}
    for name in EFFECTS:
        series = [systems[s][name] for s in SYSTEMS]
        selected[name] = {**dict(zip(SYSTEMS, series)), 'average': paired_mean(series)}
    bundles = allocate_bundles((d for systems in selected.values() for d in systems.values()), stat)
    effects = {}
    for name, by_system in selected.items():
        effects[name] = {}
        for s, days in by_system.items():
            sig = signature(days) if days else ()
            effects[name][s] = {'point': point(days) if days else None,
                                'day': day_band(days, (sig, bundles.get(sig)), stat), 'cluster': cluster_band(days)}
    return {'effects': effects, 'bundles': [{'signature': sig, 'sha256': b.sha256} for sig, b in bundles.items()]}

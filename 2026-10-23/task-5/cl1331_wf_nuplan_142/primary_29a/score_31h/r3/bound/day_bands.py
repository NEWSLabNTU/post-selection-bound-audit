"""Registered stage-two day-band calls, with full signature bindings."""

from collections import Counter
from dataclasses import dataclass
from math import fsum, isfinite

import numpy as np


SYSTEMS = (20261006, 20261007, 20261008)
SEED, REPLICATES = 20261021, 10_000
CITIES = ('boston', 'las_vegas', 'pittsburgh', 'singapore', '未认证')
VERSION = 'cl965-stage2-day-bands-v1'


class IntegrityError(ValueError):
    pass


@dataclass(frozen=True)
class Day:
    city: str
    identity: str
    vehicle: str
    date: str
    value: float


@dataclass(frozen=True)
class Binding:
    signature: tuple
    bundle: object


def validated(rows):
    ordered = sorted(rows, key=lambda day: (day.city.encode('utf-8'), day.identity.encode('utf-8')))
    identities = [day.identity for day in ordered]
    if len(identities) != len(set(identities)):
        raise IntegrityError('duplicate vehicle day')
    if any(not isfinite(day.value) or not day.identity or day.city not in CITIES for day in ordered):
        raise IntegrityError('invalid D or day identity/city')
    return ordered


def signature(rows):
    return tuple((day.city, day.identity) for day in validated(rows))


def shared_mean(series):
    if any(days is None for days in series):
        return None
    lists = [validated(days) for days in series]
    if any(signature(days) != signature(lists[0]) for days in lists[1:]):
        raise IntegrityError('common-support signatures differ')
    out = []
    for a, b, c in zip(*lists):
        if (a.vehicle, a.date) != (b.vehicle, b.date) or (a.vehicle, a.date) != (c.vehicle, c.date):
            raise IntegrityError('common-support day group metadata differs')
        out.append(Day(a.city, a.identity, a.vehicle, a.date, fsum([a.value, b.value, c.value]) / 3))
    return out


def allocate(series, stat, *, cg=False):
    signatures = sorted({signature(rows) for rows in series if rows}, key=repr)
    # Same seed and paired days, separate PCG64 subsequence for both CG rows.
    bitgen = np.random.PCG64(SEED)
    stream = np.random.Generator(bitgen.jumped(1) if cg else bitgen)
    return {sig: Binding(sig, stat.make_index_bundle(dict(Counter(city for city, _ in sig)), REPLICATES, SEED, rng=stream))
            for sig in signatures}


def call(days, stat, binding=None, *, theta=False):
    if not days:
        return {'usable': False, 'reasons': ['effect undefined' if days is None else 'no evaluable days']}
    rows = validated(days)
    bundle = None
    if not theta:
        sig = signature(rows)
        if binding is None or binding.signature != sig:
            raise IntegrityError('complete day signature differs from bound index bundle')
        bundle = binding.bundle
        city_sizes = Counter(city for city, _ in sig)
        cities = tuple(sorted(city_sizes, key=str.encode))
        if bundle.cities != cities or set(bundle.indices) != set(cities) or bundle.seed != SEED or bundle.replicates != REPLICATES:
            raise IntegrityError('bundle cities, seed or replicates differ')
        for city, size in city_sizes.items():
            indices = bundle.indices[city]
            if indices.dtype != np.int32 or indices.shape != (REPLICATES, size):
                raise IntegrityError('bundle index dtype or shape differs')
    data = [{'city': row.city, 'vehicle_day': row.identity, 'B': 1.0, 'D': row.value} for row in rows]
    raw = stat.analyze_effect(data, expected_cities=CITIES, replicates=REPLICATES, seed=SEED, bundle=bundle)
    # Discard frozen sentinel endpoints and p-value placeholders on unavailable runs.
    result = {'usable': raw['usable'], 'reasons': raw['reasons'], 'n_days': raw['n_days'],
              'invalid_bootstrap_replicates': raw['invalid_bootstrap_replicates']}
    if bundle is not None or 'bootstrap_index_sha256' in raw:
        result['index_sha256'] = bundle.sha256 if bundle is not None else raw['bootstrap_index_sha256']
    if raw['usable']:
        result.update(low=raw['ci_low'], high=raw['ci_high'], se=raw['se'])
    return result

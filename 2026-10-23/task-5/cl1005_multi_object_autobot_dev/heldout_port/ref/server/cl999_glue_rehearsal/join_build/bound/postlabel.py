"""M4: registered checks 4–7 after the authorized caller connects labels."""

from math import isfinite

import numpy as np

from bands import cluster_band, day_band, point, signature
from displacement import TOL, group_geometry, ratio, use_group


def close(observed, expected):
    if observed is None or expected is None:
        return observed is None and expected is None
    return abs(observed - expected) <= TOL


def compare_bands(observed, expected):
    if observed['usable'] != expected['usable']:
        return False
    if not observed['usable']:
        return observed['reasons'] == expected['reasons']
    return all(close(observed[k], expected[k]) for k in ('low', 'high'))


def check_anchor(days, reference, original_bundle, stat):
    """Recompute the anchor on the existing directory's original signature-bound bundle."""
    expected_days = reference['days']
    sig = signature(days)
    same_signature = sig == signature(expected_days)
    errors = [abs(days[k][0] - expected_days[k][0]) for k in sig] if same_signature else []
    if not same_signature:
        return {'passed': False, 'signature_matches': False, 'reason': 'day signature differs'}
    got_day = day_band(days, original_bundle, stat)
    got_cluster = cluster_band(days)
    checks = {'signature_matches': True, 'max_day_error_mm': max(errors, default=0.0),
              'point_matches': close(point(days), reference['point']),
              'day_band_matches': compare_bands(got_day, reference['day']),
              'cluster_matches': compare_bands(got_cluster, reference['cluster']),
              'bundle_matches': got_day.get('index_sha256') == reference['day'].get('index_sha256')}
    checks['passed'] = (checks['max_day_error_mm'] <= TOL and
                        all(checks[k] for k in ('point_matches', 'day_band_matches', 'cluster_matches', 'bundle_matches')))
    return checks


def check_geometry(result):
    counts = result['violations']
    return {'passed': not any(counts.values()), 'observed': counts, 'expected': {'first': 0, 'second': 0}}


def placebo(windows, sealed, x_prime, verified_full_bundle, stat):
    """Describe the original 200 groups using a verified existing full-day index bundle."""
    acted, first = sealed['acted'], sealed['first']
    x_prime = np.asarray(x_prime, dtype=np.float64)
    n, finite, excluded = len(sealed['placebo_members']), 0, 0
    for members in sealed['placebo_members']:
        g = np.zeros_like(acted)
        g[np.asarray(members, dtype=np.int64)] = True
        mass = float(np.sum(windows.alpha[g] * first['distance'][g]))
        geo = {**first, 'members': g, 'mass': mass, 'sigma': ratio(mass, first['acted_mass'])}
        term = use_group(windows, x_prime, acted, geo)
        band = day_band(term['days'], verified_full_bundle, stat)
        if band['usable'] and isfinite(band['low']) and isfinite(band['high']):
            finite += 1
            excluded += int(band['low'] > 0 or band['high'] < 0)
    return {'draws': n, 'finite_bands': finite, 'excludes_zero_fraction': ratio(excluded, finite)}


def check_closure(windows, sealed, x_prime, x, result):
    """Recompute the three references from the read-back groups and increments."""
    x_prime, x = np.asarray(x_prime, dtype=np.float64), np.asarray(x, dtype=np.float64)
    acted = sealed['acted']
    prime_total = point(windows.series(x_prime))
    x_acted_total = point(windows.series(np.where(acted, x, 0.0)))
    references = (('V_prime', sealed['first'], x_prime, prime_total),
                  ('V_double', sealed['second'], x, x_acted_total),
                  ('V', sealed['first'], x, x_acted_total))
    checks = {}
    for name, geometry, increment, total in references:
        sigma = geometry['sigma']
        expected = None
        if sigma is not None:
            contribution = point(windows.series(np.where(geometry['members'], increment, 0.0)))
            expected = contribution - sigma * total
        observed = result['terms'][name]['V']
        checks[name] = {'observed': observed, 'expected': expected, 'passed': close(observed, expected)}
    return checks

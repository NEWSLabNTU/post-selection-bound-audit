"""Pure hypothetical evidence gaps. No source of permissions, I/O or score values.

assess(shared, seeds) -> {'seeds': {seed: {section: Finding}}, 'merge': ...}
The registered roster is fixed. Use plain dicts, exact bool assertions, and tuples.
A missing fact is unknown. See examples.py for a complete fictional input.
"""
from typing import NamedTuple

ROSTER = ('06', '07', '08')
MODEL = 'NDPNet'
SMALL = (('N1', '0.1'), ('N1b', '0.1'), ('N2', '0.01'), ('N2', '0.1'))
CURVE = tuple((m, a) for m in ('N1', 'N1b') for a in ('0.3', '1.0', '3.0'))


class Finding(NamedTuple):
    state: str
    gaps: tuple


def _dict(value):
    return value if type(value) is dict else {}


def _name(value):
    return type(value) is str and bool(value.strip())


def _seq(value):
    return value if type(value) is tuple else ()


def _flags(data, prefix, fields):
    return [prefix + f for f in fields.split() if data.get(f) is not True]


def _result(gaps, state='covered'):
    return Finding('missing' if gaps and state == 'covered' else state,
                   tuple(dict.fromkeys(gaps)))


def _arm(key, allowed):
    return (type(key) is tuple and len(key) == 2 and
            all(type(k) is str for k in key) and key in allowed)


def _product(stock, key, seed, idx, category):
    # Explicit identity, independent of position. Index tokens are opaque strings.
    item = _dict(stock.get(key))
    prefix = f'{seed}.{category}.{key[0]}@{key[1]}.'
    if not item:
        return [prefix + 'absent'], None
    errors = _flags(item, prefix, 'sealed digest_bound')
    if category == 'small':
        errors += _flags(item, prefix, 'inventoried')
    token = idx.get(key)
    if not _name(token):
        errors.append(prefix + 'registered_index')
    elif sum(k[0] == key[0] and idx.get(k) == token for k in (SMALL if category == "small" else CURVE)) != 1:
        errors.append(prefix + 'ambiguous_index')
    if item.get('identity') != (MODEL, seed, *key, token):
        errors.append(prefix + 'identity')
    ref = item.get('ref')
    if not _name(ref):
        errors.append(prefix + 'named_binding')
        ref = None
    return errors, ref


def _inventory(data, idx):
    errors, seen, scopes = [], {}, {}
    for seed, row in data.items():
        stock = _dict(row.get('small'))
        if any(not _arm(k, SMALL) for k in stock):
            errors.append(seed + '.small.unregistered')
        scope = []
        for k in SMALL:
            gaps, ref = _product(stock, k, seed, idx, 'small')
            errors += gaps
            if ref is not None:
                if ref in seen:
                    errors.append(f'{seed}.small.duplicate_binding_with.{seen[ref]}')
                seen[ref] = seed
                scope.append((*k, idx.get(k), ref))
        scopes[seed] = tuple(scope)
    return errors, scopes


def _curve(row, seed, idx):
    # Only the previously named subset counts. Other inventory never enlarges it.
    stock = _dict(row.get('curve'))
    spec = _dict(row.get('scope'))
    keys = _seq(spec.get('arms'))
    errors = _flags(spec, seed + '.scope.', 'before_release independent')
    if not keys:
        errors.append(seed + '.scope.empty')
    scope, visited, refs = [], set(), set()
    for k in keys:
        if not _arm(k, CURVE) or k in visited:
            errors.append(seed + '.scope.invalid_arm')
            continue
        visited.add(k)
        gaps, ref = _product(stock, k, seed, idx, 'curve')
        errors += gaps
        if ref is not None:
            if ref in refs:
                errors.append(seed + '.scope.duplicate_binding')
            refs.add(ref)
            scope.append((*k, idx.get(k), ref))
    return errors, tuple(scope)


def _produce(row, seed, stage, prior, shared):
    rec = _dict(row.get(stage))
    prefix = seed + '.' + stage + '.'
    state = rec.get('state')
    gaps = prior + _flags(rec, prefix, 'permission')
    if state == 'interrupted':
        return _result(gaps + [prefix + 'interrupted'], 'stop')
    if stage == 'W19' and state == 'partial':
        # The applicability of an individual named block is checked below.
        return _result(gaps + [prefix + 'remaining_blocks'], 'partial')
    if state == 'completed':
        if rec.get('completion') != (MODEL, seed, stage):
            gaps.append(prefix + 'completion')
        return _result(gaps, 'unverified_completion' if gaps else 'completed')
    if state != 'pending':
        return _result(gaps + [prefix + 'state'], 'unknown')
    gaps += _flags(shared, 'model.', 'main_card_released')
    gaps += _flags(rec, prefix, 'capacity')
    return _result(gaps)


def _main(row, seed):
    state = row.get('t1')
    if state == 'interrupted':
        return _result([seed + '.T1.interrupted'], 'stop')
    if state != 'completed':
        return _result([seed + '.T1.success'], 'unknown')
    if row.get('usable') is False:
        return _result([seed + '.T1.failed_usability'], 'skip')
    return _result(_flags(row, seed + '.T1.', 'usable'))


def _read(row, seed, stage, prior, scope, gaps):
    rec = _dict(row.get(stage))
    prefix = seed + '.' + stage + '.'
    state = rec.get('state')
    issues = list(prior.gaps) + gaps
    # A planned entry is not an actual entry. Do not invent access on a skip.
    entry = rec.get('entry')
    if state == 'interrupted' or prior.state == 'stop':
        return _result(issues + [prefix + 'stop'], 'stop')
    if state == 'skipped' or prior.state == 'skip':
        if entry is not None or state == 'completed':
            return _result(issues + [prefix + 'conflict'], 'stop')
        if state == 'skipped' and not _name(rec.get('reason')):
            issues.append(prefix + 'omission_reason')
        return _result(issues + [prefix + 'omitted'], 'skip')
    if state not in ('pending', 'completed'):
        return _result(issues + [prefix + 'state'], 'unknown')
    binding = (MODEL, seed, stage, scope)
    if not scope or rec.get('release') != binding:
        issues.append(prefix + 'release')
    if state == 'pending':
        if entry is not None:
            return _result(issues + [prefix + 'unexpected_entry'], 'stop')
        if rec.get('entry_plan') != binding:
            issues.append(prefix + 'entry_plan')
        return _result(issues)
    if entry != binding:
        issues.append(prefix + 'entry')
    if rec.get('success') is not True:
        return _result(issues + [prefix + 'success'], 'stop')
    return _result(issues, 'unverified_completion' if issues else 'completed')


def _merge(data, findings, scopes, stage, arms):
    """Only gaps for interpretation / display. Never compute a subset mean."""
    out = {}
    for arm in arms:
        gaps = []
        for seed, row in data.items():
            proof = findings[seed][stage]
            if proof.state != 'completed':
                gaps += list(proof.gaps) + [seed + '.' + stage + '.not_completed']
            if arm not in [x[:2] for x in scopes[seed]]:
                gaps.append(seed + '.outside_original_scope')
            saved = _dict(_dict(row.get('saved')).get(arm))
            gaps += _flags(saved, seed + '.', 'permitted_keys permitted_scalars defined')
        out[arm] = _result(gaps)
    return out


def assess(shared, seeds):
    """Return a fresh diagnostic snapshot. No fact is carried to another call."""
    shared, seeds = _dict(shared), _dict(seeds)
    data = {s: _dict(seeds.get(s)) for s in ROSTER}
    idx = _dict(shared.get('original_indices'))
    model = _flags(shared, 'model.', 'exact_version integrity_clear')
    if set(seeds) - set(ROSTER):
        model.append('model.unregistered_seed')
    for s, row in data.items():
        if row.get('model_pass') != (MODEL, s, 'pass'):
            model.append(s + '.model_pass')
    inventory, small_scopes = _inventory(data, idx)
    base = _flags(shared, 'W15.', 'signed_disposition strict_ten_windows')
    result, curves = {}, {}
    for s, row in data.items():
        zero = _dict(row.get('zero'))
        common = base + _flags(zero, s + '.', 'original_zero')
        parts = {}
        for method in ('N1b', 'N2'):
            material = _dict(zero.get(method))
            miss = _flags(material, s + '.' + method + '.', 'R_path V configuration')
            if material.get('receipt') != (MODEL, s, method):
                miss.append(s + '.' + method + '.receipt')
            parts[method] = _result(common + miss)
        pre = list(parts['N1b'].gaps + parts['N2'].gaps)
        small = _produce(row, s, 'W17', pre, shared)
        after = [] if small.state == 'completed' else list(small.gaps) + [s + '.W17.completed']
        curve_prod = _produce(row, s, 'W19', after, shared)
        result[s] = {'W16': _result(pre), 'W16.N1b': parts['N1b'], 'W16.N2': parts['N2'],
                     'W17': small, 'W19': curve_prod, 'T1': _main(row, s)}
        if after:
            inventory.extend(after)
    for s, row in data.items():
        f = result[s]
        t3 = _read(row, s, 'T3', f['T1'], small_scopes[s], model + inventory)
        f['W18'] = t3
        gaps, curves[s] = _curve(row, s, idx)
        # A completed, authorized T3 is a separate dependency, never just T3 readiness.
        if t3.state != 'completed':
            gaps.append(s + '.T3.authorized_success')
        prod = f['W19']
        if prod.state == 'partial':
            gaps += [x for x in prod.gaps if x != s + '.W19.remaining_blocks']
            done = _dict(_dict(row.get('W19')).get('completed_blocks'))
            for m, a, token, ref in curves[s]:
                if done.get((m, a)) != (MODEL, s, 'W19', m, a, token, ref):
                    gaps.append(f'{s}.W19.{m}@{a}.completion')
        elif prod.state != 'completed':
            gaps += list(prod.gaps) + [s + '.W19.completed']
        f['W20'] = _read(row, s, 'T4', t3, curves[s], model + gaps)
    return {'seeds': result, 'model': _result(model), 'inventory': _result(inventory),
            'merge': {'interpretation': _merge(data, result, small_scopes, 'W18', SMALL),
                      'display_only': _merge(data, result, curves, 'W20', CURVE)}}

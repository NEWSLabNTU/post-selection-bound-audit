"""28J: decoded r4 projections -> 28I inputs. No I/O, execution or authorization."""
from collections import Counter
from copy import deepcopy
from typing import NamedTuple

LEVELS = {'N1': ('0.1', '0.3', '1.0', '3.0'), 'N1b': ('0.1', '0.3', '1.0', '3.0'),
          'N2': ('0.01', '0.1')}


class Arm(NamedTuple):
    key: tuple
    name: str
    index: str
    stock: str


def need(ok, cause):
    if not ok:
        raise ValueError(cause)


def arm(method, amplitude):
    need(type(method) is str and method in LEVELS, 'method')
    need(type(amplitude) in (float, int), 'amplitude')
    levels = LEVELS[method]
    hits = [v for v in levels if float(v) == amplitude]
    need(len(hits) == 1, 'amplitude')
    value = hits[0]
    return Arm((method, value), f'{method}_{amplitude:g}', str(levels.index(value)),
               'small' if method == 'N2' or value == '0.1' else 'curve')


def _occupancy(window):
    base, outside = window['roster'], window['outside']
    need(isinstance(base, (list, tuple)) and isinstance(outside, (list, tuple)), 'roster')
    n, L = len(base)-1, len(outside)
    need(0 <= n <= 31 and (not L or n == 31), 'K31')
    need('sdc_id' not in window or base[0] == window['sdc_id'], 'SDC')
    ids = tuple(base) + tuple(outside)
    need(len(set(ids)) == len(ids), 'duplicate actor')
    return n, L


def _formal(base, outside):
    """Reference order of shared_actions.actions, rehearsal=False. No observed facts."""
    yield 'S0', base, None, None
    for i in range(1, len(base)):
        yield f'D:{i}', base[:i]+base[i+1:], base[i], None
    for i in range(1, len(base)):
        for j, actor in enumerate(outside):
            yield f'R:{i}:{j}', base[:i]+base[i+1:]+(actor,), base[i], actor
    for i in range(1, len(base)):
        yield f'O:{i}', base[:i]+base[i+1:]+(base[i],), base[i], base[i]


def _n2_projection(predicted, moved):
    """Check the structure recoverable from keys alone, not real occupancy."""
    if not predicted or predicted[0] != 'S0':
        return False
    n = 0
    while n+1 < len(predicted) and predicted[n+1] == f'D:{n+1}':
        n += 1
    if n > 31 or moved != (('N2:window',) if n else ()):
        return False
    swaps = predicted[1+n:]
    if not swaps:
        return True
    if n != 31 or len(swaps) % n:
        return False
    L = len(swaps)//n
    return tuple(swaps) == tuple(f'R:{slot}:{j}' for slot in range(1,n+1) for j in range(L))


def keys(window, method, original_actions=None):
    """N2 takes full formal tuples before filtering. Preserve physical identities."""
    n, L = _occupancy(window)
    if method == 'N1':
        items = tuple(f'N1:{o}:{q}' for o in range(1, n+1) for q in range(L))
    elif method == 'N1b':
        items = tuple(f'N1b:{q}' for q in range(n*L))
    else:
        need(method == 'N2', 'method')
        need(original_actions is not None, 'actions')
        observed, items = iter(original_actions), []
        end = object()
        for reference in _formal(tuple(window['roster']), tuple(window['outside'])):
            actual = next(observed, end)
            need(isinstance(actual, (tuple, list)) and len(actual) == 4, 'actions')
            key, roster, outgoing, incoming = actual
            need(isinstance(roster, (list, tuple)) and
                 (key, tuple(roster), outgoing, incoming) == reference, 'actions')
            if not key.startswith('O:'):
                items.append(key)
        need(next(observed, end) is end, 'actions')
        return tuple(items), (('N2:window',) if n or L else ())
    return items, items


def layout(windows, method, actions=None):
    """Project ordered windows, not stream seed indices. The original subset order is input."""
    result = {}
    for w in windows:
        wid = w['window_id']
        need(wid not in result, 'duplicate window')
        result[wid] = keys(w, method, None if actions is None else actions.get(wid))
    return result


def check_keys(plan, rows, landed):
    """Compare projections (window_id,key) only. SQLite traversal order is immaterial."""
    for index, data, cause in ((0, rows, 'rows'), (1, landed, 'landed')):
        expected = Counter((w, k) for w, pair in plan.items() for k in pair[index])
        need(Counter(tuple(item) for item in data) == expected, cause)
    return tuple(sum(len(p[j]) for p in plan.values()) for j in (0, 1))


def check_timing(spec, plan, timing):
    """Timing lines may interleave other arms and window_setup. One target per position."""
    seen = set()
    ordered = tuple(plan)
    for rec in timing:
        if rec['arm'] != spec.name:
            continue
        j = rec['position']
        need(type(j) is int and 0 <= j < len(ordered) and j not in seen, 'position')
        need(rec['window_id'] == ordered[j], 'window_id')
        count = rec['forwards']
        need(type(count) is int and count == len(plan[ordered[j]][0]), 'forwards')
        seen.add(j)
    need(len(seen) == len(ordered), 'timing')
    return len(seen)


def _present(x):
    return type(x) is str and bool(x.strip())


def project(meta, receipt, expected, plan=None):
    """One arm from decoded producer metadata, receipt and an independent manifest projection.

    expected contains model, integer seed, product, amplitude, checkpoint_sha256,
    action_table_sha256, action_code_sha256, n0_sha256, windows and the producer's
    arms[name] summary. Values are compared, not authenticated. No seals inferred.
    """
    spec = arm(meta['product'], meta['amplitude'])
    need(meta['model'] == receipt['model'] == expected['model'] == 'ndpnet', 'model')
    need(meta['predictor'] == receipt['predictor'] == 'model', 'predictor')
    seed = meta['seed']
    need(type(seed) is type(receipt['seed']) is type(expected['seed']) is int and
         seed == receipt['seed'] == expected['seed'] and
         seed in (20261006, 20261007, 20261008), 'seed')
    need(arm(expected['product'], expected['amplitude']) == spec, 'arm')
    need(meta['stream_amplitude'] == meta['amplitude'], 'stream_amplitude')
    need(meta['batch'] == 'one item per model call', 'batch')
    if spec.key[0] == 'N2':
        need(meta.get('excluded_actions') == 'O', 'excluded_actions')
    for k in ('n0_sha256', 'action_code_sha256', 'action_table_sha256', 'checkpoint_sha256'):
        need(_present(expected.get(k)) and meta.get(k) == expected[k], k)
    need(receipt['n0_sha256'] == meta['n0_sha256'], 'receipt version')
    nwin = receipt['windows']
    need(type(nwin) is type(expected['windows']) is int and nwin == expected['windows']
         and nwin > 0, 'windows')
    record = receipt['arms'][spec.name]
    want = expected['arms'][spec.name]
    for k in ('rows','landed_rows','sqlite_bytes'):
        need(type(record[k]) is type(want[k]) is int and record[k] == want[k]
             and record[k] >= (1 if k == 'sqlite_bytes' else 0), k)
    need(_present(want.get('sha256')) and record['sha256'] == want['sha256'], 'sha256')
    if plan is not None:
        for predicted, moved in plan.values():
            if spec.key[0] == 'N2':
                need(_n2_projection(predicted, moved), 'plan arm')
            else:
                need(predicted == moved and all(k.startswith(spec.key[0] + ':')
                     for k in predicted), 'plan arm')
        need(len(plan) == nwin, 'windows')
        for j, k in enumerate(('rows','landed_rows')):
            need(record[k] == sum(len(pair[j]) for pair in plan.values()), 'planned '+k)
    return str(seed)[-2:], spec, record['sha256']


def wire(shared, seeds, meta, receipt, expected, *, inventory=None, plan=None):
    """Return new (shared,seeds) for ready.assess. No replacement of old entries.

    inventory is a separately supplied 28I evidence record whose ref here is the
    original digest token. Without it only identity/ref are projected. Flags are
    copied only when explicitly supplied with the same identity and token.
    """
    seed, spec, ref = project(meta, receipt, expected, plan)
    identity = ('NDPNet', seed, *spec.key, spec.index)
    g, rows = deepcopy(shared), deepcopy(seeds)
    indices = g.setdefault('original_indices', {})
    need(indices.setdefault(spec.key, spec.index) == spec.index, 'index conflict')
    stock = rows.setdefault(seed, {}).setdefault(spec.stock, {})
    item = stock.setdefault(spec.key, {'identity':identity, 'ref':ref})
    need(type(item) is dict, "binding")
    for record in (item, inventory):
        if record is None:
            continue
        need(record.get('identity') == identity and record.get('ref') == ref, 'binding')
    if inventory is not None:
        for name in ('sealed', 'digest_bound', 'inventoried'):
            if name in inventory:
                value = inventory[name]
                need(type(value) is bool and item.setdefault(name, value) is value, name)
    return g, rows

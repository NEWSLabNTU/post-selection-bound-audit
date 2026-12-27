"""MTR WOMD (241), CL1334 section B. CANDIDATE, not installed, issues nothing. Supersedes fields30.py (kept).
The whole statistics table of each seed, as JSON, for the private folder of the first read.
No statistic is computed here: the input is the table cl197_bootstrap returned. Two changes of form only:
  1. a cell with n <= 4 keeps n and nothing else (the rule of the NDPNet reader, cl1257_main/main.py:217);
  2. a number that is not finite is written as {"nonfinite": "inf" | "-inf" | "nan"}, so it cannot stop the write.
"""
import math

SEEDS = (20261006, 20261007, 20261008)
KEYS = tuple('alignment_%s_%s' % (g, k) for g in ('raw', 'abstain') for k in (
    'D', 'U1', 'U32', 'Uall', 'U1_minus_D', 'U32_minus_U1', 'Uall_minus_U32')) + (
    'R2', 'R2_above_09', 'holdout_R2', 'interaction_rms', 'W')
QUANTITIES = ('n', 'mean', 'ci95', 'median', 'q25', 'q75')
SMALL = 4


def plain(x):
    """JSON values only. Tuples become lists, keys become text."""
    if x is None or isinstance(x, (str, bool)):
        return x
    if isinstance(x, dict):
        out = {}
        for k, v in x.items():
            k = '|'.join(map(str, k)) if isinstance(k, tuple) else str(k)
            if k in out:
                raise ValueError('two keys with one name')
            out[k] = plain(v)
        return out
    if isinstance(x, (list, tuple)):
        return [plain(v) for v in x]
    if hasattr(x, 'tolist'):                    # numpy scalar or array
        return plain(x.tolist())
    if isinstance(x, int):
        return x
    if isinstance(x, float):
        return x if math.isfinite(x) else {'nonfinite': 'nan' if x != x else 'inf' if x > 0 else '-inf'}
    raise TypeError(type(x).__name__)


def back(x):
    """Inverse of plain for the non-finite numbers. Lists stay lists, text keys stay text."""
    if isinstance(x, dict):
        return float(x['nonfinite']) if set(x) == {'nonfinite'} else {k: back(v) for k, v in x.items()}
    return [back(v) for v in x] if isinstance(x, list) else x


def small(cell, count='n'):
    return isinstance(cell, dict) and count in cell and cell[count] <= SMALL


def mean(cells):
    """Mean of the per-seed ratios, unless a seed's own ratio is held back: it could be subtracted out again."""
    return None if any(small(c, 'used') for c in cells['per'].values()) else plain(cells['mean_of_ratios'])


def table(stats):
    """One seed. None stays None: the acceptance check must see that the seed is absent."""
    if stats is None:
        return None
    return {k: {'n': int(v['n'])} if small(v) else plain(v) for k, v in stats.items()}


def gate(g):
    return dict(n=int(g['n']), **{'pass': bool(g['pass'])}) if small(g) else plain(g)


def ratio(cell):
    """Item 12a, one seed. With four or fewer windows in the numerator only the counts stay."""
    return {k: int(cell[k]) for k in ('n', 'used', 'empty')} if small(cell, 'used') else plain(cell)


def record(result, paired=None):
    """The private aggregate. gates first and whole; the rest cannot remove them."""
    body = dict(line='MTR-F', content='whole statistics table of every registered seed, passing or not',
                small_cells='n <= 4: n only', seeds=list(SEEDS),
                gates={str(s): table(result.gates.get(s)) for s in SEEDS})
    try:
        i = result.internal
        more = dict(passers=plain(i['passers']), threshold=plain(result.threshold),
                    item_12a={'|'.join(k): dict(per={str(s): ratio(c) for s, c in v['per'].items()},
                                                mean_of_ratios=mean(v))
                              for k, v in i['ratio'].items()},
                    native_top1=plain(i.get('native27')),
                    certificate_received=sorted(int(s) for s in getattr(result, 'frozen_C', None) or {}),
                    certificate_failed=plain(getattr(result, 'certificate_failed', None)),
                    certificate_pairs=plain(paired))
    except Exception as e:
        more = dict(absent=type(e).__name__)
    return dict(body, beside_the_tables=more)


def missing(body, names):
    """What must be there and is not, and the cells held back for size. names: every name of the whole table."""
    absent, held = [], []
    gates = body.get('gates') or {}
    more = body.get('beside_the_tables') or {}
    seen = []
    for s in SEEDS:
        t = gates.get(str(s))
        if not t:
            absent.append((s, 'whole table'))
            continue
        if t in seen:
            absent.append((s, 'own table: it is the table of another seed'))
        seen.append(t)
        absent += [(s, k) for k in names if k not in t and k not in KEYS]
        absent += [(s, k + ': value beside a count of four or fewer') for k, c in t.items()
                   if k not in KEYS and small(c) and set(c) != {'n'}]
        for k in KEYS:
            c = t.get(k)
            if not isinstance(c, dict) or type(c.get('n')) is not int:
                absent.append((s, k))
            elif c['n'] <= SMALL:
                held.append((s, k, c['n']))
                if set(c) != {'n'}:
                    absent.append((s, k + ': value beside a count of four or fewer'))
            else:
                for q in QUANTITIES[1:]:
                    v = c.get(q)
                    v = v if q == 'ci95' and isinstance(v, list) and len(v) == 2 else [v]
                    if len(v) != (2 if q == 'ci95' else 1) or not all(
                            type(a) in (int, float) and math.isfinite(a) for a in v):
                        absent.append((s, k + '.' + q))
    passers = more.get('passers')
    if not isinstance(passers, list):
        absent.append(('beside the tables', 'passers'))
    elif passers:
        absent += [('beside the tables', k) for k in ('threshold', 'item_12a', 'native_top1') if not more.get(k)]
        if more.get('certificate_received') and not more.get('certificate_pairs'):
            absent.append(('beside the tables', 'certificate_pairs, although C was received'))
    return absent, held

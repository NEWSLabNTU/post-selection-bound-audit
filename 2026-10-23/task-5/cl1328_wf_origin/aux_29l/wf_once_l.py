"""Wayformer WOMD, 29L §2. One in-memory projection. No I/O and no source discovery.

Scope and Source are the independent one_pass_k objects. Source.take(fields) yields
(seed, passed, rows) in original seed order. A row is (original physical key, cells)
where cells has physical addresses, not a sequence of already named estimates.
Use indexed() at the existing decoder, before losing the b7 row. The outer custodian
authenticates the physical binding, permit, qualifiers, draw order, and the one use.
"""
from dataclasses import dataclass
import numpy as np
import one_pass_k as P
import ratio29 as R

K = P.K
need = P.need
# Zero-based positions in the existing WF tuple. Only the named offsets are accessed.
KEY, LENGTH, H = (11, 0), (11, 1), (11, 3)
CG, S, N6 = (10, 1), (10, 2), (10, 12)
B = (3, 'duals', 0, 0)
NR = ('nR',)
OFFSET = {'b7.key': KEY, 'b7.L': LENGTH, 'arms[2]': S, 'arms[12]': N6,
          'arms[1]': CG, 'baseline': B, 'nR': NR, 'b7[3]': H}
RATIO_FIELDS = frozenset(('b7.key', 'b7.L', 'arms[2]', 'arms[1]', 'b7[3]'))


def indexed(fields, keys, b7, arms, *, dual0=None, counts=None):
    """Yield sparse addressed rows from already held indexed views of ONE seed.

    keys is the original row binding for these physical views, possibly in a
    different order from Bound.axis.keys. Never derive a new reference from b7.
    dual0 is the indexed view of duals[0]. counts is the held legal R count by key.
    Neither is needed for A25 or for the ratio. No full-table decode here.
    """
    need(fields <= OFFSET.keys() and {'b7.key', 'b7.L', 'arms[2]', 'arms[12]'} <= fields,
         'wf-fields')
    n = len(keys)
    need(arms.shape == (n, 18), 'wf-arms')
    if 'baseline' in fields:
        need(dual0 is not None and dual0.shape == (n, 8), 'wf-duals')
    if 'nR' in fields:
        need(counts is not None and set(counts) == set(keys), 'wf-count-keys')
    size = 0
    for i, x in enumerate(b7):
        need(i < n, 'wf-rows')
        key = keys[i]
        values = {KEY: x[0], LENGTH: x[1], S: arms[i, 2], N6: arms[i, 12]}
        if 'arms[1]' in fields:
            values[CG] = arms[i, 1]
        if 'baseline' in fields:
            values[B] = dual0[i, 0]
        if 'nR' in fields:
            values[NR] = counts[key]
        if 'b7[3]' in fields:
            values[H] = x[3]
        size += 1
        yield key, values
    need(size == n, 'wf-rows')


@dataclass
class _Arms:
    """Sparse logical 18-column view for cell_k.wf_rows. No padding values."""
    data: list

    @property
    def shape(self):
        return len(self.data), 18

    def __getitem__(self, i):
        return self.data[i]


def _scalar(x):
    need(isinstance(x, (float, int, np.integer, np.floating)), 'wf-number')
    return K.scalar(x)


def _packets(bound, stream, fields, ratios):
    a = bound.axis
    pos = {k: j for j, k in enumerate(a.keys)}
    need(all(type(k) is str and k for k in a.keys), 'wf-axis')
    addresses = frozenset(OFFSET[q] for q in fields)
    lengths = {}
    packets = []
    for seed, passed, rows in stream:
        t = len(packets)
        need(t < len(a.seeds) and P.same(seed, a.seeds[t]) and
             type(passed) is bool and passed == a.passed[t], 'wf-seed')
        # Materialize only the small projection while this seed's view is valid.
        keys, arm, seen = [], [], set()
        base = [] if B in addresses else None
        counts = {} if NR in addresses else None
        for key, cells in rows:
            need(type(key) is str and key in pos and key not in seen, 'wf-keys')
            need(frozenset(cells) == addresses and
                 all(P.same(q, next(z for z in addresses if z == q)) for q in cells),
                 'wf-offsets')
            need(P.same(key, cells[KEY]), 'wf-physical-key')
            seen.add(key)
            l = K.integer(cells[LENGTH])
            need(l >= 0 and lengths.setdefault(key, l) == l, 'wf-L')
            keys.append((key, l))
            row = {2: _scalar(cells[S]), 12: _scalar(cells[N6])}
            if CG in addresses:
                row[1] = _scalar(cells[CG])
            arm.append(row)
            if base is not None:
                base.append(_scalar(cells[B]))
            if counts is not None:
                count = _scalar(cells[NR])
                # Only check existing counts. The pinned WF menu requires all
                # 31 replaceable slots when L>0. Never supply 31*L as a column.
                need(count.is_integer() and count >= 0 and (count > 0) == (l >= 1),
                     'wf-eligibility')
                need(count == 31 * l, 'wf-R-count')
                counts[key] = count
            if ratios is not None:
                h = _scalar(cells[H])
                need(h >= 0 and (l >= 1 or h == 0), 'wf-native-H')
                j = pos[key]
                ratios['W1_mm'][t, j] = row[2]
                ratios['CG_F0_increment_mm'][t, j] = row[1]
                ratios['H_native_mm'][t, j] = h
                ratios['replaceable'][t, j] = l >= 1
        need(seen == pos.keys(), 'wf-coverage')
        packets.append((seed, passed, (keys, _Arms(arm), base), counts))
    need(len(packets) == len(a.seeds), 'wf-seeds')
    return packets


def reduce_wf(scope, source, items, *, ratio=False):
    """Return only A25/N6 and/or A27, plus optional ratio29 aggregate or missing.

    The ratio must be explicitly in scope.items as 'ratio'. Its additional
    physical field is 'b7[3]'. It can ride only on an existing A25/A27 call.
    Missing inventory is resolved before take. A mismatch after take is fatal.
    """
    items = frozenset(items)
    need(scope.bound.axis.model == 'Wayformer' and items and
         items <= {'A25', 'A27'} and type(ratio) is bool, 'wf-purpose')
    need(not ratio or 'ratio' in scope.items, 'wf-ratio-purpose')
    a = scope.bound.axis
    missing = RATIO_FIELDS - (scope.fields & source.held)
    ratios = None
    used = False

    def take(fields):
        nonlocal used, ratios
        need(not used, 'wf-consumed')
        used = True
        if ratio and not missing:
            fields = fields | RATIO_FIELDS
            shape = (len(a.seeds), len(a.keys))
            ratios = {q: np.empty(shape, dtype=bool if q == 'replaceable' else np.float64)
                      for q in ('W1_mm', 'CG_F0_increment_mm', 'H_native_mm', 'replaceable')}
        need(fields <= source.held and fields <= scope.fields and fields <= OFFSET.keys(),
             'wf-scope')
        return _packets(scope.bound, source.take(fields), fields, ratios)

    # 28K checks the independent bound, exact seeds, gate and original draw
    # multiplicities. It requests once, or not at all when both branches lack inputs.
    out = P.reduce_once(scope, P.Source(source.bound, source.held, take), items)
    if ratio:
        if not used:
            out['ratio'] = dict(missing='no-shared-projection')
        elif missing:
            out['ratio'] = dict(missing=tuple(sorted(missing)))
        else:
            def column(name):
                return R.Column(scope.bound.batch, a.model, a.keys, a.seeds, a.passed,
                                name, ratios[name])
            out['ratio'] = R.ratio(scope.bound, column('W1_mm'), column('CG_F0_increment_mm'),
                                   column('H_native_mm'), column('replaceable'))
    return out

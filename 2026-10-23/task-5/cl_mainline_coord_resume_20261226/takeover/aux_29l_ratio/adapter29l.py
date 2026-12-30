"""29L. Attach the optional estimate without changing 28K's decoder request.

The custodian binds scope, single-use source and pre-existing native column
independently. No opening, sampling, oracle reconstruction or new permissions.
"""
from dataclasses import dataclass
import numpy as np
import one_pass_k as K
import cell_k as C
import ratio29 as R

need = K.need
TAG = 'S-CG_over_native_H'
FIELD = {'AutoBot': 'window_quantities.H_top1', 'Wayformer': 'b7.row[3]'}
DEFINITION = 'max(0, S0_ADE - min_R_ADE)'


@dataclass(frozen=True)
class Existing:
    bound: K.Bound
    field: str
    unit: str
    definition: str
    origin: str  # externally checked, not established by this module


class Captured:
    def __init__(self, bound):
        self.bound = bound
        self.rows = []

    def take(self, source, fields):
        # Unmodified fields. No callback to ask for H even when declared.
        packets = source.take(fields)
        if not set(K._COLUMNS[self.bound.axis.model][1].split()) <= fields:
            return packets
        return tuple(self.wrap(*p) for p in packets)

    def wrap(self, seed, passed, payload, counts):
        seen = {}
        self.rows.append((seed, passed, seen))
        if self.bound.axis.model == 'AutoBot':
            rows = self.ab(payload, seen)
        else:
            b7, arms, baseline = payload
            need(type(arms) is np.ndarray and
                 type(baseline) in (np.ndarray, tuple, list), 'wf-memory')
            rows = (Buffered(self.wf(b7, arms, baseline, seen), len(b7)),
                    arms, baseline)
        return seed, passed, rows, counts

    def save(self, seen, key, row, h):
        need(type(key) is str and key not in seen, 'key')
        b, w1, _, cg, own, _, _ = C.project(self.bound.axis.model, row, True, False)
        seen[key] = (w1, cg - b, C.scalar(h), own)

    def ab(self, rows, seen):
        for row in rows:
            # Attached by the original decoder ONLY if this table is in use.
            need(type(row) is dict and type(row.get('window_quantities')) is dict,
                 'ab-buffer')
            q = row['window_quantities']
            key = row['scenario_id']
            need(K.same(q['window_id'], key), 'window-key')
            need(C.integer(q['L_w']) >= 0 and (C.integer(q['L_w']) >= 1) == bool(C.integer(row['replaceable'])),
                 'window-support')
            self.save(seen, key, row, q['H_top1'])
            yield row

    def wf(self, rows, arms, baseline, seen):
        for j, x in enumerate(rows):
            # Only 0,1,3 are consumed. Slot 2 is not the oracle.
            need(type(x) in (tuple, list) and len(x) >= 4, 'b7-buffer')
            key, length = x[0], x[1]
            need(C.integer(length) >= 0, 'b7-L')
            self.save(seen, key, (C.integer(length), arms[j], baseline[j]), x[3])
            yield key, length

    def result(self):
        a = self.bound.axis
        if not self.rows:
            return dict(missing='no-paired-projection')
        need(K.same(tuple(s for s,p,r in self.rows), a.seeds), 'seeds')
        need(K.same(tuple(p for s,p,r in self.rows), a.passed), 'gates')
        data = []
        for _, _, rows in self.rows:
            need(set(rows) == set(a.keys), 'coverage')
            data.append(tuple(zip(*(rows[key] for key in a.keys))))
        def column(i, field):
            return R.Column(self.bound.batch, a.model, a.keys, a.seeds, a.passed,
                            field, np.asarray([x[i] for x in data]))
        return R.ratio(self.bound, column(0, 'W1_mm'), column(1, 'CG_F0_increment_mm'),
                       column(2, 'H_native_mm'), column(3, 'replaceable'))


class Buffered:
    def __init__(self, rows, size):
        self.rows, self.size = rows, size

    def __len__(self):
        return self.size

    def __iter__(self):
        return self.rows


def reduce_once(scope, source, items, *, support=None, existing=None):
    """Call instead of, never after, one_pass_k.reduce_once.

    None means no admissible H column: retain 28K subtables unchanged.
    A contradictory binding is an error, never converted to absence.
    """
    captured = None
    original = source
    if existing is not None:
        K._match(scope.bound, existing.bound)
        m = scope.bound.axis.model
        need(m in FIELD and existing.field == FIELD[m], 'native-field')
        need(TAG in scope.items and existing.field in scope.fields and
             existing.field in source.held, 'column-right')
        need(existing.unit == 'mm' and existing.definition == DEFINITION, 'native-scale')
        need(existing.origin == 'held-in-same-decoded-buffer', 'extra-source')
        captured = Captured(scope.bound)
        original = K.Source(source.bound, source.held, lambda fields: captured.take(source, fields))
    out = K.reduce_once(scope, original, items, support=support)
    out[TAG] = captured.result() if captured else dict(missing='H_native_mm')
    return out

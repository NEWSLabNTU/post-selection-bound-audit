"""Narrow Wayformer A24 callback for a single, externally verified memory loan.

lookup(seed, path) returns Cells from the corresponding original row. The
read-only F accessor is at(offset, name), the J accessor is at(offset).
These are scalar projections of independently held columns, never readers of
a mixed record. Provenance, legal possession and loan lifetime stay external.
"""
from dataclasses import dataclass, replace
import numpy as np
import join_wf_q as q


@dataclass(frozen=True)
class Cells:
    seed: str
    source_sha: str              # original INDEX or original J source, independently observed
    path: tuple                  # ('windows', F ordinal, 'actions') or (9, b7 ordinal, 2)
    key: str
    menu_ref: str
    count: int                   # whole original physical block length, including D
    member: object               # F member locator for F, None for J
    at: object                   # only the holder can supply this approved scalar capability


def _address(seed):
    # Metadata only. J ordinals include windows with no replacements.
    q.need(type(seed.errors) is tuple, 'metadata')
    indexed = []
    for i, pair in enumerate(seed.errors):
        q.need(type(pair) is tuple and len(pair) == 2 and pair[1] is None
               and type(pair[0]) is q.m.Window, 'metadata-only')
        w = pair[0]
        indexed.append((w, (9, i, 2) if w.eligible else None))
    return replace(seed, errors=tuple(indexed))


class _Loan(q._Holder):
    def __init__(self, expected, held, lookup):
        q.need(callable(lookup) and held.physical is None and callable(held.member_bytes),
               'single-route')
        self.lookup = lookup
        super().__init__(expected, replace(held, physical=self._actions,
                         seeds=tuple(_address(s) for s in held.seeds)))
        self.by_f = {(name, i): (key, wid) for name, (s, _, _) in self.tables.items()
                     for i, key, wid, _, _, _ in s.members}

    def _reader(self, seed, digest, path, w, member):
        cells = self.lookup(seed, path)
        q.need(type(cells) is Cells and callable(cells.at) and
               q.same((cells.seed, cells.source_sha, cells.path, cells.key,
                       cells.menu_ref, cells.count, cells.member),
                      (seed, digest, path, w.key, w.menu_ref, w.action_count, member)),
               'row-binding')
        return cells.at

    def _actions(self, seed, i):
        # Called only by the original route after removing this key from loc.
        key, wid = self.by_f.pop((seed, i))
        s, rows, _ = self.tables[seed]
        w = rows[key][0]
        at = self._reader(seed, s.observed[1], ('windows', i, 'actions'), w, wid)
        actions = []
        for pos in q.m.physical('Wayformer', w):
            kind, slot, candidate = at(pos, 'kind'), at(pos, 'slot'), at(pos, 'candidate')
            q.need(type(kind) is str and type(slot) is int and type(candidate) is int,
                   'action-type')
            actions.append((pos, kind, slot, candidate))
        # wf_a24_p._rows compares the observed actions before asking for J.
        return key, wid, w.menu_ref, tuple(actions)

    def take_error(self, seed, key):
        row = self.pending
        q.need(type(row) is tuple and len(row) == 6 and q.same(row[:2], (seed, key)),
               'J-order')
        self.pending = ()         # terminal on any failure before the shard handoff
        _, _, wid, stamp, w, path = row
        s = self.tables[seed][0]
        at = self._reader(seed, s.original[1], path, w, None)
        positions = q.m.physical('Wayformer', w)
        values = np.empty(len(positions), dtype=np.float64)
        for j, pos in enumerate(positions):
            value = at(pos)
            q.need((type(value) is float or isinstance(value, np.floating))
                   and np.isfinite(value) and value >= 0, 'J-scalar')
            values[j] = value
        q.need(np.isfinite(values).all(), 'J-range')
        values.flags.writeable = False
        self.pending = (seed, wid)
        return q.m.Field(stamp, positions, 'error_mm', values)

    def finish(self):
        super().finish()
        q.need(not self.by_f, 'remaining-actions')


def wayformer(expected, inventory, lookup):
    """Sole aggregate entry. Supply q.Held with physical=None and (Window,None) metadata."""
    q.need(type(inventory) is q.Held and type(inventory.seeds) is tuple
           and len(inventory.seeds) == 3 and all(type(s) is q.Seed and
           len(s.errors) == 5858 for s in inventory.seeds), 'cohort')
    q._check_origin(inventory)
    loan = _Loan(expected, inventory, lookup)
    result = q.p.wayformer(expected, loan.source, loan.scope, loan)
    loan.finish()
    return result

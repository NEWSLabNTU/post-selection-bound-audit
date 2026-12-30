"""W05/28H. Symbolic, in-memory consumer. No file/score/permission interface.

Use the two original paper modules as loaded in accept28h.py. The paper run
covers all shares for plumbing only. It specifies no real read grouping.
"""
from collections import namedtuple

# A route is (paper seed, method, method-local index, literal amplitude label).
Delivery = namedtuple("Delivery", "route share batches")
Stamp = namedtuple("Stamp", "route ordinal recording_id window_id share_row batch store")
Batch = namedtuple("Batch", "stamp values")
Symbol = namedtuple("Symbol", "origin key")  # a q or a five-field action, no payload

Seed = namedtuple("Seed", "seed shares")
Part = namedtuple("Part", "route windows")
Visit = namedtuple("Visit", "ordinal recording_id window_id k L share_row n2_directions calls")
Call = namedtuple("Call", "stamp actions")
Single = namedtuple("Single", "value position q repeat move")
Joint = namedtuple("Joint", "value position q moves")
Menu = namedtuple("Menu", "value position kind slot candidate object_id candidate_id")


def require(ok, code):
    if not ok:
        raise ValueError(code)


def same(actual, wanted):
    """Exact paper identity, including integer positions versus booleans."""
    if type(actual) is not type(wanted):
        return False
    if isinstance(wanted, tuple):
        return len(actual) == len(wanted) and all(same(x, y) for x, y in zip(actual, wanted))
    return actual == wanted


def bind_batches(share, batches):
    """Pair each independently stamped symbol with its original index entry."""
    require(type(batches) is tuple, "BATCHES")
    route = share[:4]
    physical = share.method == "N2"
    j = 0
    visits = []
    for w in share.windows:
        groups = []
        for start in range(0, len(w.entries), 128):
            entries = w.entries[start:start+128]
            expected = Stamp(route, w.ordinal, w.recording_id, w.window_id, w.share_row,
                             entries[0].position.batch, "full" if physical else "xy30")
            require(j < len(batches) and type(batches[j]) is Batch, "BATCH_COVERAGE")
            block = batches[j]
            j += 1
            require(same(block.stamp, expected), "BATCH_IDENTITY")
            require(type(block.values) is tuple and len(block.values) == len(entries),
                    "ACTION_COVERAGE")
            for value, entry in zip(block.values, entries):
                require(type(value) is Symbol and same(value.origin, expected), "VALUE_ORIGIN")
                require(same(value.key, entry[1:] if physical else entry.q), "VALUE_KEY")
            groups.append((block, entries))
        visits.append((w, tuple(groups)))  # includes N1/N1b gaps with no group
    require(j == len(batches), "BATCH_COVERAGE")
    return tuple(visits)


def prepare(full, deliveries, aw2, index):
    """Check every declared share and inner value before the first consumer call."""
    require(type(full) is tuple and full and type(deliveries) is tuple, "PAPER_ONLY")
    expected = tuple((s, m, a, tag) for s in aw2.SEEDS
                     for m in ("N1", "N1b", "N2")
                     for a, tag in enumerate(aw2.METHODS[m]))
    bound = {}
    for packet in deliveries:
        require(type(packet) is Delivery and any(same(packet.route, x) for x in expected),
                "ROUTE")
        route, raw, batches = packet
        require(route not in bound, "DUPLICATE_SHARE")
        require(type(raw) is tuple and len(raw) == 5 and same(raw[:4], route), "SHARE_ORIGIN")
        require(type(raw[4]) in (tuple, list) and all(type(row) is dict and set(row) ==
                {"window_id", "keys", "occupancy", "L", "n_angles", "batches"} for row in raw[4]),
                "PAPER_FIELDS")
        share = index.paper_index(full, raw, aw2)
        bound[route] = bind_batches(share, batches)
    require(len(bound) == len(expected), "MISSING_SHARE")
    return expected, bound


class SymbolConsumer:
    """Each method receives just one checked, nonempty, in-window block."""
    def n1(self, block, entries):
        return tuple(Single(v, e.position, e.q, e.repeat, e.moves[0])
                     for v, e in zip(block.values, entries))

    def n1b(self, block, entries):
        return tuple(Joint(v, e.position, e.q, e.moves)
                     for v, e in zip(block.values, entries))

    def n2(self, block, entries):
        return tuple(Menu(v, e.position, e.kind, e.slot, e.candidate, e.object_id, e.candidate_id)
                     for v, e in zip(block.values, entries))

    def consume(self, full, deliveries, aw2, index):
        order, bound = prepare(full, deliveries, aw2, index)
        handlers = {"N1": self.n1, "N1b": self.n1b, "N2": self.n2}
        results = []
        for seed in aw2.SEEDS:
            parts = []
            for route in order:
                if route[0] != seed:
                    continue
                handler = handlers[route[1]]
                windows = []
                for w, groups in bound[route]:
                    calls = tuple(Call(b.stamp, handler(b, entries)) for b, entries in groups)
                    windows.append(Visit(w.ordinal, w.recording_id, w.window_id, w.k, w.L,
                                         w.share_row, w.n2_directions, calls))
                parts.append(Part(route, tuple(windows)))
            results.append(Seed(seed, tuple(parts)))
        return tuple(results)

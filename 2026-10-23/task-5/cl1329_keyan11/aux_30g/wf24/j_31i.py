"""A24 J, in the original Wayformer holder. No opener, sink or whole-object decoder."""
from dataclasses import replace
from hashlib import sha256
from math import isfinite
from struct import unpack_from

from wf_site_l import Cursor, N
import wf_cells_q5 as q5

q = q5.q
need = q.need


def _locations(raw, seed, s):
    # The issuer bound the seed, gate, draw pair and full menu commitments
    # independently. Never obtain these from the F request or from a fresh digest.
    size, digest, mark = s.original
    need(type(raw) is bytes and len(raw) == size == mark[2] and
         sha256(raw).hexdigest() == digest, 'J-source')
    c = Cursor(raw)
    layout = []
    keys = []
    for tag in c.sequence(b't', 12):
        if tag == 9:
            for _ in c.sequence(b'l', N):
                for field in c.sequence(b't', 6):
                    if field == 2:
                        base, dtype, shape = c.array()
                        need(len(shape) == 1 and dtype.str in ('<f8', '>f8', '<f4', '>f4'),
                             'J-layout')
                        fmt = dtype.str[0] + ('d' if dtype.itemsize == 8 else 'f')
                        layout.append((base, dtype.itemsize, fmt, shape[0]))
                    else:
                        c.skip()
        elif tag == 11:
            for _ in c.sequence(b't', N):
                for field in c.sequence(b't', 6):
                    if field == 0:
                        key = c.scalar()
                        need(type(key) is str and key, 'J-key')
                        keys.append(key)
                    else:
                        c.skip()
        else:
            c.skip()
    need(c.pos == c.end and c.block == size and len(set(keys)) == N, 'J-boundary')
    need(len(s.errors) == N and all(type(w) is q.m.Window and v is None
                                    for w, v in s.errors), 'J-metadata')
    by_key = {w.key: w for w, _ in s.errors}
    need(set(by_key) == set(keys), 'J-support')
    rows = []
    left = {}
    for i, key in enumerate(keys):
        w = by_key[key]
        q.m.physical('Wayformer', w)
        need(layout[i][3] == w.action_count, 'J-whole-block')
        rows.append((w, None))
        if w.eligible:
            left[(9, i, 2)] = (w, layout[i])
    return replace(s, errors=tuple(rows)), left


def _cells(raw, seed, pin, path, w, layout):
    base, stride, fmt, count = layout
    positions = iter(q.m.physical('Wayformer', w))

    def at(pos):
        # No view of the whole vector. The first offset is zero, then 1+n
        # through count-1. The intervening deletion rows are never fetched.
        need(type(pos) is int and 0 <= pos < count and pos == next(positions, None),
             'J-position')
        value, = unpack_from(fmt, raw, base + pos*stride)
        need(isfinite(value) and value >= 0, 'J-scalar')
        return value

    return q5.Cells(seed, pin, path, w.key, w.menu_ref, count, None, at)


def wayformer(expected, inventory, lookup_f, reader):
    """One Q5 call. reader is the original in-domain single-use Local.get owner."""
    need(type(inventory) is q.Held and type(inventory.seeds) is tuple and
         len(inventory.seeds) == 3 and inventory.physical is None, 'J-inventory')
    q._check_origin(inventory)
    sources, seeds = {}, []
    for seed, s in zip(q.SEEDS, inventory.seeds):
        need(type(s) is q.Seed and s.number == int(seed) == s.f_number and s.gate is True,
             'J-seed')
        size, pin, mark = s.original
        raw = reader.get(seed+'wf', [size, pin, list(mark)])
        ordered, pending = _locations(raw, seed, s)
        seeds.append(ordered)
        sources[seed] = raw, pin, pending

    def lookup(seed, path):
        if path[0] == 'windows':
            return lookup_f(seed, path)
        data, pin, pending = sources[seed]
        need(path in pending, 'J-origin')
        w, layout = pending.pop(path)
        return _cells(data, seed, pin, path, w, layout)

    result = q5.wayformer(expected, replace(inventory, seeds=tuple(seeds)), lookup)
    need(all(not pending for _, _, pending in sources.values()), 'J-unused')
    return result

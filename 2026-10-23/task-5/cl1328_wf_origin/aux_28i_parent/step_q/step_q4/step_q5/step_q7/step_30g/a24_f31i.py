"""A24_WF_31I01. Single call inside the original authorized holder.

Seed.errors contains the independently registered (Window, None) records,
including original full menu commitments, before either physical source.
Seed.members is built here, never taken from the request. No mapping leaves
the call. The holder owns the F Members and the scoring owner's Local reader.
"""
from dataclasses import replace
import json
import re

from a24_f31 import _WINDOW, _columns, Cells, q
from a24_g import Registered
import j_31i as scoring
from wf_site_l import _STRING, N


_PIN = re.compile(rb'"([0-9a-f]{64})"')
_DAY = b',"vehicle_day":'
_WID = b',"window_id":'
_SHARD = b',"shard_sha256":'


def _index(raw, menus):
    # P5X passes the scenario key as vehicle_day. Do not open the separate
    # key object. Delimiters below have unescaped quotes in canonical JSON.
    starts = [m.end() for m in _WINDOW.finditer(raw)]
    q.need(len(starts) == len(menus) == N, 'F-axis')
    starts.append(len(raw))
    seen, ids, selected, offsets = set(), set(), [], {}
    for j, begin in enumerate(starts[:-1]):
        limit = starts[j + 1]
        end = raw.find(b'],"batches":', begin, limit)
        day = raw.find(_DAY, end, limit) if end > begin else -1
        q.need(day > end > begin, 'F-window')
        token = _STRING.match(raw, day + len(_DAY), limit)
        q.need(token is not None and raw.startswith(_WID, token.end(), limit), 'F-day')
        key = json.loads(token[0])
        q.need(key in menus and key not in seen, 'F-unique-key')
        seen.add(key)
        w = menus[key]
        count = raw.count(b'{"candidate":', begin, end)
        q.need(count == w.action_count, 'F-whole-block')
        if not w.eligible:
            continue
        shard = raw.find(_SHARD, end, day)
        q.need(shard > end, 'F-shard')
        pin = _PIN.match(raw, shard + len(_SHARD), day)
        wid = _PIN.match(raw, token.end() + len(_WID), limit)
        q.need(pin is not None and wid is not None and wid[1] not in ids and
               raw.startswith(b',"slot_ids":', pin.end(), day) and
               raw.startswith(b'}', wid.end(), limit), 'F-member')
        ids.add(wid[1])
        # Only the registered menu reference is shared. F supplies its own
        # ordinal, key, member, count and pin. _rows checks the observed order.
        row = (j, key, wid[1].decode('ascii'), w.menu_ref, count, pin[1].decode('ascii'))
        selected.append(row)
        offsets[j] = (row, begin, end)
    q.need(seen == menus.keys(), 'F-coverage')
    return tuple(selected), offsets


def wayformer(expected, inventory, members, reader):
    """One Registered.receive. Never also call scoring.wayformer or OriginalF."""
    q.need(type(inventory) is q.Held and inventory.physical is None and
           type(inventory.seeds) is tuple and len(inventory.seeds) == 3 and
           type(expected) is q.m.entry29l.Header and expected.model == 'Wayformer'
           and scoring.q is q, 'A24-holder')
    q._check_origin(inventory)
    f_source, j_source, seeds = {}, {}, []
    for seed, s in zip(q.SEEDS, inventory.seeds):
        q.need(type(s) is q.Seed and s.number == s.f_number == int(seed) and s.gate is True
               and type(s.f_commit) is tuple and len(s.f_commit) == 4
               and all(map(q._pin, s.f_commit)) and s.f_commit[3] == inventory.cache_sha
               and q.same(s.observed, s.f_commit + (s.f_commit[0],))
               and q.same(s.layout, ('cl787-ledger-v1','formal',128,'full',31,32,'Wayformer',150)),
               'F-commit')
        q.need(type(s.errors) is tuple and len(s.errors) == N, 'F-registry')
        menus = {}
        for w, value in s.errors:
            q.need(type(w) is q.m.Window and value is None and w.key not in menus, 'F-menu')
            q.m.physical('Wayformer', w)
            menus[w.key] = w
        q.need(set(expected.keys) == menus.keys(), 'F-original-keys')
        index_pin = s.f_commit[1]
        raw = members._bytes('ledger-index', seed + '/ledger/INDEX.json', index_pin)
        selected, offsets = _index(raw, menus)
        f_source[seed] = raw, index_pin, offsets
        del raw
        # The scoring owner's own _locations observes b7 order and matches
        # the complete key set to the registry before any J scalar is fetched.
        size, pin, mark = s.original
        buf = reader.get(seed + 'wf', [size, pin, list(mark)])
        ordered, pending = scoring._locations(buf, seed, s)
        j_source[seed] = buf, pin, pending
        del buf
        seeds.append(replace(ordered, members=selected))

    ticket = None

    def f_at(seed, j):
        nonlocal ticket
        data, digest, left = f_source[seed]
        q.need(ticket is None and j in left, 'F-ordinal')
        (actual, key, wid, menu, count, pin), begin, end = left.pop(j)
        ticket = (seed, wid + '.npz', pin)
        return Cells(seed, digest, ('windows', actual, 'actions'), key, menu, count,
                     wid, _columns(data, begin, end, count))

    def j_at(seed, i):
        data, digest, left = j_source[seed]
        path = (9, i, 2)
        q.need(path in left, 'J-origin')
        w, layout = left.pop(path)
        return scoring._cells(data, seed, digest, path, w, layout)

    def member_bytes(seed, basename):
        nonlocal ticket
        prior, ticket = ticket, None
        q.need(prior is not None and prior[:2] == (seed, basename), 'F-shard-order')
        return members._bytes('trajectory', seed + '/ledger/' + basename, prior[2])

    held = replace(inventory, seeds=tuple(seeds), member_bytes=member_bytes)
    result = Registered(expected, held, f_at=f_at, j_at=j_at).receive()
    q.need(ticket is None and all(not left for source in (f_source, j_source)
                                 for _, _, left in source.values()), 'A24-closure')
    return result

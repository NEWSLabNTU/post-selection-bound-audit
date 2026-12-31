"""F side of the original A24 Registered loan. No path or file opener.

The original holder supplies A24-authorized Members and independent Seed.members
observations from the pinned F writer. Neither the J row nor an expected menu is
a source of F ordinals, window bindings, or shard commitments.
"""
import re

from wf_cells_q5 import Cells, q


# storage.canonical writes sorted, compact JSON. Each marker begins with
# punctuation and an unescaped quote, so it cannot match inside an ID string.
_WINDOW = re.compile(rb'\{"actions":\[')
_ACTION = re.compile(rb'\{"candidate":')
_CANDIDATE = re.compile(rb'\{"candidate":(-1|0|[1-9][0-9]*),"candidate_id":')
_KIND = re.compile(rb',"kind":"(S0|R)","object_id":')
_SLOT = re.compile(rb',"slot":(-1|0|[1-9][0-9]*)\}')


def _columns(raw, begin, end, count):
    starts = [m.start() for m in _ACTION.finditer(raw, begin, end)]
    q.need(len(starts) == count and starts[0] == begin, 'F-block')
    starts.append(end + 1)
    # The existing port asks for kind, slot, candidate at S0 then every R.
    # With outside candidates, Wayformer has 31 occupied non-ego slots.
    def values():
        for pos in range(count):
            if 0 < pos <= 31:
                continue
            lo, hi = starts[pos], starts[pos + 1] - 1
            candidate = _CANDIDATE.match(raw, lo, hi)
            kind = _KIND.search(raw, lo, hi)
            slot = _SLOT.search(raw, lo, hi)
            q.need(candidate and kind and slot and candidate.end() < kind.start()
                   and kind.end() < slot.start() and slot.end() == hi, 'F-columns')
            yield pos, 'kind', kind[1].decode('ascii')
            yield pos, 'slot', int(slot[1])
            yield pos, 'candidate', int(candidate[1])

    stream = values()

    def at(pos, field):
        item = next(stream, None)
        q.need(item is not None and item[:2] == (pos, field), 'F-column-order')
        return item[2]
    return at


class OriginalF:
    """Use f_at and member_bytes together in one admitted statistics process."""

    def __init__(self, seeds, members):
        self._take = members._bytes
        self._seeds = iter(seeds)
        self._seed = self._pending = self._raw = None
        self._rows = {}

    def f_at(self, seed, j):
        q.need(self._pending is None and seed in q.SEEDS, 'F-sequence')
        if seed != self._seed:
            s = next(self._seeds, None)
            q.need(not self._rows and type(s) is q.Seed and s.f_number == s.number == int(seed)
                   and s.observed[1] == s.f_commit[1], 'F-source')
            self._rows = {n: (key, wid, menu, count, pin)
                          for n, key, wid, menu, count, pin in s.members}
            q.need(j in self._rows and len(self._rows) == len(s.members), 'F-members')
            self._seed, self._pin = seed, s.f_commit[1]
            self._raw = self._take('ledger-index', seed + '/ledger/INDEX.json', self._pin)
            self._offsets = [m.end() for m in _WINDOW.finditer(self._raw)]
            q.need(len(self._offsets) == len(s.errors), 'F-axis')
        q.need(j in self._rows and 0 <= j < len(self._offsets), 'F-ordinal')
        key, wid, menu, count, pin = self._rows.pop(j)
        begin = self._offsets[j]
        limit = self._offsets[j + 1] if j + 1 < len(self._offsets) else len(self._raw)
        end = self._raw.find(b'],"batches":', begin, limit)
        q.need(end > begin, 'F-actions')
        at = _columns(self._raw, begin, end, count)
        self._pending = (seed, wid + '.npz', pin)
        if not self._rows:
            self._raw = None
        return Cells(seed, self._pin, ('windows', j, 'actions'), key, menu, count, wid, at)

    def member_bytes(self, seed, basename):
        pending, self._pending = self._pending, None
        q.need(pending is not None and pending[:2] == (seed, basename), 'F-shard-order')
        return self._take('trajectory', seed + '/ledger/' + basename, pending[2])

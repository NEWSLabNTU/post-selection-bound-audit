"""P09/241 in-process producer adapter. No source discovery, IO or authentication.

The owner supplies authenticated Pairs callback references and the original
live stream under its exclusive generation lock. Neither this adapter nor its
caller may reconstruct a stream from a completed run. Only the original
writer owns the physical lease, attempt, capture and output protocol.
"""
from hashlib import sha256
from threading import Lock


class Stop(RuntimeError):
    pass


def need(ok, why):
    if not ok:
        raise Stop(why)


def from_staging(binding, staged, sealed):
    """Project in-memory references after trusted completion of the original Pairs.

    staged: ordered (pair, package, write_one_return) from that single staging.
    sealed: (pins, day_bytes, day_sha) from seal, with the original binding
    argument omitted. The custodian independently verifies that these all
    belong to binding.package. A digest match here does not establish authority.
    """
    pins, day, day_sha = sealed
    need(type(day) is bytes and sha256(day).hexdigest() == day_sha == binding.day,
         'day binding')
    need(type(pins) is tuple and type(staged) is tuple and
         len(staged) == len(pins) == len(binding.systems) == 3, 'staging count')
    packs = {}
    for expected, pin, source in zip(binding.systems, pins, staged):
        pair, package, written = source
        seed, index = expected
        need(type(seed) is int and type(pair) is tuple and pair == expected and
             type(pair[0]) is int and seed not in packs, 'staging order')
        need(type(written) is str and len(written) == 64 and
             all(c in '0123456789abcdef' for c in written) and
             pin == (seed, index, written), 'member commitment')
        need(type(package['system']) is int and package['system'] == seed and
             package['ledger_sha'] == index, 'staging identity')
        packs[seed] = package
    return packs, day


def _deliver(push, record, i, systems, roster, packs):
    # No reslicing, sorting, implicit read, fallback values or fault reclassification.
    key, window_id, members, xy, accepted, bits, reason = record
    need((key, window_id) == roster[i][:2], 'source window')
    need(type(members) is tuple and len(members) == len(systems), 'source count')
    predictions = {}
    for (s, index), (seed, supplied_index, row, values) in zip(systems, members):
        need(type(seed) is int and seed == s and supplied_index == index, 'source member')
        p = packs[s]
        need(p['metadata']['rows'][i]['key'] == key and
             row is p['windows'][i] and row['window_id'] == window_id and
             p['private']['window_id'][i] == window_id, 'source row')
        need(values is None or (type(values) is tuple and len(values) == 3), 'prediction triple')
        predictions[s] = values
    push(key, predictions, xy, accepted, mask30=bits, reason=reason)


class _Feed:
    """The position fence belongs to the producer, not to the reader or Writer."""
    def __init__(self, order, scope, packs, acquire, current):
        self.order, self.scope, self.packs = order, scope, packs
        self.acquire, self.current = acquire, current
        self.fence = None
        self.state = 'NEW'
        self.ownership = 'NOT_ACQUIRED'

    def live(self):
        lock = self.fence
        b = lock.binding
        need(self.ownership == 'HELD' and type(b) is type(self.order.binding) and
             type(b.generation) is int and b == self.order.binding and
             lock.valid(self.order) is True, 'source ownership')

    def check(self, order, stage, bill):
        need(order is self.order, 'source order')
        if self.current(order, stage, bill) is not True:
            return False
        if stage == 'before_attempt':
            need(self.state == 'NEW', 'source spent')
            self.ownership = 'ACQUIRE_UNKNOWN'
            self.fence = self.acquire(order)
            need(self.fence is not None, 'no source lock')
            self.ownership = 'HELD'
            self.state = 'LOCKED'
        self.live()
        if stage == 'enter':
            need(self.state == 'LOCKED', 'source entry')
            self.state = 'ENTERED'
        if stage == 'install':
            need(self.state == 'ENTERED', 'source installation')
            self.state = 'INSTALL_CHECKED'
        return True

    def _at(self, expected):
        self.live()
        found = self.fence.position(self.order)
        need(type(found) is int and found == expected, 'source position')
        self.live()
        return found

    def position(self, order):
        need(order is self.order and self.state in ('LOCKED','ENTERED','INSTALL_CHECKED'),
             'source not ready')
        return self._at(0)

    def emit(self, push):
        # writer29i invokes this only inside the installed Host/Capture stream.
        need(self.state == 'INSTALL_CHECKED' and callable(push), 'source not installed')
        self.state = 'INSTALLING'
        self._at(0)
        take = self.fence.install(self.order)
        need(callable(take), 'source callback')
        total = self.order.shape.windows
        need(total == len(self.scope.roster) and total > 0, 'source size')
        self.state = 'STREAMING'
        for i in range(total):
            self._at(i)
            item = take()
            self._at(i+1)
            _deliver(push, item, i, self.order.binding.systems, self.scope.roster, self.packs)
            del item
        self._at(total)
        self.state = 'DRAINED'

    def close(self):
        if self.ownership == 'HELD':
            self.ownership = 'RELEASE_UNKNOWN'
            need(self.fence.release() is True, 'source release')
            self.ownership = 'RELEASED'


class Run:
    """One writer29i.load result. No automatic retry. Return only after both releases."""
    def __init__(self, session):
        self._session = session
        self._once = Lock()
        self.state, self.ownership = 'NEW', 'NOT_ACQUIRED'

    def run_once(self, *, order, observed, scope, packs, day, services, acquire,
                 current, reader, host_budget, read_budget):
        need(self._once.acquire(blocking=False), 'used run')
        self.state = 'HOLD'
        need(callable(current) and callable(acquire), 'source providers')
        feed = _Feed(order, scope, packs, acquire, current)
        try:
            outcome = self._session.run_once(order=order, observed=observed,
                     scope=scope, packs=packs, day=day, services=services,
                     producer=feed, current=feed.check, reader=reader,
                     host_budget=host_budget, read_budget=read_budget)
            status = self._session.status()
            need(feed.state == 'DRAINED' and status['state'] == 'RETURNED'
                 and status['lease'] == 'RELEASED' and status['stream'] == 'DRAINED',
                 'incomplete writer')
            feed.live()
        finally:
            try:
                feed.close()
            finally:
                self.ownership = feed.ownership
        need(self.ownership == 'RELEASED', 'unresolved ownership')
        self.state = 'RETURNED'
        return outcome

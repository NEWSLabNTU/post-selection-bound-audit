"""P09 29K: one in-process, synchronous source cursor for producer29i.Run.

No user identity, clock, root, storage or authority is established here.
The trusted owner supplies an exclusive reservation and original live callbacks.
"""
from contextlib import contextmanager
from threading import Lock, current_thread


class Stop(RuntimeError):
    pass


def _need(ok, why):
    if not ok:
        raise Stop(why)


def _live(lease, order):
    issued, actual = order.binding, lease.binding
    _need(type(actual) is type(issued) and type(actual.generation) is int
          and type(issued.generation) is int and actual == issued, 'generation')
    start = lease.start
    _need(type(start) is int and start == 0, 'late start')
    _need(lease.valid(order) is True, 'expired')


def check_before(lease, order, scope, slot, header):
    """Metadata only. header's final member is an uncalled, single-window closure."""
    _need(type(header) is tuple and len(header) == 5, 'header')
    generation, number, key, wid, read = header
    _need(type(generation) is int and generation == order.binding.generation
          and generation == scope.generation, 'header generation')
    _need(type(number) is int and number == slot and 0 <= slot < len(scope.roster),
          'header position')
    _need((key, wid) == scope.roster[slot][:2] and callable(read), 'header identity')
    _live(lease, order)
    return read


def bind(order, scope, *, reserve, head, from_live):
    """Return the one-use acquire argument. Binding this function opens nothing.

    reserve(order) returns the real owner's exclusive lease with binding, start
    (immutable position at acquisition), valid(order) and release(). The owner
    must prevent duplicate grants and exclude external readers until release.
    head(lease, order) offers one metadata tuple for the next original callback.
    """
    _need(callable(reserve) and callable(head) and callable(from_live), 'providers')
    once = Lock()

    def acquire(assigned):
        _need(assigned is order and once.acquire(blocking=False), 'acquire spent')
        _need(type(scope.generation) is int and scope.generation == order.binding.generation
              and len(scope.roster) == order.shape.windows > 0, 'scope')
        cursor = _Cursor(order, scope, head, from_live)
        # Leave validation to the original _Feed after it owns the return obligation.
        cursor._lease = reserve(order)
        _need(cursor._lease is not None, 'reserve unknown')
        return cursor
    return acquire


class _Cursor:
    def __init__(self, order, scope, head, convert):
        self._owner, self._mutex = current_thread(), Lock()
        self._order, self._scope = order, scope
        self._head, self._convert = head, convert
        self._lease, self._slot, self._state = None, 0, 'HELD'

    @contextmanager
    def _exclusive(self):
        _need(current_thread() is self._owner and self._mutex.acquire(blocking=False),
              'concurrent or recursive access')
        try:
            _need(self._lease is not None, 'closed')
            yield
        finally:
            self._mutex.release()

    @property
    def binding(self):
        with self._exclusive():
            return self._lease.binding

    def _check(self, order):
        _need(order is self._order and self._state in ('HELD','READY','DRAINED'), 'inactive')
        try:
            _live(self._lease, order)
        except BaseException:
            self._state = 'HOLD'
            raise

    def valid(self, order):
        with self._exclusive():
            self._check(order)
            return True

    def position(self, order):
        with self._exclusive():
            self._check(order)
            return self._slot

    def install(self, order):
        with self._exclusive():
            _need(self._state == 'HELD', 'install spent')
            self._check(order)
            self._state = 'READY'
            return self._take

    def _take(self):
        with self._exclusive():
            _need(self._state == 'READY', 'unavailable')
            # Any failure, even an exception after an ambiguous read, spends this cursor.
            self._state = 'HOLD'
            lease, order, slot = self._lease, self._order, self._slot
            _live(lease, order)
            header = self._head(lease, order)
            read = check_before(lease, order, self._scope, slot, header)
            current = read()
            _live(lease, order)
            _need(type(current) is dict and type(current['slot']) is int
                  and (current['slot'], current['key'], current['window_id']) == header[1:4],
                  'changed window')
            item = self._convert(**current)
            _live(lease, order)
            self._slot = slot + 1
            self._state = 'DRAINED' if self._slot == order.shape.windows else 'READY'
            return item

    def release(self):
        # The producer29i finally calls this even for an expired or wrong-generation lease.
        with self._exclusive():
            lease, self._lease = self._lease, None
            self._state = 'RELEASE_UNKNOWN'
            self._head = self._convert = self._scope = self._order = None
            _need(lease.release() is True, 'release unknown')
            self._state = 'RELEASED'
            return True

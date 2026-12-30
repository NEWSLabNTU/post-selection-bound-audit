"""Independent trusted loader only. See DIRECT_PORTS.txt. No credential creation."""
from pathlib import Path
from threading import Lock

import bind29n2 as base
from file29 import KINDS, namespace, require, stable
from registry29i import Registry


def inject(*, coordinator, control, verify, reference, principal, pin, clock):
    """Read the original control under the caller's mutex. No format substitution."""
    require(type(control) is type(Path()) and control.is_absolute()
            and type(coordinator) is str and coordinator.strip()
            and type(reference) is str and reference.strip()
            and callable(verify) and callable(clock), 'control inputs')
    first = None

    def issuer(key):
        nonlocal first
        require(type(key) is str and key == reference, 'control reference')
        namespace(control.parent)
        raw = stable(control)
        require(raw, 'empty control')
        result = verify(raw, key)
        require(type(result) is tuple and len(result) == 2 and type(result[0]) is str
                and result[0] == coordinator, 'control custodian')
        r = base._registration(lambda _: result[1], key, pin, principal)
        # Use original purpose, identity, type and half-open time checks even on events.
        view = base.Snapshot(r.issue.activation, r.purpose, r.authorized, r.revoked)
        Registry(principal, r.issue.activation, lambda: view, clock=clock).current()
        if first is None:
            first = r
        else:
            base.relay._match(r.issue, first.issue)
            require((r.store, r.epoch) == (first.store, first.epoch), 'control changed')
        return (r,)
    return issuer


class _Inbox:
    """Private state for one issue. Incoming requests carry no authority fields."""
    def __init__(self, reference, pin, issuer, peer, holder, parent):
        self.key, self.pin, self.issuer = reference, pin, issuer
        self.peer, self.holder, self.parent = peer, holder, parent
        self.prefix, self.rows, self.pending = (), None, None
        self.serial = Lock()
        self.failed = False

    def reception(self, key):
        require(key == self.key and not self.failed, 'closed reception')
        r, = self.issuer(key)
        b = r.issue.activation.binding
        observed = self.peer(key)
        require(type(observed) is tuple and len(observed) == 4, 'channel')
        local, remote, me, stamp = observed
        require(type(local) is str and type(remote) is str
                and (local, remote) == (b.reader_id, b.writer_id), 'channel principals')
        require(type(me) is base.relay.Process and type(me.pid) is int
                and me == r.issue.reader, 'local launch')
        base._stamp(stamp, r)
        return (base.Reception(stamp, me, self.prefix,
                               None if self.rows is None else self.rows.copy()),)

    def _event(self, kind, phases):
        r, = self.issuer(self.key)
        require(type(kind) is str and r.purpose == kind, 'event purpose')
        self.reception(self.key)
        h = base._one(self.holder, self.key, base.Holding)
        base._stamp(h.stamp, r)
        require((h.source, h.physical) == phases, 'event leases')
        return r.issue.activation.binding

    def _once(self, operation):
        require(self.serial.acquire(blocking=False), 'busy reception')
        try:
            require(not self.failed, 'closed reception')
            try:
                return operation()
            except BaseException:
                self.failed = True
                raise
        finally:
            self.serial.release()

    def wrap(self, port, finish):
        def lookup(auth, kind):
            def read():
                require(self.pending is None and self.rows is None, 'pending comparison')
                value = port.lookup(auth, kind)
                self.pending = kind
                return value
            return self._once(read)

        def compared(kind):
            def accept():
                with base._locked(self.pin):
                    require(type(kind) is str and self.pending == kind
                            and self.prefix + (kind,) == KINDS[:len(self.prefix)+1],
                            'unpaired comparison')
                    self._event(kind, ('HELD', 'HELD'))
                    self.prefix += (kind,)
                    self.pending = None
                    return True
            return self._once(accept)

        def returned(rows):
            def accept():
                with base._locked(self.pin):
                    require(self.prefix == KINDS and self.pending is None and self.rows is None,
                            'unexpected return')
                    b = self._event(KINDS[-1], ('RELEASED', 'RELEASED'))
                    self.rows = base._read_return(rows, self.parent.Receipt, b)
                    return True
            return self._once(accept)

        def close():
            def complete():
                require(self.rows is not None, 'missing return')
                ok = finish()
                self.failed = True
                return ok
            return self._once(complete)

        return base.ReaderPort(port.identity, lookup), compared, returned, close


def attach(*, reference, principal, pin, parent, coordinator, control, verify, peer, holder, clock):
    require(callable(peer) and callable(holder), 'custodian ports')
    issuer = inject(coordinator=coordinator, control=control, verify=verify,
                    reference=reference, principal=principal, pin=pin, clock=clock)
    box = _Inbox(reference, pin, issuer, peer, holder, parent)
    port, finish = base.load(reference=reference, principal=principal, pin=pin,
                             issuer=issuer, holder=holder, receiver=box.reception,
                             parent=parent, clock=clock)
    return box.wrap(port, finish)

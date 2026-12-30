"""Observer-side synchronous join. Import only in the protected controller.
No signing, I/O, model, OS interception, supervisor, thread or worker API.
The external origin serializes the original event stream and snapshot access.
"""
import time


def need(ok, why):
    if not ok:
        raise ValueError(why)


def private_view(E, view, inventory, root):
    """Copy the minimal header. Never pass private paths or trust worker IDs."""
    need(E.process_key(root) and type(view) is dict and type(inventory) is dict,
         'binding')
    need(set(view) == {'files', 'epoch', 'request_sha', 'admitted_ns', 'valid_until_ns'}
         and set(view['files']) == set(E.ROLES), 'view')
    need((view['epoch'], view['request_sha'], root) ==
         (inventory['epoch'], inventory['request_sha'], inventory['root'])
         and E.process_key(inventory['root']), 'inventory-binding')
    ids = inventory['identities']
    need(set(ids) == set(E.ROLES), 'inventory-roles')
    # Ledger verifies shape and uniqueness. Only this private copy gets IDs.
    return dict(view, files={role: {'id': tuple(ids[role])} for role in E.ROLES})


class Interlock:
    """Synchronous call/acknowledgement discipline. No permissions inferred.
    A separate authority must be able to block the actual read until capture.
    """
    def __init__(self, invalidate):
        need(callable(invalidate), 'invalidation')
        self._invalidate = invalidate
        self.state = 'new'
        self.busy = False

    def abort(self):
        if self.state != 'failed':
            self.state = 'failed'
            need(self._invalidate() is True, 'hold')

    def step(self, kind, commit, capture=None):
        try:
            need(not self.busy and self.state not in ('failed', 'done'), 'stopped')
            self.busy = True
            if kind == 'baseline':
                need(self.state == 'new', 'baseline')
                after = 'live'
            elif kind in ('change', 'read', 'last'):
                need(self.state == 'live', 'not-live')
                after = 'closing' if kind == 'last' else 'live'
            else:
                need(kind == 'drain' and self.state == 'closing', 'terminal')
                after = 'done'
            need(callable(capture) if kind in ('read', 'last') else capture is None,
                 'capture')
            need(commit() is True and self.state != 'failed', 'commit')
            if capture is not None:
                # The pending read takes this exact published version here.
                need(capture() is True and self.state != 'failed', 'capture')
            self.state = after
            self.busy = False
            return True
        except BaseException:
            self.abort()
            raise


class Boundary:
    """Ordered capture-side API. Only Bridge connects this to publication."""
    def __init__(self, E, root, append, commit, lock):
        self.root = root
        self.append = append
        self.commit = commit
        self.lock = lock
        self.recorder = E.Recorder(self._event)
        self.tail = []

    def _event(self, event):
        try:
            # Append actual errors before denying continuation. Never manufacture
            # a success projection with a failure field or an earlier sequence.
            need(self.append(event) is True, 'journal')
            need(type(event.error) is int and event.error == 0, 'event-failed')
            if self.lock.state == 'closing':
                need(not self.lock.busy, 'busy')
                need(event.kind in ('birth', 'exit'), 'post-final-access')
                self.tail.append(event)
                return True
            if self.lock.state == 'new':
                need(event.kind == 'birth' and event.process == self.root, 'root-first')
                kind = 'baseline'
            else:
                need(event.kind != 'exit' or event.process != self.root, 'early-exit')
                kind = 'change'
            return self.lock.step(kind, lambda: self.commit(kind, event.serial, (event,)))
        except BaseException:
            self.lock.abort()
            raise

    def before_snapshot(self, capture, *, last=False):
        """On the original, blocked snapshot-open path only. Never a poll."""
        try:
            need(type(last) is bool and not self.recorder.broken, 'source')
            kind = 'last' if last else 'read'
            return self.lock.step(kind, lambda: self.commit(kind, self.recorder.through, ()),
                                  capture)
        except BaseException:
            self.lock.abort()
            raise

    def finish(self):
        """Only after original exit evidence, no wait or parent call."""
        try:
            need(not self.recorder.broken, 'source')
            return self.lock.step('drain', lambda: self.commit(
                'drain', self.recorder.through, tuple(self.tail)))
        except BaseException:
            self.lock.abort()
            raise

    def abort(self):
        """Receive a coverage, publication or owner failure outside an event."""
        self.lock.abort()


class Bridge:
    """One instance per independently bound attempt; keep inside its origin."""
    def __init__(self, E, observer, *, view, inventory, root, append, cut,
                 verify, publish_atomic, invalidate):
        self.lock = Interlock(invalidate)
        try:
            need(all(callable(x) for x in (append, cut, verify, publish_atomic)), 'provider')
            binding = private_view(E, view, inventory, root)
            self.cut = cut
            self.verify = verify
            self.expected = None
            self.deadline = None
            self.source = E.Source(observer, binding, root, self._checked, publish_atomic)
            self.port = Boundary(E, root, append, self._commit, self.lock)
        except BaseException:
            self.lock.abort()
            raise

    def _checked(self, raw):
        # Independent verification must precede decoding/trusting the cut.
        x = self.verify(raw)
        need(type(x) is dict and self.expected is not None and
             type(x['events']) is tuple and x['events'] == self.expected,
             'prefix')
        self.deadline = x['expires_ns']
        return x

    def _commit(self, kind, serial, events):
        raw = self.cut(kind, serial)
        self.expected = events
        self.deadline = None
        if kind == 'drain':
            self.source.seal(raw)
        else:
            self.source.publish(raw, final=(kind == 'last'))
        self.expected = None
        # The actual reader checks its own clock too. A slow commit is not a permit.
        need(time.time_ns() < self.deadline, 'late')
        return True

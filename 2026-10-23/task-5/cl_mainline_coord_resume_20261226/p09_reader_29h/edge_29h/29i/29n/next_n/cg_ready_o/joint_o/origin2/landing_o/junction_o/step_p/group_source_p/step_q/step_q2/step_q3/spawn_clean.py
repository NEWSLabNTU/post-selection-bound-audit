"""Bound the original supervisor's join. Only the parent may collect its own spawn."""
import math
import os
import time
from multiprocessing.context import SpawnProcess
# Child deserialization imports only stdlib. These helpers are parent-only.

def need(ok, reason):
    from cg_supervisor_o import need as check
    check(ok,reason)


def seconds(value):
    need(type(value) in (int, float) and math.isfinite(value) and value > 0, 'finite deadline')
    return float(value)


class Member(SpawnProcess):
    def begin(self, *, root, seed, entry, lifetime, grace):
        import local29p as old
        need(not hasattr(self, '_owned') and self.pid is None and not self.daemon, 'fresh process')
        need(type(seed) is int and seed in old.s.SEEDS and old.s.valid_hash(entry)
             and entry != '0'*64, 'scope')
        limit, pause = seconds(lifetime), seconds(grace)
        prefix = str(seed) + '.'
        old.exclusive(root, prefix+'launching', old.wire(dict(seed=seed, entry=entry)))
        until = time.monotonic() + limit
        self.start()
        self._owned = (os.getpid(), self.pid, self.sentinel, root, prefix, entry,
                       until, pause)
        self._settled = False
        self._spent = False
        return self

    def _check(self):
        parent, pid, handle = self._owned[:3]
        need((os.getpid(), self.pid, self.sentinel) == (parent, pid, handle)
             and not self._settled, 'owner')

    def _collect(self, duration):
        self._check()
        super().join(timeout=duration)
        rc = self.exitcode
        if rc is None:
            return False
        need(type(rc) is int and not self.is_alive(), 'kernel exit')
        self._settled = True
        return True

    def _record(self, kind, **extra):
        import local29p as old
        _, pid, _, root, prefix, entry, _, _ = self._owned
        old.exclusive(root, prefix+kind, old.wire(
            dict(entry=entry, pid=pid, exit=self.exitcode, **extra)))

    def abort(self):
        # Cleanup can never issue an observed-success receipt.
        self._check()
        self._spent = True
        pause = self._owned[-1]
        stage = 'exited'
        if not self._collect(0):
            for stage, stop in (('terminate', self.terminate), ('kill', self.kill)):
                self._check()
                if self.exitcode is None:
                    stop()
                if self._collect(pause):
                    break
        self._record('aborted', stage=stage, reaped=self._settled)
        need(self._settled, 'unconfirmed cleanup')

    def join(self, timeout=None):
        self._check()
        need(not self._spent, 'one wait')
        self._spent = True
        try:
            left = self._owned[-2] - time.monotonic()
            if timeout is not None:
                left = min(left, seconds(timeout))
            if left <= 0 or not self._collect(left):
                raise TimeoutError('worker deadline')
            self._record('observed')
        finally:
            if not self._settled:
                self.abort()

    def finish(self):
        if hasattr(self, '_owned'):
            if not self._settled and not self._spent:
                self.abort()
            need(self._settled, 'unconfirmed cleanup')
            self.close()

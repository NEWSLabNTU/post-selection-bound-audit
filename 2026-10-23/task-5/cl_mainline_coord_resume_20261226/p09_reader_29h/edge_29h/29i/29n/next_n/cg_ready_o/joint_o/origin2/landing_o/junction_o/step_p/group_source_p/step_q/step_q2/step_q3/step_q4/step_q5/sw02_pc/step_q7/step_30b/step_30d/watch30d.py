"""30D. Measured supervisor-side watchdog. No CLI, discovery or identity factory."""
import hashlib
import math
import os
import select
import socket
import struct
import sys
import time
import types

SOURCE = 'aa858a4fe41ef40a1b55c7a5626a749a547b819b8a76085661993b224e4b6995'
ROLES = ('control', 'observer', 'vault')


class Hold(Exception):
    pass


def need(value):
    if not value:
        raise Hold('stop group')


def interval(n):
    need(type(n) in (float, int) and math.isfinite(n) and n > 0)
    return n


def _wait_all(jobs, grace):
    end = time.monotonic() + grace
    while True:
        pending = []
        for key, job in jobs.items():
            try:
                if job.poll() is None:
                    pending.append(key)
            except BaseException:
                pending.append(key)
        if not pending or time.monotonic() >= end:
            return pending
        time.sleep(.01)


def _abort(owner, jobs, lines, grace):
    # No positive decision after this point. Use only handles returned by start.
    errors = []
    def attempt(action, *args):
        try:
            need(action(*args) is True)
        except BaseException:
            errors.append('unconfirmed')
    attempt(owner.block)
    for line in lines.values():
        try:
            line.send('stop')
        except BaseException:
            pass  # a disconnected peer cannot acknowledge a stop
    attempt(owner.cut)
    pending = _wait_all(jobs, grace)
    for key in pending:
        attempt(owner.stop_owned, key, jobs[key])
    if pending:
        pending = _wait_all(jobs, grace)
    attempt(owner.retain, tuple(pending))
    if errors or pending:
        raise Hold('shutdown unconfirmed')


def _cycle(owner, slots, seconds, grace):
    """Default-denied start. owner callbacks must have independent deadlines."""
    interval(grace)
    end = time.monotonic() + interval(seconds)
    jobs, lines, stages, returns = {}, {}, {}, {}
    retiring = None
    started = False

    def live():
        need(time.monotonic() < end and owner.healthy() is True)

    try:
        need(owner.begin() is True)
        for key in slots:
            live()
            job, line = owner.start(key)
            jobs[key] = job
            lines[key] = line
            stages[key] = 'starting'
        need(len({j.pid for j in jobs.values()}) == len(slots))
        need(owner.bind(dict(jobs)) is True)
        while len(returns) < len(slots):
            live()
            for key, job in jobs.items():
                if key in returns:
                    continue
                rc = job.poll()
                if rc is not None:
                    need(key == retiring and stages[key] == 'released')
                    need(type(rc) is int and rc == 0)
                    need(lines[key].poll() == 'bye')
                    returns[key] = rc
                    retiring = None
                    continue
                if key == retiring:
                    continue
                msg = lines[key].poll()
                if msg is None:
                    continue
                if stages[key] == 'starting':
                    need(msg == 'ready' and not started)
                    stages[key] = 'ready'
                else:
                    need(msg == 'drained' and started and stages[key] == 'ready')
                    stages[key] = 'drained'
            if not started and all(v == 'ready' for v in stages.values()):
                live()
                need(all(j.poll() is None for j in jobs.values()))
                # 'go' only enters the receive loop. The common gate stays
                # shut until every service has acknowledged it.
                for key in slots:
                    lines[key].send('go')
                for key in slots:
                    stages[key] = 'waiting'
                while 'waiting' in stages.values():
                    live()
                    for key in slots:
                        need(jobs[key].poll() is None)
                        packet = lines[key].poll()
                        if packet is not None:
                            need(stages[key] == 'waiting' and packet == 'armed')
                            stages[key] = 'ready'
                    time.sleep(.005)
                live()
                need(all(j.poll() is None for j in jobs.values()))
                need(owner.open_group() is True)
                started = True
            if started and retiring is None and len(returns) < len(slots):
                waiting = [k for k in reversed(slots) if k not in returns]
                if all(stages[k] == 'drained' for k in waiting):
                    live()
                    need(all(jobs[k].poll() is None for k in waiting))
                    retiring = waiting[0]
                    lines[retiring].send('retire')
                    stages[retiring] = 'released'
            if len(returns) < len(slots):
                time.sleep(.01)
        need(tuple(returns) == tuple(reversed(slots)))
        live()
        need(owner.finish(dict(returns)) is True)
        return returns
    except BaseException:
        _abort(owner, jobs, lines, grace)
        raise
    finally:
        for line in lines.values():
            try:
                line.close()
            except OSError:
                pass


class _Line:
    """Private lifecycle channel only. Pins come from the authenticated manager."""
    TOKENS = ('ready', 'go', 'armed', 'drained', 'retire', 'bye', 'stop', 'fault')

    def __init__(self, sock, pin):
        self.sock, self.pin = sock, pin
        self._check()

    def _check(self):
        s = self.sock
        need(type(s) is socket.socket and s.family == socket.AF_UNIX and
             s.getsockopt(socket.SOL_SOCKET, socket.SO_TYPE) == socket.SOCK_SEQPACKET)
        need(not s.get_inheritable() and interval(s.gettimeout()))
        need(type(self.pin) is tuple and len(self.pin) == 3 and
             all(type(i) is int and i > 0 for i in self.pin))
        raw = s.getsockopt(socket.SOL_SOCKET, socket.SO_PEERCRED, struct.calcsize('3i'))
        need(struct.unpack('3i', raw) == self.pin and self.pin[0] != os.getpid())

    def send(self, word):
        self._check()
        need(word in self.TOKENS)
        data = word.encode('ascii')
        need(self.sock.send(data) == len(data))

    def receive(self):
        self._check()
        data, anc, flags, _ = self.sock.recvmsg(16)
        need(data and not anc and not flags)
        word = data.decode('ascii')
        need(word in self.TOKENS)
        return word

    def poll(self):
        r, _, x = select.select([self.sock], [], [self.sock], 0)
        need(not x)
        return self.receive() if r else None

    def close(self):
        self.sock.close()


class _Owner:
    def __init__(self, manager):
        self.manager = manager
        self.pins = {}

    def __getattr__(self, name):
        return getattr(self.manager, name)

    def start(self, role):
        # Manager owns partially launched processes even if start or pinning fails.
        job, sock, pin = self.manager.start(role)
        try:
            line = _Line(sock, pin)
            need(pin[0] == job.pid)
            self.pins[role] = pin
            return job, line
        except BaseException:
            sock.close()
            raise

    def bind(self, jobs):
        need(len({p[1] for p in self.pins.values()}) == len(ROLES))
        return self.manager.bind(jobs, dict(self.pins))


def supervise(manager, *, seconds, grace):
    """Run once from the original manager. No endpoint parameters from operator."""
    need(sys.platform == 'linux' and sys.flags.isolated and sys.flags.dont_write_bytecode
         and not sys.flags.optimize)
    return _cycle(_Owner(manager), ROLES, seconds, grace)


class _Site:
    def __init__(self, site, line):
        self.site, self.line = site, line

    def __getattr__(self, name):
        return getattr(self.site, name)

    def arm(self, scope, me):
        need(self.site.arm(scope, me) is True)
        self.line.send('ready')
        need(self.line.receive() == 'go')
        self.line.send('armed')
        return True

    def _live(self):
        # No inbound control word is valid during live service.
        need(self.line.poll() is None)

    def active(self, *args):
        self._live()
        return self.site.active(*args)

    def alive(self, *args):
        self._live()
        return self.site.alive(*args)

    def publish(self, *args):
        self._live()
        return self.site.publish(*args)

    def reserve(self, *args):
        self._live()
        return self.site.reserve(*args)

    def lease(self, *args):
        self._live()
        return self.site.lease(*args)

    def commit(self, *args):
        self._live()
        return self.site.commit(*args)

    def finish(self, scope, last):
        # Original session has already seen closed(), synced the final row
        # and released its business sockets. No service traffic after this.
        need(self.site.finish(scope, last) is True)
        self.line.send('drained')
        need(self.line.receive() == 'retire')
        return True


def service(site, manager_socket, manager_pin, source):
    """In each protected role host, after the manager has supplied actual pins."""
    try:
        line = _Line(manager_socket, manager_pin)
        try:
            need(type(source) is bytes and hashlib.sha256(source).hexdigest() == SOURCE)
            unit = types.ModuleType('services30b')
            exec(compile(source, 'services30b.py', 'exec', dont_inherit=True), vars(unit))
            need(site.role in ROLES)
            getattr(unit, site.role)(_Site(site, line))
            line.send('bye')
        except BaseException:
            try:
                line.send('fault')
            except BaseException:
                pass
            raise
    finally:
        manager_socket.close()

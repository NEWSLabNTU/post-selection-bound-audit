"""P09 writer: one cold entry. No discovery, signing, input opener or default owner."""
from hashlib import sha256
import os
from pathlib import Path
import stat
import sys
from threading import Lock
from types import ModuleType
from typing import NamedTuple

PINS = {
    'writer29i': 'a18b0efb3ffcf22493dca0eed2c0d2dbb961a19d583d269d28a90c63ec09fd7e',
    'producer29i': 'ae6ea17f37f6341559a1850064d3c526bec769790de6d64ed71351eab9c77bd4',
    'live29j': '3a7a76306ecbb4e457ffbc5cec4da46541dfbf47bf479d7b47279a90186859b8',
    'cursor29k': 'd9440c4dcf77c086121fa5bcbff373bc5e1397ac1194e90c962ff4883136ce29',
    'reservation29l': '2eb884796c862338652709a0c494e17f95b9f157fcca3f93d0077edccfddc797',
}
_COLD = Lock()


class Hold(RuntimeError):
    pass


def need(ok, text):
    if not ok:
        raise Hold(text)


class Registration(NamedTuple):
    """Immutable projection from the external issuer, not a credential."""
    reference: str
    binding: object
    producer: str
    start_ns: int
    end_ns: int
    objects: tuple
    source: tuple
    mutex: tuple


def load(manifest, members, additions):
    """Called by the independently verified bootstrap, once per clean process."""
    need(_COLD.acquire(blocking=False), 'cold entry spent')
    need(type(additions) is dict and set(additions) == set(PINS), 'software set')
    code = {}
    for name, expected in PINS.items():
        raw = additions[name]
        need(type(raw) is bytes and sha256(raw).hexdigest() == expected
             and name not in sys.modules, 'software identity')
        code[name] = compile(raw, name+'.py', 'exec', dont_inherit=True)

    def publish(name):
        need(name not in sys.modules, 'occupied')
        mod = ModuleType(name)
        sys.modules[name] = mod
        mod.__file__ = name+'.py'
        exec(code[name], vars(mod))
        return mod

    session = publish('writer29i').load(manifest, members)
    file_api = sys.modules['file29']
    need(session.Binding is sys.modules['service_link'].Binding, 'binding alias')
    producer, live, cursor, reserved = (publish(n) for n in
        ('producer29i','live29j','cursor29k','reservation29l'))
    need(reserved.cursor29k is cursor and reserved.once is file_api.once
         and reserved.token is file_api.token and reserved.stable is file_api.stable,
         'reservation aliases')
    return _Entry(session, producer, live, reserved, file_api)


def _key(reg, session, files):
    need(type(reg) is Registration and type(reg.binding) is session.Binding
         and type(reg.binding.generation) is int, 'registration binding')
    need(all(type(x) is str and x.strip() for x in (reg.reference, reg.producer))
         and type(reg.start_ns) is type(reg.end_ns) is int
         and reg.start_ns < reg.end_ns, 'registration')
    paths = (reg.objects, reg.source, reg.mutex)
    for p in paths:
        need(type(p) is tuple and len(p)==3 and type(p[0]) is str
             and Path(p[0]).is_absolute() and '..' not in Path(p[0]).parts
             and type(p[1]) is type(p[2]) is int and p[2]!=0, 'anchor')
    need(len({p[1:] for p in paths})==3, 'overlap')
    obj, source, lock = (Path(p[0]) for p in paths)
    need(all(a!=b and a not in b.parents and b not in a.parents
             for a,b in ((obj,source),(obj,lock),(source,lock))), 'nested')
    return (files.token(reg.binding), reg)


class _Entry:
    def __init__(self, session, producer, live, reserved, files):
        self._session, self._producer = session, producer
        self._live, self._reserved, self._files = live, reserved, files
        self._pid, self._once = os.getpid(), Lock()
        self.Binding, self.Assignment = session.Binding, session.Assignment
        self.Scope, self.Shape = session.Scope, session.Shape

    def run_once(self, *, registration, mutex, owner, snapshot, clock, current,
                 order, observed, scope, packs, day, services, reader,
                 host_budget, read_budget):
        """snapshot() is the custodian's fresh projection under its original lock.

        Returns (registration, actual_mutex, actual_producer, effective_writer_id,
                 authorized, revoked, stopped). The custodian verifies the lock's
        physical identity, generation owner and deployment independently.
        Its callbacks must never reacquire the mutex or call into the reader.
        """
        need(os.getpid()==self._pid and self._once.acquire(blocking=False), 'entry spent')
        pin = _key(registration, self._session, self._files)
        b = registration.binding
        need(type(order) is self.Assignment and type(scope) is self.Scope
             and type(observed) is type(order.binding) is self.Binding
             and b == observed == order.binding and type(scope.generation) is int
             and scope.generation == b.generation and str(order.directory)==registration.objects[0]
             and services.identity == b.writer_id != b.reader_id == reader.identity,
             'assignment')
        need(all(callable(v) for v in (snapshot,clock,current,owner.reserve,owner.head,
                                        mutex.acquire,mutex.release)), 'ports')

        def observe():
            now, held, actual, caller, allowed, revoked, stopped = snapshot()
            need(os.getpid()==self._pid and held is mutex and actual is owner, 'holder')
            need(_key(now,self._session,self._files)==pin and caller==b.writer_id,
                 'registration changed')
            for path, device, inode in (now.source, now.objects, now.mutex):
                s = os.lstat(path)
                kind = (stat.S_ISREG(s.st_mode) and s.st_nlink == 1 and s.st_size >= 1
                        if path == now.mutex[0] else stat.S_ISDIR(s.st_mode))
                need(kind and (s.st_dev,s.st_ino)==(device,inode), 'location changed')
            tick = clock()
            need(type(tick) is int and now.start_ns <= tick < now.end_ns
                 and allowed is True and revoked is False and stopped is False, 'inactive')
            return now.binding, caller, True

        def guard(assigned, stage, bill):
            need(assigned is order and current(assigned,stage,bill) is True,'original guard')
            need(mutex.acquire() is True,'mutex')
            try:
                observe()
                return True
            finally:
                mutex.release()

        acquire = self._reserved.bind(order,scope,mutex=mutex,
                    source_root=registration.source,observe=observe,
                    reserve=owner.reserve,head=owner.head,from_live=self._live.from_live)
        return self._producer.Run(self._session).run_once(
            order=order, observed=observed, scope=scope, packs=packs, day=day,
            services=services, acquire=acquire, current=guard, reader=reader,
            host_budget=host_budget, read_budget=read_budget)

"""Offline CL812 binding for schedule.py. No launch, transport or record injection."""
from copy import deepcopy
from hashlib import sha256
import os
import threading
from types import ModuleType

FLOW = '9a683693d212f5c2f91dcd8dd6aa48a2a2427409ec80aa3f1ecddb4794466403'


def _need(ok):
    if not ok:
        raise ValueError('independent binding unavailable')


def _load(raw, pin, name):
    _need(type(raw) is bytes and sha256(raw).hexdigest() == pin)
    unit = ModuleType(name)
    exec(compile(raw, name + '.py', 'exec', dont_inherit=True), vars(unit))
    return unit


def prepare(*, flow, pair, parent, policy, events, worker, main, manager, edge,
            attachment, software_owner, independent, limits, runtime, protected, reads, spools):
    """Pre-spawn. 'independent' is the software pair, never the host control dictionary."""
    l = _load(flow, FLOW, 'flow30l')
    k = _load(pair, l.PAIR, 'pair30k')
    base = _load(parent, k.PARENT, 'parent30k')
    host = _load(edge, base.EDGE, 'edge')
    for raw, pin in ((policy, k.POLICY), (events, k.EVENTS), (worker, k.WORKER),
                     (main, k.MAIN), (manager, k.MANAGER), (attachment, base.ATTACH)):
        k._pin(raw, pin)
    row = dict(software_owner=software_owner, independent=independent, limits=limits,
               runtime=runtime, protected=protected, reads=reads, spools=spools)
    base._ordinary(row)
    for group in (protected, reads, spools):
        base._roots(group)
    frozen = deepcopy(row)
    # Same six-field projection as ReviewParent.parent_material, without a placeholder PID.
    material = host.material(dict(frozen, reads=(), spools=()))
    params = dict(pair=pair, parent=parent, policy=policy, events=events, worker=worker,
                  main=main, manager=manager, edge=edge, attachment=attachment, **frozen)
    return _Desk(l, params, material)


class _Revoked(threading.Event):
    """Shared with Schedule and Run. Loss or withdrawal is terminal."""
    def clear(self):
        raise RuntimeError('withdrawal is final')


class _Local:
    def __reduce__(self):
        raise TypeError('local only')


class _Desk(_Local):
    def __init__(self, module, params, material):
        self._module, self._params, self._material = module, params, material
        self._owner = os.getpid()
        self._once = threading.Lock()
        self._stop = _Revoked()

    @property
    def revoked(self):
        return self._stop

    def close(self):
        # Never join, acquire a host lock or wait for an exchange from the parent thread.
        self._stop.set()

    def _active(self):
        _need(not self._stop.is_set() and os.getpid() == self._owner)

    def parent_material(self):
        self._active()
        result = deepcopy(self._material)
        self._active()
        return result

    def bind(self, *, pid, ppid):
        """Called by serve only after identify. These arguments do not attest the peer."""
        try:
            self._active()
            _need(self._once.acquire(False))
            _identity(pid, ppid, self._owner)
            flow = self._module.review_flow(pid=pid, ppid=ppid, **self._params)
            _need(flow.parent_material() == self._material)
            self._active()
            return _Session(self, flow)
        except BaseException:
            self.close()
            raise


def _identity(pid, ppid, owner):
    _need(type(pid) is int and type(ppid) is int and min(pid, ppid) > 1
          and pid != ppid and ppid == owner)


class _Session(_Local):
    def __init__(self, desk, flow):
        self._desk, self._flow = desk, flow
        self._thread = threading.current_thread()
        self._busy = threading.Lock()

    def close(self):
        self._desk.close()

    def exchange(self, contact, payload):
        """relay passes the untouched request. 30L owns serials and both evidence gates."""
        try:
            self._desk._active()
            _need(threading.current_thread() is self._thread and self._busy.acquire(False))
            try:
                raw = self._flow.exchange(contact, payload)
                self._desk._active()
                return raw
            finally:
                self._busy.release()
        except BaseException:
            self.close()
            raise

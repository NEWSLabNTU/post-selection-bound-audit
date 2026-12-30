"""CL812 binding for schedule.py in the original admitting parent."""
from copy import deepcopy
from hashlib import sha256
import os
import threading
from types import ModuleType

FLOW = '4664cf9a973b7db7892897d913e236e005d489875d8ca3a3561b0bf6b51c0c85'


def _need(ok):
    if not ok:
        raise ValueError('independent binding unavailable')


def _load(raw, pin, name):
    _need(type(raw) is bytes and sha256(raw).hexdigest() == pin)
    unit = ModuleType(name)
    exec(compile(raw, name + '.py', 'exec', dont_inherit=True), vars(unit))
    return unit


def schedule_args(*, flow, pair, parent, policy, events, worker, main, manager, edge,
                  attachment, software_owner, independent, limits, runtime, protected,
                  reads, spools, source30n01, receive_bytes, source_reads, source_spools,
                  observed_admin, body30j, witness, signed_bodies, approved_bodies, until,
                  custody, holder, receive_seconds, root):
    """The two keyword arguments of schedule.launch. Only software is projected here.
    Source and worker retain their own approved read and spool directories.
    Keep custody in CL812, with approved and prior_pins from independent review.
    """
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
    material = host.material(deepcopy(dict(frozen, reads=(), spools=())))
    params = dict(pair=pair, parent=parent, policy=policy, events=events, worker=worker,
                  main=main, manager=manager, edge=edge, attachment=attachment, **frozen)

    def prepare_desk(*, manager30i, s, origin, transfer):
        # schedule.open_events supplies the actual linked graph, after dispatch.
        packet = dict(frozen, reads=source_reads, spools=source_spools)
        pending = source30n01.prepare_source_parent(
            receive_bytes=receive_bytes, policy_bytes=policy, manager30i=manager30i,
            packet=packet, transfer=transfer, until=until, s=s, origin=origin,
            body30j=body30j, witness=witness, runtime=runtime, source_reads=source_reads,
            signed_bodies=signed_bodies, approved_bodies=approved_bodies,
            admin=s.Root(*protected[0]), observed_admin=s.Root(*observed_admin))
        try:
            return prepare(module=l, params=params, material=material, custody=custody,
                           pending=pending, holder=holder, receive_seconds=receive_seconds,
                           root=root)
        except BaseException:
            pending.close()
            raise

    return dict(parent_material=deepcopy(material), prepare_desk=prepare_desk)


def prepare(*, module, params, material, custody, pending, holder, receive_seconds, root):
    """Bind the retained source in this parent. Only return_review may accept it."""
    return _Desk(module, params, material, custody, pending, holder, receive_seconds, root)


class _Revoked(threading.Event):
    """Shared with Schedule and Run. Loss or withdrawal is terminal."""
    def clear(self):
        raise RuntimeError('withdrawal is final')


class _Local:
    def __reduce__(self):
        raise TypeError('local only')


class _Desk(_Local):
    def __init__(self, module, params, material, custody, pending, holder, receive_seconds, root):
        self._module, self._params, self._material = module, params, material
        self._owner = os.getpid()
        self._once = threading.Lock()
        self._stop = _Revoked()
        self.pending, self.holder = pending, holder
        self.receive_seconds, self.root = receive_seconds, root
        self.observer = custody['observer']
        _need(self.observer is not custody['control'] and
              custody['approved'] == pending.handoff[0] and
              custody['prior_pins'] == pending.handoff[2])
        self.independent = dict(custody, observer=self,
                                receive_offer=lambda: pending.handoff,
                                return_review=self._accept)

    def _accept(self, approved, reviewed):
        self._active()
        _need(self.pending.accept(approved, reviewed) == 20261006)

    def read(self, scope, name):
        # Keep the very observations consumed by supervise06. No second
        # read of a spent source_history, worker identity or transfer grant.
        self._active()
        value = self.observer.read(scope, name)
        if name == 'source_history':
            _need(value['checked'] == self.pending.checked)
            self.scope = deepcopy(scope)
            row = value['proofs'][0]
            self.proof = dict(generation=row['generation'], basis=row['basis'],
                              pins=deepcopy(row['pins']), keys=row['keys'], receipt=row['event'])
        elif name == 'worker_pid':
            self.worker_pid = value
        elif name == 'transfer':
            self.transfer_grant = deepcopy(value)
        return value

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
            flow = self._module.review_flow(pid=pid, ppid=ppid, desk=self, **self._params)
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

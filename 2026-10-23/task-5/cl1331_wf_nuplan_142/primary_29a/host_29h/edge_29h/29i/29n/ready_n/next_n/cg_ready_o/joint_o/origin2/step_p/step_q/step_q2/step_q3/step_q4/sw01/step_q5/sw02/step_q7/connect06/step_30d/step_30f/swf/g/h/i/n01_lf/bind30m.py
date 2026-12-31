"""CL812 binding for schedule.py in the original admitting parent."""
from copy import deepcopy
from hashlib import sha256
import json
import os
from pathlib import PurePosixPath
import stat
import sys
import threading
from types import ModuleType

FLOW = '0a562310b037553bb71a90cb8631c8670b3d98edbdda91da81b20e5a99f3ef39'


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
    Keep custody in CL812. The current independent reservation readback and
    witnessed projections supply prior_pins and approved during prepare_desk.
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


class HolderControl06(_Local):
    """Holder process only. Pass control=self, lease=self.lease to holder06.
    No documents or open directories before confinement. The original
    reservation service owns durable consumption, current status and rewind.
    """
    def __init__(self, *, software_owner, protected, reads, reservation):
        self.pid = os.getpid()
        self.protected, self.reads = protected, reads
        self.reservation = reservation
        catalog = software_owner[0]['CATALOG_Q7.json']
        _need(sha256(catalog).hexdigest() ==
              'ac1a31ad2e2ad63123b45f4d88a14ff19342ce468fd3915b2ac2dfb081bece55')
        self.locations = json.loads(catalog)['per_release']
        self.directory = self._body = None
        self.stage = 'receive'

    def _take(self, stage):
        previous, self.stage = self.stage, None
        _need(previous == stage and self.pid == os.getpid() and
              sys.modules['cl812_limits30h']._STATE == (self.pid, 'holder', self.protected))
        return sys.modules['live_q2']

    def receive(self, *, request, batch, issue, unlock_pin, original, registration_path):
        """After holder06, before serve_worker. Only the trusted holder receives
        the coordinator's original and the separately authenticated issue pin.
        request is CL812's custody['holder_request'], never the worker's incoming frame.
        """
        live = self._take('receive')
        _need(type(request) is bytes and type(original) is bytes and
              live.stamp(unlock_pin) and live.sha(original) == unlock_pin)
        row = json.loads(request)
        dest = row['address']
        _need(live.canon(row) == request and batch == dest['batch'] == 'P09_CG_30N01'
              and issue == dest['issue'] == 'P09_CG_30N01_20261006'
              and type(dest['seed']) is int and dest['seed'] == 20261006 and
              live.stamp(row['entry']) and row['registration'] == live.ref.PLAN and
              row['profile'] == 'BOUND_DEV' and
              live._IMAGE == ('holder', row['software'], row['runtime'], self.pid))
        doc = json.loads(original.decode('utf-8'))
        # The independent pin covers the exact 06 release. Its source pin
        # covers the separate r3 member used in this worker's binding.
        _need(doc['batch'] == batch and doc['issue'] == issue and
              type(doc['seed']) is int and doc['seed'] == dest['seed'] and
              doc['source_sha256'] == row['authorization'] and
              doc['owner_decision'] == row['owner'] == live.ref.DECISION and
              doc['application'] == row['order'] == live.ref.ORDER and
              doc['program'] == row['program'] == live.ref.ENGINE and
              doc['arm'] == row['arm'] == live.ref.ARM and doc['profile'] == row['profile'] and
              doc['draft'] is False and doc['purpose'] == 'scoring' and
              doc['registration_sha256'] == live.ref.PLAN and
              doc['registration_path'] == registration_path and
              PurePosixPath(registration_path).is_absolute())
        if 'entry' in doc:
            _need(doc['entry'] == row['entry'])
        self.address, self.entry = live.canon(dest), row['entry']
        self.request, self.pin, self._body = request, unlock_pin, original
        self.stage = 'granted'

    def granted(self, address, entry):
        self._take('granted')
        _need(type(address) is bytes and address == self.address and entry == self.entry)
        self.stage = 'unlock'
        return self.request, self.pin

    def unlock(self, entry):
        live = self._take('unlock')
        data, self._body = self._body, None
        _need(entry == self.entry and live.sha(data) == self.pin)
        # HolderDesk.admit still runs the original registration file and split gate.
        self.stage = 'reserve'
        return data

    def reserve(self, request):
        live = self._take('reserve')
        _need(request == self.request)
        raw = self.reservation.reserve(self.request)
        self.event, self.store = live._approval(raw, self.request)
        self.stage = 'acquire'
        return raw

    def current(self, event, stage):
        _need(stage in ('acquire', 'groups'))
        live = self._take(stage)
        _need(event == self.event)
        raw = self.reservation.current(event, stage)
        live._live(raw, event, stage)
        self.stage = 'dev_store' if stage == 'acquire' else 'rewind'
        return raw

    def whole_file_witnessed(self, event):
        self._take('rewind')
        _need(event == self.event and self.reservation.whole_file_witnessed(event) is True)
        self.stage = 'group_map'
        return True

    def lease(self, seed, event, key, path, pin):
        # program_q7._file owns the only file open. Lend its parent directory
        # until the next lease or holder shutdown, never a pathname fallback.
        _need(key in ('dev_store', 'group_map'))
        self._take(key)
        _need(type(seed) is int and seed == 20261006 and event == self.event and
              [path, pin] == self.locations[key])
        self._close_directory()
        p = PurePosixPath(path)
        anchor, = (row for row in self.reads if PurePosixPath(row[0]) in p.parents)
        self.directory = sys.modules['cl812_limits30h']._open(anchor)
        try:
            for component in p.parent.relative_to(anchor[0]).parts:
                old = self.directory
                self.directory = os.open(component, os.O_PATH | os.O_DIRECTORY |
                                         os.O_NOFOLLOW | os.O_CLOEXEC, dir_fd=old)
                os.close(old)
            parent = os.fstat(self.directory)
            st = os.stat(p.name, dir_fd=self.directory, follow_symlinks=False)
            generation = (st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns)
            _need(stat.S_ISREG(st.st_mode) and st.st_size > 0)
            if key == 'dev_store':
                _need(generation == self.store)
                self.stage = 'groups'
            return self.directory, (parent.st_dev, parent.st_ino), generation
        except BaseException:
            self._close_directory()
            raise

    def _close_directory(self):
        fd, self.directory = self.directory, None
        if fd is not None:
            os.close(fd)

    def close(self):
        self.stage = self._body = None
        self._close_directory()


class _Desk(_Local):
    def __init__(self, module, params, material, custody, pending, holder, receive_seconds, root):
        self._module, self._params, self._material = module, params, material
        self._owner = os.getpid()
        self._once = threading.Lock()
        self._stop = _Revoked()
        self.pending, self.holder = pending, holder
        self.receive_seconds, self.root = receive_seconds, root
        self.custody = custody
        self.observer = custody['observer']
        _need(self.observer is not custody['control'] and
              pending.approved == pending.handoff[0] and
              pending.prior_pins == pending.handoff[2])
        # Retain any separately supplied constraints. Never replace a conflict.
        for field, value in (('approved', pending.approved), ('prior_pins', pending.prior_pins)):
            if field in custody:
                _need(type(custody[field]) is type(value) and custody[field] == value)
        self.independent = dict(custody, observer=self, approved=pending.approved,
                                prior_pins=pending.prior_pins,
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

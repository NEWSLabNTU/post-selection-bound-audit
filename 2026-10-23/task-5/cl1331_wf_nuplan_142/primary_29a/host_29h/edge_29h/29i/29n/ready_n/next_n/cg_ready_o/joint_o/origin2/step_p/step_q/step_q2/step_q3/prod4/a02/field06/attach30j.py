"""CL812, in-process attachments for the approved 30I application only.
No endpoint discovery, issuer, path access, spawn, approval or log output.
"""
import hashlib
import io
import json
import math
import os
import socket
import stat
import struct
import sys
import time
from threading import Lock

SEED = 20261006
CHUNK = 16384
MANAGER = '651c6f9714bf8cbf5ff30da6b657b1ac559e37c9dfb6e369fc8339e7448232b6'


def need(ok):
    if not ok:
        raise ValueError('30J hold')


def sha(b):
    need(type(b) is bytes and b)
    return hashlib.sha256(b).hexdigest()


def wire(x):
    return (json.dumps(x, ensure_ascii=False, allow_nan=False, sort_keys=True,
                       separators=(',', ':'))+'\n').encode()


def decode(raw):
    x = json.loads(raw)
    need(wire(x) == raw)
    return x


def keys(d, names):
    need(type(d) is dict and set(d) == set(names.split()))
    return d.copy()


def once(fn):
    owner, lock = os.getpid(), Lock()
    def call(*args, **kw):
        need(owner == os.getpid() and lock.acquire(False))
        return fn(*args, **kw)
    return call


def check_fd(f, generation):
    import fcntl
    fd = f.fileno()
    st = os.fstat(fd)
    flags = fcntl.fcntl(fd, fcntl.F_GETFL)
    need(stat.S_ISREG(st.st_mode) and st.st_size > 0 and
         flags & os.O_ACCMODE == os.O_RDONLY and not flags & os.O_PATH and
         not os.get_inheritable(fd) and f.tell() == os.lseek(fd, 0, os.SEEK_CUR) == 0)
    need(wire([st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns]) == wire(generation))
    return fd


class _Link:
    """Dedicated, already authorised, credential-passing seqpacket connection."""
    def __init__(self, sock, peer, deadline, maximum):
        self.sock = sock
        self.owner = os.getpid()
        self.peer = peer
        self.deadline = deadline
        self.maximum = maximum
        need(type(maximum) is int and maximum > 0 and type(deadline) in (int, float)
             and math.isfinite(deadline) and type(peer) is tuple and len(peer) == 3
             and all(type(v) is int and v > 0 for v in peer) and peer[0] != self.owner)
        need(sock.family == socket.AF_UNIX and sock.type == socket.SOCK_SEQPACKET
             and not sock.get_inheritable() and sock.getsockopt(socket.SOL_SOCKET, socket.SO_PASSCRED) == 1)
        need(sock.getsockopt(socket.SOL_SOCKET, socket.SO_PEERCRED, 12) == struct.pack('3i', *peer))

    def budget(self):
        left = self.deadline - time.monotonic()
        need(left > 0 and self.owner == os.getpid())
        self.sock.settimeout(left)

    def send(self, raw, fd=None):
        self.budget()
        need(type(raw) is bytes and 0 < len(raw) <= CHUNK)
        extra = [] if fd is None else [(socket.SOL_SOCKET, socket.SCM_RIGHTS, struct.pack('i', fd))]
        need(self.sock.sendmsg([raw], extra) == len(raw))

    def recv(self, want_fd=False):
        self.budget()
        fds, creds = [], []
        try:
            raw, ancillary, flags, _ = self.sock.recvmsg(
                CHUNK, socket.CMSG_SPACE(12)+socket.CMSG_SPACE(4), socket.MSG_CMSG_CLOEXEC)
            for level, kind, part in ancillary:
                if (level, kind) == (socket.SOL_SOCKET, socket.SCM_RIGHTS):
                    fds.extend(i for i, in struct.iter_unpack('i', part))
                elif (level, kind) == (socket.SOL_SOCKET, socket.SCM_CREDENTIALS):
                    creds.append(part)
            need(raw and not flags & ~socket.MSG_CMSG_CLOEXEC and len(ancillary) == 1+int(want_fd)
                 and creds == [struct.pack('3i', *self.peer)] and len(fds) == int(want_fd))
            if want_fd:
                return raw, fds.pop()
            return raw
        finally:
            for fd in fds:
                os.close(fd)


def scope(request, pid):
    doc = decode(request)
    need(doc['address']['pid'] == pid and doc['address']['seed'] == SEED and
         doc['profile'] == 'BOUND_DEV')
    return doc['group_map']


def holder_once(methods, sock, peer, deadline, maximum):
    """Holder process only. Own and close this endpoint, even on failure."""
    with sock:
        methods = keys(methods, 'admit acquire groups')
        line = _Link(sock, peer, deadline, maximum)
        request = line.recv()
        group_pin = scope(request, peer[0])
        gate, original = methods['admit'](request)
        admission = decode(original)
        need(admission['request'] == sha(request))
        event = admission['event']
        line.send(wire(gate))
        line.send(original)
        need(line.recv() == wire(['acquire', event]))
        with methods['acquire'](event) as stream:
            fd = check_fd(stream, admission['store'])
            line.send(wire(['store', event]), fd)
        need(stream.closed)
        need(line.recv() == wire(['groups', event]))
        groups = methods['groups'](event)
        need(sha(groups) == group_pin and len(groups) <= maximum)
        line.send(wire(['groups', event, len(groups)]))
        for offset in range(0, len(groups), CHUNK):
            line.send(groups[offset:offset+CHUNK])


class HolderClient:
    def __init__(self, sock, peer, deadline, maximum):
        try:
            self.link = _Link(sock, peer, deadline, maximum)
            self.step = 'admit'
        except BaseException:
            sock.close()
            raise

    def _burn(self, stage):
        old, self.step = self.step, None
        need(old == stage)

    def admit(self, request):
        link = self.link
        try:
            self._burn('admit')
            self.pin = scope(request, os.getpid())
            link.send(request)
            gate = decode(link.recv())
            raw = link.recv()
            rec = decode(raw)
            need(rec['request'] == sha(request))
            self.event, self.generation = rec['event'], rec['store']
            self.step = 'acquire'
            return gate, raw
        except BaseException:
            link.sock.close()
            raise

    def acquire(self, event):
        link = self.link
        try:
            self._burn('acquire')
            need(event == self.event)
            link.send(wire(['acquire', event]))
            raw, fd = link.recv(True)
            try:
                stream = io.FileIO(fd, 'rb', closefd=True)
            except BaseException:
                os.close(fd)
                raise
            try:
                need(raw == wire(['store', event]))
                check_fd(stream, self.generation)
                self.step = 'groups'
                return stream
            except BaseException:
                stream.close()
                raise
        except BaseException:
            link.sock.close()
            raise

    def groups(self, event):
        link = self.link
        with link.sock:
            self._burn('groups')
            need(event == self.event)
            link.send(wire(['groups', event]))
            op, key, size = decode(link.recv())
            need(op == 'groups' and key == event and type(size) is int and 0 < size <= link.maximum)
            buf = bytearray()
            while len(buf) < size:
                part = link.recv()
                need(len(part) == min(CHUNK, size-len(buf)))
                buf.extend(part)
            raw = bytes(buf)
            need(sha(raw) == self.pin)
            return raw


def require_state(role, pid, ppid, seed):
    state = sys.modules['cl812_limits30h']._STATE
    need(type(seed) is int and seed == SEED and (pid, ppid) == (os.getpid(), os.getppid())
         and state[:2] == (pid, role) and 'cl812_host30h_l' in sys.modules)
    return state[2]


class Observation:
    """Same-session cross-check. All evidence still comes from the real witness."""
    def __init__(self, origin):
        self.origin = origin
        self.stream = self.session = self.order = None
        self.attempts, self.complete_count = [], 0
        self.failure = self.closed_ok = self.spent = False

    def __getattr__(self, name):
        # Keep the original implementation for these per-call checks only.
        if name not in ('admission','same_pair','key','end'):
            raise AttributeError(name)
        return getattr(self.origin, name)

    def same_store(self, stream, generation):
        if self.stream is None:
            self.stream, self.generation = stream, generation
        need(self.stream is stream and generation == self.generation and not self.spent)
        return self.origin.same_store(stream, generation)

    def whole_file(self, stream, generation, count, pin):
        need(stream is self.stream and self.generation == generation and generation[2] == count)
        return self.origin.whole_file(stream, generation, count, pin)

    def mapping(self, raw, table, order):
        need(self.order is None)
        result = self.origin.mapping(raw, table, order)
        need(result is True)
        self.order = tuple(order)
        need(len(self.order) == 2915)
        return result

    def same_reader(self, session, stream, generation, fields):
        if self.session is None:
            self.session = session
        need(stream is self.stream and session is self.session and session.stream is stream
             and generation == self.generation)
        return self.origin.same_reader(session, stream, generation, fields)

    def begin(self, n, key, fields):
        need(not self.failure and not self.closed_ok and
             len(self.attempts) == self.complete_count == n-1 and self.order[n-1] == key)
        self.failure = True
        self.attempts.append(key)
        result = self.origin.begin(n, key, fields)
        need(result is True)
        self.failure = False
        return result

    def complete(self, n, key, fields):
        need(not self.failure and len(self.attempts) == n == self.complete_count+1
             and self.attempts[-1] == key)
        self.failure = True
        result = self.origin.complete(n, key, fields)
        need(result is True)
        self.complete_count += 1
        self.failure = False
        return result

    def closed(self, session, attempts, full):
        need(session is self.session and session.closed and not self.failure)
        result = self.origin.closed(session, attempts, full)
        self.closed_ok = result is True and full is True
        return result

    def journal(self, receipt):
        need(self.closed_ok and self.stream.closed and not self.spent and
             self.complete_count == len(self.order) and tuple(self.attempts) == self.order)
        self.spent = True
        observed = self.origin.journal(receipt)
        need(tuple(observed['attempts']) == self.order == tuple(observed['completed'])
             and self.generation == tuple(observed['generation']))
        return observed


def _events(loaded, origins, collect):
    state = []
    @once
    def attest_loaded(raw):
        need(not state)
        result = loaded(raw)
        need(result is True)
        state.append('loaded')
        return result

    @once
    def attest_origins(raw):
        need(state == ['loaded'])
        result = origins(raw)
        need(result is True)
        state.append('origins')
        return result

    @once
    def inputs(seed):
        need(type(seed) is int and seed == SEED and state == ['loaded','origins'])
        return collect(seed)
    return dict(attest_loaded=attest_loaded, attest_origins=attest_origins, inputs=inputs)


def child_events(pid, ppid, seed, *, loaded, origins, collect):
    protected = require_state('child', pid, ppid, seed)

    def inputs(s):
        require_state('child', pid, ppid, s)
        supplied = collect(s)
        standard = 'plan parent_ids lifetime binding_bytes proof witness journal authority receive_seconds'
        routed = 'holder' in supplied
        data = keys(supplied, standard + (' holder transfer' if routed else ' provider take'))
        proof = data['proof']
        need(data['journal'] is not data['authority'])
        data['journal'] = Observation(data['journal'])
        if routed:
            transfer = data.pop('transfer')
            data['provider'] = HolderClient(*data.pop('holder'))
        else:
            transfer = data.pop('take')

        @once
        def take(address, entry):
            require_state('child', pid, ppid, s)
            dest = decode(address)
            need(dest['pid'] == pid and dest['seed'] == SEED and
                 dest['plan_sha256'] == sha(data['plan']) and
                 dest['binding_sha256'] == sha(data['binding_bytes']))
            ready, received = transfer(address, entry)
            pins = keys(received, 'address entry summary source_pid token key root source_ids attestor')
            peer = sys.modules['cl812_live_q2']
            root = pins['root']
            if type(root) is tuple:
                pins['root'] = peer.s.Root(*root)
            spool = pins['root']
            need(type(spool) is peer.s.Root and (spool.path, spool.device, spool.inode) not in protected)
            need(pins['source_pid'] not in (pid, ppid) and ready == peer.message(
                address, entry, pins['summary'], proof, pins['source_pid']))
            return ready, pins
        data['take'] = take
        return data

    return _events(loaded, origins, inputs)


def parent_events(*, loaded, origins, receive_offer, approved, prior_pins, return_review,
                  accepted, control, observer, child_ids, lifetime, grace, max_bytes):
    """No access to Batch.accept, a source grant or a holder descriptor."""
    @once
    def open_events(pid, ppid, seed):
        protected = require_state('parent', pid, ppid, seed)
        need(control is not observer and type(approved) is bytes and
             type(prior_pins) is tuple and len(prior_pins) == 3)

        def inputs(s):
            require_state('parent', pid, ppid, s)
            proposal, prepared, prior = receive_offer()
            need(proposal == approved and type(proposal) is bytes and
                 prior == prior_pins and type(prior) is tuple and len(prepared) == 3)
            plan = decode(approved)
            need(plan['profile'] == 'BOUND_DEV' and
                 tuple(t['seed'] for t in plan['tickets']) == (SEED, SEED+1, SEED+2))
            def root(row):
                return dict(path=row[0], device=row[1], inode=row[2])
            need([plan['admin'], plan['private']] == list(map(root, protected[:2])))
            @once
            def forward(reviewed):
                need(type(reviewed) is bytes and reviewed == approved)
                # Only this pair is returned. The retained source keeps first().
                need(return_review(approved, reviewed) is None)

            @once
            def witnessed(batch):
                need(batch == plan['batch'])
                row = accepted(batch)
                need(row['batch'] == batch and row['plan'] == sha(approved))
                return row

            desk = _Control(approved, control)
            view = _Observer(approved, observer, desk)
            return dict(plan=approved, prepared=prepared, prior=prior, accepted=witnessed,
                        control=desk, observer=view, child_ids=child_ids,
                        watch=root(protected[2]), archive=root(protected[3]),
                        lifetime=lifetime, grace=grace, max_bytes=max_bytes,
                        review_delivery=forward if return_review is not None else None)
        return _events(loaded, origins, inputs)
    return open_events


def launch(manager_bytes, *, application, parent_material, independent):
    """Only in CL812. No fallback launcher or role acquisition."""
    from types import ModuleType
    need(sha(manager_bytes) == MANAGER)
    manager = ModuleType('cl812_manager30i')
    exec(compile(manager_bytes, 'manager30i.py', 'exec', dont_inherit=True), vars(manager))
    exact = keys(application, 'path identity main_sha worker worker_sha')
    return manager.dispatch(**exact, material=parent_material,
                            open_events=parent_events(**independent))


class _Bound:
    def __init__(self, approved, origin):
        self.scope = wire(dict(plan=sha(approved), ticket=decode(approved)['tickets'][0]))
        self.origin = origin
        self.owner = os.getpid()
        self.used = set()

    def _check(self, scope):
        need(self.owner == os.getpid() and wire(scope) == self.scope)

    def read(self, scope, name):
        self._check(scope)
        need(name in self.allowed and name not in self.used)
        self.used.add(name)
        return self.origin.read(scope, name)


class _Observer(_Bound):
    allowed = frozenset(('source_history','projection','isolation_parent','projection_event',
                         'isolation_child','worker_pid','transfer','access'))

    def __init__(self, approved, origin, desk):
        super().__init__(approved, origin)
        self.desk = desk

    def read(self, scope, name):
        result = super().read(scope, name)
        if name == 'worker_pid':
            need(type(result) is int and result > 1 and result != self.owner)
            self.desk.child = result
        if name == 'projection_event':
            self.desk.projection = result
        return result


def _sequence():
    yield 'reserve', 0
    yield 'fit', 0
    yield 'open', 0
    for n in range(1, 2916):
        yield 'fetch', n
    for stage in ('audit','put','seal'):
        yield stage, 2915
    yield 'close', 0
    yield 'commit', 0


class _Control(_Bound):
    allowed = frozenset(('source_history','isolation_parent','isolation_child',
                         'reservation','reserved','control_account'))

    def __init__(self, approved, origin):
        super().__init__(approved, origin)
        self.cursor = _sequence()
        self.phase = self.child = self.projection = self.entry = None

    def active(self, scope, side, stage, n, request_digest):
        self._check(scope)
        need(self.phase != 'held' and next(self.cursor) == (stage, n))
        self.phase = 'held'
        need(side == ('parent' if stage in ('reserve','close','commit') else 'child'))
        pid = self.owner if stage == 'reserve' else self.child
        need(pid is not None and type(n) is int and
             request_digest == sha(wire(dict(seed=SEED, stage=stage, ordinal=n, pid=pid))))
        allowed = self.origin.active(scope, side, stage, n, request_digest)
        need(allowed is True)
        self.phase = stage
        return allowed

    def reserve(self, scope, projection_ref):
        self._check(scope)
        need(self.phase == 'reserve' and self.projection is not None and projection_ref == self.projection)
        self.phase = 'held'
        self.entry = self.origin.reserve(scope, projection_ref)
        self.phase = 'reserved'
        return self.entry

    def commit(self, scope, entry, archived):
        self._check(scope)
        need(self.phase == 'commit' and self.entry is not None and self.entry == entry and
             'control_account' in self.used)
        self.phase = 'held'
        return self.origin.commit(scope, entry, archived)

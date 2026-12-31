"""Parent-only scheduling for the unmodified 30K manager.

There is no CLI, endpoint owner, default provider, live permission or test mode.
Only CL812 may bind a reviewed controller in the original monitored manager.
"""
import hashlib
import json
import math
import os
import select
import socket
import stat
import struct
import sys
import threading
import time
from types import ModuleType

SEED = 20261006
ATTACH = 'fc638c1ab20309833d61969c351a1fdd223dbd7713466c6e61dfc45cc1130cff'
MANAGER = '9868201a2e12fc571a731b1e699fc13aaed56b8b9f0ee567c84fc20e94297960'
POLICY = 'ae3f3b70f9c7c3e7dd23566eeddc1497a2aaa8bd1dbdcfd0b3dc95c37c4eeee8'
WORKER = 'e1ec70ab0fc7b5f56bd3cbe9194b9c5fb00f4f8f40a683313e8c99592fa3bf34'
MAIN = 'd42961053ec7df5126279eeb670ec68cfe34f535214a4784f834909d9ffcf924'
MARKER = str(SEED)+'.launched'
_ONCE = threading.Lock()


def need(ok):
    if not ok:
        raise ValueError('P09 scheduling held')


def pinned(raw, expected):
    need(type(raw) is bytes and hashlib.sha256(raw).hexdigest() == expected)


def module(name, raw, expected):
    pinned(raw, expected)
    m = ModuleType(name)
    exec(compile(raw, name+'.py','exec',dont_inherit=True), vars(m))
    return m


def seconds(x):
    need(type(x) in (int,float) and math.isfinite(x) and x>0)
    return float(x)


class Run:
    """One supervised task. Failure and withdrawal never grant completion."""
    def __init__(self, lifetime, grace, revoked):
        self.owner = os.getpid()
        self.revoked = revoked
        self.grace = seconds(grace)
        self.deadline = time.monotonic() + seconds(lifetime)
        self.stop = threading.Event()
        self.done = threading.Event()
        self.failed = threading.Event()
        self.used = threading.Lock()
        self.thread = None

    def active(self):
        need(os.getpid()==self.owner and not self.revoked.is_set() and
             not self.stop.is_set() and not self.failed.is_set())
        remaining = self.deadline - time.monotonic()
        if remaining <= 0:
            raise TimeoutError('control lifetime')
        return remaining

    def begin(self, task):
        self.active()
        need(self.used.acquire(False))
        def execute():
            try:
                self.active()
                task()
                self.active()
            except BaseException:
                # Do not propagate payload, exception text or tracebacks across roles.
                self.failed.set()
                self.stop.set()
                self.revoked.set()
            finally:
                self.done.set()
        thread = threading.Thread(target=execute, name='p09-parent-control', daemon=True)
        thread.start()
        self.thread = thread

    def wait(self):
        need(self.thread is not None)
        self.thread.join(self.active())
        need(self.done.is_set() and not self.thread.is_alive())
        self.active()

    def close(self):
        self.stop.set()
        if self.thread is not None:
            self.thread.join(self.grace)
            need(self.done.is_set() and not self.thread.is_alive())


def ready(sock, run, writing=False):
    # The 50 ms interval is only a cancellation wakeup, not a new timeout
    # or repeat of a request. Frame I/O still obeys the shared absolute deadline.
    while True:
        remaining = run.active()
        rd, wr, bad = select.select([] if writing else [sock], [sock] if writing else [],
                                    [sock], min(remaining,0.05))
        need(not bad)
        if rd or wr:
            run.active()
            return


class Link:
    """Only the socket operations used by the original codec. No descriptor forwarding."""
    def __init__(self, sock, run):
        self.sock, self.run = sock, run
        self.family, self.type = sock.family, sock.type
        self.getsockopt = sock.getsockopt
        self.get_inheritable = sock.get_inheritable

    def settimeout(self, seconds_left):
        self.sock.settimeout(min(self.run.active(), seconds_left))

    def recvmsg(self, *args):
        ready(self.sock, self.run)
        self.sock.settimeout(self.run.active())
        return self.sock.recvmsg(*args)

    def sendmsg(self, *args):
        ready(self.sock, self.run, True)
        self.sock.settimeout(self.run.active())
        return self.sock.sendmsg(*args)


def peer_tuple(codec, scope_bytes, launched, owner, ids, kernel):
    # The only admissible PID came from the parent's mark('launched',who).
    obj = json.loads(launched)
    pid = obj['pid']
    need(type(pid) is int and pid>1 and pid!=owner and
         codec.wire(dict(scope=json.loads(scope_bytes),pid=pid))==launched)
    need(type(ids) is tuple and len(ids)==2 and all(type(x) is int and x>0 for x in ids))
    peer = (pid,*ids)
    need(type(kernel) is bytes and struct.pack('3i',*peer)==kernel)
    return peer


def _stamp(info):
    need(stat.S_ISREG(info.st_mode) and info.st_nlink==1 and
         info.st_uid==os.geteuid() and stat.S_IMODE(info.st_mode)==0o600)
    return (info.st_dev,info.st_ino,info.st_size,info.st_mtime_ns,info.st_ctime_ns)


class Launch:
    """Inside CL812's existing admin authority. No material is forwarded to the child."""
    def __init__(self, codec, scope, ids, run):
        guard = sys.modules['cl812_limits30h']
        owner, role, roots = guard._STATE
        need(owner==run.owner and role=='parent' and len(roots)==4)
        self.supervisor = sys.modules['cg_supervisor_o']
        self.root = self.supervisor.Root(*roots[0])
        self.path = self.root.checked()/MARKER
        self.scope = codec.wire(scope)
        self.ids, self.run, self.codec = ids, run, codec
        self.stamp = self.peer = None
        try:
            self.path.lstat()
        except FileNotFoundError:
            return
        raise ValueError('prior launch mark')

    def identify(self, sock, contact):
        self.run.active()
        kernel = sock.getsockopt(socket.SOL_SOCKET,socket.SO_PEERCRED,12)
        if contact==0:
            need(self.peer is None and struct.unpack("3i",kernel)[1:]==self.ids)
            # The socket can be queued before mark(). Only wait for publication.
            # The original _once uses exclusive create and the original _read
            # checks stable bytes. Never retry a failed read or a changed marker.
            while True:
                self.run.active()
                try:
                    info = self.path.lstat()
                except FileNotFoundError:
                    info = None
                if info is not None:
                    current = _stamp(info)
                    if current[2]>0:
                        break
                self.run.stop.wait(min(self.run.active(),0.01))
            raw = self.supervisor._read(self.root,MARKER)
            self.peer = peer_tuple(self.codec,self.scope,raw,self.run.owner,self.ids,kernel)
            self.stamp = current
        else:
            need(contact==1 and self.peer is not None)
        need(self.root.checked()/MARKER==self.path and self.stamp==_stamp(self.path.lstat()))
        self.codec.check_peer(sock,self.peer)
        self.run.active()
        return self.peer


def classify(codec, raw, pid, ppid, contact, serial):
    need(type(contact) is int and contact in (0,1) and type(serial) is int and
         serial>=0 and (contact==0)==(serial==0))
    name, args = codec.parse_request(raw,pid,ppid,serial)
    opening = ('packet','attest_loaded','attest_origins','inputs')
    if serial<len(opening):
        need(name==opening[serial])
        if serial==0:
            need(args==[])
        elif serial<3:
            need(len(args)==1 and type(args[0]) is bytes)
        else:
            need(len(args)==1 and type(args[0]) is int and args[0]==SEED)
    else:
        need(name not in opening)
    return name, args, name=='confirm' and len(args)==3 and args[0]=='RETURN'


def relay(codec, link, run, peer, exchange, contact, serial):
    raw = codec.recv_frame(link,peer,run.deadline)
    name, args, last = classify(codec,raw,peer[0],run.owner,contact,serial)
    if name == 'transfer':
        pending = run.desk.pending
        address, entry = args
        plan, prepared, _ = pending.handoff
        seed, issue, binding = prepared[0]
        need(seed == SEED and entry == run.fit_entry and
             address == codec.wire(dict(batch=json.loads(plan)['batch'], seed=SEED,
                 issue=issue, pid=peer[0], plan_sha256=codec.digest(plan),
                 binding_sha256=codec.digest(binding))))
    elif name == 'received':
        # The worker has drained the stream. The source can now reach its
        # next pending request without waiting on a consume reply from us.
        run.delivery.join(run.active())
        need(not run.delivery.is_alive())
    run.active()
    # CL812 alone judges every operation. Do not mirror a request as an approval.
    reply = exchange(contact,raw)
    run.active()
    need(type(reply) is bytes and 0<len(reply)<=codec.LIMIT)
    value = codec.response(reply,raw)
    if contact==0:
        codec.software_only(value)
    elif name == 'inputs':
        # The same proof is matched by supervise06 against both histories
        # before it releases the actual reservation entry to this worker.
        run.proof = value['proof']
        run.receive_seconds = value['receive_seconds']
    elif name == 'transfer':
        # The independent exchange holds the current private channel grant.
        # No credential, commitment or worker identity comes from the request.
        need(value['source_pid'] == pending.process.pid == pending.peer[0] and
             value['source_ids'] == pending.peer[1:])
        # The worker dialled this holder in events.receive before asking for transfer.
        # Only the authenticated CL812 parent sends the independent request.
        endpoint, identity, until, _ = run.desk.holder
        deadline = min(until, run.deadline)
        request = run.desk.custody['holder_request']
        run.holder_sock = codec.dial(endpoint, identity, deadline)
        run.holder_request = request
        codec.send_frame(Link(run.holder_sock, run), identity,
                         codec.wire(codec.pack((peer, request))), deadline)
        published = threading.Event()

        def one_transfer(member):
            run.active()
            need(member == SEED)
            return dict(pid=peer[0], child_ids=peer[1:], entry=run.fit_entry,
                        proof=run.proof, seconds=run.receive_seconds,
                        token=value['token'], key=value['key'], root=value['root'])

        def publish(ready_bytes):
            need(ready_bytes == value['ready'])
            run.active()
            codec.send_frame(link,peer,reply,run.deadline)
            published.set()
            return True

        def deliver():
            try:
                pending.transfer(SEED, one_transfer=one_transfer, publish=publish)
            except BaseException:
                run.revoked.set()
                published.set()

        # transfer waits for the next source request. This same relay must
        # answer consume before the worker can read even the first frame.
        run.delivery = threading.Thread(target=deliver, daemon=False)
        run.delivery.start()
        need(published.wait(run.active()))
        run.active()
        return False
    elif name == 'reserved':
        # CL812 has independently read the holder's committed reservation.
        need(args == [run.fit_entry] and value == run.holder_record)
    elif last or serial in (1,2):
        need(value is True)
    codec.send_frame(link,peer,reply,run.deadline)
    # One synchronous handoff per existing worker transition. Reply first:
    # only then can the worker enter the matching holder method.
    if name == 'confirm' and args[0] == 'RESERVED_BEFORE_DEV':
        _holder_event(codec, run, 'reserve')
    elif name == 'admission':
        _holder_event(codec, run, 'acquire')
    elif name == 'whole_file':
        _holder_event(codec, run, 'groups', (args, value))
    return last


def serve(listener, launch, run, codec, bind):
    session = None
    serial = 0
    with listener:
        for contact in (0,1):
            ready(listener,run)
            listener.settimeout(run.active())
            sock,_ = listener.accept()
            with sock:
                sock.setsockopt(socket.SOL_SOCKET,socket.SO_PASSCRED,1)
                peer = launch.identify(sock,contact)
                if contact==0:
                    # Only authenticated process IDs pass to the controller factory.
                    session = bind(pid=peer[0],ppid=run.owner)
                    need(callable(session.exchange))
                else:
                    listener.close()
                line = Link(sock,run)
                while True:
                    last = relay(codec,line,run,peer,session.exchange,contact,serial)
                    serial += 1
                    if contact==0 or last:
                        break
                # K packet() has shut down writes. The event client closes after RETURN.
                ready(sock,run)
                sock.settimeout(run.active())
                need(sock.recv(1)==b'')
    run.active()


def arm(codec, scope, ids, run, bind):
    current = Launch(codec,scope,ids,run)
    listener = socket.socket(socket.AF_UNIX,socket.SOCK_SEQPACKET)
    try:
        need(not listener.get_inheritable())
        listener.setsockopt(socket.SOL_SOCKET,socket.SO_PASSCRED,1)
        listener.bind(codec.address(run.owner))
        listener.listen(1)
        run.begin(lambda:serve(listener,current,run,codec,bind))
    except BaseException:
        listener.close()
        raise
    return listener


class Schedule:
    """Forward the original control unchanged. The sole new work is local scheduling."""
    def __init__(self, original, codec, bind, revoked, desk):
        self.desk = desk
        self.control = original['control']
        need(self.control is not original['observer'])
        self.ids = original['child_ids']
        self.lifetime,self.grace = original['lifetime'],original['grace']
        self.codec,self.bind,self.revoked = codec,bind,revoked
        self.owner = os.getpid()
        self.once = threading.Lock()
        self.run = self.listener = None

    def guard(self):
        need(os.getpid()==self.owner and not self.revoked.is_set())
        if self.run is not None:
            self.run.active()

    def read(self,scope,name):
        self.guard()
        observed = self.control.read(scope,name)
        self.guard()
        if name=='reserved':
            need(self.once.acquire(False))
            need(self.codec.wire(observed)==self.codec.wire(
                 dict(exclusive=True,current=True,prior_closed=True)))
            self.run = Run(self.lifetime,self.grace,self.revoked)
            self.run.desk = self.desk
            self.run.held = dict(observed)
            self.run.holder_sock = None
            self.run.open_entry = None
            self.listener = arm(self.codec,scope,self.ids,self.run,self.bind)
            self.guard()
        return observed

    def reserve(self,scope,projection):
        self.guard()
        self.entry = self.control.reserve(scope,projection)
        return self.entry

    def active(self,scope,side,stage,n,request_digest):
        self.guard()
        if stage in ('close','commit'):
            self.run.wait()
        value = self.control.active(scope,side,stage,n,request_digest)
        if stage == 'fit' and value is True:
            self.run.fit_entry = self.entry
        if self.run is not None:
            self.run.open_entry = self.entry if stage == 'open' and value is True else None
        self.guard()
        return value

    def commit(self,scope,entry,archived):
        self.guard()
        self.run.wait()
        return self.control.commit(scope,entry,archived)

    def close(self):
        if self.run is not None:
            try:
                self.run.close()
            finally:
                if self.run.holder_sock is not None:
                    self.run.holder_sock.close()
                if self.listener is not None:
                    self.listener.close()


def _holder_event(codec, run, stage, whole=None):
    """Existing protected parent only. No holder access to any protected root."""
    _, identity, until, _ = run.desk.holder
    deadline = min(until, run.deadline)
    line = Link(run.holder_sock, run)
    op, ref, generation = codec.decode(codec.recv_frame(line, identity, deadline))
    run.active()
    need(op == stage and run.open_entry == run.fit_entry)
    sup = sys.modules['cg_supervisor_o']
    admin = sup.Root(*sys.modules['cl812_limits30h']._STATE[2][0])
    mark = sup._read(admin, str(SEED)+'.custody2-reservation')
    prior = codec.decode(mark)
    need(prior['scope'] == run.desk.scope and prior['value']['entry'] == run.fit_entry)
    key = str(SEED)+'.holder-reservation'
    if stage == 'reserve':
        need(ref == sup.digest(run.holder_request))
        store = sys.modules['live_q2']._file_id(generation)
        event = sup.digest(sup.wire(dict(entry=run.fit_entry, request=ref, store=store)))
        record = sup.wire(dict(request=ref, event=event, store=store, **run.held,
                               retained=True, single_use=True))
        # One fixed name per member, regardless of PID, request digest or generation.
        # _once does exclusive creation, file fsync and directory fsync.
        run.active()
        sup._once(admin, key, record)
        run.holder_record = sup._exact(admin, key, record)
        result = run.holder_record
    else:
        record = codec.decode(sup._exact(admin, key, run.holder_record))
        need(ref == record['event'] and generation == tuple(record['store']))
        if stage == 'groups':
            args, accepted = whole
            need(accepted is True and args == [generation, generation[2],
                                               codec.decode(run.holder_request)['dev_store']])
        result = sup.wire(dict(event=ref, stage=stage, current=record['current'],
                               exclusive=record['exclusive']))
    run.active()
    codec.send_frame(line, identity, codec.wire(codec.pack((result, whole))), deadline)
    if stage == 'groups':
        run.holder_sock.close()


class _Reservation06:
    """Holder only. The same authenticated connection carries no file descriptors."""
    def __init__(self, codec, deadline, reads):
        self.codec, self.deadline, self.reads = codec, deadline, reads
        self.whole = None

    def _call(self, stage, ref):
        raw = self.codec.wire(self.codec.pack((stage, ref, self.generation)))
        self.codec.send_frame(self.link, self.peer, raw, self.deadline)
        answer = self.codec.recv_frame(self.link, self.peer, self.deadline)
        result, self.whole = self.codec.decode(answer)
        return result

    def reserve(self, request):
        # The original split gate has already succeeded. Measure metadata only.
        # HolderControl06.lease checks this generation at its one actual open.
        from pathlib import PurePosixPath
        path, self.pin = self.location
        need(self.codec.decode(request)['dev_store'] == self.pin)
        p = PurePosixPath(path)
        root, = (r for r in self.reads if PurePosixPath(r[0]) in p.parents)
        fd = sys.modules['cl812_limits30h']._open(root)
        try:
            for part in p.parent.relative_to(root[0]).parts:
                prev = fd
                fd = os.open(part, os.O_PATH | os.O_DIRECTORY | os.O_NOFOLLOW |
                             os.O_CLOEXEC, dir_fd=prev)
                os.close(prev)
            st = os.stat(p.name, dir_fd=fd, follow_symlinks=False)
            need(stat.S_ISREG(st.st_mode) and st.st_size > 0)
            self.generation = (st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns)
        finally:
            os.close(fd)
        raw = self._call('reserve', self.codec.digest(request))
        self.event, store = sys.modules['live_q2']._approval(raw, request)
        need(store == self.generation)
        return raw

    def current(self, event, stage):
        need(event == self.event)
        return self._call(stage, event)

    def whole_file_witnessed(self, event):
        evidence, self.whole = self.whole, None
        args, accepted = evidence
        return (event == self.event and accepted is True and
                args == [self.generation, self.generation[2], self.pin])


def holder06(main_name, *, receive_bytes, attachment, listener, deadline, maximum,
             bind30m, policy, **owner):
    """In the trusted holder only. Supply the grant here, never in launch()."""
    ingress = module('receive06_30n01', receive_bytes,
                     '36ea6a2f57439e59713058ad5c3968d83e6d5fe9b87003942d08a2cdc9394cdf')
    attach = module('attach30j', attachment, ATTACH)
    codec = module('p09_codec', policy, POLICY)
    reservation = _Reservation06(codec, deadline, owner['reads'])
    control = bind30m.HolderControl06(software_owner=owner['software'],
                                     protected=owner['protected'], reads=owner['reads'],
                                     reservation=reservation)
    reservation.location = control.locations['dev_store']
    methods = ingress.receive(main_name, role='holder', control=control,
                              lease=control.lease, **owner)
    listener.setsockopt(socket.SOL_SOCKET, socket.SO_PASSCRED, 1)
    listener.listen(2)
    holder = (listener.getsockname(), (os.getpid(), os.geteuid(), os.getegid()),
              deadline, maximum)

    def serve_worker(manager_peer, *, original, unlock_pin, registration_path):
        # Worker connects during inputs. CL812 connects on the same endpoint
        # during transfer, only after independently identifying that worker.
        try:
            with listener:
                codec.budget(listener, deadline)
                sock, _ = listener.accept()
                with sock:
                    sock.setsockopt(socket.SOL_SOCKET, socket.SO_PASSCRED, 1)
                    codec.budget(listener, deadline)
                    control_link, _ = listener.accept()
                    with control_link:
                        listener.close()
                        control_link.setsockopt(socket.SOL_SOCKET, socket.SO_PASSCRED, 1)
                        peer, request = codec.decode(codec.recv_frame(
                            control_link, manager_peer, deadline))
                        reservation.link, reservation.peer = control_link, manager_peer
                        control.receive(request=request, batch='P09_CG_30N01',
                                        issue='P09_CG_30N01_20261006', original=original,
                                        unlock_pin=unlock_pin, registration_path=registration_path)
                        return attach.holder_once(methods, sock, peer, deadline, maximum)
        finally:
            control.close()

    return holder, serve_worker


def launch(manager_bytes, *, attachment, policy, application, parent_material,
           prepare_desk):
    """Only in the authorized manager. bind(pid=...,ppid=...) belongs to CL812.
    No issuer, default exchange, credential, real invocation, spawn or child patch.
    """
    need(_ONCE.acquire(False) and sys.platform=='linux')
    need(type(application) is dict)
    pinned(manager_bytes,MANAGER)
    pinned(application['worker'],WORKER)
    need(application['worker_sha']==WORKER and application['main_sha']==MAIN)
    attach = module('attach30j',attachment,ATTACH)
    codec = module('p09_codec',policy,POLICY)
    # Same manager and application as attach30j.launch. Defer its parent_events
    # binding to the loaded callback, after host_q2 has linked the actual graph.
    attach.need(attach.sha(manager_bytes) == attach.MANAGER)
    manager = ModuleType('cl812_manager30i')
    exec(compile(manager_bytes, 'manager30i.py', 'exec', dont_inherit=True), vars(manager))
    exact = attach.keys(application, 'path identity main_sha worker worker_sha')
    desk = schedule = None

    def open_events(pid, ppid, seed):
        nonlocal desk, schedule
        desk = prepare_desk(manager30i=manager, s=sys.modules['cg_supervisor_o'],
                            origin=sys.modules['origin_ready'], transfer=sys.modules['transfer_o'])
        independent, bind, revoked = desk.independent, desk.bind, desk.revoked
        need(callable(bind) and type(independent) is dict)
        need(isinstance(revoked,threading.Event) and not revoked.is_set())
        schedule = Schedule(independent,codec,bind,revoked,desk)
        schedule.guard()
        return attach.parent_events(**dict(independent,control=schedule))(pid,ppid,seed)

    try:
        result = manager.dispatch(**exact, material=parent_material, open_events=open_events)
        need(schedule.run is not None)
        schedule.run.wait()
        # Keep the live connection in the same admitting parent. No reply to 07 here.
        desk.custody['source_pending'] = desk.pending
        return result
    except BaseException:
        if desk is not None:
            desk.revoked.set()
        raise
    finally:
        if schedule is not None:
            schedule.close()


if __name__ == '__main__':
    # Enter from the original authenticated interpreter, once per owner.
    # Only ordinary code comes from the release. No stdin, argv or environment grant.
    from pathlib import Path
    role, inputs = globals().pop('_p09_06')
    directory = Path(__file__).resolve().parents[4]

    def code(name):
        return (directory / (name + '.py')).read_bytes()

    receive_bytes = code('receive06')
    if role == 'software_owner':
        ingress = module('receive06_30n01', receive_bytes,
                         '36ea6a2f57439e59713058ad5c3968d83e6d5fe9b87003942d08a2cdc9394cdf')
        result = ingress.software_owner(**inputs)
    elif role in ('holder', 'parent'):
        bind30m = module('bind30m', code('bind30m'),
                         '74e8781f212c375ad724923fa18cb27e22732b828a7dd8998810dfdf38348aa1')
        manager_bytes = code('manager30i')
        policy = code('policy')
        attachment = code('attach30j')
        if role == 'holder':
            manager = module('cl812_manager30i', manager_bytes, MANAGER)
            result = holder06(__name__, receive_bytes=receive_bytes, attachment=attachment,
                              bind30m=bind30m, policy=policy, route_bytes=manager.ROUTE,
                              **inputs)
        else:
            source = module('source30n01', code('source30n01'),
                            'e846b94822d43630fd8258467231821702ceb33d996b5c14683c8cfb9d957a85')
            worker = code('worker')
            # CL812 supplies its deployment identity and the existing body30j
            # module privately. Only .attach is needed, never the application.
            active = dict(inputs)
            application = dict(path=str(directory / 'cg06_main.py'),
                               identity=active.pop('identity'), main_sha=MAIN,
                               worker=worker, worker_sha=WORKER)
            args = bind30m.schedule_args(
                flow=code('flow30l'), pair=code('pair30k'), parent=code('parent30k'),
                policy=policy, events=code('events'), worker=worker, main=code('cg06_main'),
                manager=manager_bytes, edge=code('edge'), attachment=attachment,
                source30n01=source, receive_bytes=receive_bytes, **active)
            result = launch(manager_bytes, attachment=attachment, policy=policy,
                            application=application, **args)

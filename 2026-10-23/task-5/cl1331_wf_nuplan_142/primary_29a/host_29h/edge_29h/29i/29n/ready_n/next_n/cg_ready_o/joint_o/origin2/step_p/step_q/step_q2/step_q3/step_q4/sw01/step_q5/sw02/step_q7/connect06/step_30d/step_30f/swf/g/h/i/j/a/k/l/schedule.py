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
    return name=='confirm' and len(args)==3 and args[0]=='RETURN'


def relay(codec, link, run, peer, exchange, contact, serial):
    raw = codec.recv_frame(link,peer,run.deadline)
    last = classify(codec,raw,peer[0],run.owner,contact,serial)
    run.active()
    # CL812 alone judges every operation. Do not mirror a request as an approval.
    reply = exchange(contact,raw)
    run.active()
    need(type(reply) is bytes and 0<len(reply)<=codec.LIMIT)
    value = codec.response(reply,raw)
    if contact==0:
        codec.software_only(value)
    elif last or serial in (1,2):
        need(value is True)
    codec.send_frame(link,peer,reply,run.deadline)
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
    def __init__(self, original, codec, bind, revoked):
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
            self.listener = arm(self.codec,scope,self.ids,self.run,self.bind)
            self.guard()
        return observed

    def reserve(self,scope,projection):
        self.guard()
        return self.control.reserve(scope,projection)

    def active(self,scope,side,stage,n,request_digest):
        self.guard()
        if stage in ('close','commit'):
            self.run.wait()
        value = self.control.active(scope,side,stage,n,request_digest)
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
                if self.listener is not None:
                    self.listener.close()


def launch(manager_bytes, *, attachment, policy, application, parent_material,
           independent, bind, revoked):
    """Only in the authorized manager. bind(pid=...,ppid=...) belongs to CL812.
    No issuer, default exchange, credential, real invocation, spawn or child patch.
    """
    need(_ONCE.acquire(False) and sys.platform=='linux' and callable(bind))
    need(type(independent) is dict and type(application) is dict)
    need(isinstance(revoked,threading.Event) and not revoked.is_set())
    pinned(manager_bytes,MANAGER)
    pinned(application['worker'],WORKER)
    need(application['worker_sha']==WORKER and application['main_sha']==MAIN)
    attach = module('attach30j',attachment,ATTACH)
    codec = module('p09_codec',policy,POLICY)
    schedule = Schedule(independent,codec,bind,revoked)
    try:
        schedule.guard()
        result = attach.launch(manager_bytes,application=application,
                               parent_material=parent_material,
                               independent=dict(independent,control=schedule))
        need(schedule.run is not None)
        schedule.run.wait()
        return result
    except BaseException:
        revoked.set()
        raise
    finally:
        schedule.close()

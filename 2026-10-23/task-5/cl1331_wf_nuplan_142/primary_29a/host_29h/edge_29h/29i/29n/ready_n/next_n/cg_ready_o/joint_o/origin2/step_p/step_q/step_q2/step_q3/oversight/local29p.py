"""Concrete local data plane for Batch.deliver and junction_o.worker.
Receives existing authenticated material only. No discovery, service or grant issuance.
"""
import ctypes
import hmac
import json
import os
import socket
import struct
import sys
from multiprocessing import connection as ipc
from multiprocessing.context import SpawnProcess

import cg_supervisor_o as s

need = s.need
wire = s.wire
digest = s.digest


def exclusive(root, name, raw):
    need(type(raw) is bytes and raw, 'empty record')
    s._once(root,name,raw)
    return s._exact(root,name,raw)


def _peer(conn, server):
    if os.name=='nt':
        kernel = ctypes.WinDLL('kernel32',use_last_error=True)
        op = kernel.GetNamedPipeClientProcessId if server else kernel.GetNamedPipeServerProcessId
        value = ctypes.c_ulong()
        need(op(ctypes.c_void_p(conn.fileno()),ctypes.byref(value))!=0,'local peer')
        return value.value
    need(sys.platform=='linux','local platform')
    with socket.fromfd(conn.fileno(),socket.AF_UNIX,socket.SOCK_STREAM) as sock:
        data = sock.getsockopt(socket.SOL_SOCKET,socket.SO_PEERCRED,struct.calcsize('3i'))
        return struct.unpack('3i',data)[0]


def _local(token):
    # No DNS or filesystem socket. Linux abstract namespace or local Windows pipe.
    if os.name=='nt':
        return r'\\.\pipe\cgdev-' + token, 'AF_PIPE'
    need(sys.platform=='linux','platform')
    return b'\0cgdev-' + token.encode('ascii'), 'AF_UNIX'


class Transfer:
    """Construct independently in each process from protected, peer-specific pins.
    Never pass this object from parent to child. One token and secret per delivery.
    """
    def __init__(self,*,address,entry,summary,source_pid,token,key,root):
        need(type(address) is bytes and type(summary) is bytes,'commitment')
        a,b = json.loads(address),json.loads(summary)
        need(wire(a)==address and wire(b)==summary and
             set(a)=={'batch','seed','issue','pid','plan_sha256','binding_sha256'} and
             type(a['seed']) is int and a['seed'] in s.SEEDS and b['seed']==a['seed'] and
             all(s.valid_hash(v) and v!='0'*64 for v in
                 (entry,token,a['plan_sha256'],a['binding_sha256'],b['manifest'])),'pins')
        need(type(key) is bytes and len(key)>=32 and type(source_pid) is int and
             type(a['pid']) is int and source_pid!=a['pid'] and min(source_pid,a['pid'])>0,
             'process pins')
        self.addr,self.entry,self.summary = address,entry,summary
        self.child,self.source = a['pid'],source_pid
        self.prefix = str(a['seed'])+'.'
        self.root = root
        self.location,self.family = _local(token)
        self.pin = wire([digest(address),entry,digest(summary),source_pid,token])
        self.key = hmac.digest(key,self.pin,'sha256')
        self.used = self.consumed = self.done = False
        self.conn = None
        self.frames = 0
        self.eof = False

    def __reduce__(self):
        raise TypeError('process local')

    def _claim(self,side):
        need(not self.used,'spent')
        self.used=True
        exclusive(self.root,self.prefix+side,self.pin)

    def listen(self):
        need(os.getpid()==self.source,'source pid')
        self._claim('send')
        self.listener=ipc.Listener(self.location,family=self.family,authkey=self.key)
        return self

    def accept(self):
        need(os.getpid()==self.source and self.used and self.conn is None,'source endpoint')
        try:
            self.conn=self.listener.accept()
            need(_peer(self.conn,True)==self.child,'child peer')
        except BaseException:
            self.close()
            raise
        finally:
            self.listener.close()
        return self

    def _connect(self,address,entry):
        need(os.getpid()==self.child and address==self.addr and entry==self.entry,'wrong release')
        self._claim('receive')
        self.conn=ipc.Client(self.location,family=self.family,authkey=self.key)
        try:
            need(_peer(self.conn,False)==self.source,'source peer')
            return self
        except BaseException:
            self.close()
            raise

    def endpoint(self,address,entry,*,attestor):
        # Bind the existing, separately authenticated child_o attestor in the private child.
        need(attestor is not None and attestor is not self,'independent attestor')
        self._attestor=attestor
        self._connect(address,entry)
        return self,self

    def _take(self,address,receiver):
        need(self.conn is not None and not self.conn.closed and os.getpid()==self.child
             and receiver is self and not self.consumed and address==self.addr,'consume')
        self.consumed=True
        exclusive(self.root,self.prefix+'consume',self.pin)
        return self.summary

    def consume(self,address,receiver):
        expected=self._take(address,receiver)
        actual=self._attestor.consume(address,receiver)
        need(type(actual) is bytes and actual==expected,'independent commitment')
        return actual

    def send_bytes(self,raw):
        need(os.getpid()==self.source and self.frames<14 and type(raw) is bytes,'send')
        self.conn.send_bytes(raw)
        self.frames+=1

    def recv_bytes(self):
        need(os.getpid()==self.child and self.consumed and not self.eof,'receive')
        try:
            data=self.conn.recv_bytes()
        except EOFError:
            self.eof=True
            raise
        self.frames+=1
        return data

    def close(self):
        if self.conn is not None:
            self.conn.close()
        if hasattr(self,'listener'):
            self.listener.close()

    def _complete(self,address,summary):
        need(os.getpid()==self.child and address==self.addr and summary==self.summary
             and self.consumed and self.conn.closed and self.frames==14 and self.eof
             and not self.done,'incomplete transfer')
        self.done=True
        exclusive(self.root,self.prefix+'received',self.pin)
        return True

    def received(self,address,summary):
        self._complete(address,summary)
        need(self._attestor.received(address,summary) is True,'independent delivery')
        return True


class Observed(SpawnProcess):
    """Returned by existing launch(seed). Observation handle is attached only AFTER spawn."""
    def start_observed(self,root,seed,entry):
        need(type(seed) is int and seed in s.SEEDS and s.valid_hash(entry) and entry!='0'*64,
             'reservation')
        name=str(seed)+'.'
        exclusive(root,name+'launching',wire(dict(seed=seed,entry=entry)))
        self.start()
        self._observation=(root,name,os.getpid(),self.pid,self.sentinel,entry)
        return self

    def join(self,timeout=None):
        root,name,owner,pid,handle,entry=self._observation
        need(os.getpid()==owner and self.pid==pid and self.sentinel==handle,'observer')
        if not ipc.wait([handle],timeout):
            raise TimeoutError('unconfirmed exit')
        super().join()
        rc=self.exitcode
        need(type(rc) is int and not self.is_alive(),'kernel exit')
        exclusive(root,name+'observed',wire(dict(entry=entry,pid=pid,exit=rc)))


def _dirsync(path):
    if os.name=='posix':
        fd=os.open(path,os.O_DIRECTORY|os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)


def _relocate(src,dst):
    if os.name=='nt':
        # Windows rename fails if dst already exists.
        os.rename(src,dst)
        return
    need(sys.platform=='linux','platform')
    libc=ctypes.CDLL(None,use_errno=True)
    op=libc.renameat2
    op.argtypes=[ctypes.c_int,ctypes.c_char_p,ctypes.c_int,ctypes.c_char_p,ctypes.c_uint]
    op.restype=ctypes.c_int
    if op(-100,os.fsencode(src),-100,os.fsencode(dst),1)!=0:
        err=ctypes.get_errno()
        raise OSError(err,os.strerror(err))


def _identity(path):
    st=path.lstat()
    import stat
    need(stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_ino and st.st_size>0,'inode')
    return [st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns,st.st_ctime_ns]


def withdraw_first(private,vault,seed,identity,entry):
    """Custodian-only primitive after independent readback and all handle closure.
    Requires protected, exclusive directories. Never opens the payload or changes its mode.
    """
    need(type(seed) is int and seed in s.SEEDS and s.valid_hash(entry) and entry!='0'*64,
         'withdrawal scope')
    a,b=private.checked(),vault.checked()
    need(a!=b and a not in b.parents and b not in a.parents and private.device==vault.device
         and not a.samefile(b),'custody roots')
    name=str(seed)+'.cg-dev'
    src,dst=a/name,b/name
    seen=_identity(src)
    need(wire(seen)==wire(identity),'generation')
    event=wire(dict(entry=entry,identity=seen))
    exclusive(vault,name+'.pending',event)
    need(seen==_identity(src),'changed')
    _relocate(src,dst)
    _dirsync(a)
    _dirsync(b)
    private.checked()
    vault.checked()
    need(_identity(dst)[:4]==seen[:4] and not os.path.lexists(src),'transition')
    return digest(exclusive(vault,name+'.moved',event))


def archive_once(archive,seed,receipt,matched_digest):
    """Store only canonical matched administrative bytes. No private body read."""
    need(type(seed) is int and seed in s.SEEDS and type(receipt) is dict and
         receipt['scope']['ticket']['seed']==seed and type(receipt['exit']) is int
         and receipt['exit']==0,'archive scope')
    body=wire(receipt)
    need(digest(body)==matched_digest,'account match')
    return digest(exclusive(archive,str(seed)+'.account',body))

"""29Q NDPNet. Embed this ordinary source in the sealed issuer under its own namespace.
No path API, credentials, model reads, network, retry or real entry point.
"""
import contextlib
import json
import os
import stat
import struct
import time

LIMIT = 4 << 20
ROLES = ('native','cache','features') + tuple(kind+'/'+k for k in
    ('20261006','20261007','20261008') for kind in ('manifest','stream'))
COUNTS = ('unlisted','label_calls','reservations','usage_delta')

def require(ok):
    if not ok:
        raise ValueError('Q-boundary')

def unique(items):
    d = dict(items)
    require(len(d) == len(items))
    return d

def exact(fd, n):
    out = bytearray()
    while len(out) < n:
        b = os.read(fd, min(65536,n-len(out)))
        if not b:
            raise EOFError('Q-EOF')
        out.extend(b)
    return bytes(out)

def send(fd, data):
    left = memoryview(data)
    while left:
        n = os.write(fd, left[:65536])
        require(n > 0)
        left = left[n:]

def frame(fd, obj):
    b = json.dumps(obj,allow_nan=False,separators=(',',':')).encode('ascii')
    require(0 < len(b) <= 65536)
    send(fd,struct.pack('>I',len(b))+b)

def receive(fd):
    n, = struct.unpack('>I',exact(fd,4))
    require(0 < n <= 65536)
    return json.loads(exact(fd,n).decode('ascii'),object_pairs_hook=unique)

class View:
    def __init__(self, owner, role, size):
        self.owner,self.role,self.size = owner,role,size
        self.at = 0
        self.closed = False
    def readable(self): return not self.closed
    def seekable(self): return not self.closed
    def writable(self): return False
    def tell(self):
        require(not self.closed)
        return self.at
    def seek(self, offset, whence=0):
        require(not self.closed and type(offset) is int and whence in (0,1,2))
        dest = (0,self.at,self.size)[whence]+offset
        require(0 <= dest <= self.size)
        self.at = dest
        return dest
    def read(self, n=-1):
        require(not self.closed and type(n) is int)
        want = self.size-self.at
        if n >= 0: want = min(want,n)
        if not want: return b''
        parts = []
        while want:
            take = min(want,LIMIT)
            parts.append(self.owner._call('read',self.role,self.at,take,body=take))
            want -= take
            self.at += take
        return parts[0] if len(parts)==1 else b''.join(parts)

class Client:
    """Issue one command/ack at a time. All anonymous ends are single-owner."""
    @classmethod
    def from_parent(cls,epoch,request_sha):
        fd1,fd2 = (int(os.environ[k]) for k in ('P12Q_SEND','P12Q_RECEIVE'))
        require(fd1>2 and fd2>2 and fd1!=fd2)
        for fd in (fd1,fd2):
            require(stat.S_ISFIFO(os.fstat(fd).st_mode))
            os.set_inheritable(fd,False)
        return cls(fd1,fd2,epoch,request_sha)

    def __init__(self,tx,rx,epoch,request_sha):
        self.tx,self.rx = tx,rx
        self.epoch,self.pin,self.pid = epoch,request_sha,os.getpid()
        self.serial,self.seq = 0,-1
        self.started,self.closed = {},{}
        self.stopped = False
        require(self._call('bind',epoch,request_sha,self.pid) is True)

    def stop(self):
        if not self.stopped:
            self.stopped = True
            try: os.close(self.tx)
            finally: os.close(self.rx)

    def _call(self,op,*args,body=0):
        try:
            require(not self.stopped and self.pid==os.getpid())
            self.serial += 1
            frame(self.tx,[self.serial,op,*args])
            a = receive(self.rx)
            require(type(a) is list and len(a)==2 and type(a[0]) is int and a[0]==self.serial)
            if body:
                require(type(a[1]) is int and a[1]==body)
                return exact(self.rx,body)
            return a[1]
        except BaseException:
            self.stop()
            raise

    @contextlib.contextmanager
    def open_readonly(self,role,pin):
        try:
            size = self._call('open',role,pin)
            require(role in ROLES and role not in self.started and type(size) is int and size>=0)
            v = View(self,role,size)
            self.started[role] = 1
            try:
                yield v
            except BaseException:
                self._call('failed',role)
                raise
            finally:
                v.closed = True
            require(self._call('close',role) is True)
            self.closed[role] = 1
        except BaseException:
            self.stop()
            raise

    def snapshot(self,last=False):
        try:
            require(type(last) is bool)
            x = self._call('last' if last else 'snapshot',self.started,self.closed)
            require(x['epoch']==self.epoch and x['request_sha']==self.pin and x['pid']==self.pid
                    and x['current'] is True and x['includes_children'] is True
                    and type(x['sequence']) is int and x['sequence']>self.seq
                    and type(x['at_ns']) is int and type(x['expires_ns']) is int
                    and x['at_ns'] <= time.time_ns() < x['expires_ns'])
            require(x['members']==self.started and x['closed']==self.closed and
                    all(type(x[k]) is int and x[k]==0 for k in COUNTS))
            self.seq = x['sequence']
            if last:
                require(set(self.closed)==set(ROLES))
                self.stop()
            return x
        except BaseException:
            self.stop()
            raise

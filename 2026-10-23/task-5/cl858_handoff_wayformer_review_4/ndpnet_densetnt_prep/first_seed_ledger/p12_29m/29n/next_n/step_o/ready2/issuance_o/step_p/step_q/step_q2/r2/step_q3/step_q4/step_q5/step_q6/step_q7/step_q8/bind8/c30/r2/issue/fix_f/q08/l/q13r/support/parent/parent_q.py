"""29Q. Load by digest only in the original dedicated parent. No CLI or implicit authority."""
import contextlib
import copy
import hashlib
import os
from pathlib import Path
import selectors
import stat
import subprocess
import sys
import time

REQUEST = '3db4d3e369672f315718adff067c7be4e26fe4baeef24a0e9a051656d395b494'
CLIENT = '288dac210246e2b732e786e56125450aefe7d8423339b9d03e9585b0c11e6319'
EVENTS = 'bed6d2311e55574d3f479ee60d3db606ed2e9c782f031791e8dbbed1701b4a46'
RUNTIME = 'ede23f9a1b71a8bc8aa66a7dd5a587f2d01a85b8135f15d626e14766740f4a65'
JOIN = '5008210fbd815fcf220bf6c72d24906e4383d379ddaa3bc2df4fc0f776dff680'
SEND,RECV = 'P12Q_SEND','P12Q_RECEIVE'
_USED = False

def need(test):
    if not test: raise ValueError('Q-hold')

def pinned(path,pin):
    p = Path(path)
    need(p.is_absolute() and p.resolve(strict=True)==p and
         hashlib.sha256(p.read_bytes()).hexdigest()==pin)

def keep(sink,*row):
    need(sink(*row) is True)

def physical_id(fd):
    x = os.fstat(fd)
    need(stat.S_ISREG(x.st_mode))
    return x.st_dev,x.st_ino,x.st_size,x.st_mtime_ns

def checked_counts(row,baseline):
    # Values are raw observations from the isolated attempt account, never defaults.
    names = {'unlisted','label_calls','reservations','usage'}
    need(type(row) is dict and set(row)==names and
         all(type(v) is int and v>=0 for v in row.values()))
    need(row['usage']==baseline and not any(row[k] for k in names-{'usage'}))
    return dict(unlisted=row['unlisted'],label_calls=row['label_calls'],
                reservations=row['reservations'],usage_delta=row['usage']-baseline)

class Handles:
    """Physical side only. No child-specified path. One FD per role, kept for seeks."""
    def __init__(self,E,wire,inventory,owner,sink):
        self.wire,self.owner,self.sink = wire,owner,sink
        self.files = copy.deepcopy(inventory)
        self.log = E.Ledger(owner,self.files)
        self.rec = E.Recorder(self._event)
        self.active = {}
        self.failed = False
        self.rec.birth(owner)

    def _event(self,event):
        keep(self.sink,'physical',event)
        self.log.apply(event)
        return True

    def _open(self,role,pin):
        info = self.files[role]
        need(pin==info['sha256'] and role not in self.log.members)
        p = Path(info['path'])
        flags = (os.O_RDONLY | getattr(os,'O_BINARY',0) | getattr(os,'O_NOFOLLOW',0)
                 | getattr(os,'O_NONBLOCK',0) | getattr(os,'O_CLOEXEC',0))
        try:
            need(p.is_absolute() and p.resolve(strict=True)==p)
            fd = os.open(p,flags)
        except BaseException as e:
            self.rec.failure(self.owner,'open',role,-1,getattr(e,'errno',None) or -1)
            raise
        self.active[role] = fd
        self.rec.local_opened(self.owner,role,fd,flags)
        return self.log.ids[role][2]

    def _close(self,role):
        fd = self.active.pop(role)
        try:
            try: need(physical_id(fd)==self.log.ids[role])
            finally: os.close(fd)
        except BaseException as e:
            self.rec.failure(self.owner,'close',role,fd,getattr(e,'errno',None) or -1)
            raise
        self.rec.closed(self.owner,role,fd)
        return True

    def _read(self,role,at,n):
        need(type(at) is int and at>=0 and type(n) is int and 0<n<=self.wire.LIMIT
             and at+n<=self.log.ids[role][2])
        fd = self.active[role]
        need(os.lseek(fd,at,os.SEEK_SET)==at)
        return self.wire.exact(fd,n)

    def command(self,msg):
        role = None
        try:
            need(not self.failed and type(msg) is list and len(msg)>=2)
            op,r,*args = msg
            need(r in self.files)
            role = r
            if op=='read' and len(args)==2: return self._read(role,*args)
            need(op in ('open','close','failed'))
            keep(self.sink,'request',op,role)
            if op=='open' and len(args)==1: return self._open(role,*args)
            if op=='close' and not args: return self._close(role)
            need(False)
        except BaseException:
            self.failed = True
            keep(self.sink,'rejected',role)
            raise

    def compare(self,opened,closed,last):
        need(not self.failed and not self.rec.broken and type(last) is bool)
        for got,want in ((opened,self.log.members),(closed,self.log.closed)):
            need(type(got) is dict and got==want and all(type(v) is int for v in got.values()))
        if last: self.log.complete()

    def discard(self):
        self.failed = True
        errors = []
        for role in tuple(self.active):
            fd = self.active.pop(role)
            try:
                os.close(fd)
                keep(self.sink,'aborted-close',role,fd)
            except BaseException:
                errors.append(role)
        if errors:
            keep(self.sink,'close-failed',tuple(errors))
            need(False)

class Session:
    """One worker connection. The private journal and account belong only to the parent."""
    def __init__(self,pool,pid,epoch,pin):
        self.pool,self.wire,self.pid = pool,pool.wire,pid
        self.epoch,self.pin = epoch,pin
        self.serial = 0
        self.initial = self.last = self.failed = False
        self.pending_close = False
        self.ready = False

    def dispatch(self,m,snapshot):
        try:
            need(not self.last and not self.failed and type(m) is list and len(m)>=2
                 and type(m[0]) is int and m[0]==self.serial+1)
            i,op,*args = m
            self.serial = i
            if i==1:
                need(op=='bind' and args==[self.epoch,self.pin,self.pid] and type(args[2]) is int)
                return True
            if op in ('snapshot','last'):
                final = op=='last'
                need(len(args)==2 and (self.initial or not final) and not (self.pending_close and final))
                self.pool.compare(*args,final)
                keep(self.pool.sink,'worker',i,op,tuple(args[0]),tuple(args[1]))
                response = snapshot(i,final)
                self.initial,self.ready,self.pending_close,self.last = True,True,False,final
                return response
            need(self.initial and not self.pending_close)
            if op=='open': need(self.ready)
            self.ready = False
            v = self.pool.command(m[1:])
            self.pending_close = op=='close'
            return v
        except BaseException:
            self.failed = True
            keep(self.pool.sink,'protocol-failed',self.serial)
            raise

    def reply(self,rx,tx,snapshot):
        obj = self.wire.receive(rx)
        v = self.dispatch(obj,snapshot)
        if type(v) is bytes:
            self.wire.frame(tx,[self.serial,len(v)])
            self.wire.send(tx,v)
        else:
            self.wire.frame(tx,[self.serial,v])

def _serve(session,rx,tx,admin,snapshot,result,labels):
    # Drain the original admin stream independently of the bounded request stream.
    early_eof = None
    stages = labels[1:]
    events = stages+('block-sent','block-returned','first-world-complete')
    seen = set()
    current = 0
    total = 0
    with selectors.DefaultSelector() as sel:
        sel.register(rx,selectors.EVENT_READ)
        sel.register(admin,selectors.EVENT_READ)
        while sel.get_map():
            for key,_ in sel.select():
                if key.fd==rx and not session.last:
                    try:
                        session.reply(rx,tx,snapshot)
                    except EOFError as exc:
                        # client.stop() precedes the admin write on exceptional unwind.
                        # No more requests. Keep the same bounded admin reader until EOF.
                        session.failed = True
                        early_eof = exc
                        sel.unregister(rx)
                else:
                    part = os.read(key.fd,65536)
                    if not part:
                        sel.unregister(key.fd)
                    else:
                        total += len(part)
                        need(key.fd==admin and total<=65536)
                        while not result and part and part[0]>=128:
                            index = part[0]-128
                            need(index<len(events) and index not in seen)
                            name = events[index]
                            if index<len(stages):
                                need(index==current)
                                current+=1
                            else:
                                need(current>0 and stages[current-1].endswith('/profile'))
                                if name=='block-returned': need(len(stages) in seen)
                                if name=='first-world-complete': need(current==6)
                            keep(session.pool.sink,'progress',name)
                            seen.add(index)
                            part=part[1:]
                        result.extend(part)
    if early_eof is not None:
        raise early_eof
    need(session.last and not session.failed)
    return bytes(result)

def _channel(stack):
    r,w = os.pipe()
    # ExitStack groups ownership without retrying a failed close.
    return (stack.enter_context(os.fdopen(r,'rb',0)),
            stack.enter_context(os.fdopen(w,'wb',0)))

class Bound:
    __file__ = __file__
    def __init__(self,E,W,rt,g,append,account,entry):
        self.E,self.W,self.rt,self.g = E,W,rt,g
        self.sink,self.account,self.entry = append,account,entry
        self.used = False
        self.pid = None
        self.generation = g['epoch']
        self.start = g['admitted_ns']
        self.end = min(g['valid_until_ns'],self.start+86400*10**9)

    def _sample(self,phase):
        t = time.time_ns()
        x = self.account(phase,self.generation,self.pid)
        need(x['epoch']==self.generation and x['request_sha']==REQUEST and
             x['phase']==phase and x['pid']==self.pid and x['isolated'] is True and
             x['no_label_capability'] is True and x['tree_covered'] is True and
             type(x['lost']) is int and x['lost']==0 and type(x['at_ns']) is int
             and self.start<=t<=x['at_ns']<=time.time_ns()<self.end)
        row = dict(x['account'])
        keep(self.sink,'account',phase,self.pid,x['at_ns'],row.copy())
        if phase=='before': self.base = row['usage']
        return checked_counts(row,self.base)

    def _snapshot(self,i,last):
        pool = self.pool
        counts = self._sample('last' if last else 'read')
        now = time.time_ns()
        need(now<self.end)
        return dict(epoch=self.generation,request_sha=REQUEST,pid=self.pid,
                    current=True,includes_children=True,sequence=i,at_ns=now,
                    expires_ns=self.end,members=dict(pool.log.members),
                    closed=dict(pool.log.closed),**counts)

    def supervise(self,entry,digest):
        need(not self.used)
        self.used = True
        self.admin = bytearray()
        labels = ()
        try:
            need((entry,digest)==self.entry and sys.platform=='linux' and os.O_NOFOLLOW
                 and sys.flags.isolated and sys.dont_write_bytecode and __debug__)
            pinned(entry,digest)
            pinned(self.rt.__file__,RUNTIME)
            _,link,_,_ = self.rt.s.load()
            need(Path(link.ROOT) in Path(entry).parents and Path(entry).suffix=='.py')
            job = link.engine()
            labels = self.labels = tuple(job.control.LABELS)
            self._sample('before')
            self.pool = Handles(self.E,self.W,self.g['files'],(os.getpid(),self.start),self.sink)
            raw,rc = self._one(entry)
            receipt = job.control._finish(raw,rc)
            need(rc==0 and receipt['terminal']=='ok')
            keep(self.sink,'accepted',self.pid)
            return receipt
        except BaseException:
            # Preserve the original rejection even when the admin stream is absent or malformed.
            detail=()
            try:
                packet=job.control._decode(self.admin) if labels and self.admin else {}
                first=packet.get('first_failure') if type(packet) is dict else None
                if (type(first) is list and len(first)==3 and type(first[2]) is bool
                        and type(first[0]) is str and type(first[1]) is str
                        and packet.get('failure_class') is True and first[0] in labels+('unknown',)
                        and first[1] in ('ValueError','ValueErrorGate','TypeError','RuntimeError','AssertionError',
                            'MemoryError','PermissionError','OSError','EOFError','TimeoutError','KeyError',
                            'IndexError','OverflowError','FloatingPointError','BrokenPipeError','SystemExit','Other')):
                    detail=tuple(first)
            except (ValueError,RecursionError,MemoryError):
                pass
            keep(self.sink,'hold',self.pid,*detail)
            raise
        finally:
            self.admin.clear()

    def _one(self,entry):
        need(SEND not in os.environ and RECV not in os.environ)
        with contextlib.ExitStack() as stack:
            rx,child_tx = _channel(stack)
            child_rx,tx = _channel(stack)
            ends = (child_tx.fileno(),child_rx.fileno())
            env = dict(os.environ,**{SEND:str(ends[0]),RECV:str(ends[1])})
            proc = subprocess.Popen([sys.executable,'-IB','-X','utf8',str(entry),
                      '--p12-meter-worker','NDPNet'],stdin=subprocess.DEVNULL,
                      stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,env=env,
                      pass_fds=ends,close_fds=True)
            self.pid = proc.pid
            try:
                child_tx.close()
                child_rx.close()
                keep(self.sink,'spawn',self.pid)
                self._sample('bound')
                session = Session(self.pool,self.pid,self.generation,REQUEST)
                raw = _serve(session,rx.fileno(),tx.fileno(),proc.stdout.fileno(),self._snapshot,self.admin,self.labels)
                self.pool.log.complete()
            finally:
                # Always close broken channels before the sole real wait. No signals.
                try:
                    try: stack.close()
                    finally: proc.stdout.close()
                finally:
                    try:
                        if self.pool.active: self.pool.discard()
                    finally:
                        rc = proc.wait()
                        try: keep(self.sink,'exit',self.pid,rc)
                        finally: self._sample('after')
            return raw,rc

def bind(*,events,wire,runtime,join,grant,witness,terms,epoch,entry,append,account):
    """Invoke once from the independently authenticated controller before enter().
    Same original allocation lock. No admission, granting or signing in this module.
    """
    global _USED
    need(not _USED)
    _USED = True
    for mod,h in ((events,EVENTS),(wire,CLIENT),(runtime,RUNTIME),(join,JOIN)):
        pinned(mod.__file__,h)
    need(callable(append) and callable(account) and type(entry) is tuple and len(entry)==2)
    g = copy.deepcopy(grant)
    need(tuple(join.members(g,witness,terms,epoch,time.time_ns()))==tuple(wire.ROLES))
    need(set(events.ROLES)==set(wire.ROLES))
    pinned(*entry)
    return Bound(events,wire,runtime,g,append,account,entry)

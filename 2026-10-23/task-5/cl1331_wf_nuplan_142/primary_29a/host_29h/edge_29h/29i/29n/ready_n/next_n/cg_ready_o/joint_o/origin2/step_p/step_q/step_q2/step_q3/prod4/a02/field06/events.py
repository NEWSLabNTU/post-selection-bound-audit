import base64
import hashlib
import json
import math
import os
import socket
import struct
import sys
import time
from threading import Lock

SEED = 20261006
LIMIT = 64 * 1024 * 1024
CHUNK = 16384
_ONCE = Lock()


def need(ok):
    if not ok:
        raise ValueError('P09 local handoff unavailable')


def digest(data):
    need(type(data) is bytes)
    return hashlib.sha256(data).hexdigest()


def wire(value):
    return (json.dumps(value, ensure_ascii=False, allow_nan=False, sort_keys=True,
                       separators=(',', ':'))+'\n').encode('utf8')


def pack(obj):
    if type(obj) is bytes:
        return {'@b': base64.b64encode(obj).decode('ascii')}
    if type(obj) is tuple:
        return {'@t': [pack(v) for v in obj]}
    if type(obj) is list:
        return [pack(v) for v in obj]
    if type(obj) is dict:
        need(all(type(k) is str and not k.startswith('@') for k in obj))
        return {k: pack(v) for k,v in obj.items()}
    need(obj is None or type(obj) in (int, float, str, bool))
    return obj


def unpack(obj):
    if type(obj) is list:
        return [unpack(v) for v in obj]
    if type(obj) is dict:
        if set(obj) == {'@b'}:
            return base64.b64decode(obj['@b'], validate=True)
        if set(obj) == {'@t'}:
            need(type(obj['@t']) is list)
            return tuple(unpack(v) for v in obj['@t'])
        need(not any(k.startswith('@') for k in obj))
        return {k: unpack(v) for k,v in obj.items()}
    return obj


def decode(raw):
    obj = unpack(json.loads(raw))
    need(wire(pack(obj)) == raw)
    return obj


def parse_request(raw, child, parent, serial):
    """Pure codec. The owner separately authenticates the sender and handles each accepted step."""
    item=decode(raw)
    need(type(item) is list and len(item)==6 and
         all(type(x) is int for x in item[:4]) and
         item[:4]==[SEED,child,parent,serial] and
         type(item[4]) is str and type(item[5]) is list)
    return item[4],item[5]


def reply(request, value):
    return wire(pack([digest(request), value]))


def address(parent):
    return b'\0cl812-30k-06-' + str(parent).encode('ascii')


def check_peer(sock, peer):
    need(type(peer) is tuple and len(peer) == 3 and all(type(i) is int and i>0 for i in peer))
    need(sock.family == socket.AF_UNIX and sock.type == socket.SOCK_SEQPACKET and
         not sock.get_inheritable() and sock.getsockopt(socket.SOL_SOCKET,socket.SO_PASSCRED) == 1 and
         struct.unpack('3i',sock.getsockopt(socket.SOL_SOCKET,socket.SO_PEERCRED,12)) == peer)


def budget(sock, until):
    if until is not None:
        left = until - time.monotonic()
        need(math.isfinite(left) and left>0)
        sock.settimeout(left)


def dial(name, peer, until):
    need(type(name) is bytes and name.startswith(b'\0') and 1<len(name)<=108)
    s=socket.socket(socket.AF_UNIX, socket.SOCK_SEQPACKET)
    try:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_PASSCRED, 1)
        budget(s, until)
        s.connect(name)
        check_peer(s, peer)
        return s
    except BaseException:
        s.close()
        raise


def send_frame(sock, peer, raw, until):
    check_peer(sock, peer)
    need(type(raw) is bytes and 0 < len(raw) <= LIMIT)
    budget(sock, until)
    need(sock.sendmsg([struct.pack('!I', len(raw))]) == 4)
    for n in range(0,len(raw),CHUNK):
        part=raw[n:n+CHUNK]
        budget(sock, until)
        need(sock.sendmsg([part]) == len(part))


def recv_frame(sock, peer, until):
    check_peer(sock, peer)
    def part(n):
        budget(sock, until)
        raw,anc,flags,_=sock.recvmsg(n,socket.CMSG_SPACE(12),socket.MSG_CMSG_CLOEXEC)
        # Never accept a descriptor over the administrative connection.
        for level,kind,data in anc:
            if (level,kind)==(socket.SOL_SOCKET,socket.SCM_RIGHTS):
                for fd, in struct.iter_unpack('i',data):
                    os.close(fd)
        need(len(raw)==n and not flags & ~socket.MSG_CMSG_CLOEXEC and
             anc==[(socket.SOL_SOCKET,socket.SCM_CREDENTIALS,struct.pack('3i',*peer))])
        return raw
    size,=struct.unpack('!I',part(4))
    need(0<size<=LIMIT)
    raw=bytearray()
    while len(raw)<size:
        raw.extend(part(min(CHUNK,size-len(raw))))
    return bytes(raw)


def assert_identity(pid,ppid,seed,actual):
    need(all(type(i) is int for i in (pid,ppid,seed)) and
         (pid,ppid)==actual and seed==SEED and ppid>1 and pid!=ppid)


def here(pid,ppid,seed):
    assert_identity(pid,ppid,seed,(os.getpid(),os.getppid()))
    need(sys.platform=='linux' and os.getuid()==os.geteuid()>0 and os.getgid()==os.getegid()>0)


def response(raw, request):
    answer=decode(raw)
    need(type(answer) is list and len(answer)==2 and answer[0]==digest(request))
    return answer[1]


import stat


def bound(pid,ppid,seed):
    limit=sys.modules.get('cl812_limits30h')
    need(limit is not None and 'cl812_host30h_l' in sys.modules)
    here(pid,ppid,seed)
    who,role,roots=limit._STATE
    need(who==pid and role=='child' and type(roots) is tuple and len(roots)==4)
    return roots


class Channel:
    """Single connection to the already authenticated independent manager in this run."""
    def __init__(self,pid,ppid,seed):
        self.owner=(pid,ppid,seed)
        self.roots=bound(*self.owner)
        self.peer=(ppid,os.geteuid(),os.getegid())
        self.index=0
        self.busy=Lock()
        self.until=None
        self.socket=dial(address(ppid),self.peer,None)

    def finish(self):
        self.socket.close()

    def ask(self, operation, *args):
        need(self.busy.acquire(False))
        try:
            need(bound(*self.owner)==self.roots)
            self.index+=1
            pid,ppid,seed=self.owner
            raw=wire(pack([seed,pid,ppid,self.index,operation,list(args)]))
            send_frame(self.socket,self.peer,raw,self.until)
            value=response(recv_frame(self.socket,self.peer,self.until),raw)
            need(bound(*self.owner)==self.roots)
        except BaseException:
            self.finish()
            raise
        self.busy.release()
        return value

    def yes(self,name,*args):
        answer=self.ask(name,*args)
        if answer is not True:
            self.finish()
            raise ValueError('original peer did not confirm')
        return answer


def receive(channel, seed):
    data=channel.ask('inputs',seed)
    need(type(data) is dict and set(data)==set(
        'plan parent_ids lifetime binding_bytes proof receive_seconds holder'.split()))
    need(data['parent_ids']==channel.peer[1:] and type(data['plan']) is bytes
         and type(data['binding_bytes']) is bytes and type(data['proof']) is dict)
    plan=json.loads(data['plan'])
    need(plan['profile']=='BOUND_DEV' and plan['tickets'][0]['seed']==SEED and
         plan['tickets'][0]['expected_sha256']==digest(data['binding_bytes']))
    for key in ('lifetime','receive_seconds'):
        need(type(data[key]) in (float,int) and math.isfinite(data[key]) and data[key]>0)
    holder=data.pop('holder')
    need(type(holder) is tuple and len(holder)==4)
    endpoint,identity_pin,until,maximum=holder
    need(type(identity_pin) is tuple and len(identity_pin)==3 and
         identity_pin[0] not in channel.owner[:2] and
         type(until) in (float,int) and math.isfinite(until) and until>time.monotonic()
         and type(maximum) is int and maximum>0)
    channel.until=time.monotonic()+data['lifetime']
    witness=Witness(channel)
    claimed=Lock()
    planned=digest(data['plan'])
    binding=digest(data['binding_bytes'])

    def transfer(addr,entry):
        need(claimed.acquire(False) and type(addr) is bytes and type(entry) is str)
        task=json.loads(addr)
        need(task['pid']==os.getpid() and task['seed']==seed and
             task['plan_sha256']==planned and task['binding_sha256']==binding)
        row=channel.ask('transfer',addr,entry)
        need(type(row) is dict and set(row)==set('ready summary source_pid token key root source_ids'.split()))
        ready=row.pop('ready')
        need(type(ready) is bytes and type(row['key']) is bytes and type(row['summary']) is bytes and
             type(row['root']) is tuple and type(row['source_ids']) is tuple)
        row.update(address=addr,entry=entry,attestor=Attestor(channel,addr))
        return ready,row

    data.update(witness=witness,journal=Journal(channel,witness),authority=Authority(channel),transfer=transfer)
    # The CL812 link is the sole descriptor path. No data descriptors on the control connection.
    sock=dial(endpoint,identity_pin,until)
    data['holder']=(sock,identity_pin,until,maximum)
    return data


def claim():
    need(_ONCE.acquire(False))


def open_events(pid, ppid, seed):
    bound(pid,ppid,seed)
    claim()
    channel=Channel(pid,ppid,seed)
    steps=iter(('loaded','origins','inputs'))

    def step(name):
        need(next(steps,None)==name and channel.roots==bound(pid,ppid,seed))

    def loaded(raw):
        step('loaded')
        need(type(raw) is bytes)
        return channel.yes('attest_loaded',raw)

    def origins(raw):
        step('origins')
        need(type(raw) is bytes)
        return channel.yes('attest_origins',raw)

    def inputs(member):
        step('inputs')
        need(type(member) is int and member==seed)
        return receive(channel,member)

    return dict(attest_loaded=loaded,attest_origins=origins,inputs=inputs)


class Attestor:
    def __init__(self, channel, address):
        self.c, self.address = channel, address
        self.state = 'consume'

    def consume(self, address, receiver):
        need(self.state == 'consume' and address == self.address == receiver.addr
             and receiver.child == os.getpid() and receiver.consumed
             and not receiver.done and not receiver.frames)
        self.state = 'spent'
        actual = self.c.ask('consume', address)
        need(type(actual) is bytes and actual)
        self.state = 'received'
        return actual

    def received(self, address, summary):
        need(self.state == 'received' and address == self.address)
        self.state = 'spent'
        return self.c.yes('received', address, summary)


class Authority:
    def __init__(self, channel):
        self.c = channel

    def confirm(self, phase, raw, generation):
        answer = self.c.yes('confirm', phase, raw, generation)
        if phase == 'RETURN':
            self.c.finish()
        return answer

    def projection(self, receipt, source, pins, keys):
        return self.c.yes('projection', receipt, source, pins, keys)

    def same_shard(self, generation, key, seal):
        return self.c.yes('same_shard', generation, key, seal)

    def close_view(self, generation, pos, finished):
        return self.c.yes('close_view', generation, pos, finished)


def identity(fd):
    info = os.fstat(fd)
    need(stat.S_ISREG(info.st_mode) and info.st_size > 0 and not os.get_inheritable(fd))
    return info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns


class Witness:
    def __init__(self, channel):
        self.c = channel
        self.fd = self.generation = None

    def reserved(self, entry):
        original = self.c.ask('reserved', entry)
        need(type(original) is bytes and original)
        return original

    def delivered(self, event, fd, generation):
        need(self.fd is None and identity(fd) == generation and os.lseek(fd, 0, os.SEEK_CUR) == 0)
        self.fd, self.generation = fd, generation
        return self.c.yes('delivered', event, generation)

    def paired(self, event, fd, raw):
        need(fd == self.fd and identity(fd) == self.generation and os.lseek(fd, 0, os.SEEK_CUR) == 0)
        return self.c.yes('paired', event, self.generation, digest(raw))


class Journal:
    """Measure only in-process references. Every acceptance is independently returned."""
    def __init__(self, channel, witness):
        self.c, self.w = channel, witness
        self.session = self.stream = self.mapping_ref = self.pending = None

    def admission(self, receipt, gate, fields):
        return self.c.yes('admission', receipt, gate, fields)

    def same_store(self, stream, generation):
        if self.stream is None:
            self.stream = stream
        need(self.stream is stream and stream.fileno() == self.w.fd
             and identity(self.w.fd) == generation == self.w.generation)
        return self.c.yes('same_store', generation)

    def whole_file(self, stream, generation, count, pin):
        need(stream is self.stream and stream.fileno() == self.w.fd and stream.rewound
             and not stream.native and stream.tell() == 0 and identity(self.w.fd) == generation
             and generation == self.w.generation and count == generation[2])
        return self.c.yes('whole_file', generation, count, pin)

    def mapping(self, raw, table, keys):
        need(self.mapping_ref is None and len(table) == len(keys)
             and all(k == entry[0] for k, entry in zip(keys, table)))
        self.mapping_ref = table
        return self.c.yes('mapping', digest(raw), digest(wire(table)), digest(wire(keys)))

    def same_reader(self, session, stream, generation, fields):
        need(self.session is None and self.stream is stream and session.stream is stream
             and stream.fileno() == self.w.fd and identity(self.w.fd) == generation == self.w.generation
             and stream.native and not session.closed and not session.spent
             and len(session._pairs) == len(self.mapping_ref)
             and all(a is b for a,b in zip(session._pairs, self.mapping_ref)))
        self.session = session
        return self.c.yes('same_reader', generation, fields)

    def begin(self, n, key, fields):
        need(self.pending is None and type(n) is int and 1 <= n <= len(self.mapping_ref)
             and self.mapping_ref[n-1][0] == key and self.session._next == n-1)
        self.pending = (n, key, fields)
        return self.c.yes('begin', n, key, fields)

    def same_pair(self, session, ref, key, xy, mask, fields):
        n, k, expected = self.pending
        need(session is self.session and (key, fields) == (k, expected) and
             session._next == n and self.mapping_ref[n-1] == (key,ref) and
             session.stream is self.stream and self.stream.native and not session.spent
             and xy is not mask and xy.id.valid and mask.id.valid and xy.id != mask.id
             and session._file.id.valid and not session._busy and len(session._seen)==3*n
             and identity(self.w.fd) == self.w.generation)
        # No names, values, selections, second dataset opens or proxy handles cross this boundary.
        return self.c.yes('same_pair', n, key, digest(ref.encode('utf-8')), self.w.generation, fields)

    def complete(self, n, key, fields):
        need(self.pending == (n,key,fields) and self.session._next == n)
        self.pending = None
        return self.c.yes('complete', n, key, fields)

    def key(self, n, key):
        return self.c.yes('key', n, key)

    def closed(self, session, attempts, full):
        need(session is self.session and session.spent and session.closed and
             not session.stream.native and not session._file.id.valid)
        return self.c.yes('closed', attempts, full)

    def end(self, receipt):
        need(self.session.closed and self.stream.closed and self.pending is None)
        return self.c.yes('end', receipt)

    def journal(self, receipt):
        record = self.c.ask('journal', receipt)
        need(type(record) is dict)
        return record

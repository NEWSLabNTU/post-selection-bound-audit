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


def ordinary(value):
    if type(value) is tuple:
        for child in value:
            ordinary(child)
    elif type(value) is dict:
        for key, child in value.items():
            need(type(key) is str)
            ordinary(child)
    else:
        need(type(value) in (bytes,str,int))


def software_only(reply):
    ordinary(reply)
    need(type(reply) is dict and set(reply)==set(
        'software_owner independent limits runtime protected reads spools'.split()))
    need(type(reply['software_owner']) is tuple and len(reply['software_owner'])==2 and
         type(reply['independent']) is tuple and len(reply['independent'])==2)
    need(all(type(reply[k]) is tuple for k in ('protected','reads','spools'))
         and len(reply['protected'])==4)
    for group in ('protected','reads','spools'):
        for row in reply[group]:
            need(type(row) is tuple and len(row)==3 and type(row[0]) is str and
                 all(type(i) is int and i>0 for i in row[1:]))
    return reply


def packet(pid, ppid, seed):
    """Fresh child only. A software-only read, closed before _enter. No role material retained."""
    here(pid,ppid,seed)
    need(_ONCE.acquire(False) and not {'cl812_limits30h','cl812_host30h_l','numpy','h5py'}.intersection(sys.modules))
    peer=(ppid,os.geteuid(),os.getegid())
    request=wire([seed,pid,ppid,0,'packet',[]])
    # The approved manager owns the hard lifetime even before the first reply.
    with dial(address(ppid),peer,None) as sock:
        send_frame(sock,peer,request,None)
        sock.shutdown(socket.SHUT_WR)
        reply=response(recv_frame(sock,peer,None), request)
        need(sock.recv(1)==b'')
    here(pid,ppid,seed)
    return software_only(reply)

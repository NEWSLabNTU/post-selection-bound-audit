"""Single synchronous handoff inside the authorized 241 scheduler, never a release source.

The reviewed registrar.py owns the real exclusion before entering and through
receipt. Its independently authenticated assignment includes the returned PID.
Any exception, lost result or incomplete context retains the exclusion and number.
No inbox, persistent listener, re-registration, HP or CPU call.
"""
import base64
import hashlib
import os
import secrets
import select
import socket
import stat
import struct
import subprocess
import sys
import threading
import time
import types
from pathlib import Path

HOME = Path('/home/thsxw')
BASE = HOME/'WF_COORD25'
HERE = BASE/'bridge25.py'
AUTH = BASE/'registrar.py'
SOURCE = HOME/'WF_O_LINK24'/'code'/'send24.py'
SEND = 'c9de0997c4563aeeb50d5fe2959d5e6545069cc1dbf6f56458b0e8881acf281d'
ORIGINAL = '0379760996116e9553f28eda51748f8e61e8b555a3bbf360662b31e36bb03a24'
COMMIT = 'c3e0d963e197b7bc3ec048b3f8543fbdd1581a79df63bbebeca823671822a4c5'
SUPPLY = 'd5893c678e3f2217601e8dc20bdd5c5a8c2b393de38ad1a3aad3cf59c548e07a'
SESSION = 'WF-O-CL1307-a01-coord'
ONCE = threading.Lock()


def need(ok):
    if not ok:
        raise RuntimeError('preserve WF-O and scheduler exclusion')


def load(path, pin):
    st = path.lstat()
    need(path.resolve(strict=True) == path and st.st_uid == 1000090 and
         st.st_nlink == 1 and stat.S_ISREG(st.st_mode) and stat.S_IMODE(st.st_mode) == 0o600)
    raw = path.read_bytes()
    need(hashlib.sha256(raw).hexdigest() == pin and path.lstat().st_ctime_ns == st.st_ctime_ns)
    mod = types.ModuleType('_wf25_' + path.stem)
    mod.__file__ = str(path)
    exec(compile(raw, str(path), 'exec', dont_inherit=True), vars(mod))
    return mod


def prepare(layout, child=False):
    need(ONCE.acquire(False) and threading.active_count() == 1)
    m = load(SOURCE, SEND)
    m.harden()
    st = BASE.lstat()
    need(BASE.resolve(strict=True) == BASE and stat.S_ISDIR(st.st_mode) and
         st.st_uid == m.UID and stat.S_IMODE(st.st_mode) == 0o700)
    # Administrative code pins only, sealed into the independently reviewed
    # installation. No authority, interval or receipt is read from this file.
    p = m.parse(m.exact(BASE/'LAYOUT.json', layout))
    need(set(p) == {'registrar.py','bridge25.py','original24.py','wf_commit24.py','supply25.py'})
    need(p['original24.py'] == ORIGINAL and p['wf_commit24.py'] == COMMIT and p['supply25.py'] == SUPPLY)
    for name, h in p.items():
        m.exact(BASE/name, h)
    op = load(BASE/'original24.py', ORIGINAL)
    commit = load(BASE/'wf_commit24.py', COMMIT)
    need(commit.OP == ORIGINAL and op.SEND == SEND and op.COORD == commit.PID_AUTH)
    m.check_code(op.LAYOUT)
    op.clear(m, True)
    need(os.path.lexists(m.STATE/'BRIDGE25') is child)
    for name in ('COORD_ALLOCATION','COORD_ENDORSED','COORD_SETTLED','BRIDGE25_HOLD','RETURN25'):
        need(not os.path.lexists(m.STATE/name))
    return m, op, commit, p


def process(m, pid, argv):
    pr = Path('/proc')/str(pid)
    fields = (pr/'stat').read_bytes().rsplit(b')', 1)[1].split()
    need(pr.stat().st_uid == m.UID and fields[0] not in (b'X', b'Z'))
    need((pr/'exe').samefile(m.PY))
    cmd = (pr/'cmdline').read_bytes()
    need(cmd == b''.join(x.encode()+b'\0' for x in argv))
    return dict(pid=pid, tick=int(fields[19]), argv=m.sha(cmd), boot=m.BOOT)


def peer(m, conn, pid, argv):
    need(pid > 1 and pid != os.getpid())
    cred = struct.unpack('3i', conn.getsockopt(socket.SOL_SOCKET,socket.SO_PEERCRED,12))
    need(cred == (pid, m.UID, os.getgid()))
    # Reuse r3 framing and per-message credentials. This peer is the original
    # registrar or the pane leader, never the already waiting operator socket.
    class Link(m.Peer):
        def __init__(self):
            self.s, self.cred = conn, cred
            self.fd = m.pidfd_opener()(pid)
            self.identity = process(m,pid,argv)
        def live(self):
            need(not select.select([self.fd],[],[],0)[0])
            need(process(m,pid,argv) == self.identity)
    return Link()


def span(m, op, anchor, decision, records):
    d = m.parse(decision)
    need(op.project({k:d[k] for k in op.FIELDS}, records) == decision)
    a = m.parse(anchor)
    need(a == dict(authority=op.COORD, run=op.RUN, registration=op.REG, ready=op.READY,
                   decision=m.sha(decision), **{k:d['proofs'][k] for k in ('order','slot','release')}))
    now = time.time_ns()
    need(max(d['from_ns'],d['release_ns']) <= now and now+d['budget']['seconds']*10**9 < d['until_ns'])
    return d


def args(m, layout, parent, nonce):
    return [m.PY,'-I','-B',str(HERE),layout,str(parent),nonce]


def registrar(m):
    return [m.PY,'-I','-B',str(AUTH)]


def check_return(m, op, pid, allocation, anchor, d, reply):
    need(set(reply) == {'signed','settled','body','endorsement'})
    body = m.exact(m.STATE/'COORD_SIGNED',reply['signed'])
    envelope = m.parse(body)
    b = envelope['body']
    need(m.sha(m.wire(b)) == reply['body'])
    signed = m.exact(m.STATE/'COORD_ENDORSED',reply['endorsement'])
    need(base64.b64decode(envelope['endorsement'],validate=True) == signed)
    need(m.parse(signed) == dict(issuer=op.COORD,parent=pid,boot=m.BOOT,order=allocation,
         body=reply['body'],verified=b['verified'],status='O_RECEIVED_ONLY'))
    need(m.parse(m.exact(m.STATE/'COORD_SETTLED',reply['settled'])) ==
         dict(allocation=allocation, returned=reply['signed'], body=reply['body']))
    need(b['producer']['leader'] == pid and b['role'] == op.COORD and b['run'] == op.RUN)
    need(b['decision'] == m.sha(m.wire(d)) and b['anchor'] == m.sha(anchor))
    need(b['status'] == 'O_RECEIVED_ONLY' and b['downstream_release'] is False)
    need(b['registration']==op.REG and b['ready']==op.READY and b['layout']==op.LAYOUT)
    need(b['slot']==d['proofs']['slot'] and b['gpu']==op.GPU and b['priority']==d['priority'])
    need(b['release'] == d['proofs']['release'] and b['order'] == d['proofs']['order'])
    need(b['waits']['shell_rc'] == b['waits']['outer_rc'] == 0 and len(set(b['exits'])) == 6)
    r = m.parse(m.exact(HOME/(op.RUN+'.server23')/'received.json',b['verified']['received']))
    need(r['o_wait']==b['waits'] and r['downstream_release'] is False)
    need(len(r['o_pins']) == 39 and m.sha(m.wire(r['o_pins'])) == b['pins'])
    need(b['exits'] == [r['o_pins']['%02d_exit'%i] for i in range(6)])
    h = m.parse(m.exact(m.ORIG/'O.handover.json',b['verified']['handover']))
    need(h['received'] == b['verified']['received'] and h['authority'] == b['decision'])
    need(h['order']==b['order'] and h['lock']==b['lock'] and h['at']==b['completed_ns'])
    need(h['gpu']['apps'] == [] and h['gpu']['info'][1] == op.GPU and h['downstream_release'] is False)
    op.clear(m,False)
    need(time.time_ns() < d['until_ns'])
    return b


def on_slot(*, layout, terminal, decisions, authenticate, other, decision, anchor, assign):
    """Original registrar only. Caller already owns the real exclusive interval.
    authenticate('MTR06',gpu,records,pins) and authenticate('WF-O',anchor,decision,
    records) verify the actual sources and dispositions. assign(leader,anchor,
    decision) returns the original independent (assignment SHA, assignment bytes)
    for that physical leader. All arguments except leader are supplied upstream.
    Only a synchronous return after settlement can be reconciled by the caller.
    """
    m, op, _, pins = prepare(layout)
    parent = os.getpid()
    who = process(m,parent,registrar(m))
    need(os.getenv('TMUX_PANE') and callable(authenticate) and callable(assign))
    supply = load(BASE/'supply25.py',SUPPLY)
    bound = supply.bind(terminal,decisions,authenticate)
    need(supply.GPU == op.GPU and set(bound[0]) == op.MTR)
    records = supply.wf_inputs(other,bound)
    d = span(m,op,anchor,decision,records)
    need(authenticate('WF-O',anchor,decision,records.copy()) is True)
    bundle = dict(decision=base64.b64encode(decision).decode(),
                  originals={k:base64.b64encode(v).decode() for k,v in records.items()})
    m.decode(bundle,m.parse(anchor))
    need(len(m.wire(bundle)) <= m.LIMIT)
    nonce = secrets.token_hex(32)
    cmd = args(m,layout,parent,nonce)
    env = dict(PATH='/usr/bin:/bin',HOME=str(HOME),LC_ALL='C.UTF-8',CUDA_VISIBLE_DEVICES='')
    tm = ['/usr/bin/tmux','-N','-L','WFO1307a01']
    def tmux(*params):
        return subprocess.check_output(tm+list(params),cwd=HOME,env=env,timeout=20,
            stdin=subprocess.DEVNULL,stderr=subprocess.DEVNULL).decode('ascii').split()
    need(tmux('display-message','-p','-t',op.RUN+':','#{pid} #{pane_pid} #{pane_dead}') ==
         ['503573','503574','0'])
    ready = m.parse(m.exact(m.STATE/'READY',op.READY))
    need(ready['registration'] == op.REG and ready['physical']['tick']==14415758)
    need(ready['physical']['pid']==503574 and ready['physical']['server']=='503573')
    m.check_reg(op.REG,ready['physical'],m.check_code(op.LAYOUT)['wf_main.py'])
    start = m.publish('BRIDGE25',dict(parent=who,anchor=m.sha(anchor),layout=layout,at=time.time_ns()))
    try:
        # Abstract, one connection, destroyed at accept. No persistent endpoint.
        with m.channel() as listener:
            listener.settimeout(min(60,(d['until_ns']-time.time_ns())/1e9))
            listener.bind('\0WF25.'+nonce)
            listener.listen(1)
            out = tmux('new-session','-d','-P','-F','#{pid} #{pane_pid} #{session_name}',
                       '-s',SESSION,'-c',str(HOME),*cmd)
            need(len(out)==3 and out[0]=='503573' and out[2]==SESSION)
            pid = int(out[1])
            conn,_ = listener.accept()
        with conn:
            conn.settimeout((d['until_ns']-time.time_ns())/1e9)
            conn.setsockopt(socket.SOL_SOCKET,socket.SO_PASSCRED,1)
            channel = peer(m,conn,pid,cmd)
            try:
                channel.live()
                # Receiver sends nothing until SO_PASSCRED is active at both ends.
                tag = dict(parent=who,leader=channel.identity,layout=layout,nonce=nonce,start=start)
                channel.send(tag)
                need(channel.receive()==tag)
                pin,assignment = assign(channel.identity.copy(),anchor,decision)
                need(parent==os.getpid() and process(m,parent,registrar(m))==who)
                need(m.digest(pin) and m.sha(assignment)==pin)
                a = m.parse(assignment)
                need(a['pid']==pid and a['anchor']==m.sha(anchor) and a['decision']==m.sha(decision))
                span(m,op,anchor,decision,records)
                m.exact(AUTH,pins['registrar.py'])
                channel.live()
                channel.send(dict(pin=pin,assignment=a,anchor=m.parse(anchor)))
                channel.send(bundle)
                reply = channel.receive()
                channel.live()
                need(m.exact(m.STATE/'COORD_ALLOCATION',pin)==assignment)
                b = check_return(m,op,pid,pin,anchor,d,reply)
                channel.send(dict(verified=reply['settled']))
                need(channel.receive()==dict(end=reply['settled']))
                op.clear(m,False)
                need(time.time_ns()<d['until_ns'])
                saved = m.publish('RETURN25',dict(parent=who,leader=channel.identity,allocation=pin,
                    result=reply,at=time.time_ns(),downstream_release=False))
                need(time.time_ns()<d['until_ns'])
                return b,reply,saved
            finally:
                channel.close()
    except BaseException:
        m.publish('BRIDGE25_HOLD',dict(parent=parent,at=time.time_ns()))
        raise


def pane():
    need(len(sys.argv)==4 and sys.argv[0]==str(HERE))
    layout, parent, nonce = sys.argv[1:]
    parent = int(parent)
    m, op, commit, pins = prepare(layout,child=True)
    need(m.digest(nonce) and os.environ['TMUX'].split(',')[1]=='503573')
    pid = os.getpid()
    need(m.pane(False)==pid)
    who = process(m,pid,args(m,layout,parent,nonce))
    with m.channel() as conn:
        conn.connect('\0WF25.'+nonce)
        channel = peer(m,conn,parent,registrar(m))
        try:
            channel.live()
            tag = channel.receive()
            need(tag==dict(parent=channel.identity,leader=who,layout=layout,nonce=nonce,start=tag['start']))
            intent = m.parse(m.exact(m.STATE/'BRIDGE25',tag['start']))
            need(intent['parent']==channel.identity and intent['layout']==layout)
            channel.send(tag)
            msg = channel.receive()
            need(set(msg)=={'pin','assignment','anchor'})
            anchor = m.wire(msg['anchor'])
            need(intent['anchor']==m.sha(anchor))
            _,_,decision,records = m.decode(channel.receive(),msg['anchor'])
            d = span(m,op,anchor,decision,records)
            m.exact(AUTH,pins['registrar.py'])
            channel.live()
            body,signed,pin,done = commit.dispatch(op,msg['pin'],m.wire(msg['assignment']),
                                                   anchor,decision,records)
            channel.live()
            need(time.time_ns() < d['until_ns'])
            channel.send(dict(body=m.sha(body),endorsement=m.sha(signed),signed=pin,settled=done))
            need(channel.receive()==dict(verified=done))
            channel.live()
            channel.send(dict(end=done))
        finally:
            channel.close()


if __name__=='__main__':
    try:
        pane()
    except BaseException:
        sys.exit(45)

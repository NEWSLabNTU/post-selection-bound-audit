"""HP07-a05 split for OWNER_HP24. Coordinator owns Desk and Registry.
Call once only in an authenticated, dedicated single-threaded release parent
before P, no open journals or other children. No CLI, listener or retries.
Keep host24_r2 as pinned library. This replaces its execute/handoff as a pair.
"""
from contextlib import contextmanager
import json
import os
import socket
import struct
import sys
from types import SimpleNamespace as NS


def need(x):
    if not x:
        raise ValueError('HP07 HOLD before P else LOCK')


def encode(obj):
    return json.dumps(obj, ensure_ascii=True, allow_nan=False, default=vars,
                      separators=(',', ':')).encode('ascii')


def unique(pairs):
    need(len(pairs) == len(dict(pairs)))
    return dict(pairs)


def send(stream, tag, *parts):
    data = encode([tag, parts])
    need(0 < len(data) <= 1048576)
    stream.sendall(struct.pack('!I', len(data)) + data)


def receive(stream, tag):
    def exact(n):
        data = bytearray()
        while len(data) < n:
            chunk = stream.recv(n-len(data))
            need(chunk)
            data.extend(chunk)
        return bytes(data)
    n, = struct.unpack('!I', exact(4))
    need(0 < n <= 1048576)
    raw = exact(n)
    name, parts = json.loads(raw, object_pairs_hook=unique)
    need(type(parts) is list and name == tag and encode([name,parts]) == raw)
    return parts


class Administrative:
    """Only CL253 rows and the two original projections leave the holder."""
    def __init__(self, stream):
        self.stream = stream

    def capture_combo(self, run, p, a, combo_holder, pending_sha, rows):
        send(self.stream, 'CL253', run, p, a, combo_holder, pending_sha, rows)
        accepted, = receive(self.stream, 'captured')
        return accepted

    def holder_pair(self, p, a, origin, outer):
        send(self.stream, 'pair', p, a, origin, outer)
        left, right = receive(self.stream, 'attested')
        return bytes.fromhex(left), bytes.fromhex(right)


def operator(host, b, record, assessment, stream):
    channel = Administrative(stream)
    holder = host.Holder(channel,record,assessment)
    host.preflight(b,record,assessment)
    plan, archive = b.assets['PLAN.tsv'], b.assets['cl1312_hp_origin/code_only.zip']
    pc, activation = b.role('pc'), b.role('activation')
    hook = b.loaded('cl1324_hp_combo/observer_hook.py',
                    'fc76559b5a150ed38fd994876a6934b03c14e372ffdd41ae95eabb5bf3e452ff')
    witness = b.loaded('cl1324_hp_combo/witness.py',
                       '975f223a80f9a672a9d1763c32ecc023b4916905319cf52887769521aff6aed0')
    observer = hook.bind(b.role('observer'), pc, witness, channel.capture_combo)
    roles = ('limits18','phase','inputs','o','resources','activation','adapter','pc')
    snapshot, _, _, after_p = b.role('holder_call').before_p(
        *(b.role(k) for k in roles), observer, plan, record, assessment)
    need(holder.parent == os.getpid())
    send(stream,'ready',os.getpid(),pc.RUN,pc.GRANT,pc.MANIFEST,pc.PLAN,pc.obligations(plan))
    raw, fields = receive(stream,'P')
    fields['entries'] = tuple(map(tuple,fields['entries']))
    counter = NS(**fields)
    initial = activation.pc_prefix(pc,plan,counter,bytes.fromhex(raw))
    verified = holder.activated(initial,snapshot)
    used = []
    def exchange(p,a):
        need(not used and os.getpid() == holder.parent and initial.pc_prelog == p)
        used.append(a)
        send(stream,'A',p,a)
        fields, = receive(stream,'PA')
        return activation.pc_continue(pc,plan,counter,p,a,NS(**fields))
    origin,outer = after_p(initial,verified,archive,exchange)
    a, = used
    need(outer.status == 'PENDING_PC' and outer.exit == 0 and outer.proof == origin.pending_sha)
    need(origin.run == outer.run == host.RUN)
    left,right = holder.attest(initial.pc_prelog,a,origin,outer)
    need(left and right and left != right)


def coordinator(host,b,reg,stream,child,reaped):
    pc = b.role('pc')
    desktop = b.loaded('cl1312_keyan10/hp/desktop.py',
                       'c83ba17dca7151fa7cca6361ec283e8cb0b07ecebfd360d6dbda479def6d6eb8')
    rec = b.loaded('cl1312_keyan10/hp/pc_reconcile.py',
                   '869333d27efe55d7628be08d8caa3e92c383180ef3ec2e3ea417284ee713f5cf')
    combo = b.loaded('cl1312_hp_combo/projection.py',
                     '02c12c8dc8a8f828bef40440618713596c40cdd7af83ecbf8120fd9e5d4c1443')
    desk = desktop.Desk(pc,b.role('activation'),rec,combo,reg,b.assets['PLAN.tsv'])
    need(reg.ready_for_original(host.RUN,host.PROJECTION,host.REVIEW,host.ORIGIN) is True)
    need(all(callable(f) for f in (reg.commit_prefix,reg.commit_continuation,reg.authenticate_original,
          reg.capture_combo,reg.holder_pair,reg.receipts,reg.same_original_exchange,reg.finish)))
    pid,run,grant,manifest,plan,items = receive(stream,'ready')
    need(pid == child and child != os.getpid())
    need((run,grant,manifest,plan)==(pc.RUN,pc.GRANT,pc.MANIFEST,pc.PLAN))
    need(tuple(map(tuple,items)) == desk.items)
    raw = reg.commit_prefix(run,grant,manifest,plan,desk.items)
    initial = desk.prefix(raw)
    need((initial.original_holder,initial.combo_holder,initial.pc)==(host.ORIGIN,host.COMBO,host.COORD))
    send(stream,'P',raw.hex(),desk.counter)
    p,a = receive(stream,'A')
    need(p == initial.pc_prelog and pc.digest(a) != p)
    pa = desk.continuation(p,a,reg.commit_continuation(run,p,a))
    send(stream,'PA',pa)
    key,x,y,who,proof,rows = receive(stream,'CL253')
    need((key,x,y,who)==(run,p,a,host.COMBO))
    need(reg.capture_combo(key,x,y,who,proof,rows) is True)
    send(stream,'captured',True)
    x,y,origin,outer = receive(stream,'pair')
    need((x,y)==(p,a))
    origin['tickets']={k:NS(**v) for k,v in origin['tickets'].items()}
    signed, terminal = reg.holder_pair(p,a,NS(**origin),NS(**outer))
    send(stream,'attested',signed.hex(),terminal.hex())
    need(stream.recv(1) == b'')
    reaped.append(os.waitpid(child,0))
    need(reaped == [(child,0)])
    independent,durable = reg.receipts(run,p,a)
    result = desk.close(signed,independent,terminal,durable)
    need(result['pending']==proof and result['state']=='ACCOUNTED_ONLY')
    need(reg.finish(run,p,a,result) is True)
    return result


@contextmanager
def _pair():
    a,b = socket.socketpair(socket.AF_UNIX,socket.SOCK_STREAM)
    with a,b:
        need(not a.get_inheritable() and not b.get_inheritable())
        yield a,b


def execute(host, registry, record, assessment, bundle):
    """Use a fresh Registry in its actual parent, never an already-open slot.
    The fork precedes registry checks, P, PA, code staging and guest creation.
    Only the coordinator owns the journal FD. The child keeps one control FD,
    reflected in the pre-P outer baseline. It is closed on guest exec.
    """
    need(sys.platform=='linux' and sys.executable==host.PY and sys.flags.isolated)
    need(sys.dont_write_bytecode and not sys.flags.optimize)
    need(os.getuid()==os.geteuid()==record.uid==1000090)
    need(socket.gethostname()==record.host=='newslab-server-241')
    need(record.authenticated is assessment.authenticated is True)
    need(registry.identity['parent']==os.getpid() and registry.identity['coord']==host.COORD)
    need(registry.phase=='new' and registry.fd is None and not registry.records)
    need(len(os.listdir('/proc/self/task'))==1)
    b=host.Bound(bundle)
    v=b.assets
    spec=json.loads(v['projection.json'])
    need(host.digest(v['projection.json'])==host.PROJECTION and host.digest(v['pins.tsv'])==host.PINS==spec['pins'])
    need(host.digest(v['rhp21c.txt'])==host.REVIEW and host.digest(v['PLAN.tsv'])==spec['plan'])
    need(registry.plan==v['PLAN.tsv'] and host.digest(v['cl1312_hp_origin/code_only.zip'])==spec['projected']['BUNDLE'])
    o,pc=b.role('o'),b.role('pc')
    need(o.RUN==pc.RUN==host.RUN and o.MANIFEST==pc.MANIFEST==spec['projected']['MANIFEST'])
    need(o.BUNDLE==spec['projected']['BUNDLE'] and o.GRANT==spec['grant'])
    need(o.LIFETIME_DECISION==spec['lifetime_decision'] and o.BYTES_DECISION==spec['bytes_decision'])
    need(record.executor==host.ORIGIN)
    reaped=[]
    with _pair() as pair:
        parent,worker=pair
        child=os.fork()
        if child==0:
            rc=1
            try:
                parent.close()
                del registry
                operator(host,b,record,assessment,worker)
                rc=0
            finally:
                os._exit(rc)
        worker.close()
        try:
            return coordinator(host,b,registry,parent,child,reaped)
        finally:
            parent.close()
            if not reaped:
                reaped.append(os.waitpid(child,0))

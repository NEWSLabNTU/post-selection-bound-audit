"""P09 30H, first seed only. In-domain import by the authenticated loader only.
The worker receives a private connected socket, never a storage descriptor.
No CLI, identity issuance, filesystem setup, retries or cleanup of spent names.
"""
import errno
import hashlib
import json
import math
import os
import socket
import stat
import struct
import time
from contextlib import ExitStack, contextmanager
from types import FunctionType

SEED = 20261006
N = 2915
CHUNK = 16384


def need(ok):
    if not ok:
        raise ValueError('30H held')


def wire(obj):
    return (json.dumps(obj, sort_keys=True, ensure_ascii=False,
                       allow_nan=False, separators=(',', ':'))+'\n').encode()


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def same(a,b):
    need(wire(a)==wire(b))


def stamp(x):
    need(type(x) is str and len(x)==64 and x!='0'*64 and
         all(c in '0123456789abcdef' for c in x))
    return x


def match(raw, actual):
    need(type(raw) is bytes and raw and type(actual) is bytes and actual==raw)


def _directory(root):
    path=root.checked()
    st=path.lstat()
    need(st.st_uid==os.geteuid()!=0 and stat.S_IMODE(st.st_mode)==0o700)
    return path


@contextmanager
def directory(root):
    path=_directory(root)
    d=os.open(path,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC)
    try:
        need(os.path.samestat(path.lstat(),os.fstat(d)) and not os.get_inheritable(d))
        yield d
        need(os.path.samestat(_directory(root).lstat(),os.fstat(d)))
    finally:
        os.close(d)


def identity(st, size, links):
    need(stat.S_ISREG(st.st_mode) and st.st_nlink==links and st.st_ino>0
         and st.st_uid==os.geteuid() and st.st_size==size>0 and stat.S_IMODE(st.st_mode)==0)
    return [st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns,st.st_ctime_ns]


def name(seed):
    need(type(seed) is int and seed==SEED)
    return str(seed)+'.cg-dev'


def put(d, raw, validate):
    """Original anonymous handoff. Only the parent calls this, once per spent slot."""
    need(type(raw) is bytes and raw)
    fd=os.open('.',os.O_TMPFILE|os.O_RDWR|os.O_CLOEXEC,0o600,dir_fd=d)
    try:
        st=os.fstat(fd)
        need(stat.S_ISREG(st.st_mode) and st.st_nlink==st.st_size==0 and
             st.st_uid==os.geteuid() and not os.get_inheritable(fd))
        view=memoryview(raw)
        while view:
            n=os.write(fd,view)
            need(n>0)
            view=view[n:]
        os.fsync(fd)
        need(os.fstat(fd).st_size==len(raw) and os.lseek(fd,0,os.SEEK_SET)==0)
        buf=bytearray()
        while len(buf)<len(raw):
            part=os.read(fd,min(1048576,len(raw)-len(buf)))
            need(part)
            buf.extend(part)
        back=bytes(buf)
        match(raw,back)
        validate(back,raw)
        os.fchmod(fd,0)
        os.fsync(fd)
        before=identity(os.fstat(fd),len(raw),0)
        os.link('/proc/self/fd/%d'%fd,name(SEED),dst_dir_fd=d,follow_symlinks=True)
        after=identity(os.fstat(fd),len(raw),1)
        need(before[:4]==after[:4])
    finally:
        os.close(fd)
    os.fsync(d)
    same(identity(os.stat(name(SEED),dir_fd=d,follow_symlinks=False),len(raw),1),after)
    return back,after


def _inaccessible(path):
    # Called inside the measured, already confined worker, before the source handoff.
    try:
        fd=os.open(path,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC|os.O_RDONLY)
    except OSError as exc:
        need(exc.errno in (errno.EACCES,errno.EPERM))
    else:
        os.close(fd)
        raise ValueError('missing confinement')
    # Landlock checks opens, not DAC search. Require the same installed role policy.
    from cl812_limits30h import require_guard
    require_guard(path)


def _gate(stage,ordinal,pid):
    return wire(dict(stage=stage,ordinal=ordinal,pid=pid,seed=SEED))


def frame(raw,stage,n,pid):
    if stage=='open' and n==0:
        if raw==b'!BIND':
            raise ValueError
        if raw==b'!PREPARE':
            raise ValueError
        if raw==b'!ROW':
            raise ValueError
        if raw==b'!WINDOW':
            raise ValueError
    match(_gate(stage,n,pid),raw)


def alive(sock, deadline):
    left=deadline-time.monotonic()
    need(math.isfinite(left) and left>0)
    sock.settimeout(left)


def send(sock,data,deadline):
    alive(sock,deadline)
    need(type(data) is bytes and 0<len(data)<=CHUNK and sock.send(data)==len(data))


def recv(sock,deadline,pid,ids):
    alive(sock,deadline)
    size=struct.calcsize('3i')
    data,anc,flags,_=sock.recvmsg(CHUNK,socket.CMSG_SPACE(size))
    need(data and not flags and len(anc)==1)
    level,kind,raw=anc[0]
    need((level,kind)==(socket.SOL_SOCKET,socket.SCM_CREDENTIALS)
         and struct.unpack('3i',raw)==(pid,*ids))
    return data


def channel(sock):
    need(sock.family==socket.AF_UNIX and sock.type==socket.SOCK_SEQPACKET
         and not sock.get_inheritable() and sock.getsockopt(socket.SOL_SOCKET,socket.SO_PASSCRED)==1)


def push(write,body):
    write(struct.pack('!Q',len(body)))
    for off in range(0,len(body),CHUNK):
        write(body[off:off+CHUNK])


def pull(read,limit):
    size,=struct.unpack('!Q',read())
    need(0<size<=limit)
    body=bytearray()
    while len(body)<size:
        chunk=read()
        need(len(chunk)==min(CHUNK,size-len(body)))
        body.extend(chunk)
    return bytes(body)


def _worker_port(holder,exchange,binding,keys):
    class Port:
        def __init__(self):
            self.n=0
            self.done=False
            self.cursor=None

        def __getattr__(self,k):
            return getattr(holder,k)

        def confirm(self,phase,envelope):
            if phase=='RESERVED_BEFORE_DEV':
                exchange('open',0)
            if phase=='FETCH':
                self.n+=1
                exchange('fetch',self.n)
            return holder.confirm(phase,envelope)

        def close_receipt(self,seed,pin,opens,hashes,attempts,lookups):
            cur=self.cursor
            need(not self.done and cur.closed and cur.stream.closed and self.n==N)
            same([seed,pin,opens,hashes,attempts,lookups],[SEED,binding,1,1,N,N])
            need(holder.close_receipt(seed,pin,opens,hashes,attempts,lookups) is True)
            row=holder.audit_source(seed,pin)
            expected=dict(seed=seed,binding_sha256=pin,activations=1,h5_checks=1,
                          fetches=N,unique=N,closed=True,keys_sha256=keys)
            same(row,dict(expected,attempts=N,lookups=N,generation=cur.generation))
            exchange('audit',N)
            self.done=True
            return True
    return Port()


def _receive(j,peer,plan,entry,binding,proof,take,seconds,original,review):
    run=peer.run
    address=j.target(plan,SEED,os.getpid(),binding)
    with ExitStack() as budget:
        budget.enter_context(run._deadline(seconds))
        ready,pins=take(address,entry)
        pins=peer.receive_pins(address,entry,proof,ready,pins)
        rx=run._Receiver(**{k:pins[k] for k in ('address','entry','summary','source_pid',
                                                'token','key','root')})
        rx._budget=budget
        budget.callback(rx.close)
        receiver,attestor=rx.endpoint(address,entry,attestor=pins['attestor'])
        run._peer(rx,rx.source,pins['source_ids'])
        snap=j.child_o.receive_one(plan,SEED,binding_bytes=binding,receiver=receiver,
                 attestor=attestor,original_code=original,review_bytes=review)
        need(snap.seed==SEED and snap.generation==proof['generation']
             and snap.source_id==proof['basis'] and sha(wire(snap.keys))==proof['keys'])
        same(snap.pins,proof['pins'])
        return snap

def _address(plan,j,pid):
    # Only a rendezvous name. Authenticate both processes via the kernel.
    return b'\0cl812-h-'+sha(wire([sha(j.plan_bytes(plan)),SEED,pid])).encode('ascii')


def _pin(sock,pid,ids):
    cred=sock.getsockopt(socket.SOL_SOCKET,socket.SO_PEERCRED,struct.calcsize('3i'))
    need(struct.unpack('3i',cred)==(pid,*ids))
    sock.setsockopt(socket.SOL_SOCKET,socket.SO_PASSCRED,1)
    channel(sock)


def worker06(*, plan, j, peer, engine, original_code, review_bytes, binding_bytes,
             proof, take, dev, journal, authority, receive_seconds, parent_ids, lifetime):
    """Trusted child boot calls this once. It never receives admin or seal handles."""
    with socket.socket(socket.AF_UNIX,socket.SOCK_SEQPACKET) as sock:
        peer.run._linux()
        pid=os.getpid()
        parent=os.getppid()
        need(parent>1 and os.getuid()==os.geteuid()>0 and peer.s is j.s)
        deadline=time.monotonic()+peer.run.bounded_q.seconds(lifetime)
        alive(sock,deadline)
        sock.setsockopt(socket.SOL_SOCKET,socket.SO_PASSCRED,1)
        sock.connect(_address(plan,j,parent))
        _pin(sock,parent,parent_ids)
        read=lambda:recv(sock,deadline,parent,parent_ids)
        write=lambda b:send(sock,b,deadline)
        def exchange(stage,n):
            request=_gate(stage,n,pid)
            write(request)
            match(request,read())
        j.plan_bytes(plan)
        guards=json.loads(read())
        need(type(guards) is list and len(guards)==4 and
             guards[:2]==[plan.admin.path,plan.private.path])
        for p in guards:
            need(type(p) is str and os.path.isabs(p))
            _inaccessible(p)
        pin=plan.tickets[0].expected_sha256
        j.order2.base._projection(SEED,binding_bytes,plan.tickets[0],plan.runtime,proof)
        write(wire(dict(pid=pid,scope=j.s._scope(plan,plan.tickets[0]),proof=proof)))
        entry=stamp(read().decode('ascii'))
        snap=_receive(j,peer,plan,entry,binding_bytes,proof,take,receive_seconds,
                      original_code,review_bytes)
        holder=None
        try:
            holder=j.holder_o.bind(snapshot=snap,original_code=original_code,review_bytes=review_bytes,
                                   expected_sha256=pin,binding_bytes=binding_bytes,authority=authority,
                                   dev=dev,proof=journal)
            need(holder.seed==SEED and holder.binding_sha256==pin and holder.snap is snap)
            port=_worker_port(holder,exchange,pin,proof['keys'])
            joint=j.order2.base.joint
            prepared=joint.launch.prepare(engine=engine,seed=SEED,expected_sha256=pin,
                      binding_bytes=binding_bytes,original_code=original_code,review_bytes=review_bytes,port=port)
        except BaseException as failure:
            # The parent is still waiting for open. Never replay an authority event.
            try:
                if holder is None:
                    write(b'!BIND')
                elif holder.phase is None:
                    write(b'!PREPARE')
                elif holder.view is not None and holder.view.closed and not holder.view.finished:
                    # close_view already carries coverage. Only distinguish the local
                    # pre-finally site on the pinned projection_ready.project body.
                    if (failure.__context__ is not None and
                            failure.__context__.__traceback__ is not None and
                            failure.__context__.__traceback__.tb_frame.f_code is joint.launch.project.__code__):
                        line=failure.__context__.__traceback__.tb_lineno
                        if 106<=line<=142:
                            write(b'!ROW')
                        elif 144<=line<=145:
                            write(b'!WINDOW')
            except BaseException:
                pass
            raise
        cur=port.cursor=prepared.source
        try:
            need(type(cur) is joint.DevelopmentCursor and cur.port is port and
                 cur.seed==SEED and cur.binding_sha256==pin and len(cur.keys)==len(set(cur.keys))==N
                 and sha(wire(cur.keys))==proof['keys'] and cur.keys==tuple(w.key for w in prepared.rows))
            cohort=engine.Cohort(profile=plan.profile,program=j.s.PROGRAM,runtime=plan.runtime)
            saved=None
            def sink(raw):
                nonlocal saved
                need(saved is None and port.done and cur.finished and cur.closed and not cur.invalid)
                saved=sha(raw)
                exchange('put',N)
                push(write,raw)
                back=pull(read,len(raw))
                match(raw,back)
                return back
            result=joint.launch.run_one(cohort=cohort,prepared=prepared,put_and_readback=sink)
            same(result,dict(seed=SEED,binding_sha256=pin,output_sha256=stamp(saved),
                             windows=N,status='FIT_RETURNED',profile=plan.profile))
            write(wire(result))
            match(read(),b'closed')
        except BaseException:
            if not cur.closed:
                cur.abort()
            raise


def true_exit(observed,pid,entry,rc,first,after):
    need(type(rc) is int and rc==0 and type(pid) is int and pid>0)
    same(observed,dict(entry=entry,pid=pid,exit=0))
    same(first,after)


def _event(scope,control,stage,n,pid):
    # A fresh authority check on every attempt. No value here issues an authorization.
    req=sha(_gate(stage,n,pid))
    need(control.active(scope,'parent' if stage in ('reserve','close','commit') else 'child',
                        stage,n,req) is True)


def _roots(plan,watch,archive):
    roots=[plan.admin,plan.private,watch,archive]
    paths=[_directory(x) for x in roots]
    need(len({(x.device,x.inode) for x in roots})==4)
    for a in paths:
        for b in paths:
            need(a not in b.parents)


def supervise06(*, plan,j,peer,engine,prepared,prior,accepted,original_code,review_bytes,
                control,observer,boot,child_ids,watch,archive,lifetime,grace,max_bytes):
    """Inside CL812. boot(seed) is an importable trusted top-level child target.
    The original issuer and observer supply independently authenticated records.
    """
    peer.run._linux()
    s=j.s
    need(peer.s is s and type(max_bytes) is int and max_bytes>0 and control is not observer)
    need(os.getuid()==os.geteuid()>0 and type(child_ids) is tuple and len(child_ids)==2
         and all(type(x) is int and x>0 for x in child_ids))
    need(type(boot) is FunctionType and boot.__module__!='__main__' and boot.__name__==boot.__qualname__ and not boot.__closure__)
    canonical,bindings=j._checked(plan,prepared,prior)
    j.order2.base.joint._check_roots(plan)
    _roots(plan,watch,archive)
    ticket=s._plan(plan,SEED)
    scope=s._scope(plan,ticket)
    batch=accepted(plan.batch)
    same(batch,dict(batch=plan.batch,plan=sha(canonical),accepted=True,event=stamp(batch['event'])))
    catalog=j.order2.o.references(original_code,review_bytes)
    proofs=j.order2._match(plan,catalog,control.read(scope,'source_history'),
                           observer.read(scope,'source_history'),bindings)
    proof=proofs[0]
    current=json.loads(bindings[0])
    need(engine.ARM==s.ARM and tuple(engine.SEEDS)==s.SEEDS)
    projection=sha(wire(proof))
    same(observer.read(scope,'projection'),dict(commitment=projection,no_labels=True))
    def mark(k,v):
        s._mark(plan,SEED,k,v)
    def record(k):
        return s._record(plan,SEED,k)
    def evidence(k,v):
        mark('custody2-'+k,dict(scope=scope,value=v))
    def isolated(side):
        expected=dict(isolated=True,private_channels=True,prior_complete=True,active=True,
                      permitted=[] if side=='parent' else [SEED],no_inheritance=True)
        for src in (control,observer):
            same(src.read(scope,'isolation_'+side),expected)
    isolated('parent')
    _event(scope,control,'reserve',0,os.getpid())
    mark('slot',scope)
    projection_ref=stamp(observer.read(scope,'projection_event'))
    entry=stamp(control.reserve(scope,projection_ref))
    same(control.read(scope,'reservation'),entry)
    same(control.read(scope,'reserved'),dict(exclusive=True,current=True,prior_closed=True))
    evidence('reservation',dict(entry=entry,projection=projection_ref))
    seconds=peer.run.bounded_q.seconds(lifetime)
    deadline=time.monotonic()+seconds
    with ExitStack() as stack:
        d=stack.enter_context(directory(plan.private))
        listener=stack.enter_context(socket.socket(socket.AF_UNIX,socket.SOCK_SEQPACKET))
        listener.bind(_address(plan,j,os.getpid()))
        listener.listen(1)
        member=peer.run.bounded_q.Member(target=boot,args=(SEED,))
        left=None
        try:
            member.begin(root=watch,seed=SEED,entry=entry,lifetime=lifetime,grace=grace)
            pid=member.pid
            who=dict(scope=scope,pid=pid)
            mark('launched',who)
            alive(listener,deadline)
            left,_=listener.accept()
            listener.close()
            _pin(left,pid,child_ids)
            read=lambda:recv(left,deadline,pid,child_ids)
            write=lambda b:send(left,b,deadline)
            def allow(stage,n):
                raw=read()
                frame(raw,stage,n,pid)
                _event(scope,control,stage,n,pid)
                write(raw)
            write(wire([plan.admin.path,plan.private.path,watch.path,archive.path]))
            match(read(),wire(dict(pid=pid,scope=scope,proof=proof)))
            mark('consumed',who)
            isolated('child')
            same(observer.read(scope,'worker_pid'),pid)
            same(observer.read(scope,'transfer'),dict(seed=SEED,exclusive=True,retained=True,unspent=True))
            _event(scope,control,'fit',0,pid)
            write(entry.encode('ascii'))
            frame(read(),'open',0,pid)
            _event(scope,control,'open',0,pid)
            mark('opening',scope)
            write(_gate('open',0,pid))
            for n in range(1,N+1):
                allow('fetch',n)
            allow('audit',N)
            audit=dict(seed=SEED,binding_sha256=ticket.expected_sha256,activations=1,h5_checks=1,
                       fetches=N,unique=N,closed=True,keys_sha256=proof['keys'])
            same(observer.read(scope,'access'),audit)
            mark('access',audit)
            allow('put',N)
            raw=pull(read,max_bytes)
            obj=json.loads(raw)
            same([obj['schema'],obj['arm'],obj['binding'],obj['seed'],obj['profile']],
                 ['WF-CG-F0-1',s.ARM,ticket.expected_sha256,SEED,plan.profile])
            _event(scope,control,'seal',N,pid)
            back,first=put(d,raw,engine.validate_output)
            receipt=dict(scope=scope,pid=pid,days=current['days'],common=current['common'],
                         system=current['system'],audit=audit,output_sha256=sha(back))
            first_row=dict(entry=entry,identity=first,receipt=sha(wire(receipt)))
            mark('immutable-first',first_row)
            lock=sha(wire(record('immutable-first')))
            initial=dict(entry=entry,lock=lock,receipt=first_row['receipt'],object=sha(wire(first)))
            evidence('first',initial)
            push(write,back)
            del raw,back,obj
            match(read(),wire(dict(seed=SEED,binding_sha256=ticket.expected_sha256,
                  output_sha256=receipt['output_sha256'],windows=N,status='FIT_RETURNED',profile=plan.profile)))
            mark('sealed',receipt)
            write(b'closed')
            left.close()
            member.join()
            rc=member.exitcode
            mark('exit',dict(who,exit=rc))
            observed=json.loads(s._read(watch,str(SEED)+'.observed'))
            def recheck():
                now=identity(os.stat(name(SEED),dir_fd=d,follow_symlinks=False),first[2],1)
                true_exit(observed,pid,entry,rc,first,now)
                _roots(plan,watch,archive)
                same(record('immutable-first'),first_row)
            recheck()
            s._verify_receipts(plan,ticket,pid,receipt)
            _event(scope,control,'close',0,pid)
            final=dict(receipt,exit=rc)
            tag=sha(wire(final))
            local=dict(event=sha(wire(dict(first=initial,observed=observed,receipt=tag))),
                       receipt=final,complete=True)
            mark('independent-account',local)
            # The control record must pre-exist and must not be reconstructed from our answer.
            separate=control.read(scope,'control_account')
            # A real post-exit same-inode check, no reopening and no external yes/no.
            recheck()
            mark('withdrawn',dict(first=initial,object=first,observed=observed))
            confirmation=sha(wire(record('withdrawn')))
            match_row=dict(events=dict(control=stamp(separate['event']),observer=local['event']),
                           confirmation=confirmation,receipt=tag)
            request=dict(match=match_row,receipt=final)
            body=peer.run.match_bytes(scope,request,separate,local,observed,initial,confirmation)
            match(body,wire(final))
            evidence('matched',match_row)
            stored=peer.run.archive(plan,SEED,archive_root=archive,request=request,
                  control=separate,observer=local,observed=observed,first=initial,confirmation=confirmation)
            same(stored,tag)
            mark('archive',dict(scope=scope,receipt=tag))
            # archive_once used exclusive() which already synced and compared the admin bytes.
            info=(archive.checked()/(str(SEED)+'.account')).lstat()
            need(stat.S_ISREG(info.st_mode) and info.st_nlink==1 and info.st_uid==os.geteuid()
                 and info.st_size==len(body) and stat.S_IMODE(info.st_mode)==0o600)
            ack=sha(wire(dict(identity=[info.st_dev,info.st_ino,info.st_size,info.st_ctime_ns],
                               tag=stored,match=match_row)))
            archived=dict(archive=stored,confirmation=ack,sha256=tag)
            evidence('archived',archived)
            recheck()
            _event(scope,control,'commit',0,pid)
            need(control.commit(scope,entry,archived) is True)
            evidence('commit',sha(wire(dict(entry=entry,archive=archived))))
            mark('closed',dict(final,accepted=True))
            peer.finish(plan,SEED,watch)
            recheck()
        finally:
            if left is not None:
                left.close()
            member.finish()
    return dict(seed=SEED,status='ACCOUNTED')


def child_entry(seed, *, host,peer,child_fields,plan,parent_ids,lifetime,**fields):
    """In the existing trusted spawn target. The original binding enters child once."""
    try:
        need(type(seed) is int and seed==SEED and host.junction_o.s is peer.s)
        args=child_fields(host,plan,seed,channels=None,**fields)
        need(args.pop('channels') is None)
        dev=host.native_dev_q.Development(args.pop('original'),seed=seed,
                expected_sha256=plan.tickets[0].expected_sha256,
                binding_bytes=args['binding_bytes'],proof=args['proof'])
        worker06(j=host.junction_o,peer=peer,dev=dev,parent_ids=parent_ids,
                 lifetime=lifetime,**args)
    except BaseException:
        raise SystemExit(1) from None


def parent_entry(*,host,peer,plan,**fields):
    host._enter('parent',plan.runtime)
    return supervise06(plan=plan,j=host.junction_o,peer=peer,engine=host.cg_single,**fields)

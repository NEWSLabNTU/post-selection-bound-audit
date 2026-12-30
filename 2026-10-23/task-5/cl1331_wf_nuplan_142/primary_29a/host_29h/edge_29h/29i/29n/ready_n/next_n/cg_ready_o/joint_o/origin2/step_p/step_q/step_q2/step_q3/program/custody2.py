"""Protected CG development client. No site discovery, service keys or default grants."""
from dataclasses import dataclass
import json
import os
import secrets
import socket
import stat
import struct
import sys

import cg_supervisor_o as s
import joint_o as joint
import origin_ready as origin

need, wire, digest = s.need, s.wire, s.digest
LIMIT = 32768
ROLES = ('control', 'vault', 'observer')


@dataclass(frozen=True)
class Peer:
    pid: int
    uid: int
    gid: int


def check_roles(operator, supervisor, peers):
    need(type(operator) is int and type(supervisor) is int and min(operator, supervisor) > 0
         and set(peers) == set(ROLES), 'role map')
    for p in peers.values():
        need(type(p) is Peer and all(type(n) is int and n > 0 for n in (p.pid,p.uid,p.gid)),
             'peer credential')
    need(len({operator,supervisor,*(p.uid for p in peers.values())}) == 5
         and len({p.pid for p in peers.values()}) == 3, 'independent custody')


def _peer(sock, pin):
    need(type(sock) is socket.socket and sock.family == socket.AF_UNIX and
         sock.getsockopt(socket.SOL_SOCKET,socket.SO_TYPE) == socket.SOCK_SEQPACKET and
         not sock.get_inheritable() and 0 < (sock.gettimeout() or 0) < float('inf'),
         'private channel')
    pid,uid,gid = struct.unpack('3i',sock.getsockopt(socket.SOL_SOCKET,socket.SO_PEERCRED,
                                                    struct.calcsize('3i')))
    need(Peer(pid,uid,gid) == pin and pid != os.getpid(), 'peer mismatch')


class Channels:
    """Only the independently pinned local launcher can supply these descriptors."""
    def __init__(self, *, operator, supervisor, peers, sockets):
        need(sys.platform == 'linux' and sys.flags.isolated and sys.flags.dont_write_bytecode
             and not sys.flags.optimize and os.getuid() == os.geteuid() == supervisor, 'loader')
        check_roles(operator,supervisor,peers)
        self.pid = os.getpid()
        self.pins,self.sockets = dict(peers),dict(sockets)
        need(set(sockets)==set(ROLES),'channels')
        for role in ROLES:
            _peer(self.sockets[role],self.pins[role])

    def exchange(self,role,data):
        need(os.getpid()==self.pid and 0<len(data)<=LIMIT,'process')
        channel = self.sockets[role]
        _peer(channel,self.pins[role])
        need(channel.send(data)==len(data),'packet write')
        raw,anc,flags,_ = channel.recvmsg(LIMIT+1)
        need(not anc and not flags and 0<len(raw)<=LIMIT,'packet read')
        _peer(channel,self.pins[role])
        return raw


def _projection(seed, raw, ticket, runtime, proof):
    need(type(raw) is bytes and digest(raw)==ticket.expected_sha256,'ticket')
    b = json.loads(raw)
    c,y = b['common'],b['system']
    need(wire(b)==raw and wire(b)==wire(dict(arm=s.ARM,seed=seed,profile='BOUND_DEV',
        windows=2915,days=40,common=c,system=y)) and set(c)==set(s.COMMON) and
        set(y)==set(s.SYSTEM) and all(s.valid_hash(x) for x in (*c.values(),*y.values()))
        and c['program']==s.PROGRAM==origin.ENGINE and c['scope']==origin.ORDER
        and c['registration']==origin.PLAN and c['runtime']==runtime
        and y['authorization']!=y['reservation'],'release binding')
    need(type(proof) is dict and set(proof)=={'generation','basis','keys','pins','receipt'}
         and all(s.valid_hash(proof[k]) for k in ('generation','basis','keys','receipt'))
         and wire(proof['pins'])==wire(dict(roster=c['roster'],columns=c['columns'],
                                           projection=y['projection'])),'pre-attested projection')
    return b


class _Link:
    def __init__(self, plan, ticket, binding, proof, transport):
        self.plan,self.t = plan,ticket
        self.seed,self.scope = ticket.seed,s._scope(plan,ticket)
        self.b,self.proof,self.transport = binding,proof,transport
        self.state = 'new'
        self.entry = None
        self.lock = None
        self.final = None
        self.fetches = 0

    def call(self,role,op,body):
        req = wire(dict(version='CG_DEV_ONLY_2',role=role,op=op,nonce=secrets.token_hex(32),
                        pid=os.getpid(),scope=self.scope,body=body))
        raw = self.transport.exchange(role,req)
        need(type(raw) is bytes and 0<len(raw)<=LIMIT,'receipt length')
        obj = json.loads(raw)
        result = obj['result']
        need(type(result) is dict and raw==wire(dict(request=digest(req),accepted=True,
                                                     result=result)), 'reply binding')
        return result

    def event(self,role,op,body,expected):
        result = self.call(role,op,body)
        ref = result.get('event')
        need(s.valid_hash(ref) and wire(result)==wire(dict(expected,event=ref)),op)
        return ref

    def mark(self,kind,row):
        s._mark(self.plan,self.seed,'custody2-'+kind,dict(scope=self.scope,value=row))

    def load(self,kind):
        row = s._record(self.plan,self.seed,'custody2-'+kind)
        need(wire(row)==wire(dict(scope=self.scope,value=row['value'])),'event scope')
        return row['value']

    def permit(self,seed,pin,stage):
        need(type(seed) is int and (seed,pin)==(self.seed,self.t.expected_sha256),'issue')
        previous = self.state
        self.state = 'stopped'
        valid = {'reserve':('new',),'fit':('new',),'open':('fit',),'fetch':('open','fetch'),
                 'audit':('fetch',),'put':('audit',),'seal':('put',),'close':('reserve',),
                 'commit':('archived',)}
        need(previous in valid[stage],'stage')
        if stage=='reserve':
            # Independent source commitment predates the final execution release.
            evidence = self.event('observer','projection',self.proof,
                                  dict(commitment=digest(wire(self.proof)),no_labels=True))
            self.entry = self.event('control','reserve',
                dict(projection=evidence,owner=origin.DECISION,order=origin.ORDER,
                     registration=origin.PLAN,prior=list(s.SEEDS[:s.SEEDS.index(seed)])),
                dict(exclusive=True,current=True,prior_closed=True))
            self.mark('reservation',dict(entry=self.entry,projection=evidence))
        else:
            if stage=='fit':
                self.entry = self.load('reservation')['entry']
                need(s.valid_hash(self.entry),'reservation proof')
            if stage=='fetch':
                self.fetches += 1
                need(self.fetches<=2915,'budget')
            if stage=='audit':
                need(self.fetches==2915,'attempts')
            args = dict(entry=self.entry,ordinal=self.fetches)
            if stage=='commit':
                args['archive'] = self.load('archived')
            ref = self.event('control',stage,args,dict(current=True,exclusive=True))
            if stage=='put':
                account = s._record(self.plan,seed,'access')
                self.check_access(account)
                self.event('vault','one_write_readback',dict(entry=self.entry,permit=ref),
                           dict(exclusive=True,empty=True,bounded=True))
            if stage=='commit':
                self.mark('commit',ref)
        self.state = stage
        return True

    def check_access(self,account):
        need(wire(account)==wire(dict(seed=self.seed,binding_sha256=self.t.expected_sha256,
            activations=1,h5_checks=1,fetches=2915,unique=2915,closed=True,
            keys_sha256=self.proof['keys'])),'independent totals')

    def validate(self,r):
        self.check_access(r['audit'])
        need(type(r['pid']) is int and r['pid']>0 and s.valid_hash(r['output_sha256']) and
             wire(r)==wire(dict(scope=self.scope,pid=r['pid'],days=40,common=self.b['common'],
                                system=self.b['system'],audit=r['audit'],
                                output_sha256=r['output_sha256'])),'private receipt')

    def seal(self,r):
        need(self.state=='seal','first closure')
        self.state = 'stopped'
        self.validate(r)
        need(r['pid']==os.getpid(),'worker identity')
        # No further open of the private body. Bind the final single-link object.
        p = self.plan.private.checked()/(str(self.seed)+'.cg-dev')
        a = p.lstat()
        need(stat.S_ISREG(a.st_mode) and a.st_nlink==1 and a.st_ino and a.st_size>0,'object')
        identity = [a.st_dev,a.st_ino,a.st_size,a.st_mtime_ns,a.st_ctime_ns]
        h = digest(wire(r))
        lock = self.event('vault','withdraw_first',dict(entry=self.entry,identity=identity,
                          receipt=r),dict(first=True,durable=True,revoked=True,handles_closed=True,
                                          object=digest(wire(identity)),receipt=h))
        self.mark('first',dict(entry=self.entry,lock=lock,receipt=h,object=digest(wire(identity))))
        self.state = 'withdrawn'
        return True

    def confirm(self,r):
        need(self.state=='close','close order')
        self.state = 'stopped'
        original = dict(r)
        rc = original.pop('exit')
        need(type(rc) is int and rc==0,'exit')
        self.validate(original)
        row = self.load('first')
        need(s.valid_hash(row['object']) and s.valid_hash(row['lock']) and
             wire(row)==wire(dict(entry=self.entry,lock=row['lock'],object=row['object'],
                                  receipt=digest(wire(original)))),'first seal')
        self.lock = self.event('observer','check_withdrawal',dict(first=row,pid=r['pid']),
                               dict(first=row['lock'],revoked=True,exit=0,unchanged=True))
        self.final = wire(r)
        self.state = 'confirmed'
        return True

    def reconcile(self,r):
        need(self.state=='confirmed' and wire(r)==self.final,'account order')
        self.state = 'stopped'
        refs = {}
        for role in ('control','observer'):
            # Query contains neither the expected totals nor the output hash.
            result = self.call(role,'account',dict(entry=self.entry))
            refs[role] = result['event']
            need(s.valid_hash(refs[role]) and wire(result)==wire(dict(
                event=refs[role],receipt=r,complete=True)), 'original account')
        need(refs['observer']!=refs['control'],'same account')
        self.mark('matched',dict(events=refs,confirmation=self.lock,receipt=digest(self.final)))
        self.state = 'matched'
        return True

    def archive(self,r):
        need(self.state=='matched' and wire(r)==self.final,'archive order')
        self.state = 'stopped'
        h = digest(self.final)
        ref = self.event('vault','archive_once',dict(receipt=r,match=self.load('matched')),
                         dict(sha256=h,readback=True,durable=True,first=True))
        proof = self.event('observer','check_archive',dict(archive=ref),
                           dict(sha256=h,durable=True,immutable=True))
        self.mark('archived',dict(archive=ref,confirmation=proof,sha256=h))
        self.state = 'archived'
        return h


def _bound(plan,seed,raw,proof,channels):
    need(type(channels) is Channels and plan.profile=='BOUND_DEV','original loader')
    joint._check_roots(plan)
    t = s._plan(plan,seed)
    b = _projection(seed,raw,t,plan.runtime,proof)
    return _Link(plan,t,b,json.loads(wire(proof)),channels)


def supervise(plan,seed,*,binding_bytes,proof,channels,launch):
    link = _bound(plan,seed,binding_bytes,proof,channels)
    return joint.supervise(plan,seed,authorize=link.permit,launch=launch,
                           confirm_seal=link.confirm,reconcile=link.reconcile,archive=link.archive)


def worker(plan,seed,*,binding_bytes,proof,channels,engine,original_code,review_bytes,port):
    try:
        link = _bound(plan,seed,binding_bytes,proof,channels)
        need(port.snap.generation==proof['generation'] and port.snap.source_id==proof['basis']
             and digest(wire(port.snap.keys))==proof['keys']
             and wire(port.snap.pins)==wire(proof['pins']),'retained snapshot')
        joint.worker_exit(plan,seed,engine=engine,binding_bytes=binding_bytes,
            original_code=original_code,review_bytes=review_bytes,port=port,
            authorize=link.permit,audit_source=port.audit_source,seal=link.seal)
    except BaseException:
        raise SystemExit(1) from None

"""Local adapter for the PC03 project stage. No network, launcher, issuer or default port.

Pass StationPort to the original H.child in each isolated worker. Pass Registrar
to join142_pc.relay_one via relay_pc. H is the original PC03 module. Port calls
inherit its deadlines, original claim, watchdog and sticky HOLD. The owner checks
all roles/capabilities before admission. No frames are used as readiness proofs.
"""
from contextlib import contextmanager


def require(ok):
    if not ok:
        raise ValueError('project handoff HOLD')


def required(p, names):
    require(all(callable(getattr(p, k, None)) for k in names.split()))


def approved(H, o, port, role, step, expected, until):
    """Original custodian independently checks both permits, executable, host
    bindings and full argv against the authorized originals at each checkpoint.
    This read is independent of Order and never gives the PC a private permit.
    """
    r = o.r
    o.unchanged()
    require(expected == r.wire(r.validate(o.spec)) and role in (*H.HOSTS, H.PC))
    require(port.clear(o.id, role, until) is True)
    a = H.canonical(r, port.authenticated_plan(o.id, role, step, until))
    require(set(a) == {'order','role','step','spec','permit_pins','argv'})
    require((a['order'], a['role'], a['step']) == (o.id, role, step))
    require(r.wire(r.validate(a['spec'])) == expected)
    require(r.wire(a['permit_pins']) == r.wire(o.a['permit_pins']))
    if role != H.PC:
        o.check_permit(role, port.read_bound('permit', until))
    args = a['argv']
    require(type(args) is list and len(args) == 2)
    for row, pin in zip(args, o.a['argv_sha']):
        require(type(row) is list and row and all(type(x) is str and x and '\x00' not in x for x in row))
        require(r.sha(r.wire(row)) == pin)
    o.unchanged()
    require(port.clear(o.id, role, until) is True)
    return tuple(tuple(row) for row in args)


def spent(H, o, h, tag):
    return o.r.wire(dict(order=o.id, role=h, session=tag, votes=H.vote_pins(o, tag)))


def ready(H, o, h, tag):
    return o.r.wire(dict(order=o.id, host=h, session=tag,
                         spent=o.r.sha(spent(H, o, h, tag))))


def connection(H, o, h, tag, raw):
    # Original management plane authenticates the bridge and job independently.
    # A connection has no read/write handles and cannot authorize their delivery.
    r = o.r
    a = H.canonical(r, raw)
    run = a['run']
    require(set(run) == {'supervisor','job','bridge','argv_sha256'})
    require(len({r.token(run[k]) for k in ('supervisor','job','bridge')}) == 3)
    require(run['argv_sha256'] == o.a['argv_sha'][H.HOSTS.index(h)])
    require(raw == r.wire(dict(order=o.id, host=h, session=tag, run=run,
                              ready_sha256=r.sha(ready(H, o, h, tag)))))
    return run


def gate(o, tag, roster_sha, connections):
    # A reference to the same two confirmed attachments. No grant or new vote.
    return o.r.wire(dict(order=o.id, session=tag, runs_sha256=roster_sha,
                         connected_sha256=connections))


class StationPort:
    """Wrap the child port before H.child. The original supervisor retains the lock.
    request_local_review_once signals eligibility for the existing local GO only.
    Remote/PC reads cannot trigger that review. It never waits for the peer's GO.
    """
    def __init__(self, H, order, host, port, approved_spec):
        require(host in H.HOSTS)
        required(port, 'authenticated_plan request_local_review_once mark_ready_once '
                       'authenticated_connection wait_release authenticated_runs_hash take_pair_once')
        self.H, self.o, self.h, self.p = H, order, host, port
        self.expected = order.r.wire(order.r.validate(approved_spec))
        require(self.expected == order.r.wire(order.spec))
        self.state, self.pubs, self.seen = 'fresh', {}, set()

    def __getattr__(self, key):
        return getattr(self.p, key)

    def publish_once(self, oid, h, raw, until):
        require(self.state == 'fresh' and (oid,h) == (self.o.id,self.h))
        self.state = 'checking'
        self.H.public(self.o, raw, h)
        approved(self.H, self.o, self.p, h, 'publish', self.expected, until)
        require(self.p.publish_once(oid, h, raw, until) is True)
        self.own, self.state = raw, 'published'
        return True

    def authenticated_public(self, oid, h, until):
        require(self.state == 'published' and oid == self.o.id and h in self.H.HOSTS and h not in self.pubs)
        raw = self.p.authenticated_public(oid, h, until)
        require(h != self.h or raw == self.own)
        self.pubs[h] = self.H.public(self.o, raw, h)
        return raw

    def authenticated_go(self, oid, h, tag, until):
        require(oid == self.o.id and h in self.H.HOSTS and h not in self.seen)
        if self.state == 'published':
            self.state = 'checking'
            require(tag == self.o.r.pair_sha(self.o.spec, self.pubs[241], self.pubs[142]))
            approved(self.H, self.o, self.p, self.h, 'go', self.expected, until)
            require(self.p.request_local_review_once(oid, self.h, tag, until) is True)
            self.tag, self.state = tag, 'reviewed'
        require(self.state == 'reviewed' and tag == self.tag)
        raw = self.p.authenticated_go(oid, h, tag, until)
        require(type(raw) is bytes and self.o.r.sha(raw) == self.H.vote_pins(self.o, tag)[str(h)])
        self.seen.add(h)
        return raw

    def take_pair_once(self, oid, tag, until):
        H, o, h, p = self.H, self.o, self.h, self.p
        require(self.state == 'reviewed' and self.seen == set(H.HOSTS))
        require((oid,tag) == (o.id,self.tag))
        self.state = 'checking'
        require(p.read_bound('spent', until) == spent(H, o, h, tag))
        if h == 142:
            require(p.read_bound('receive_history.access.json', until) ==
                    o.r.wire(H.access(o,h)) + b'\n')
        require(p.clear(oid,h,until) is True)
        require(p.mark_ready_once(oid,h,tag,ready(H,o,h,tag),until) is True)
        self.state = 'ready'
        raw = p.authenticated_connection(oid,h,tag,until)
        connection(H,o,h,tag,raw)
        self.state = 'connected'
        # A single immutable external record for both workers, created only by
        # release_if_clear_once. Neither local attach nor a first frame opens it.
        released = p.wait_release(oid,h,tag,until)
        pairs = H.canonical(o.r,released)['connected_sha256']
        require(set(pairs) == {'241','142'} and pairs[str(h)] == o.r.sha(raw))
        require(len({o.r.token(x) for x in pairs.values()}) == 2)
        roster_sha = o.r.token(p.authenticated_runs_hash(oid,tag,until))
        require(released == gate(o,tag,roster_sha,pairs))
        require(p.clear(oid,h,until) is True)
        self.state = 'released'
        # Holder must compare the released pair and actual attached handles under
        # its original lock, check STOP and deadlines again, and transfer once.
        handles = p.take_pair_once(oid,tag,until)
        self.state = 'taken'
        return handles

class PairedLive:
    def __init__(self, live, jobs, roster, gate_bytes):
        self.live, self.jobs = live, jobs
        self.frozen, self.record = roster, gate_bytes
        self.used = False

    def __getattr__(self, key):
        return getattr(self.live, key)

    def approved_binary_handles(self):
        require(not self.used)
        self.used = True
        v = self.live
        l, o, tag = v.l, v.l.o, v.pair_sha256
        # Original PC03 calls runs(), current_run(), binary_jobs_once() and
        # bound_job() for each role. No handoff on a partial or failing check.
        jobs, pins = v.approved_binary_handles()
        require(v.state == 'relaying' and o.r.wire(v.roster) == self.frozen)
        require(all(a is b for a,b in zip(jobs,self.jobs)))
        require(tuple(pins) == tuple(o.a['argv_sha']))
        require(all(j.poll() is None and not j.text_mode and
                    o.r.sha(o.r.wire(j.args)) == pin for j,pin in zip(jobs,pins)))
        l.check()
        # Atomic conditional write by the original holder. Under the same lock
        # recheck STOP, lifetime, live job/bridge identities, fixed roster, both
        # attachments and no prior release. Never wait for endpoint data here.
        proof = l.invoke(l.port.release_if_clear_once,o.id,tag,self.record)
        require(type(proof) is bytes and proof == self.record)
        return jobs, pins


class Registrar:
    """PC03 registrar adapter. The PC port must hold the separately approved
    external capability to submit both jobs and retain either on partial failure.
    submit_once returns the exact object held for binary_jobs_once, without
    waiting for connection or bytes. No opener is supplied by this module.
    """
    def __init__(self,H,order,authority,approved_spec):
        self.H, self.o = H, order
        self.expected = order.r.wire(order.r.validate(approved_spec))
        require(self.expected == order.r.wire(order.spec))
        self.original = H.Registrar(order,authority)

    @contextmanager
    def consume_once(self, requested):
        H, o, r = self.H, self.o, self.o.r
        o.unchanged()
        require(requested == 'project' and self.expected == r.wire(o.spec))
        with self.original.consume_once(requested) as v:
            l, tag = v.l, v.pair_sha256
            p = l.port
            required(p, 'authenticated_plan authenticated_ready submit_once '
                        'authenticated_connection authenticated_runs bound_job current_run '
                        'binary_jobs_once release_if_clear_once')
            require(v.state == 'approved' and l.role == H.PC)
            require(r.wire(v.permit_pins) == r.wire(o.a['permit_pins']))
            require(self.expected == r.wire(r.validate(v.spec)))
            require(tag == r.pair_sha(v.spec,v.public241,v.public142))
            require(l.read('spent') == spent(H,o,H.PC,tag))
            for h in H.HOSTS:
                row = l.invoke(p.authenticated_ready,o.id,h,tag)
                require(type(row) is bytes and row == ready(H,o,h,tag))
            # Explicit, independent check after Live and both ready proofs.
            # join142_pc's own spec check runs only AFTER this adapter yields.
            pc = r.token(l.invoke(p.current_run,o.id))
            args = approved(H,o,p,H.PC,'launch',self.expected,l.w.until)
            require(self.expected == r.wire(r.validate(v.spec)))
            require(r.wire(v.permit_pins) == r.wire(o.a['permit_pins']))
            require(tag == v.pair_sha256 == r.pair_sha(v.spec,v.public241,v.public142))
            jobs = []
            for h,argv in zip(H.HOSTS,args):
                job = l.invoke(p.submit_once,o.id,h,tag,argv)
                require(job is not None and all(job is not x for x in jobs))
                jobs.append(job)
            links, connected = {}, {}
            for h in H.HOSTS:
                raw = l.invoke(p.authenticated_connection,o.id,h,tag)
                links[str(h)] = connection(H,o,h,tag,raw)
                connected[str(h)] = r.sha(raw)
            roster = H.runs(l,tag)
            require(roster['pc'] == pc and all(roster[k] == row for k,row in links.items()))
            frozen = r.wire(roster)
            record = gate(o,tag,r.sha(frozen),connected)
            yield PairedLive(v,tuple(jobs),frozen,record)


def relay_pc(history,join142_pc,order,authority,approved_spec):
    # Same independent immutable snapshot is checked before launch and by join.
    spec = order.r.validate(approved_spec)
    return join142_pc.relay_one(Registrar(history,order,authority,spec),spec)
